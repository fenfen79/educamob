# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 40: O Renascimento e o Classicismo: A Epopeia d'Os Lusíadas e a Lírica Filosófica de Luís de Camões
Objeto de Conhecimento: O Renascimento e o Classicismo: A Epopeia d'Os Lusíadas e a Lírica Filosófica de Luís de Camões
E-book Fonte: em-lp-c40-obj1-classicismo-camoes-lusiadas-sonetos.md
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis)
Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0
"""

import subprocess
import re

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Foco: Identificação direta, conceitos primários do Classicismo e Camões.
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O Classicismo é o movimento estético do Renascimento europeu que recupera os modelos culturais e filosóficos de qual período histórico?",
        "alternativas": {
            "a": "Da Antiguidade Clássica greco-latina.",
            "b": "Da Idade Média feudal celta.",
            "c": "Do Egito faraônico pré-dinástico.",
            "d": "Da Mesopotâmia suméria arcaica.",
            "e": "Do Império Bizantino otomano."
        },
        "gabarito": "a",
        "resolucao": "O Classicismo renascentista inspira-se diretamente nos valores estéticos e filosóficos da Grécia e da Roma antigas, como o equilíbrio, a harmonia e a clareza formal."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O poeta responsável por introduzir a 'medida nova' (versos decassílabos e formas poéticas italianas como o soneto) em Portugal no ano de 1527 foi:",
        "alternativas": {
            "a": "Sá de Miranda.",
            "b": "Gil Vicente.",
            "c": "Fernão Lopes.",
            "d": "Garcia de Resende.",
            "e": "Padre Antônio Vieira."
        },
        "gabarito": "a",
        "resolucao": "Ao retornar da Itália em 1527, Sá de Miranda introduziu em Portugal o verso decassílabo e as formas renascentistas italianas, inaugurando o Classicismo literário."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A forma poética clássica composta estritamente por catorze versos organizados em dois quartetos e dois tercetos chama-se:",
        "alternativas": {
            "a": "Soneto.",
            "b": "Vilancete.",
            "c": "Cantiga de refrão.",
            "d": "Poema em prosa.",
            "e": "Epigrama fúnebre."
        },
        "gabarito": "a",
        "resolucao": "O soneto é a forma lírica de origem italiana estruturada em quatro estrofes (dois quartetos e dois tercetos), amplamente cultivada por Camões e poetas renascentistas."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Na lírica camoniana, a corrente filosófica que concebe o amor humano como reflexo imperfeito de uma Ideia Suprema de Beleza divina é:",
        "alternativas": {
            "a": "O Neoplatonismo.",
            "b": "O Niilismo.",
            "c": "O Materialismo mecânico.",
            "d": "O Ceticismo radical.",
            "e": "O Existencialismo laico."
        },
        "gabarito": "a",
        "resolucao": "O neoplatonismo renascentista distingue o amor carnal perecível da contemplação espiritual pura da ideia de beleza, inspirando a reflexão lírica de Luís de Camões."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A obra-prima épica de Luís de Camões, publicada em 1572 e consagrada como a maior epopeia da língua portuguesa, intitula-se:",
        "alternativas": {
            "a": "Os Lusíadas.",
            "b": "Mensagem.",
            "c": "Auto da Fama.",
            "d": "Prosopopeia.",
            "e": "Caramuru."
        },
        "gabarito": "a",
        "resolucao": "'Os Lusíadas' (1572) é o grande poema épico nacional português, celebrando a expansão marítima ultramarina e os feitos históricos do povo lusitano."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Sob o ponto de vista de sua estrutura externa, o poema 'Os Lusíadas' divide-se rigorosamente em:",
        "alternativas": {
            "a": "10 cantos compostos em oitava rima com versos decassílabos.",
            "b": "3 atos teatrais escritos em redondilha menor com coro.",
            "c": "100 sonetos independentes sem ligação temática interna.",
            "d": "12 capítulos em prosa jornalística moderna sem rimas.",
            "e": "5 diálogos cômicos entre marinheiros e mercadores."
        },
        "gabarito": "a",
        "resolucao": "'Os Lusíadas' possui 10 cantos, totalizando 1.102 estrofes de oito versos decassílabos (oitava rima, com esquema rimático ABABABCC)."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Quem é o verdadeiro herói cantado na epopeia 'Os Lusíadas'?",
        "alternativas": {
            "a": "O povo português coletivo (o 'peito ilustre lusitano').",
            "b": "Exclusivamente a figura individual do navegador Vasco da Gama.",
            "c": "O deus grego Baco em suas conquistas pela Ásia.",
            "d": "A deusa romana Vênus em suas disputas no Olimpo.",
            "e": "O rei D. Sebastião em sua campanha militar em Alcácer-Quibir."
        },
        "gabarito": "a",
        "resolucao": "Diferente das epopeias antigas centradas em um herói único (Aquiles, Odisseu, Eneias), Camões canta a coletividade dos marinheiros e guerreiros de Portugal."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A viagem marítima histórica que serve de eixo narrativo central para o enredo de 'Os Lusíadas' é:",
        "alternativas": {
            "a": "A expedição pioneira de Vasco da Gama às Índias (1497-1498).",
            "b": "A primeira viagem de circunavegação planetária de Fernão de Magalhães.",
            "c": "A travessia do oceano Atlântico por Pedro Álvares Cabral em 1500.",
            "d": "A exploração das geleiras do polo sul pela marinha de Portugal.",
            "e": "A rota comercial terrestre pela Rota da Seda na Ásia Central."
        },
        "gabarito": "a",
        "resolucao": "O fio condutor de 'Os Lusíadas' é a viagem de Vasco da Gama contornando a África rumo a Calicute (Índia), inserindo na narrativa toda a história passada de Portugal."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A estrutura interna canônica da epopeia clássica em 'Os Lusíadas' organiza-se na seguinte sequência de partes:",
        "alternativas": {
            "a": "Proposição, Invocação, Dedicatória, Narração e Epílogo.",
            "b": "Prólogo, Apresentação de Atores, Farsa, Dança e Cortina.",
            "c": "Tese, Antítese, Síntese, Conclusão e Bibliografia.",
            "d": "Ensaio, Crônica, Notícia, Entrevista e Editorial.",
            "e": "Mote, Primeira Volta, Segunda Volta e Refrão Final."
        },
        "gabarito": "a",
        "resolucao": "A epopeia clássica segue o modelo formal de Homero e Virgílio: Proposição do tema, Invocação das divindades inspiradoras, Dedicatória ao patrono, Narração dos fatos e Epílogo conclusivo."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Na parte da Invocação de 'Os Lusíadas' (Canto I), o poeta pede inspiração poética e vigor verbal para quais entidades?",
        "alternativas": {
            "a": "Às Tágides, ninfas das águas do rio Tejo.",
            "b": "Aos guerreiros samurais do império japonês.",
            "c": "Aos anjos e arcanjos do paraíso bíblico celestial.",
            "d": "Aos corsários ingleses saqueadores de ouro no mar.",
            "e": "Aos filósofos da Revolução Francesa moderna."
        },
        "gabarito": "a",
        "resolucao": "Camões invoca as Tágides (ninfas mitológicas do rio Tejo, em Lisboa), pedindo-lhes um som 'alto e sublimado' para celebrar a glória dos navegadores lusos."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A Dedicatória de 'Os Lusíadas' foi dirigida a qual monarca português da época da publicação (1572)?",
        "alternativas": {
            "a": "Ao jovem rei D. Sebastião.",
            "b": "Ao rei D. Manuel I, o Venturoso.",
            "c": "Ao rei D. João I, mestre de Avis.",
            "d": "Ao rei D. Afonso Henriques.",
            "e": "Ao imperador D. Pedro I do Brasil."
        },
        "gabarito": "a",
        "resolucao": "Camões dedica sua epopeia ao jovem rei D. Sebastião, depositando nele esperanças de renovação patriótica e expansão da fé e do império português."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No plano mitológico de 'Os Lusíadas', qual deus do Olimpo atua como ferrenho adversário dos portugueses tentando impedir sua chegada à Índia?",
        "alternativas": {
            "a": "Baco.",
            "b": "Apolo.",
            "c": "Marte.",
            "d": "Júpiter.",
            "e": "Netuno."
        },
        "gabarito": "a",
        "resolucao": "Baco opõe-se aos lusitanos com fúria por temer que a glória das conquistas portuguesas no Oriente ofuscasse suas próprias vitórias míticas na Índia."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Qual deusa mitológica assume a defesa apaixonada dos portugueses no concílio dos deuses do Canto I, por ver neles semelhanças com seus amados romanos?",
        "alternativas": {
            "a": "Vênus.",
            "b": "Minerva.",
            "c": "Diana.",
            "d": "Juno.",
            "e": "Ceres."
        },
        "gabarito": "a",
        "resolucao": "Vênus (Afrodite) torna-se a protetora dos navegadores lusos, identificando no povo português a bravura, a língua derivada do latim e a devoção amorosa."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto IV de 'Os Lusíadas', no momento da partida das naus na praia de Belém, qual personagem idoso ergue a voz criticando a vaidade do imperialismo ultramarino?",
        "alternativas": {
            "a": "O Velho do Restelo.",
            "b": "O Gigante Adamastor.",
            "c": "O Parvo Joane.",
            "d": "O Conde Andeiro.",
            "e": "O Mestre de Avis."
        },
        "gabarito": "a",
        "resolucao": "O Velho do Restelo é a personificação da prudência tradicional e do bom senso, alertando para os perigos da cobiça e o abandono da agricultura no reino."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto V, a terrível figura monstruosa que surge em forma de nuvem negra e ameaça os marinheiros ao contornarem o sul da África é:",
        "alternativas": {
            "a": "O Gigante Adamastor.",
            "b": "O Minotauro de Creta.",
            "c": "A Quimera com cauda de serpente.",
            "d": "O Cão Cérbero do inferno.",
            "e": "O dragão alado de Fáfnir."
        },
        "gabarito": "a",
        "resolucao": "Adamastor é o gigante mítico criado por Camões para simbolizar o Cabo das Tormentas e a barreira outrora intransponível aos navegadores europeus."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto III de 'Os Lusíadas', o comovente episódio lírico de amor e tragédia da nobre assassinada por razões de Estado é a história de:",
        "alternativas": {
            "a": "Inês de Castro.",
            "b": "D. Leonor Teles.",
            "c": "Florença.",
            "d": "Brízida Vaz.",
            "e": "Inês Pereira."
        },
        "gabarito": "a",
        "resolucao": "O episódio de Inês de Castro ('aquela que depois de morta foi rainha') é a mais célebre pausa lírica do poema épico, retratando o poder destrutivo do ciúme e da tirania de Estado."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Nos Cantos IX e X, a ilha paradisíaca criada por Vênus para premiar os navegadores portugueses com deleites sensoriais e descanso após as lutas é:",
        "alternativas": {
            "a": "A Ilha dos Amores.",
            "b": "A Ilha de Atlântida.",
            "c": "A Ilha das Serpentes.",
            "d": "A Ilha do Naufrágio.",
            "e": "A Ilha de Creta."
        },
        "gabarito": "a",
        "resolucao": "A Ilha dos Amores é uma recompensa alegórica em que as ninfas (Tétis e companheiras) acolhem os heróis lusitanos, simbolizando a glória e a imortalidade conquistadas pelo esforço humano."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O famoso verso camoniano 'Mudam-se os tempos, mudam-se as vontades' introduz uma das temáticas filosóficas mais marcantes de sua lírica, que é:",
        "alternativas": {
            "a": "A instabilidade e a constante mutabilidade de todas as coisas do mundo terreno.",
            "b": "A certeza dogmática de que nada no universo se altera através dos séculos.",
            "c": "A superioridade da força militar bruta sobre os sentimentos de afeto e justiça.",
            "d": "A condenação definitiva da juventude e o elogio cego da velhice passiva.",
            "e": "A proibição de escrever poesias líricas fora de cerimônias de coroação régia."
        },
        "gabarito": "a",
        "resolucao": "O soneto sobre a mutabilidade expressa a angústia renascentista perante a passagem contínua do tempo e a metamorfose contínua da existência e dos sentimentos."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Na lírica de Camões, o poema que começa com os célebres versos 'Amor é fogo que arde sem se ver; / é ferida que dói e não se sente' constrói sua expressividade principalmente através de:",
        "alternativas": {
            "a": "Paradoxos e antíteses, expressando as contradições do sentimento amoroso.",
            "b": "Relatórios descritivos sobre despesas com combustíveis de navios mercantes.",
            "c": "Provérbios camponeses sobre plantio e colheita de videiras no outono.",
            "d": "Palavras estrangeiras inglesas sem tradução para a língua portuguesa.",
            "e": "Insultos agressivos nominais dirigidos aos inimigos de Portugal."
        },
        "gabarito": "a",
        "resolucao": "Camões utiliza antíteses e paradoxos conceituais para definir o amor como experiência inconciliável que une sofrimento e prazer no mesmo instante da sensibilidade humana."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto X de 'Os Lusíadas', a deusa Tétis revela ao navegador Vasco da Gama a visão cósmica do universo conhecida como:",
        "alternativas": {
            "a": "A Máquina do Mundo.",
            "b": "O Labirinto do Minotauro.",
            "c": "O Julgamento da Barca da Glória.",
            "d": "A Dança Macabra Medieval.",
            "e": "A Roda da Fortuna das Feiras."
        },
        "gabarito": "a",
        "resolucao": "A 'Máquina do Mundo' é a representação astronômica ptolomaica dos céus e das esferas planetárias, concedida como prêmio do conhecimento ao comandante português."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Aplicação, comparação épica x lírica, análise dos episódios e contexto.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A estética clássica valorizou o princípio da 'mímesis' criativa da Antiguidade. Na composição de 'Os Lusíadas', Camões aplicou esse princípio ao:",
        "alternativas": {
            "a": "Emular os modelos de Homero (Ilíada e Odisseia) e Virgílio (Eneida), adaptando a mitologia clássica e a forma épica à história real e recente do povo português.",
            "b": "Copiar integralmente trechos em latim sem traduzi-los, mantendo personagens gregos que nada tinham a ver com navegações.",
            "c": "Rejeitar qualquer referência mitológica para redigir uma crônica jornalística puramente factual em prosa.",
            "d": "Defender a superioridade dos mitos nórdicos dos vikings sobre as tradições literárias do mar Mediterrâneo.",
            "e": "Proibir que marinheiros portugueses entrassem em contato com povos do continente africano e asiático."
        },
        "gabarito": "a",
        "resolucao": "A imitação clássica não era cópia servil, mas emulação: Camões aproveita as convenções épicas greco-romanas para cantar um feito histórico concreto e superior aos mitos antigos."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A narração em 'Os Lusíadas' inicia-se segundo o consagrado procedimento clássico da 'in media res' (no meio das coisas). Isso significa que o relato poético começa:",
        "alternativas": {
            "a": "Com a esquadra portuguesa já navegando no meio do oceano Índico ao longo da costa da África, retomando os fatos anteriores por meio de relatos em retrospectiva.",
            "b": "Com o nascimento do primeiro rei português no século XII, seguindo rigorosa ordem cronológica linear sem saltos.",
            "c": "Com a chegada triunfal de Vasco da Gama a Lisboa após a conclusão bem-sucedida de todas as navegações.",
            "d": "Com a invasão muçulmana da Península Ibérica narrada por soldados espanhóis prisioneiros de guerra.",
            "e": "Com um debate filosófico em uma praça pública ateniense entre Sócrates e jovens estudantes gregos."
        },
        "gabarito": "a",
        "resolucao": "Seguindo Virgílio e Homero, a epopeia começa 'in media res' (Canto I, com a frota já no mar da África Oriental); os acontecimentos prévios de Portugal são contados depois por Vasco da Gama ao rei de Melinde."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A presença simultânea da fé católica cristã e dos deuses pagãos do panteão olímpico (Vênus, Marte, Baco, Júpiter) em 'Os Lusíadas' explica-se porque:",
        "alternativas": {
            "a": "A mitologia atua como convenção literária e alegoria estética herdada do Renascimento, enquanto o cristianismo expressa a fé religiosa real dos marinheiros e do reino.",
            "b": "Camões abandonou a religião cristã para fundar uma seita clandestina de adoração a estátuas de deuses romanos.",
            "c": "O papa de Roma proibiu expressamente a menção a santos católicos em qualquer livro impresso no século XVI.",
            "d": "Os navegadores portugueses acreditavam realmente que os deuses gregos apareciam fisicamente no convés das caravelas.",
            "e": "A corte portuguesa pretendia converter todos os povos asiáticos ao culto das divindades mitológicas do monte Olimpo."
        },
        "gabarito": "a",
        "resolucao": "O plano mitológico é um recurso figurativo do classicismo (o 'maravilhoso pagão') que serve para abrilhantar esteticamente a ação, sem anular a identidade cristã e histórica da expedição."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto IV, o discurso do Velho do Restelo representa uma profunda reflexão crítica inserida na epopeia porque:",
        "alternativas": {
            "a": "Questiona os custos humanos e sociais da expansão ultramarina, alertando para o despovoamento do campo e a busca insaciável por fama e riquezas ilusórias.",
            "b": "Exige que o rei D. Manuel entregue o controle de todos os navios aos comerciantes italianos e franceses.",
            "c": "Convoca os marinheiros a abandonarem a fé cristã e ingressarem na tripulação de corsários e piratas turcos.",
            "d": "Celebra com entusiasmo a expansão das guerras imperiais e incentiva a cobrança de tributos cada vez mais altos.",
            "e": "Comprova que o navegador Vasco da Gama desconhecia totalmente a arte da navegação e o uso da bússola marítima."
        },
        "gabarito": "a",
        "resolucao": "O Velho do Restelo encarna o contraponto crítico à euforia imperialista, expondo os sacrifícios dolorosos das famílias, o abandono da produção agrícola interna e a vaidade fútil do poder militar."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O episódio do Gigante Adamastor (Canto V) adquire dimensão mitológica e psicológica grandiosa ao combinar dois planos dramáticos:",
        "alternativas": {
            "a": "A fúria cósmica do monstro derrotado pela coragem científica dos navegadores e a dor pessoal de seu amor trágico e frustrado pela ninfa Tétis.",
            "b": "Uma disputa comercial sobre taxas alfandegárias de especiarias e a assinatura de acordos marítimos pacíficos.",
            "c": "A apresentação de receitas culinárias marinhas e a descrição biológica minuciosa de baleias e tubarões do oceano.",
            "d": "A fuga covarde dos marinheiros lusos perante os avisos do monstro e o cancelamento definitivo da viagem marítima.",
            "e": "A intervenção mágica de sereias encantadas que transformam o comandante Vasco da Gama em estátua de sal marinho."
        },
        "gabarito": "a",
        "resolucao": "Adamastor é ao mesmo tempo a personificação dos terrores geográficos dos mares austrais superados pela técnica humana e uma figura trágica, punido pelos deuses com a petrificação após a desilusão amorosa com Tétis."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No episódio de Inês de Castro (Canto III), Camões constrói uma das passagens mais intensas de sua poesia ao sintetizar a tragédia amorosa no célebre verso:",
        "alternativas": {
            "a": "'Tirar Inês ao mundo determina, / Por lhe tirar o filho que tem preso / Na cega afeição que o desengana...'",
            "b": "'Mudam-se os tempos, mudam-se as vontades, / muda-se o ser, muda-se a confiança...'",
            "c": "'À barca, à barca, senhores do mundo, / que a maré vos convida a navegar...'",
            "d": "'Mais quero asno que me carregue em paz / que cavalo que me derrube no chão...'",
            "e": "'Ondas do mar de Vigo revolto, / se vistes meu amigo que tardou tanto...'"
        },
        "gabarito": "a",
        "resolucao": "A morte de Inês é apresentada como sacrifício trágico da beleza e do amor legítimo perante a razão de Estado autoritária do rei D. Afonso IV e seus conselheiros implacáveis."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Na alegoria da Ilha dos Amores (Canto IX), o próprio Camões faz questão de explicar ao leitor que os banquetes e carinhos oferecidos pelas ninfas aos heróis significam:",
        "alternativas": {
            "a": "A recompensa moral e a glória imortal que os seres humanos valorosos conquistam pelos seus árduos trabalhos em benefício da humanidade.",
            "b": "O incentivo ao pecado da gula e ao desregramento moral dos tripulantes em terras estrangeiras.",
            "c": "A prova definitiva de que todas as mulheres do mundo antigo eram seres dotados de poderes divinos mágicos.",
            "d": "O plano traiçoeiro elaborado pela rainha de Espanha para capturar Vasco da Gama e suas mercadorias orientais.",
            "e": "Um sonho delirante provocado pela falta de água potável e pelo consumo de alimentos estragados na viagem."
        },
        "gabarito": "a",
        "resolucao": "Camões esclarece expressamente a alegoria: as deusas e a ilha formosa nada mais são do que as honras e o prêmio da imortalidade histórica ('fama') que enobrece os atos extraordinários do ser humano."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O Epílogo de 'Os Lusíadas' (final do Canto X) surpreende muitos leitores habituados ao tom heroico do poema porque Camões encerra sua obra com:",
        "alternativas": {
            "a": "Um tom de profunda tristeza e desencanto, lamentando a decadência moral de Portugal, entregue à cobiça medíocre e incapaz de valorizar as artes e os heróis.",
            "b": "Uma festa ruidosa com queima de fogos e comemoração da posse de todas as minas de diamantes do mundo.",
            "c": "A notícia oficial de que o rei D. Sebastião derrotou todos os exércitos europeus em batalhas decisivas.",
            "d": "A promessa solene de que o poeta iria destruir os manuscritos para não permitir sua leitura por estranhos.",
            "e": "Uma pregação teológica conclamando os cidadãos de Lisboa a abandonarem a cidade e viverem nas cavernas."
        },
        "gabarito": "a",
        "resolucao": "Longe da apologia ufanista ingênua, Camões termina com voz melancólica e amarga ('Não mais, Musa, não mais, que a lira tenho / Destemperada e a voz enrouquecida...'), alertando para a cegueira e a decadência do país."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A lírica amorosa de Camões desenvolve-se sob a tensão entre dois polos conceituais característicos da cultura renascentista:",
        "alternativas": {
            "a": "O amor neoplatônico idealizado (espiritual, puro e harmonioso) e o amor sensual concreto (marcado pelo desejo físico, pela dor e pela imperfeição terrena).",
            "b": "O amor patriótico pelos reis absolutistas e o ódio violento contra camponeses e artesãos da aldeia.",
            "c": "A paixão exclusiva por animais de estimação e o desprezo por qualquer relacionamento interpessoal.",
            "d": "A adoração cega de máquinas a vapor fabris e a rejeição de toda manifestação poética e artística.",
            "e": "O interesse puramente comercial em obter empréstimos a juros altos e o apego a processos judiciais."
        },
        "gabarito": "a",
        "resolucao": "O conflito camoniano central nasce da dualidade entre o ideal platônico de união das almas e a atração irresistível dos sentidos humanos, gerando desassossego e reflexão existencial."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Leia a estrofe inicial de um dos sonetos mais conhecidos de Camões:\n\n'Sete anos de pastor Jacob servia\nLabão, pai de Raquel, serrana bela;\nmas não servia a ele, servia a ela,\ne a ela só de prêmio pretendia.'\n\nNesses versos, o poeta retoma a narrativa bíblica de Jacó para demonstrar que:",
        "alternativas": {
            "a": "O amor verdadeiro e nobre é paciente e desinteressado de bens materiais, transformando o esforço do trabalho em devoção à amada.",
            "b": "O trabalho rural de pastoreio de ovelhas era a única profissão lucrativa permitida pelo clero medieval.",
            "c": "O pretendente enganou o sogro para fugir com todo o rebanho de ovelhas e vacas da fazenda.",
            "d": "O tempo não tem importância na vida humana porque os deuses do Olimpo controlam o destino.",
            "e": "O casamento entre membros de diferentes classes sociais era expressamente proibido pela lei régia."
        },
        "gabarito": "a",
        "resolucao": "Camões exalta o amor idealizado e perseverante: mesmo quando o sogro o engana entregando Lia, Jacó aceita servir mais sete anos sem lamentar, pois quem ama verdadeiramente não mede sacrifícios."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O conceito do 'desconcerto do mundo' na lírica filosófica de Camões fundamenta-se na dolorosa constatação de que:",
        "alternativas": {
            "a": "A realidade terrena é injusta e desordenada, premiando os perversos e medíocres enquanto pune ou esquece os homens de bem e de verdadeiro talento.",
            "b": "A Terra gira em torno do Sol em órbitas elípticas perfeitas conforme demonstrado por astrônomos.",
            "c": "A natureza foi destruída por fábricas químicas e poluição provocada por veículos automotores modernos.",
            "d": "Os seres humanos deixaram de ler obras de teatro grego para acompanhar partidas de futebol.",
            "e": "Os poetas renascentistas recebiam salários astronômicos pagos pela corte sem prestar contas ao reino."
        },
        "gabarito": "a",
        "resolucao": "O 'desconcerto do mundo' é o tema existencial em que o poeta expressa sua angústia perante o descompasso moral do mundo: 'Os bons vi sempre passar / No mundo graves tormentos; / E pera mais me espantar / Os maus vi sempre nadar / Em mar de contentamentos'."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Além de cultivar os sonetos e a métrica decassílaba da 'medida nova', Luís de Camões produziu extensa e brilhante obra lírica na chamada 'medida velha', constituída por:",
        "alternativas": {
            "a": "Redondilhas menores (cinco sílabas) e maiores (sete sílabas), compostas em vilancetes, cantigas e esparsas da tradição ibérica popular.",
            "b": "Poemas concretos compostos por símbolos gráficos sem palavras legíveis.",
            "c": "Versos alexandrinos franceses de doze sílabas poéticas rimadas aos pares.",
            "d": "Crônicas históricas em prosa destinadas ao arquivo secreto da coroa.",
            "e": "Comédias em latim eclesiástico destinadas exclusivamente a estudantes universitários."
        },
        "gabarito": "a",
        "resolucao": "Camões foi mestre em ambas as vertentes: não abandonou as redondilhas populares da medida velha herdadas de Portugal, aliando a musicalidade tradicional ao rigor humanista."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A estrofe utilizada por Camões em 'Os Lusíadas' é a oitava rima (oitava heroica). O esquema rimático exato dessa estrofe de oito versos é:",
        "alternativas": {
            "a": "ABABABCC.",
            "b": "AABBCCDD.",
            "c": "ABBAABBA.",
            "d": "AAAAFFFF.",
            "e": "ABCDEFGH."
        },
        "gabarito": "a",
        "resolucao": "A oitava rima clássica organiza-se no esquema alternado nos seis primeiros versos e emparelhado no dístico final: ABABABCC."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O ritmo do verso decassílabo clássico de Camões divide-se preferencialmente em duas cadências métricas harmoniosas:",
        "alternativas": {
            "a": "O decassílabo heroico (com acentos tônicos nas 6ª e 10ª sílabas) e o decassílabo sáfico (com tônicas nas 4ª, 8ª e 10ª sílabas).",
            "b": "O verso monossilábico sem rima e o verso composto por dezenove sílabas átonas consecutivas.",
            "c": "O verso livre sem qualquer métrica regular e o poema em prosa de ritmo quebrado.",
            "d": "A redondilha menor de três sílabas e a redondilha maior de onze sílabas gramaticais.",
            "e": "O dístico latino de hexâmetros datílicos não adaptados à fonética portuguesa."
        },
        "gabarito": "a",
        "resolucao": "Os dois padrões fundamentais do decassílabo renascentista são o heroico (acentuado na 6ª e na 10ª sílaba poética) e o sáfico (acentuado na 4ª, na 8ª e na 10ª)."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto V de 'Os Lusíadas', antes de desaparecer nas ondas do oceano, o Gigante Adamastor profetiza desgraças futuras contra os navegadores portugueses. Entre essas previsões funestas, destaca-se:",
        "alternativas": {
            "a": "O trágico naufrágio e a morte dolorosa de D. Manuel de Sousa de Sepúlveda e de sua esposa D. Leonor nas praias agrestes da África.",
            "b": "A conquista das terras portuguesas por caravelas de piratas do oceano Pacífico.",
            "c": "A destruição da cidade de Lisboa por uma erupção de vulcões adormecidos.",
            "d": "A vitória pacífica de todos os navios sem qualquer perda de vidas ou tempestades.",
            "e": "A descoberta de civilizações extraterrestres que presenteariam a coroa com ouro infinito."
        },
        "gabarito": "a",
        "resolucao": "Adamastor antecipa vinganças terríveis contra as futuras armadas lusas, profetizando o célebre naufrágio da nau Galeão Grande São João e a morte pungente de Sepúlveda e sua família na costa africana."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A respeito do episódio de Inês de Castro em 'Os Lusíadas', a crítica literária destaca que a linguagem empregada por Camões abandona o tom bélico e marcial do poema para assumir:",
        "alternativas": {
            "a": "Um tom comovente de elegia lírica, centrado no sofrimento da vítima inocente, no amor puro e na piedade comovida do leitor.",
            "b": "Uma linguagem satírica grotesca inspirada nas cantigas de maldizer mais vulgares do trovadorismo.",
            "c": "O jargão forense de um inquérito policial moderno com acusações de sonegação fiscal.",
            "d": "Um discurso matemático que calcula a velocidade de rotação da Terra em torno do Sol.",
            "e": "Um cântico patriótico que glorifica os assassinos como nobres heróis de honra nacional."
        },
        "gabarito": "a",
        "resolucao": "Camões transforma a tragédia de Inês em uma das páginas mais pungentes da lírica universal, invocando a compaixão e denunciando a crueldade da razão cega do poder régio."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A concepção astronômica que fundamenta o episódio da 'Máquina do Mundo' no Canto X de 'Os Lusíadas' é baseada no modelo cosmológico:",
        "alternativas": {
            "a": "Geocêntrico ptolomaico, com a Terra imóvel no centro cercada por esferas celestes concêntricas de planetas e estrelas fixas.",
            "b": "Heliocêntrico copernicano moderno, com a Terra orbitando o Sol em movimento perpétuo.",
            "c": "Relativista einsteiniano, baseado no espaço-tempo quadridimensional curvado pela gravidade.",
            "d": "Mítico babilônico, no qual a Terra é um disco plano sustentado por tartarugas gigantes.",
            "e": "Quântico moderno, estruturado em partículas subatômicas em permanente incerteza probabilística."
        },
        "gabarito": "a",
        "resolucao": "Apesar dos avanços práticos da navegação renascentista, a visão cosmológica de Camões é a do sistema de Ptolomeu, admitida pela cultura do século XVI, na qual a Terra ocupa o centro do cosmos cercada pelos céus cristalinos."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A publicação de 'Os Lusíadas' em 1572 ocorreu poucos anos antes de uma das maiores tragédias da história de Portugal, que pôs fim à dinastia de Avis e levou à união com a Espanha. Esse acontecimento histórico foi:",
        "alternativas": {
            "a": "O desastre militar da Batalha de Alcácer-Quibir (1578), na qual o jovem rei D. Sebastião desapareceu em combate no Marrocos.",
            "b": "A invasão armada de tropas francesas lideradas pelo imperador Napoleão Bonaparte em Lisboa.",
            "c": "A assinatura do tratado comercial de panos e vinhos com o parlamento da Inglaterra em 1703.",
            "d": "A proclamação da República portuguesa após a revolução dos cravos vermelhos em 1974.",
            "e": "A abolição de todas as tarifas de importação de ouro das minas do estado de Minas Gerais."
        },
        "gabarito": "a",
        "resolucao": "Apenas seis anos após a publicação de 'Os Lusíadas', a impetuosidade cega de D. Sebastião conduziu as forças portuguesas à aniquilação em Alcácer-Quibir (1578), confirmando as advertências proféticas de Camões no final do poema."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No soneto que encerra com o verso 'Transforma-se o amador na cousa amada, / Por virtude do muito imaginar', Camões expressa a quintessência da teoria amorosa renascentista, segundo a qual:",
        "alternativas": {
            "a": "O amor idealizado espiritualiza o ser humano de tal forma que a alma do amante funde-se completamente à essência pura da pessoa amada.",
            "b": "O amante deve trocar de identidade jurídica em cartório civil para assumir as dívidas de sua noiva.",
            "c": "A imaginação poética prejudica a memória de fatos reais e impede a navegação científica de navios.",
            "d": "O sentimento amoroso deve ser combatido pelos médicos por provocar doenças contagiosas na corte.",
            "e": "Os casamentos arranjados pela nobreza tinham por único objetivo a transferência pacífica de cavalos e terras."
        },
        "gabarito": "a",
        "resolucao": "Inspirando-se em Platão e Petrarca, Camões afirma que a intensidade do pensamento amoroso realiza uma metamorfose espiritual: quem ama absorve a alma do ser amado, dispensando a união carnal imediata."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O desaparecimento do rei D. Sebastião em Alcácer-Quibir gerou no imaginário cultural e literário lusófono o movimento mítico e messiânico denominado:",
        "alternativas": {
            "a": "Sebastianismo, a crença na volta redentora do rei encoberto para restaurar a grandeza e a soberania de Portugal.",
            "b": "Positivismo, a confiança cega no desenvolvimento mecânico das indústrias e do comércio marítimo.",
            "c": "Iluminismo, a supremacia da razão científica sobre as lendas religiosas da Idade Média.",
            "d": "Dadaísmo, a recusa radical de todas as regras estéticas e gramaticais na escrita poética.",
            "e": "Realismo burguês, a descrição detalhada das heranças materiais em testamentos familiares."
        },
        "gabarito": "a",
        "resolucao": "O Sebastianismo transformou-se no mito nacional português por excelência: a esperança messiânica de que o jovem rei D. Sebastião retornaria em uma manhã de névoa para libertar o país do jugo estrangeiro e inaugurar a era da justiça."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Foco: Resoluções em duas etapas lógicas (- **Etapa 1:** e - **Etapa 2:**),
    # rigor filológico, análise intertextual e conexão dialética lírica-épica.
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Na Proposição de 'Os Lusíadas' (Canto I, estrofes 1 a 3), Camões estabelece o programa ideológico e estético de sua epopeia:\n\n'As armas e os barões assinalados,\nQue da ocidental praia Lusitana,\nPor mares nunca dantes navegados,\nPassaram ainda além da Taprobana...'\n\nSob a ótica da tradição épica clássica e da afirmação renascentista lusitana, essa abertura cumpre a função de:",
        "alternativas": {
            "a": "Declarar expressamente a superação dos heróis da Antiguidade greco-latina pelos navegadores portugueses, demonstrando que os feitos históricos reais dos lusitanos ultrapassam as fábulas mitológicas de Odisseu e Eneias.",
            "b": "Pedir perdão aos reis de Espanha pela ousadia de navegar em mares reservados às caravelas de Colombo.",
            "c": "Reconhecer a incapacidade dos portugueses de competirem com os grandes impérios do passado europeu.",
            "d": "Narrar a infância humilde dos marinheiros lisboetas antes de ingressarem nas forças militares da coroa.",
            "e": "Convidar os filósofos atenienses a visitarem os estaleiros navais da foz do Tejo para aprenderem carpintaria."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a intertextualidade fundadora: Camões dialoga abertamente com o verso inicial da 'Eneida' de Virgílio ('Arma virumque cano'), mas substitui o homem individual ('o herói') pelo sujeito coletivo plural ('os barões assinalados').\n- **Etapa 2:** Compreender a tese da emulação clássica: ao afirmar 'Cesse tudo o que a Musa antiga canta, / Que outro valor mais alto se alevanta', Camões postula que a história viva dos portugueses, ao cruzar 'mares nunca dantes navegados', suplanta as façanhas ficcionais da mitologia greco-romana."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A arquitetura narrativa de 'Os Lusíadas' estrutura-se na articulação engenhosa de quatro planos narrativos simultâneos que se entrecruzam ao longo dos dez cantos. Esses quatro planos são:",
        "alternativas": {
            "a": "O plano da Viagem (a rota de Vasco da Gama), o plano da História de Portugal (as façanhas do passado narradas em retrospectiva), o plano Mitológico (as disputas entre os deuses olímpicos) e o plano do Poeta (as reflexões e lamentos éticos de Camões no início ou término dos cantos).",
            "b": "O plano Jurídico dos tribunais civis, o plano Contábil das frotas, o plano Botânico das ervas e o plano Agrícola das colheitas.",
            "c": "O plano dos Anjos bíblicos, o plano das Bruxas medievais, o plano dos Fantasmas do mar e o plano dos Soldados mouros.",
            "d": "O plano das Guerras napoleônicas, o plano da Revolução Industrial, o plano da Conquista espacial e o plano da Internet digital.",
            "e": "O plano Gramatical da ortografia, o plano Múltiplo das notas de rodapé, o plano Tipográfico dos tipos móveis e o plano Editorial das livrarias."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Distinguir os níveis de estruturação épica: a narrativa não é linear simples; ela entrelaça a aventura marítima concreta (viagem) com a memória nacional gloriosa (história) e as forças sobrenaturais da imaginação clássica (mitologia).\n- **Etapa 2:** Reconhecer a voz subjetiva e crítica do autor: o quarto plano (do Poeta) confere singularidade à obra camoniana, funcionando como coro trágico moderno onde o autor interpela reis, desabafa mágoas e profere juízos morais lúcidos sobre a condição humana."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O episódio do Velho do Restelo (Canto IV) estabelece uma densa tensão dialética com o próprio projeto expansionista celebrado na epopeia. Essa contradição ideológica reside no fato de que:",
        "alternativas": {
            "a": "O poema glorifica os feitos heróicos da expansão militar e marítima, mas dá voz a uma crítica contundente que desmascara a cobiça desmedida do império, denunciando a morte de jovens, a orfandade e o empobrecimento interno do reino.",
            "b": "O marinheiro Vasco da Gama ordena a prisão imediata do ancião para evitar que suas profecias desanimem a tripulação da esquadra.",
            "c": "O orador nobre defende a conversão de todos os navios em embarcações de pesca costeira de sardinhas e bacalhau.",
            "d": "O rei de Portugal concorda plenamente com o discurso do velho e desiste de enviar armadas para o oceano Índico.",
            "e": "Os tripulantes das naus revoltam-se contra os capitães e decidem viver como piratas nos portos de Tânger e Ceuta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o núcleo do discurso de Restelo: a condenação da 'cobiça' e da 'vã cobiça' que promete fama dourada ao preço do sangue de gerações de portugueses e da ruína do solo pátrio.\n- **Etapa 2:** Analisar a complexidade ética de Camões: ao inserir esse libelo anti-imperialista na boca de uma testemunha respeitável no ápice da partida das naus, Camões introduz a lucidez trágica no interior do próprio monumento épico, evitando a propaganda triunfalista simplista."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto V, a aparição do Gigante Adamastor corporifica o choque entre a razão audaz do homem renascentista e os terrores mitológicos do desconhecido. A superação desse obstáculo pelo comandante Vasco da Gama consagra-se literariamente quando:",
        "alternativas": {
            "a": "O navegador recusa a intimidação e interpela o monstro com firmeza racional ('Quem és tu?'), forçando a criatura aterradora a abandonar as ameaças e a confessar sua fragilidade e sua dolorosa história pessoal de amor frustrado.",
            "b": "O capitão português dispara todos os canhões das naus contra a montanha de pedra, destruindo a formação rochosa do cabo com pólvora.",
            "c": "A esquadra dá meia-volta apavorada e busca refúgio seguro nos portos da Espanha, desistindo de alcançar as terras da Ásia.",
            "d": "O monstro exige um tributo em moedas de prata e ouro para conceder salvo-conduto marítimo aos navios lusitanos.",
            "e": "A deusa romana Vênus desce do céu montada em uma carruagem alada para degolar o gigante com uma espada encantada."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Observar a postura de Vasco da Gama: perante o espetáculo sublime e tenebroso da nuvem negra que se materializa em gigante colérico, o herói não recorre à fuga ou à superstição; enfrenta o perigo com a palavra e a autoridade da razão renascentista.\n- **Etapa 2:** Analisar a desconstrução do monstro: ao ser indagado, Adamastor 'com um bramido negro e sonoro' dobra-se à narrativa de sua dor íntima; a força bruta da natureza hostil curva-se diante da dignidade e da técnica do navegador humano."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No plano do maravilhoso pagão em 'Os Lusíadas', a batalha entre Vênus e Baco pela sorte dos portugueses opera como uma profunda alegoria filosófica renascentista. Essa disputa cósmica expressa:",
        "alternativas": {
            "a": "O combate entre a força civilizadora do conhecimento, da concórdia e do amor universal (Vênus) contra a desordem caótica, o obscurantismo e a tirania do ciúme arcaico (Baco).",
            "b": "A oposição irreconciliável entre o comércio de especiarias finas e a fabricação doméstica de calçados de couro em Lisboa.",
            "c": "Uma disputa pessoal entre dois nobres ministros da corte manuelina pela posse de feudos produtores de uvas no Minho.",
            "d": "A preferência dos deuses clássicos pelo cultivo de cereais em detrimento da criação de gado leiteiro em fazendas alentejanas.",
            "e": "A condenação definitiva da navegação marítima como atividade perigosa que deveria ser banida pelo parlamento europeu."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Interpretar o simbolismo de Baco: personificação da desmesura, das trevas orientais e do apego cego a glórias ultrapassadas que rejeitam o novo tempo da história.\n- **Etapa 2:** Interpretar o simbolismo de Vênus: deusa da luz, da união entre os povos e da harmonia; ao apoiar os portugueses, ela consagra a navegação como ponte de comunicação entre continentes e elevação da humanidade à imortalidade."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A Ilha dos Amores (Canto IX) tem sido frequentemente interpretada de maneira reducionista como simples fantasia erótica. Contudo, em termos de filosofia neoplatônica e moral humanista, o episódio representa:",
        "alternativas": {
            "a": "A consagração e apoteose da ação heroica: os deuses imortais acolhem os navegadores mortais no banquete cósmico, demonstrando que a coragem, o saber e o sacrifício moral dignificam o homem ao nível da divindade terrena.",
            "b": "O naufrágio moral irremediável dos comandantes da armada portuguesa, que abandonam seus postos para viverem no ócio e na gula.",
            "c": "A assinatura de um pacto secreto com forças satânicas para obter o mapa das minas de ouro do continente africano.",
            "d": "Um aviso divino contra os perigos de consumir bebidas alcoólicas e alimentos gordurosos em viagens tropicais.",
            "e": "A transformação dos marinheiros em plantas aquáticas medicinais para consumo de pescadores do estuário de Coimbra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a metáfora da imortalização: as ninfas e a união amorosa expressam a ideia humanista de que quem realiza feitos grandiosos em favor da humanidade vence o esquecimento da morte física.\n- **Etapa 2:** Integrar a revelação da Máquina do Mundo: a recompensa culmina no Canto X não apenas com prazer sensorial, mas com o conhecimento supremo do cosmos revelado por Tétis, coroando o ideal renascentista da união entre virtude prática e sabedoria teórica."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Analise com rigor filológico e conceituai os versos do célebre soneto camoniano:\n\n'Tanto de meu estado me acho incerto,\nque em vivo ardor tremendo estou de frio;\nsem causa, juntamente choro e rio;\no mundo todo abarco e nada aperto.'\n\nEssa composição exemplifica de forma exemplar o procedimento lírico de:",
        "alternativas": {
            "a": "Agudeza engenhosa por meio de antíteses e oximoros conceituais, traduzindo a dissonância interior do sujeito lírico dilacerado entre as certezas da razão e os impulsos incontroláveis da paixão.",
            "b": "Descritivismo naturalista baseado na observação clínica de sintomas febris de pneumonia e gripe em marinheiros.",
            "c": "Sátira agressiva medieval utilizando trocadilhos vulgares para difamar autoridades eclesiásticas da cúria régia.",
            "d": "Narrativa épica em verso decassílabo comemorando batalhas navais contra as armadas mercantes de Gênova e Veneza.",
            "e": "Farsa teatral cômica destinada a divertir a plateia palaciana com gesticulações caricatas de criados nobres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a tessitura retórica: a sequência de termos antagônicos em tensão direta ('ardor/frio', 'choro/rio', 'abarco/nada aperto') configura antíteses e paradoxos sucessivos.\n- **Etapa 2:** Analisar a densidade psicológica: a lírica camoniana expressa a crise do humanismo renascentista; o sujeito lúcido percebe que sua razão não consegue dominar ou harmonizar o turbilhão dos sentimentos, vivendo em permanente instabilidade existencial."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Leia a estrofe final do soneto 'Erros meus, má fortuna, amor ardente':\n\n'Se lágrimas na alma me não chora\num tão querido e vão contentamento,\nse meu tormento com tal dano agrada,\nque esperança terei, se toda agora\nse converte em perpétuo sofrimento,\nsó de ver tanta glória malograda?'\n\nA chave temática desse soneto reflete uma das características mais dolorosas da poesia camoniana, que é:",
        "alternativas": {
            "a": "A consciência lúcida do destino trágico pessoal, no qual erros de conduta própria ('erros meus'), o azar inflexível ('má fortuna') e a paixão cega ('amor ardente') somam-se para anular as esperanças terrenas do poeta.",
            "b": "O contentamento radiante com a fortuna material acumulada durante as campanhas militares no Oriente.",
            "c": "A acusação de conspiração golpista contra generais da coroa portuguesa que combatiam no Marrocos.",
            "d": "A esperança ingênua de que a rainha da Inglaterra enviaria socorros financeiros para o sustento de sua velhice.",
            "e": "O alívio cômico provocado por partidas de dados e jogos de azar nos salões da nobreza lisboeta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a tríade da perdição camoniana: Camões identifica três causas para sua ruína existencial — a responsabilidade individual ('erros meus'), o fado ou acaso cego ('má fortuna') e a força tirânica dos afetos ('amor ardente').\n- **Etapa 2:** Avaliar a conclusão ética: diferente dos estóicos imperturbáveis, o eu lírico assume a dor de ver seus dons e sua nobreza de espírito frustrados pela mesquinhez do mundo e pelas armadilhas da vida real."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No soneto 'O dia em que eu nasci, moura e pereça', Camões expressa um grau extremo de desespero lírico. O procedimento retórico adotado nesse poema remete diretamente a qual tradição literária e filosófica?",
        "alternativas": {
            "a": "Às imprecações bíblicas do Livro de Jó, no qual o sofredor inocente amaldiçoa o próprio dia de seu nascimento perante a magnitude insondável de suas dores existenciais.",
            "b": "Às cantigas satíricas de escárnio galego-portuguesas que zombavam de dançarinas populares de vilas camponesas.",
            "c": "Aos manifestos modernistas da Semana de Arte Moderna de 1922 pregando a quebra total da gramática normativa.",
            "d": "Aos tratados renascentistas de agronomia e veterinária dedicados à criação de cavalos de corrida real.",
            "e": "Às cantigas de amor provençais que celebravam o sorriso alegre da mulher amada em jardins de rosas florescentes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o modelo intertextual: os versos 'O dia em que eu nasci, moura e pereça, / Não o conte o tempo no número dos anos' retomam literalmente a queixa de Jó (Jó 3:3: 'Pereça o dia em que nasci').\n- **Etapa 2:** Interpretar a função expressiva: Camões universaliza sua tragédia pessoal através do molde bíblico clássico; a revolta contra a existência atinge um patamar cósmico, marcando o apogeu da dor metafísica na lírica lusófona."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "O soneto camoniano dedicado à morte precoce de sua amada Dinamene nos mares da Ásia inicia-se com os versos:\n\n'Alma minha gentil, que te partiste\ntão cedo desta vida, descontente,\nrepousa lá no Céu eternamente\ne viva eu cá na terra sempre triste.'\n\nA concepção de amor e de imortalidade manifestada nessa elegia estrutura-se em:",
        "alternativas": {
            "a": "Uma síntese tocante entre a fé cristã na vida eterna no além e o neoplatonismo petrarquiano, no qual a amada falecida converte-se em intercessora espiritual junto a Deus pela paz do amante sofredor na terra.",
            "b": "Uma negação radical da existência da alma e uma defesa da decomposição estritamente biológica dos corpos sem memória.",
            "c": "Uma acusação violenta contra médicos e curandeiros indianos por negligência no tratamento de febres marinhas.",
            "d": "Um pedido formal ao monarca português para que as despesas do sepultamento fossem custeadas pelo tesouro régio.",
            "e": "A promessa solene de que o poeta iria casar-se imediatamente com outra donzela da nobreza de Goa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a cisão entre céu e terra: o poema contrapõe o repouso bem-aventurado da donzela no paraíso ('lá no Céu') à condenação à tristeza perpétua do poeta que permanece exilado no mundo dos vivos ('cá na terra').\n- **Etapa 2:** Reconhecer a continuidade espiritual do afeto: no terceto final ('Roga a Deus, que teus anos encurtou, / Que tão cedo de cá me leve a ver-te'), o amante pede à amada que interceda pelo fim abreviado de seu próprio sofrimento, coroando o amor como laço indissolúvel que transcende a morte."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No soneto 'Mudam-se os tempos, mudam-se as vontades', a estrofe final traz uma surpreendente e desolada virada de pensamento:\n\n'E, afora este mudar-se cada dia,\noutra mudança faz de mor espanto:\nque não se muda já como soía.'\n\nEssa conclusão eleva a reflexão sobre a passagem do tempo a um patamar metafísico porque:",
        "alternativas": {
            "a": "Constata que a própria dinâmica da mutabilidade piorou: as mudanças outrora traziam renovação cíclica e esperança, mas agora as transformações operam apenas para agravar as desilusões e a decadência humana.",
            "b": "Anuncia a descoberta de um relógio de pêndulo infalível que paralisou o movimento dos ponteiros em toda a Europa.",
            "c": "Celebra a eternidade do ouro e dos diamantes que nunca sofrem oxidação com as intempéries do clima.",
            "d": "Comprova que o ser humano consegue controlar com precisão as estações do ano através de leis municipais.",
            "e": "Determina que todas as poesias sobre o tempo fossem eliminadas dos compêndios escolares de Lisboa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a expectativa da primeira parte do soneto: as quadras descrevem a lei universal da mudança heraclitiana (o tempo passa, a confiança muda, as estações sucedem-se em ritmo natural).\n- **Etapa 2:** Decodificar o fecho paradoxal: Camões quebra a lei cósmica ao afirmar que 'não se muda já como soía' (não se muda como costumava); a nova mudança é a piora sistemática das coisas, convertendo a mudança natural em decadência permanente e irreparável."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Em vários sonetos camonianos (como 'Busque Amor novas artes, novo engenho'), o eu lírico dialoga com a própria personificação do Amor como uma divindade tirânica. O argumento central desenvolvido pelo poeta contra o Amor funda-se no princípio de que:",
        "alternativas": {
            "a": "O sofrimento acumulado tornou o amante invulnerável a novos tormentos: tendo suportado todas as dores e desilusões possíveis, nada mais há que o Amor possa tirar-lhe ou infligir-lhe.",
            "b": "O Amor concordou em assinar um tratado de paz perpétua com a corte em troca de caravelas armadas.",
            "c": "O amante descobriu uma fórmula química em laboratório capaz de neutralizar a atração entre homens e mulheres.",
            "d": "O sentimento amoroso deve ser submetido a julgamento penal nos tribunais ordinários da cidade do Porto.",
            "e": "Os reis de Portugal proibiram a escrita de poemas de amor para que todos os jovens se dedicassem à guerra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o desafio lançado pelo poeta: 'Busque Amor novas artes, novo engenho, / Para matar-me, e novas esquivanças; / Que não pode tirar-me as esperanças, / Que mal me tirará o que eu não tenho'.\n- **Etapa 2:** Interpretar a lógica da imunidade pela dor: quando o sujeito chega ao esgotamento absoluto de suas esperanças, a ameaça perde sua eficácia; a própria privação total de ilusões converte-se em escudo inexpugnável contra novos golpes da paixão."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto VII de 'Os Lusíadas', ao interromper a narrativa da chegada à costa de Calicute, Camões faz uma célebre apóstrofe aos povos cristãos da Europa que se dilaceravam em guerras religiosas fratricidas. O teor dessa exortação camoniana consiste em:",
        "alternativas": {
            "a": "Criticar alemães, ingleses, franceses e italianos por despenderem suas forças em guerras internas insanas, conclamando-os a seguirem o exemplo valoroso de Portugal na propagação da civilização e da fé contra os inimigos comuns.",
            "b": "Exigir que todas as nações da Europa abandonassem a navegação marítima e entregassem o monopólio comercial à França.",
            "c": "Propor a unificação política de todos os reinos europeus sob o comando militar absoluto do império otomano.",
            "d": "Defender a destruição de todas as igrejas e templos religiosos em favor da adoração exclusiva aos deuses gregos.",
            "e": "Elogiar os saques e massacres de civis inocentes cometidos por exércitos mercenários no norte da Europa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contextualizar o cenário geopolítico do século XVI: a Europa vivia as sangrentas guerras de religião provocadas pela Reforma e Contrarreforma (franceses contra franceses, nobres alemães contra o imperador).\n- **Etapa 2:** Analisar a censura camoniana: Camões censura os grandes impérios europeus que gastam ouro e vidas em disputas intestinas vis, enquanto o pequeno Portugal, 'com pouca terra e força', assume sozinho a tarefa colossal de desbravar o planeta."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A representação dos povos orientais e africanos em 'Os Lusíadas' revela a mentalidade eurocêntrica do Renascimento português. Essa representação oscila esteticamente entre:",
        "alternativas": {
            "a": "A desconfiança hostil contra os governantes que conspiram emboscadas traiçoeiras (como em Moçambique e Mombaça) e o acolhimento generoso e admirativo do rei de Melinde, que reconhece com nobreza a coragem e a verdade dos navegadores lusitanos.",
            "b": "A recusa absoluta em desembarcar em qualquer porto estrangeiro por temor de monstros marinhos lendários.",
            "c": "A afirmação de que todos os povos de fora da Europa eram semideuses dotados de poderes divinos mágicos superiores.",
            "d": "O abandono dos navios portugueses e a miscigenação imediata da tripulação com os habitantes do arquipélago das Molucas.",
            "e": "A celebração incondicional da vitória militar de monarcas orientais sobre as armadas do império português."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Observar a dualidade no tratamento dos interlocutores: onde há conspiração islâmica orquestrada por Baco (Mombaça), o texto acentua a pérfida traição e a agressividade dos povos locais.\n- **Etapa 2:** Analisar a exceção de Melinde: o rei de Melinde é apresentado como modelo de civilidade, cortesia e respeito diplomático; é a ele que Vasco da Gama narra a história de Portugal, consolidando a aliança entre os dois reinos."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A redondilha 'Descalça vai pera a fonte / Lianor pela verdura', pertencente à lírica na medida velha de Camões, ilustra com perfeição a síntese entre a tradição trovadoresca ibérica e o ideal clássico renascentista. Essa síntese manifesta-se no fato de que:",
        "alternativas": {
            "a": "Adota o formato métrico tradicional do vilancete em redondilhas com mote e voltas, mas retrata a donzela camponesa com a graça escultural, a harmonia e a nobreza serena da beleza clássica renascentista.",
            "b": "Utiliza versos decassílabos de padrão italiano para insultar os camponeses da região com palavrões satíricos.",
            "c": "Elimina a rima e a métrica regular para defender o verso livre modernista das vanguardas do século XX.",
            "d": "Constitui um texto teatral cômico com rubricas de iluminação destinado a atores profissionais da corte.",
            "e": "Trata-se de uma oração fúnebre em latim medieval recitada em claustros de mosteiros beneditinos fechados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a forma externa tradicional: a estrutura em redondilha maior de sete sílabas, o ambiente campestre da 'fonte' e o tema da donzela enamorada herdam a matriz viva da cantiga de amigo medieval.\n- **Etapa 2:** Identificar a transfiguração clássica: Lianor não é rústica; seus gestos, seu pé descalço e seu rosto formoso ('tão bela que a todos mata') são moldados pelo equilíbrio, pela graça e pela idealização estética do Renascimento."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No Canto I de 'Os Lusíadas', durante o Concílio dos Deuses, a intervenção de Marte a favor de Vênus e dos portugueses adquire valor decisivo. Sob o ponto de vista retórico e dramatúrgico, a atitude de Marte caracteriza-se por:",
        "alternativas": {
            "a": "Golpear violentamente com a sua lança no chão do Olimpo, silenciando os deuses hesitantes com a autoridade de deus da guerra e defendendo os portugueses tanto por seu amor a Vênus quanto pela genuína admiração à bravura guerreira do povo luso.",
            "b": "Fugir apavorado perante os gritos furiosos de Baco, abandonando Vênus e os navegadores à mercê das tempestades marinhas.",
            "c": "Propor um pacto financeiro prevendo a distribuição de caixas de seda e pimenta entre os deuses neutros do conselho.",
            "d": "Exigir que todos os marinheiros da armada portuguesa abandonassem suas espadas e adotassem o pacifismo absoluto.",
            "e": "Convencer Júpiter a transformar a esquadra de caravelas em pássaros marinhos voadores sem rumo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a cena dramática do concílio: com a discórdia acalorada entre Baco e Vênus, os deuses vacilavam sem tomar uma resolução definitiva perante o soberano Júpiter.\n- **Etapa 2:** Avaliar a intervenção decisiva de Marte: o deus da guerra ergue-se com porte temível, bate com o conto da lança no solo olímpico e faz valer a sua voz; ao aliar a força das armas à causa do amor de Vênus, Marte garante o decreto divino de proteção aos navegadores."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No episódio de Inês de Castro, Camões personifica o Amor como um agente cruel e implacável:\n\n'Tu só, tu, puro Amor, com força crua,\nQue os corações humanos tanto obriga,\nDeste causa à moléstia que ainda dura\nNas entranhas de toda a gente pura...'\n\nEssa apóstrofe adquire profunda ressonância trágica porque:",
        "alternativas": {
            "a": "Apresenta o Amor não como virtude pacífica, mas como fatalidade avassaladora que arrasta os amantes à transgressão das normas políticas e os expõe à vingança sangrenta da tirania de Estado.",
            "b": "Comprova que D. Pedro mandou assassinar Inês de Castro por motivos de ciúme infundado em festas palacianas.",
            "c": "Isenta os conselheiros do rei de qualquer responsabilidade moral pelo crime cometido nos paços de Coimbra.",
            "d": "Convida o leitor a celebrar a morte trágica como uma vitória militar das forças da nobreza portuguesa.",
            "e": "Demonstra que a paixão amorosa pode ser facilmente evitada mediante conselhos de médicos e advogados da corte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Interpretar a visão camoniana do Amor trágico: no Classicismo de Camões, o amor é potência soberana que domina o ser humano de modo irresistível, retirando-lhe a ponderação prudente da razão calculista.\n- **Etapa 2:** Articular amor e destino político: a intensidade do vínculo entre Inês e o infante D. Pedro colide frontalmente com a estabilidade do reino pretendida por D. Afonso IV; o 'puro amor' torna-se simultaneamente a glória moral dos amantes e a causa de seu suplício trágico."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "Ao comparar a epopeia de Camões ('Os Lusíadas') com as grandes epopeias da Antiguidade (a 'Ilíada' de Homero e a 'Eneida' de Virgílio), os historiadores da literatura apontam uma inovação histórica radical da obra portuguesa. Essa inovação consiste em:",
        "alternativas": {
            "a": "O fato de cantar um evento contemporâneo real, comprovado historicamente pela ciência geográfica e marítima de sua época, vivenciado em parte pelo próprio autor nos mesmos mares e terras narrados no poema.",
            "b": "O emprego obrigatório do idioma grego arcaico para que os textos fossem compreendidos por sacerdotes do Egito.",
            "c": "A abolição total de qualquer personagem humano para narrar batalhas disputadas unicamente por anjos e demônios.",
            "d": "A exigência de que os navegadores viajassem com bússolas magnéticas desligadas para dependerem unicamente do acaso.",
            "e": "A substituição das estrofes poéticas regulares por tabelas estatísticas de importação de ouro e tecidos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar matéria mítica versus matéria histórica: enquanto Homero e Virgílio cantaram lendas da guerra de Troia e da fundação de Roma ambientadas em um passado remoto e mítico, Camões canta acontecimentos ocorridos poucos decênios antes de sua escrita.\n- **Etapa 2:** Valorizar a experiência empírica do autor: Camões esteve pessoalmente em Ceuta, navegou para a Índia, sofreu naufrágio na foz do rio Mecom e combateu na África; a autoridade de seu testemunho ocular confere à epopeia uma autenticidade e uma espessura humana sem paralelos na história do gênero."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "A lírica filosófica de Camões atinge sua máxima tensão conceitual nos sonetos e composições sobre a dialética entre a 'razão' e o 'desejo'. Essa tensão expressa-se na seguinte análise:",
        "alternativas": {
            "a": "O intelecto humano compreende com extrema lucidez o dever moral e as leis da harmonia, mas a vontade carnal sucumbe às pulsões do instinto, criando um sentimento perpétuo de culpa, autoanálise e desassossego interior.",
            "b": "A razão humana consegue erradicar completamente todas as emoções afetivas e desejos biológicos desde o nascimento.",
            "c": "O desejo carnal é sempre recompensado com riquezas infinitas e coroas de ouro concedidas pelos imperadores de Roma.",
            "d": "A filosofia renascentista defendia a submissão cega do ser humano aos caprichos passageiros de reis e príncipes estrangeiros.",
            "e": "O ser humano deve recusar o estudo das ciências e da literatura para viver como eremita silencioso nas cavernas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o postulado racionalista do Classicismo: o homem renascentista aspira ao autocontrole, ao equilíbrio estóico e ao triunfo da mente sobre as sombras da ignorância e da desordem passional.\n- **Etapa 2:** Evidenciar o drama camoniano: na prática da vida, Camões reconhece que 'vejo o melhor e o pior sigo' (retomando Ovídio e Petrarca); a lucidez não elimina o sofrimento, tornando o poeta um observador doloroso de suas próprias fraquezas e contradições íntimas."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "classicismo-camoes-lusiadas-sonetos",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio (EM13LP01, EM13LP02, EM13LP45, EM13LP46 e EM13LP49), a leitura crítica e estética da obra monumental de Luís de Camões (épica e lírica) consolida na formação dos estudantes contemporâneos:",
        "alternativas": {
            "a": "A capacidade de reconhecer o virtuosismo expressivo da língua portuguesa em seu momento de apogeu clássico, desenvolvendo uma reflexão ética e estética profunda sobre a condição humana, a fragilidade dos impérios, o valor perene da coragem e as contradições imortais do sentimento amoroso.",
            "b": "O treinamento burocrático e mecânico para preencher fichas funcionais de repartições públicas sem qualquer reflexão crítica.",
            "c": "A exigência de que todos os cidadãos brasileiros passem a redigir mensagens eletrônicas cotidianas exclusivamente em oitava rima decassílaba.",
            "d": "A defesa dogmática de que nenhuma obra literária produzida após o século XVI possui mérito artístico ou valor formativo.",
            "e": "A exclusão do ensino de artes e humanidades da grade curricular em favor de cursos rápidos de digitação mecânica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Alinhar as competências pedagógicas da BNCC: a apreciação de Camões desenvolve a sensibilidade estética refinada e a competência de analisar textos de alta densidade simbólica e histórica em língua portuguesa.\n- **Etapa 2:** Afirmar a relevância humanística universal: de Vasco da Gama a Adamastor, da dor de Inês aos sonetos sobre o desconcerto e o amor, o estudante depara-se com as grandes questões existenciais perenes da humanidade, fortalecendo seu senso crítico, sua empatia e sua autonomia cidadã."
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
    print(f"Distribuição de Gabarito Cap 40: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "O Renascimento e o Classicismo: A Epopeia d\'Os Lusíadas e a Lírica Filosófica de Luís de Camões"')
    md.append('ebook_fonte: "em-lp-c40-obj1-classicismo-camoes-lusiadas-sonetos.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Renascimento e o Classicismo: A Epopeia d'Os Lusíadas e a Lírica Filosófica de Luís de Camões")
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
    md.append("- BERARDINELLI, Cleonice. *Estudos camonianos*. Rio de Janeiro: Nova Fronteira, 2000.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CAMÕES, Luís de. *Os Lusíadas*. Edição comemorativa com introdução e notas de Massaud Moisés. São Paulo: Cultrix, 1998.")
    md.append("- CAMÕES, Luís de. *Rimas*. Organização, introdução e notas de Álvaro J. da Costa Pimpão. Coimbra: Almedina, 2005.")
    md.append("- SARAIVA, António José. *Luís de Camões*. 6. ed. Lisboa: Gradiva, 2005.")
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
    draft_path = "temp_draft_lp_em_c40.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-40-classicismo-camoes-epica-lirica/ebooks/em-lp-c40-obj1-classicismo-camoes-lusiadas-sonetos-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 40 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

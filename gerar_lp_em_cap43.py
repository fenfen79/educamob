# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 43: O Arcadismo no Brasil: Iluminismo, Convenções Pastorais Latinas e o Grupo Mineiro da Inconfidência
Objeto de Conhecimento: O Arcadismo no Brasil: Iluminismo, Convenções Pastorais Latinas e o Grupo Mineiro da Inconfidência
E-book Fonte: em-lp-c43-obj1-arcadismo-iluminismo-inconfidencia-ouro-preto.md
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis)
Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0
"""

import subprocess
import re

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Foco: Identificação direta, convenções latinas, Arcadismo mineiro, Cláudio e Gonzaga.
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O Arcadismo (ou Neoclassicismo) é o movimento literário do século XVIII diretamente associado à corrente filosófica racionalista denominada:",
        "alternativas": {
            "a": "Iluminismo (ou Século das Luzes).",
            "b": "Existencialismo moderno do século XX.",
            "c": "Escolástica medieval agostiniana.",
            "d": "Niilismo anarquista da Revolução Russa.",
            "e": "Positivismo determinista da Belle Époque."
        },
        "gabarito": "a",
        "resolucao": "O Arcadismo inspirou-se nas ideias do Iluminismo francês e inglês, valorizando a razão, a clareza, a simplicidade e a harmonia com as leis naturais."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A convenção pastoral latina que prega a eliminação de excessos decorativos, figuras mirabolantes e trocadilhos do Barroco traduz-se no lema:",
        "alternativas": {
            "a": "'Inutilia truncat' (cortar o inútil).",
            "b": "'Fugere urbem' (fugir da cidade).",
            "c": "'Carpe diem' (aproveitar o dia).",
            "d": "'Locus amoenus' (lugar aprazível).",
            "e": "'Memento mori' (lembra-te da morte)."
        },
        "gabarito": "a",
        "resolucao": "'Inutilia truncat' resume o ideal neoclássico de desbastar os excessos ornamentais do cultismo barroco em busca de clareza e sobriedade expressiva."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O princípio árcade que orienta o poeta a afastar-se da agitação, do ruído e da corrupção dos centros urbanos para viver na tranquilidade do campo é:",
        "alternativas": {
            "a": "'Fugere urbem' (fugir da cidade).",
            "b": "'Aurea mediocritas' (áurea mediania).",
            "c": "'Inutilia truncat' (cortar o inútil).",
            "d": "'Ut pictura poesis' (poesia como pintura).",
            "e": "'Ridendo castigat mores' (o riso corrige os costumes)."
        },
        "gabarito": "a",
        "resolucao": "'Fugere urbem' consiste no topos poético clássico de rejeição à vida urbana degradada em favor da pureza e do repouso oferecidos pelo ambiente pastoral."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A descrição de uma paisagem bucólica idealizada, com riachos cristalinos, relva macia, brisas amenas e sombra de árvores acolhedoras, recebe o nome latino de:",
        "alternativas": {
            "a": "'Locus amoenus' (lugar aprazível).",
            "b": "'Locus horribilis' (lugar terrível).",
            "c": "'Terra incognita' (terra desconhecida).",
            "d": "'Chiaroscuro' (claro e escuro).",
            "e": "'Tabula rasa' (tábua sem escrita)."
        },
        "gabarito": "a",
        "resolucao": "O 'locus amoenus' é a paisagem campestre equilibrada e acolhedora da tradição greco-latina, servindo de cenário pacífico para o diálogo dos pastores enamorados."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A fórmula horaciana que defende uma vida modesta, sem ambição excessiva de riquezas, honras ou luxos materiais desmedidos, denomina-se:",
        "alternativas": {
            "a": "'Aurea mediocritas' (áurea mediania).",
            "b": "'Carpe diem' (aproveitar o dia).",
            "c": "'Inutilia truncat' (cortar o inútil).",
            "d": "'Fugere urbem' (fugir da cidade).",
            "e": "'Locus amoenus' (lugar aprazível)."
        },
        "gabarito": "a",
        "resolucao": "'Aurea mediocritas' (o meio-termo de ouro) expressa a sabedoria estoica e epicurista de contentar-se com o suficiente para viver em paz e harmonia moral."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O marco cronológico inaugural do Arcadismo no Brasil é fixado no ano de 1768 com a publicação de qual livro de poesias?",
        "alternativas": {
            "a": "'Obras Poéticas', de Cláudio Manuel da Costa.",
            "b": "'Marília de Dirceu', de Tomás Antônio Gonzaga.",
            "c": "'O Uraguai', de Basílio da Gama.",
            "d": "'Caramuru', de Frei Santa Rita Durão.",
            "e": "'Prosopopeia', de Bento Teixeira."
        },
        "gabarito": "a",
        "resolucao": "Em 1768, Cláudio Manuel da Costa publicou em Lisboa suas 'Obras Poéticas', marco tradicional que introduziu formalmente o Arcadismo na literatura brasileira."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Os poetas árcades adotavam a convenção do 'fingimento poético', assumindo nomes de pastores fictícios. Cláudio Manuel da Costa assinava seus versos com o pseudônimo pastoral de:",
        "alternativas": {
            "a": "Glauceste Satúrnio.",
            "b": "Dirceu.",
            "c": "Critilo.",
            "d": "Alceste.",
            "e": "Termindo."
        },
        "gabarito": "a",
        "resolucao": "Cláudio Manuel da Costa adotou o nome árcade de Glauceste Satúrnio, cantando seus amores platônicos dedicados à pastora Nise entre os penhascos de Minas."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O magistrado e poeta luso-brasileiro autor de 'Marília de Dirceu', que utilizava o pseudônimo de Dirceu, foi:",
        "alternativas": {
            "a": "Tomás Antônio Gonzaga.",
            "b": "Cláudio Manuel da Costa.",
            "c": "Basílio da Gama.",
            "d": "Silva Alvarenga.",
            "e": "Alvarenga Peixoto."
        },
        "gabarito": "a",
        "resolucao": "Tomás Antônio Gonzaga imortalizou-se com 'Marília de Dirceu', dedicando suas liras apaixonadas à jovem Maria Doroteia Joaquina de Seixas."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A obra-prima lírica 'Marília de Dirceu' divide-se em duas partes fundamentais com tons emocionais distintos causados por qual fato biográfico e histórico?",
        "alternativas": {
            "a": "A prisão de Gonzaga na Ilha das Cobras em virtude de seu envolvimento na Inconfidência Mineira.",
            "b": "A coroação imperial de D. Pedro I como primeiro imperador do Brasil independente.",
            "c": "O naufrágio da caravela do poeta em uma viagem militar para a ilha de Fernando de Noronha.",
            "d": "A conversão religiosa do magistrado que o levou a ingressar em um convento de franciscanos.",
            "e": "A expulsão dos jesuítas de Minas Gerais determinada pelas ordens do Marquês de Pombal."
        },
        "gabarito": "a",
        "resolucao": "A Parte I de 'Marília de Dirceu' é solar e confiante, celebrando o noivado; a Parte II é sombria e carcerária, redigida enquanto o poeta definhava preso sob acusação de sedição na Inconfidência."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A maior sátira política do século XVIII luso-brasileiro, composta por treze cartas em versos decassílabos brancos assinadas pelo pseudônimo Critilo, intitula-se:",
        "alternativas": {
            "a": "Cartas Chilenas.",
            "b": "Cartas Persas.",
            "c": "Cartas da Prisão.",
            "d": "Sermão aos Governadores.",
            "e": "Tratado das Minas de Ouro."
        },
        "gabarito": "a",
        "resolucao": "As 'Cartas Chilenas' (atribuídas a Tomás Antônio Gonzaga) denunciam as arbitrariedades e a tirania do governador de Minas Gerais, Luís da Cunha Meneses, disfarçado sob o nome de Fanfarrão Minésio."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Nas 'Cartas Chilenas', o autor disfarça o cenário real dos abusos políticos de Vila Rica situando ficticiamente a sua narrativa na cidade de:",
        "alternativas": {
            "a": "Santiago do Chile.",
            "b": "Buenos Aires na Argentina.",
            "c": "Lima no Peru colonial.",
            "d": "Bogotá na Colômbia.",
            "e": "Caracas na Venezuela."
        },
        "gabarito": "a",
        "resolucao": "Para despistar a censura e escapar da prisão régia, o autor ambientou a sátira em Santiago do Chile, utilizando o remetente Critilo escrevendo a seu amigo Doroteu em Madri."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Na sátira das 'Cartas Chilenas', o arrogante e corrupto governador de Minas Gerais Luís da Cunha Meneses é ridicularizado sob qual alcunha cômica?",
        "alternativas": {
            "a": "Fanfarrão Minésio.",
            "b": "Boca do Inferno.",
            "c": "Mestre de Avis.",
            "d": "Conde Andeiro.",
            "e": "Glauceste Satúrnio."
        },
        "gabarito": "a",
        "resolucao": "Cunha Meneses é retratado impiedosamente como o 'Fanfarrão Minésio', um administrador incompetente, avarento, vaidoso e despótico que humilhava a população de Vila Rica."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O poema épico neoclássico 'O Uraguai' (1769), que narra a expedição militar luso-espanhola contra as missões jesuíticas do sul, foi escrito por:",
        "alternativas": {
            "a": "Basílio da Gama.",
            "b": "Frei Santa Rita Durão.",
            "c": "Cláudio Manuel da Costa.",
            "d": "Tomás Antônio Gonzaga.",
            "e": "Silva Alvarenga."
        },
        "gabarito": "a",
        "resolucao": "Basílio da Gama compôs 'O Uraguai' em versos decassílabos brancos, consagrando as figuras dos guerreiros indígenas Sepé Tiaraju e Lindóia."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Em 'O Uraguai', a comovente passagem em que a jovem índia prefere ser picada por uma serpente venenosa a casar-se com o usurpador Baldeta é a célebre morte de:",
        "alternativas": {
            "a": "Lindóia.",
            "b": "Moema.",
            "c": "Paraguaçu.",
            "d": "Iracema.",
            "e": "Marília."
        },
        "gabarito": "a",
        "resolucao": "A morte da bela Lindóia é um dos pontos altos da épica neoclássica: vestida de flores, ela abraça o sono eterno para permanecer fiel à memória de seu amado Cacambo."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O poema épico árcade 'Caramuru' (1781), que narra em oitava rima clássica a história de Diogo Álvares Correia na Bahia do século XVI, foi escrito por:",
        "alternativas": {
            "a": "Frei Santa Rita Durão.",
            "b": "Basílio da Gama.",
            "c": "Cláudio Manuel da Costa.",
            "d": "Tomás Antônio Gonzaga.",
            "e": "Bento Teixeira."
        },
        "gabarito": "a",
        "resolucao": "Frei José de Santa Rita Durão compôs 'Caramuru' seguindo fielmente a arquitetura camoniana d'Os Lusíadas (10 cantos em oitava rima decassílaba)."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No Canto VI do poema épico 'Caramuru', qual jovem índia apaixona-se por Diogo Álvares e morre afogada nadando atrás da caravela que levava seu amado para a Europa?",
        "alternativas": {
            "a": "Moema.",
            "b": "Lindóia.",
            "c": "Paraguaçu.",
            "d": "Nise.",
            "e": "Florença."
        },
        "gabarito": "a",
        "resolucao": "O episódio de Moema é uma das passagens líricas mais tocantes da épica brasileira: desesperada com a partida de Diogo, ela nada até a exaustão nas águas da Baía de Todos os Santos."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A conspiração política do século XVIII em Minas Gerais na qual se envolveram os principais poetas do Arcadismo brasileiro foi:",
        "alternativas": {
            "a": "A Inconfidência Mineira (1789).",
            "b": "A Revolução Praieira (1848).",
            "c": "A Revolta da Chibata (1910).",
            "d": "A Guerra dos Emboabas (1708).",
            "e": "A Cabanagem no Pará (1835)."
        },
        "gabarito": "a",
        "resolucao": "A Inconfidência Mineira congregou magistrados, intelectuais e mineradores (como Cláudio Manuel da Costa, Tomás Antônio Gonzaga e Alvarenga Peixoto) contra os abusos da coroa portuguesa."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP50",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A cobrança compulsória e forçada de impostos atrasados sobre o ouro que a Coroa portuguesa pretendia decretar em Minas Gerais, desencadeando a revolta dos inconfidentes, chamava-se:",
        "alternativas": {
            "a": "Derrama.",
            "b": "Quinto régio.",
            "c": "Dízimo eclesiástico.",
            "d": "Tarifa alfandegária.",
            "e": "Sisa municipal."
        },
        "gabarito": "a",
        "resolucao": "A ameaça iminente da Derrama (cobrança forçada que confiscava bens da população para atingir a meta de cem arrobas anuais de ouro) foi o estopim imediato da Inconfidência Mineira de 1789."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O estilo lírico de Cláudio Manuel da Costa diferencia-se dos modelos europeus convencionais pela presença marcante em seus sonetos da imagem de:",
        "alternativas": {
            "a": "Penhascos, rochedos ásperos, pedras duras e montanhas da paisagem real de Vila Rica.",
            "b": "Geleiras polares flutuantes e montanhas de gelo no mar ártico.",
            "c": "Dunas de areia fina do deserto do Saara africano.",
            "d": "Fábricas têxteis com chaminés fumegantes de carvão mineral.",
            "e": "Vulcões ativos expelindo torrentes de lava ardente sobre aldeias."
        },
        "gabarito": "a",
        "resolucao": "Cláudio introduz na lírica árcade a paisagem pétrea e montanhosa das Minas ('Destes penhascos fez a natureza / O berço em que nasci...'), rompendo com a suavidade pastoril artificial da Europa."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP50",
        "dificuldade": "basico",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Sob o aspecto sociopolítico da Inconfidência Mineira de 1789, a moderna pesquisa histórica demonstra que o movimento era liderado por:",
        "alternativas": {
            "a": "Membros da elite letrada, burocrática e proprietária de terras e minas, sem prever a abolição geral da escravidão.",
            "b": "Trabalhadores rurais e escravizados que exigiam a divisão imediata de fazendas agrícolas.",
            "c": "Comerciantes holandeses que desejavam transferir a capital da colônia para Recife.",
            "d": "Marinheiros de caravelas que protestavam contra os baixos soldos militares pagos no mar.",
            "e": "Sacerdotes franciscanos que pretendiam fundar uma ordem monástica no interior do sertão."
        },
        "gabarito": "a",
        "resolucao": "A Inconfidência foi uma revolta da elite intelectual e econômica colonial contra o arrocho fiscal metropolitano; a maioria dos líderes era proprietária de escravizados e não pretendia a libertação das senzalas."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Aplicação, comparação estética, dualidade colonial e análise textual.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A atitude estética dos poetas do Arcadismo brasileiro envolvia uma singular tensão entre o modelo neoclássico e a realidade material da colônia. Essa dualidade manifestava-se através de:",
        "alternativas": {
            "a": "O fingimento de viverem como pastores tranquilos da Arcádia em cenários campestres amenos, enquanto na vida real habitavam o ambiente agitado e tenso da exploração mineradora e da opressão fiscal em Vila Rica.",
            "b": "A recusa em aprender o idioma português para se expressarem unicamente através de danças populares indígenas.",
            "c": "A destruição sistemática de todas as bibliotecas da capitania para evitar a leitura de filósofos iluministas.",
            "d": "A exigência de que todos os cidadãos de Minas Gerais abandonassem o cristianismo para adorarem árvores da serra.",
            "e": "O isolamento completo em aldeias isoladas sem qualquer contato com o comércio ou tribunais da colônia."
        },
        "gabarito": "a",
        "resolucao": "Os inconfidentes conciliavam a máscara poética da Arcádia grega (pastores, ovelhas e fontes cristalinas) com suas atividades cotidianas como juristas, mineradores e magistrados imersos nas tensões políticas do ouro."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Leia o fragmento do célebre soneto de Cláudio Manuel da Costa:\n\n'Destes penhascos fez a natureza\nO berço em que nasci; ó quem cuidara\nQue entre pedras tão brutas se criara\nUma alma terna, um peito sem dureza!'\n\nA antítese central desenvolvida nos versos contrapõe:",
        "alternativas": {
            "a": "A aspereza rígida e estéril dos rochedos minerais de sua terra natal e a sensibilidade afetuosa e lírica de sua própria alma poética.",
            "b": "O calor escaldante do meio-dia tropical e o frio congelante das noites de inverno europeu.",
            "c": "A riqueza acumulada nas minas de ouro e a falência bancária das casas comerciais de Lisboa.",
            "d": "A agilidade física dos animais selvagens da mata e a lentidão dos bois de carga na estrada.",
            "e": "A sabedoria dos filósofos da Grécia clássica e o analfabetismo dos soldados do regimento militar."
        },
        "gabarito": "a",
        "resolucao": "Cláudio articula a oposição entre o mundo mineral concreto das Minas Gerais ('penhascos', 'pedras brutas') e a delicadeza espiritual do poeta educado nas letras clássicas ('alma terna', 'peito sem dureza')."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Na Lira I da Parte I de 'Marília de Dirceu', o pastor Dirceu declara à amada os motivos pelos quais ela não deve recear um futuro ao seu lado. O argumento do pastor baseia-se em:",
        "alternativas": {
            "a": "Não ser um vaqueiro pobre que vive de salário alheio, possuindo rebanho próprio, lavouras férteis e uma casa modesta onde nada faltará para o sustento do casal.",
            "b": "Ter conquistado coroas de ouro e honras militares como general das esquadras marítimas do império.",
            "c": "Ser o proprietário exclusivo de todas as minas de diamantes do arraial do Tijuco no norte da capitania.",
            "d": "Prometer levar Marília para viver em palácios luxuosos de mármore e ouro na corte de Madri.",
            "e": "Planejar fugir da capitania para fundar uma companhia comercial de tecidos em portos holandeses."
        },
        "gabarito": "a",
        "resolucao": "Dirceu sintetiza o ideal da 'aurea mediocritas': 'Eu, Marília, não sou algum vaqueiro, / Que viva de guardar alheio gado... / Tenho próprio casal, e nele assisto; / Dá-me vinho, legume, azeite, rosas'."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Em contraste marcante com a primeira parte, a Lira I da Parte II de 'Marília de Dirceu' abre-se com versos carregados de dor e isolamento:\n\n'Neste estirado assento,\nAo pé de uma mesinha,\nOnde o papel me estendo,\nE a pena molho em tinta,\nEscrevo, ó bela amante,\nA minha dor infinda.'\n\nEssa mudança radical no ambiente lírico reflete a seguinte condição biográfica do autor:",
        "alternativas": {
            "a": "O confinamento solitário do magistrado na prisão da Ilha das Cobras no Rio de Janeiro, após ser detido sob acusação de conspirar contra a rainha D. Maria I.",
            "b": "O retiro voluntário do poeta em uma fazenda de café no interior paulista para escrever um tratado de agronomia.",
            "c": "A estadia alegre de Gonzaga em uma estância de águas termais nas montanhas do sul de Minas.",
            "d": "O trabalho noturno como escrivão em um tribunal civil da corte da cidade de Coimbra.",
            "e": "A viagem pacífica a bordo de um navio mercante que transportava açúcar para feiras europeias."
        },
        "gabarito": "a",
        "resolucao": "A Parte II é o testemunho pungente da queda política de Gonzaga: a mesa rústica e a cela estreita substituem os campos bucólicos floridos, transformando a lírica em desabafo doloroso contra o infortúnio e a separação."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Nas 'Cartas Chilenas', o narrador Critilo denuncia o desmando do Fanfarrão Minésio na execução de obras públicas sem planejamento, como a construção desastrosa de uma ponte em Vila Rica. Essa crítica expõe o vício político de:",
        "alternativas": {
            "a": "Desperdiçar o dinheiro dos cofres públicos em empreendimentos mal executados para promover a vaidade pessoal do governante e enriquecer empreiteiros apadrinhados.",
            "b": "Contratar arquitetos renomados da Itália para desenharem monumentos de pedra sem cobrar juros.",
            "c": "Proibir que a população da cidade utilizasse charretes ou cavalos para cruzar rios durante o inverno.",
            "d": "Construir escolas públicas gratuitas em todas as esquinas das vilas coloniais da capitania.",
            "e": "Doar todos os materiais de construção para asilos e hospitais beneficentes da irmandade religiosa."
        },
        "gabarito": "a",
        "resolucao": "Gonzaga ataca com ironia mordaz as obras públicas suntuosas e inúteis de Cunha Meneses, demonstrando que os tributos extorquidos da população serviam apenas à propaganda do tirano e à corrupção administrativa."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No poema épico 'O Uraguai', Basílio da Gama adota uma postura ideológica alinhada com as reformas iluministas do Marquês de Pombal. Essa orientação política transparece no texto através de:",
        "alternativas": {
            "a": "A acusação explícita contra os padres jesuítas das Missões, retratados como exploradores ambiciosos que manipulavam a inocência indígena para manter um império teocrático particular.",
            "b": "O elogio entusiástico ao poder universal da Companhia de Jesus sobre todas as monarquias da Europa.",
            "c": "A defesa da submissão de Portugal aos imperadores de Espanha para partilha de colônias asiáticas.",
            "d": "A exigência de que todos os exércitos europeus fossem dissolvidos em favor do desarmamento mundial.",
            "e": "A condenação da ciência e o incentivo ao retorno a lendas e feitiçarias medievais arcaicas."
        },
        "gabarito": "a",
        "resolucao": "Basílio da Gama compôs sua epopeia para agradar a Pombal (que expulsou os jesuítas em 1759); a obra retrata o Padre Balda como o verdadeiro vilão que explora os indígenas contra a Coroa portuguesa."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Em 'O Uraguai', os guerreiros indígenas Sepé Tiaraju e Cacambo são descritos pelo narrador não como selvagens vis, mas sim como:",
        "alternativas": {
            "a": "Heróis valorosos, corajosos e dignos de admiração militar e moral, que lutavam bravamente pela liberdade de suas terras ancestrais.",
            "b": "Criminosos fugitivos sem honra que traíam seus companheiros de armas por moedas de cobre.",
            "c": "Comerciantes gananciosos que vendiam cavalos roubados para a tripulação de corsários franceses.",
            "d": "Figuras cômicas de farsas teatrais que divertiam os oficiais do exército com danças rústicas.",
            "e": "Estudantes acadêmicos que viajavam em busca de diplomas universitários em cidades europeias."
        },
        "gabarito": "a",
        "resolucao": "Mesmo lutando contra o exército luso-espanhol, Sepé e Cacambo recebem tratamento nobre e heroico: Basílio da Gama eleva a altivez indígena, antecipando traços da valorização do nativo que floresceria no Romantismo."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A métrica utilizada por Tomás Antônio Gonzaga nas liras de 'Marília de Dirceu' destaca-se pela leveza e musicalidade obtidas através de:",
        "alternativas": {
            "a": "Estrofes curtas que alternam versos decassílabos e hexassílabos (seis sílabas poéticas), com rimas suaves e linguagem direta e acolhedora.",
            "b": "Versos alexandrinos franceses de doze sílabas rimados de forma emparelhada e pesada.",
            "c": "Prosa jurídica em parágrafos contínuos sem qualquer preocupação melódica ou cadência de voz.",
            "d": "Sonetos camonianos clássicos com vocabulário latino rebuscado e hipérbatos intrincados.",
            "e": "Poemas concretos compostos por diagramas visuais e números sem frases verbais."
        },
        "gabarito": "a",
        "resolucao": "A lira gonzagueana consagrou-se pela fluidez melódica: o casamento rítmico entre decassílabos e hexassílabos cria um tom confidencial, transparente e límpido que encantou gerações de leitores."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No soneto 'Onde estou? Este sítio desconheço', Cláudio Manuel da Costa expressa a desolação do eu lírico perante a devastação da paisagem mineira provocada pelo ciclo do ouro:\n\n'Onde estou? Este sítio desconheço:\nQuem fez tão diferente aquele prado?\nTudo outra natureza tem tomado,\nE em contemplá-lo tímido esmoreço.'\n\nEssa perplexidade poética traduz o sentimento de:",
        "alternativas": {
            "a": "Estranhamento perante o impacto predatório da mineração predatória, que transformou vales verdes em crateras estéreis de cascalho e lama, frustrando o anseio árcade de comunhão com uma natureza bucólica acolhedora.",
            "b": "Alegria incontida com a abertura de estradas de ferro modernas para exportação de carvão.",
            "c": "Orgulho cívico pela destruição de florestas tropicais para a construção de palácios de ferro.",
            "d": "Comemoração patriótica do enriquecimento dos barões do açúcar na costa litorânea da Bahia.",
            "e": "Desejo de que todos os rios fossem soterrados para permitir corridas de cavalo nas vilas."
        },
        "gabarito": "a",
        "resolucao": "Cláudio registra a ferida ecológica do ouro: o modelo árcade do campo ameno colide com o desastre real da mineração em Vila Rica, onde a terra fora revirada e destruída pela voracidade extrativista colonial."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A autoria das 'Cartas Chilenas' foi cercada de mistério e debates filológicos durante mais de um século. A atribuição da obra a Tomás Antônio Gonzaga consolidou-se na crítica moderna em razão de:",
        "alternativas": {
            "a": "Coincidências biográficas, semelhanças vocabulares e estilísticas minuciosas com 'Marília de Dirceu', além de alusões explícitas aos desafetos políticos do ouvidor em Vila Rica.",
            "b": "A assinatura com firma reconhecida em cartório do nome de batismo completo do magistrado no final da primeira carta.",
            "c": "A confissão pública espontânea de Gonzaga perante os juízes da devassa régia da Inquisição em Coimbra.",
            "d": "A descoberta do manuscrito original em uma biblioteca universitária na cidade de Berlim na Alemanha.",
            "e": "A publicação da obra sob a chancela oficial da gráfica da rainha D. Maria I de Portugal."
        },
        "gabarito": "a",
        "resolucao": "Estudos linguísticos e filológicos de mestres como Manuel Rodrigues Lapa e Afonso Arinos comprovaram a autoria de Gonzaga pelas marcas sintáticas, trocadilhos e detalhes da vida administrativa colonial de Ouro Preto."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP50",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Diferente dos revolucionários da Conjuração Baiana (1798), os inconfidentes mineiros de 1789 não aprovaram em suas reuniões secretas a libertação geral dos escravizados. Essa postura explica-se pelo fato de que:",
        "alternativas": {
            "a": "Muitos dos principais líderes inconfidentes eram mineradores e proprietários rurais dependentes da mãodeobra escravizada para sustentar sua própria riqueza e status econômico.",
            "b": "As leis da capitania proibiam que qualquer pessoa escravizada trabalhasse em serviços domésticos.",
            "c": "A população negra já havia conquistado a liberdade total através de compras de cartas de alforria coletivas.",
            "d": "Os revolucionários pretendiam trocar todos os trabalhadores das minas por imigrantes europeus contratados.",
            "e": "Os poetas do Arcadismo consideravam a escravidão uma prática aprovada pelos filósofos iluministas de Paris."
        },
        "gabarito": "a",
        "resolucao": "A Inconfidência Mineira tinha recorte social elitista: inspirada na independência dos Estados Unidos (que manteve a escravidão), o projeto republicano dos inconfidentes excluía a emancipação dos cativos para preservar a base patrimonial dos senhores."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Em várias liras de 'Marília de Dirceu', Gonzaga descreve com deleite o futuro envelhecimento harmonioso do casal:\n\n'Os teus cabelos negros, cor de ébano,\nCom o tempo mudar-se-ão em neve;\nOs meus, outrora louros e ondulados,\nSerão como a geada sobre a relva...'\n\nEssa visão serena da velhice afasta-se do terror mortal barroco porque, no Arcadismo:",
        "alternativas": {
            "a": "O tempo é visto como ordem natural do cosmos que deve ser aceita com sobriedade racional e dignidade, coroando o amor verdadeiro com o respeito e o companheirismo duradouros.",
            "b": "O poeta supunha que os seres humanos rejuvenesciam biologicamente a cada trinta anos de vida terrena.",
            "c": "A passagem dos anos era vista como motivo de enriquecimento ilícito mediante heranças de família.",
            "d": "A beleza física da mocidade era considerada desprezível e feia em comparação com os idosos.",
            "e": "O autor pretendia converter os versos em tratados de medicina geriátrica para asilos de idosos."
        },
        "gabarito": "a",
        "resolucao": "Diferente do pavor angustiado de Gregório de Matos diante do pó e da cinza, Gonzaga acolhe o envelhecimento com doçura neoclássica: o amor maduro fundamenta-se na estima mútua e na paz da virtude vivida."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Nas 'Cartas Chilenas', Critilo ironiza o costume do governador Fanfarrão Minésio de se apropriar de presentes e exigir propinas veladas de cidadãos que buscavam audiências públicas. Essa conduta expõe a prática de:",
        "alternativas": {
            "a": "Peculato, concussão e clientelismo, nos quais o agente imperial utilizava o cargo público para extorquir benefícios materiais pessoais em flagrante prejuízo da justiça civil.",
            "b": "Generosidade altruísta e distribuição equitativa de bens para as famílias necessitadas das aldeias.",
            "c": "Defesa intransigente do cumprimento estrito das leis promulgadas pelo parlamento republicano.",
            "d": "Recusa sistemática de qualquer tipo de homenagem por humildade franciscana exemplar.",
            "e": "Investimento exclusivo de suas rendas particulares na fundação de bibliotecas populares gratuitas."
        },
        "gabarito": "a",
        "resolucao": "A sátira gonzagueana é uma radiografia premonitória do patrimonialismo colonial brasileiro: o governante confunde a esfera pública com seus interesses privados, transformando a máquina administrativa em balcão de vantagens ilegais."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No poema épico 'O Uraguai', de Basílio da Gama, observa-se uma modernização formal na arquitetura épica ao abandonar o modelo estrito d'Os Lusíadas. Essa inovação consistiu em:",
        "alternativas": {
            "a": "Reduzir a extensão para cinco cantos e adotar versos decassílabos brancos (sem rima) e sem divisão rígida em estrofes regulares de oitava rima.",
            "b": "Escrever a obra inteiramente em prosa poética moderna com ilustrações coloridas em aquarela.",
            "c": "Utilizar a língua tupi antiga em todos os diálogos dos capitães do exército colonial português.",
            "d": "Compor a epopeia sob a forma de diálogos dramáticos teatrais para encenação em feiras livres.",
            "e": "Introduzir capítulos jornalísticos em linguagem de reportagem com entrevistas de marinheiros."
        },
        "gabarito": "a",
        "resolucao": "Basílio da Gama inovou corajosamente ao recusar a oitava rima camoniana e a mitologia pagã acadêmica; preferiu o verso branco livre e um ritmo ágil de cinco cantos, antecipando o poema épico moderno."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No episódio da morte de Lindóia em 'O Uraguai', a descrição do corpo inerte da guerreira cercada pela natureza tropical constitui um dos quadros plásticos mais harmoniosos do Arcadismo brasileiro. A beleza da cena reside em:",
        "alternativas": {
            "a": "Retratar a morte não como decomposição hedionda ou desespero sangrento, mas como um sono suave de beleza serena, em que a pele morena e as flores silvestres fundem-se à paz da relva.",
            "b": "Descrever com detalhes clínicos a ação hemorrágica e a infecção bacteriana do veneno ofídico.",
            "c": "Narrar a fuga apressada dos sacerdotes espanhóis que abandonaram a jovem índia na mata.",
            "d": "Condenar a alma da donzela às penas eternas do fogo por ter cometido o pecado de tirar a própria vida.",
            "e": "Comemorar a vitória dos soldados que atearam fogo nas matas para capturar animais silvestres."
        },
        "gabarito": "a",
        "resolucao": "Basílio idealiza a morte segundo o decoro neoclássico: 'Inda conservam palidez suave / Um não sei quê de gracioso e belo...'. A morte trágica adquire o encanto de um sono estético perfeito em comunhão com a natureza."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A respeito da morte trágica de Cláudio Manuel da Costa em 1789, nos calabouços do Palácio dos Governadores em Vila Rica, a historiografia oficial da época registrou suicídio por enforcamento, mas a crítica histórica moderna sustenta a sólida hipótese de:",
        "alternativas": {
            "a": "Assassinato de Estado planejado para queimar arquivos e silenciar um dos chefes intelectuais da conspiração que poderia comprometer figuras da alta administração colonial.",
            "b": "Morte natural provocada por pneumonia contraída durante viagens marítimas pelas ilhas dos Açores.",
            "c": "Fuga bem-sucedida do poeta para o território dos Estados Unidos onde viveu como professor universitário.",
            "d": "Libertação pacífica concedida pela rainha D. Maria I com devolução de todos os seus bens confiscados.",
            "e": "Troca de prisioneiros diplomáticos negociada entre a coroa de Portugal e os reis da Inglaterra."
        },
        "gabarito": "a",
        "resolucao": "Historiadores e filólogos (como Tarquínio de Oliveira e Manuel Rodrigues Lapa) reuniram fortes indícios de que Cláudio foi executado na prisão por ordens do visconde de Barbacena para calar delações embaraçosas à cúpula do governo colonial."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP50",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A comparação entre o indianismo árcade (século XVIII) e o indianismo romântico (século XIX) revela uma profunda diferença de perspectiva ideológica. Enquanto no Arcadismo o indígena é:",
        "alternativas": {
            "a": "Ainda visto sob a ótica civilizatória do europeu e integrado à fé cristã ou ao Estado esclarecido, no Romantismo ele é alçado a herói nacional supremo e símbolo puro da independência e da brasilidade autêntica.",
            "b": "Retratado exclusivamente como feiticeiro diabólico perseguido por tribunais da Santa Inquisição.",
            "c": "Excluído totalmente de qualquer menção poética por ser considerado indigno da literatura culta.",
            "d": "Visto como o único detentor do saber científico moderno capaz de construir máquinas industriais.",
            "e": "Descrito como um monarca absolutista com poderes hereditários sobre as coroas da Europa."
        },
        "gabarito": "a",
        "resolucao": "Em Durão e Basílio da Gama, o indígena é valorizado na medida em que dialoga com o colonizador ou aceita o batismo (como Paraguaçu, que se casa com Diogo na França); no Romantismo de Alencar e Gonçalves Dias, o indígena torna-se mito fundador autônomo da pátria."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No soneto 'Torno a ver-vos, ó montes excelentes', de Cláudio Manuel da Costa, o poeta expressa o retorno à terra natal com sentimentos ambivalentes de amor e amargura. Esse desabafo poético funda-se no fato de que:",
        "alternativas": {
            "a": "O reencontro com as montanhas de Vila Rica desperta a memória de amores frustrados e a solidão profunda de um intelectual refinado exilado em uma terra rústica e pedregosa.",
            "b": "O autor comemora a descoberta de uma jazida de prata em seu quintal que o tornou o homem mais rico do Brasil.",
            "c": "O viajante pretendia transformar as colinas de Minas em um centro industrial de tecelagem a vapor.",
            "d": "O poeta lamenta ter perdido seu passaporte diplomático durante a travessia das pontes da cidade.",
            "e": "O escritor celebra a ausência total de montanhas e pedras na paisagem plana de sua capitania natal."
        },
        "gabarito": "a",
        "resolucao": "Cláudio vive a melancolia do retorno: educado em Coimbra, ele volta para os 'montes excelentes' de Minas e depara-se com a aspereza do isolamento provinciano e o peso sufocante de suas próprias desilusões amorosas com Nise."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Nas 'Cartas Chilenas', o autor adota a técnica epistolar (cartas endereçadas a um amigo distante) com uma finalidade retórica e estratégica precisa. Essa escolha de gênero permitia:",
        "alternativas": {
            "a": "Criar um tom íntimo e confidencial de conversa entre iguais, facilitando a exposição detalhada e irônica de escândalos cotidianos da administração colonial com aparência de conversa privada.",
            "b": "Impedir que os correios da colônia interceptassem as correspondências trocadas entre juízes régios.",
            "c": "Vender as cartas em livrarias comerciais de Madri para arrecadar fundos para a armada naval espanhola.",
            "d": "Obrigar os soldados da capitania a lerem as mensagens em voz alta durante as formaturas militares.",
            "e": "Substituir as peças de teatro da comédia vicentina por leituras silenciosas de atas judiciais."
        },
        "gabarito": "a",
        "resolucao": "O gênero epistolar confere verossimilhança e agilidade narrativa: Critilo desabafa com Doroteu como quem comenta os absurdos do dia a dia com um confidente de confiança, tornando a sátira viva, envolvente e politicamente demolidora."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O contexto histórico e social do Arcadismo em Minas Gerais durante a segunda metade do século XVIII favoreceu uma intensa vida cultural e urbana nas cidades coloniais devido a:",
        "alternativas": {
            "a": "O enriquecimento propiciado pela extração do ouro e diamantes, gerando uma sociedade urbana letrada, confrarias religiosas ricas, intensa produção barroca nas artes plásticas e circulação de ideias das Luzes.",
            "b": "A fundação de indústrias automobilísticas e montadoras mecânicas de trens modernos em Ouro Preto.",
            "c": "O declínio total das cidades e o retorno de 100% da população colonial para aldeias isoladas nas praias.",
            "d": "A concessão de bolsas de estudo da coroa francesa para que todos os camponeses aprendessem alemão.",
            "e": "A abolição pacífica e antecipada de todos os tributos aduaneiros e a declaração de independência do Brasil."
        },
        "gabarito": "a",
        "resolucao": "O ciclo do ouro concentrou em Minas uma elite burocrática e culta com filhos formados na Europa, criando o ambiente urbano sofisticado em que floresceram simultaneamente o Arcadismo literário, o Barroco de Aleijadinho e a conspiração da Inconfidência."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Foco: Resoluções em duas etapas lógicas (- **Etapa 1:** e - **Etapa 2:**),
    # rigor filológico, análise comparativa lírico-política e contexto iluminista.
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Ao analisar a produção poética de Cláudio Manuel da Costa sob o prisma da teoria do sistema literário, Antonio Candido observa que o poeta mineiro representa um 'divisor de águas' na poesia brasileira. Essa centralidade historiográfica explica-se pelo fato de que:",
        "alternativas": {
            "a": "Cláudio consegue operar a transição da tradição barroca e camoniana para o ideário neoclássico das Luzes, fundando uma dicção poética em que o rigor da forma italiana equilibra-se com a inserção da paisagem montanhosa e pétrea de Minas Gerais na lírica em língua portuguesa.",
            "b": "Ele abandonou todas as regras clássicas de métrica para inventar o verso livre modernista de 1922.",
            "c": "Sua obra foi a primeira a ser redigida em dialeto tupi antigo por um sacerdote franciscano nascido na Bahia.",
            "d": "O poeta recusou qualquer contato com a cultura europeia e viveu recluso como eremita nas florestas do rio Doce.",
            "e": "Seus sonetos eram traduções literais de peças teatrais de Shakespeare sem qualquer alteração vocabular."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a encruzilhada estética de Cláudio: formado no humanismo de Coimbra, ele traz o peso da tradição de Camões e Petrarca (frequentemente com resíduos cultistas de tensão interior), mas adota os princípios de clareza do Iluminismo árcade.\n- **Etapa 2:** Reconhecer a territorialização da lírica: pela primeira vez na poesia colonial, o topos do 'locus amoenus' europeu é tensionado pela topografia concreta do país; as pedras, o ribeirão do Carmo e as montanhas mineiras ganham corpo na linguagem poética, iniciando a autonomização da sensibilidade literária brasileira."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Na Carta Segunda das 'Cartas Chilenas', o remetente Critilo descreve a cerimônia suntuosa de posse do governador Fanfarrão Minésio em termos de implacável ironia neoclássica:\n\n'Entrou, prezado amigo, o novo chefe / Na nossa grande e povoada terra;\nVeio montado em um soberbo potro / Que as pedras da calçada em fogo acende;\nOlhava com desdém a quantos via,\nComo se fora o próprio rei do mundo...'\n\nA eficácia satírica dessa passagem funda-se no procedimento discursivo de:",
        "alternativas": {
            "a": "Desmascarar a soberba arrogante do administrador colonial através do contraste entre a solenidade postiça do aparato militar e a baixeza moral de um governante medíocre que trata os cidadãos com desprezo autoritário e ridícula afetação régia.",
            "b": "Elogiar a nobreza e a humildade do governador por ter financiado a pavimentação das ruas com recursos próprios.",
            "c": "Descrever com rigor veterinário as raças de cavalos de montaria criados nas estâncias da capitania de Minas.",
            "d": "Apresentar um tratado militar sobre táticas de combate de cavalaria em terrenos montanhosos e pedregosos.",
            "e": "Comprovar que o governador era um homem santo dotado de virtudes morais santificadas pela igreja romana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a caricatura do 'déspota de província': Gonzaga utiliza a hipérbole irônica ('soberbo potro', 'como se fora o próprio rei') para expor o ridículo da desmedida; o governador provinciano comporta-se com uma majestade teatral desproporcional à sua pequenez ética.\n- **Etapa 2:** Evidenciar a crítica iluminista ao poder absolutista: sob o prisma das Luzes, o governante é um servidor do bem comum e da justiça; ao retratar Minésio como tirano pomposo que despreza o povo ('olhava com desdém'), Critilo ataca a arbitrariedade do Antigo Regime colonial, alimentando a consciência inconfidente."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A respeito da evolução estética e existencial entre a Parte I e a Parte II de 'Marília de Dirceu', os historiadores da literatura apontam o nascimento de traços 'pré-românticos' na segunda fase da obra de Gonzaga. Essa transição sensível manifesta-se através de:",
        "alternativas": {
            "a": "A irrupção da dor biográfica concreta que estraçalha a máscara bucólica convencional, expressando-se em confissão íntima, melancolia noturna, queixa contra a injustiça do destino e nostalgia lancinante da amada distante.",
            "b": "O abandono da fé cristã em favor da celebração das revoluções científicas industriais do século XIX.",
            "c": "A utilização de poemas concretos geométricos com palavras cortadas sem qualquer sentido gramatical.",
            "d": "A decisão do poeta de redigir todas as liras da prisão em dialeto galego-português arcaico do século XII.",
            "e": "A comemoração jubilosa do cativeiro carcerário como uma oportunidade única para descanso físico do magistrado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar a convenção e a fratura histórica: na Parte I, Dirceu atua como pastor idealizado sob as regras do decoro árcade; com a prisão na Ilha das Cobras (1789-1792), a convenção bucólica desmorona perante o choque do cárcere frio, da solidão e da acusação de alta traição.\n- **Etapa 2:** Identificar as marcas pré-românticas: na Parte II, o sujeito poético chora a sua dor real; a noite, o silêncio das celas, o desabafo confessional e a saudade de Marília anunciam a sensibilidade subjetiva e elegíaca que desabrocharia no Romantismo poucas décadas depois."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No Canto II de 'O Uraguai', de Basílio da Gama, o cacique Sepé Tiaraju profere a célebre fala perante o general português Gomes Freire de Andrade antes do combate armado:\n\n'Esta terra que vês é nossa terra...\nAntes de vós aqui já nós vivíamos;\nNão vos devemos nada; nada temos\nQue vos pagar... Ide-vos desta terra,\nSe não quereis que a terra vos enterre!'\n\nA força dramática e histórica desse discurso reside primariamente em:",
        "alternativas": {
            "a": "Constituir a mais contundente afirmação de soberania originária e de autodeterminação dos povos indígenas na literatura colonial, proclamando o direito ancestral sobre o solo contra a violência espoliativa dos tratados imperialistas de demarcação territorial europeus.",
            "b": "Uma tentativa ingênua de vender o gado das missões para os comerciantes portugueses em troca de fuzis modernos.",
            "c": "A confissão de covardia dos guerreiros guaranis, que pretendiam fugir para as florestas argentinas sem combater.",
            "d": "Um pedido diplomático de socorro militar endereçado à corte da rainha da Inglaterra contra os reis de Espanha.",
            "e": "A promessa solene de que todos os indígenas aceitariam trabalhar gratuitamente nas fazendas de café de São Paulo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o conteúdo jurídico-filosófico da réplica: Sepé não se apoia em bulas papais ou tratados de corte (como o Tratado de Madri de 1750, que cedeu as Missões a Portugal); fundamenta seu direito na ocupação imemorial e na dignidade natural da liberdade.\n- **Etapa 2:** Avaliar o alcance histórico: a frase de Sepé ('Esta terra tem dono!') tornou-se símbolo eterno da resistência dos povos originários; Basílio da Gama empresta ao cacique uma voz de grandeza épica que transcende as convenções da época e ecoa na luta contemporânea pelos direitos territoriais indígenas."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Analise a tessitura estilística deste soneto de Cláudio Manuel da Costa:\n\n'Se sou pobre pastora, dotada de beleza,\nMais que a rica fidalga enobrecida,\nNão me invejeis o berço, nem a vida,\nQue a virtude supera a nobreza.'\n\nEsse poema expressa a matriz ideológica iluminista do Arcadismo ao defender o princípio filosófico de que:",
        "alternativas": {
            "a": "O verdadeiro valor humano e a nobreza moral decorrem do mérito individual, da virtude e da integridade interior, desqualificando a fidalguia hereditária de sangue e os privilégios estamentais do Antigo Regime feudal.",
            "b": "A riqueza financeira acumulada através da exploração de minas de ouro é a única prova legítima de virtude moral.",
            "c": "As mulheres camponesas devem ser proibidas de aprender a ler e escrever para manterem a submissão aos nobres.",
            "d": "O destino das pessoas é determinado fatalmente pelo alinhamento dos planetas e constelações no momento do nascimento.",
            "e": "A nobreza de sangue é um direito sagrado e irrevogável concedido por Deus exclusivamente aos reis absolutistas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Conectar o texto ao pensamento das Luzes: pensadores como Rousseau e Voltaire combatiam a sociedade de privilégios hereditários, postulando a igualdade natural dos homens perante a lei e a supremacia do mérito ético pessoal.\n- **Etapa 2:** Analisar a tradução lírica de Cláudio: a pastora humilde mas virtuosa é superior à fidalga ociosa que apenas herdou títulos; a poesia árcade funciona aqui como veículo de difusão de valores burgueses e republicanos em gestação na colônia."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A leitura atenta das 'Cartas Chilenas' permite identificar que a obra não constitui apenas uma sátira moral aos costumes de época, mas sim um projeto de intervenção cívico-política. Esse propósito revolucionário consolida-se porque o autor:",
        "alternativas": {
            "a": "Constrói uma pedagogia política republicana, expondo a ilegitimidade do despotismo colonial e preparando a consciência crítica da sociedade letrada para a ruptura com a tirania metropolitana e a defesa do Estado de Direito.",
            "b": "Pretendia divertir o rei de Portugal com anedotas ligeiras para obter a sua promoção ao cargo de desembargador na Bahia.",
            "c": "Exigia que a capitania de Minas Gerais fosse entregue à administração direta da marinha imperial francesa.",
            "d": "Defendia a dissolução de todos os tribunais de justiça para que a colônia fosse regida por leis de vingança privada.",
            "e": "Aconselhava os inconfidentes a abandonarem as conspirações armadas e aceitarem o pagamento perpétuo da Derrama régia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desvelar a arquitetura ideológica das 'Cartas': Critilo não apenas zomba de Fanfarrão Minésio; ele confronta as ações do tirano com as teorias do Direito Natural e do contrato social iluminista (Locke, Montesquieu).\n- **Etapa 2:** Integrar a obra à Inconfidência Mineira: circular clandestinamente textos que mostravam o governante como criminoso desprovido de legitimidade era a forma de desautorizar a Coroa portuguesa perante os colonos, servindo de fermento ideológico à sublevação republicana de 1789."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No Canto VI da epopeia 'Caramuru' (1781), Frei José de Santa Rita Durão constrói o célebre episódio da morte de Moema, no qual a jovem donzela nada em desespero atrás da caravela de Diogo Álvares que parte para a Europa. Sob o prisma da poética clássica, a força trágica desse episódio reside em:",
        "alternativas": {
            "a": "A intensidade do amor passional não correspondido que arrasta a heroína à entrega sacrificial de si mesma, transformando o afogamento nas águas da baía em um comovente quadro de dor lírica e fidelidade que comove o leitor e supera em vigor dramático a matéria épica circundante.",
            "b": "A celebração militar da marinha mercante que derrotou uma flotilha de canoas indígenas em batalha de artilharia naval.",
            "c": "A intervenção mágica de deuses do Olimpo grego que transformam a donzela afogada em uma estátua de sal marinho.",
            "d": "A recusa da jovem indígena em aprender as orações da fé católica durante as pregações de sacerdotes jesuítas.",
            "e": "A condenação moral de Diogo Álvares Correia ao enforcamento por ter abandonado donzelas nas praias da Bahia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a tensão entre a matéria épica e o surto lírico: o poema 'Caramuru' pretendia glorificar a colonização e a conversão cristã (representada pelo casamento oficial de Diogo com Paraguaçu em Paris); no entanto, o episódio marginal de Moema rouba a cena pela força do sentimento puro e desesperado.\n- **Etapa 2:** Reconhecer o legado estético: as queixas de Moema enquanto nada contra as ondas ('Bárbaro, se te vais, ao menos leva / O corpo meu que no teu barco espera...') tocam a dignidade da tragédia humana, tornando-se uma das cenas mais lembradas e imitadas da literatura de língua portuguesa."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A respeito do poema épico inacabado 'Vila Rica' (1773), de Cláudio Manuel da Costa, que narra a fundação da cidade colonial e os episódios da Guerra dos Emboabas, a crítica historiográfica aponta uma contradição ideológica central na obra:",
        "alternativas": {
            "a": "O poema celebra a bravura dos primeiros bandeirantes paulistas e a imposição da autoridade régia portuguesa pacificadora, mas ao mesmo tempo expressa o orgulho nativista e a densa melancolia de um território que gerou imensa riqueza mineral para a corte enquanto permaneceu subjugado e vigiado pelo poder colonial.",
            "b": "O texto defende a independência imediata das capitanias sob a liderança dos chefes militares indígenas tamoios.",
            "c": "O autor utiliza versos satíricos vulgares inspirados nas cantigas medievais de maldizer para difamar o rei D. José I.",
            "d": "A obra foi escrita em prosa científica com tabelas contábeis de produção de arrobas de ouro nas minas de Sabará.",
            "e": "O poema nega a existência da Inconfidência Mineira e apoia incondicionalmente a execução forçada da Derrama tributária."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a encomenda e o compromisso da épica: Cláudio compõe 'Vila Rica' em decassílabos clássicos para louvar a história dos fundadores da capitania (o governador Antônio de Albuquerque e os bandeirantes) que dominaram a terra bravia.\n- **Etapa 2:** Identificar a fratura nativista subterrânea: nas entrelinhas da apologia oficial, Cláudio projeta seu amor filial pela terra de Minas; a memória da violência da conquista e a consciência do esgotamento do ouro geram uma atmosfera de sobriedade e amargura, prenunciando a tragédia do inconfidente de 1789."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Na Lira XIV da Parte I de 'Marília de Dirceu', Gonzaga descreve a contemplação serena do rosto da pastora adormecida em uma tarde de verão. A construção poética dessa cena neoclássica caracteriza-se por:",
        "alternativas": {
            "a": "Uma atmosfera de delicadeza pictórica, harmonia e transparência luminosa, na qual a beleza da mulher amada não desperta o desespero culposo ou a tentação pecaminosa do Barroco, mas sim o enlevo estético tranquilo de uma razão em repouso amoroso com a natureza.",
            "b": "Um pânico existencial dilacerante perante a certeza inelutável da morte e da putrefação física do corpo sepultado.",
            "c": "Uma sequência de imprecações bíblicas tiradas do Livro de Jó amaldiçoando o dia em que o poeta nasceu na corte.",
            "d": "A tentativa violenta do amante de acordar a donzela para exigir o pagamento de promissórias bancárias vencidas.",
            "e": "A descrição detalhada de tempestades marítimas que ameaçam afundar navios mercantes em alto-mar."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar com a sensibilidade barroca: enquanto Gregório de Matos diante de Ângela tremia entre o anjo e o demônio, temendo o inferno da carne, Gonzaga contempla Marília sob a luz serena do Iluminismo estético.\n- **Etapa 2:** Reconhecer o equilíbrio árcade: a mulher neoclássica é doce companheira de virtude; sua beleza não desordena a mente do homem prudente, mas pacifica o coração, celebrando a bondade natural dos afetos humanos em harmonia com a ordem cósmica."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Nas 'Cartas Chilenas', o autor faz uma distinção rigorosa entre a autoridade legítima do monarca em Lisboa e o comportamento tirânico dos governadores locais em Minas Gerais. Essa estratégia política e discursiva tinha a função prudente de:",
        "alternativas": {
            "a": "Criticar com veemência o déspota regional sem incorrer imediatamente no crime de lesa-majestade contra a rainha, resguardando a segurança jurídica dos autores enquanto denunciava a opressão arbitrária vivida pela capitania.",
            "b": "Convencer a coroa de Portugal a transformar o Brasil em uma colônia militar perpétua sob o comando da Inquisição.",
            "c": "Propor que todas as leis civis fossem revogadas em favor da autoridade religiosa absoluta do papa de Roma.",
            "d": "Comprovar que o governador Fanfarrão Minésio agia sob ordens secretas emitidas pelos generais de Napoleão Bonaparte.",
            "e": "Exigir a entrega pacífica do controle das alfândegas portuárias aos comerciantes de escravizados africanos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a prudência jurídica do magistrado: Tomás Antônio Gonzaga conhecia com profundidade as Ordenações Filipinas; atacar diretamente a monarca significaria pena de morte imediata por crime de lesa-majestade.\n- **Etapa 2:** Compreender a tática da sátira iluminista: Critilo afirma que 'a augusta rainha é mãe piedosa', mas que seus ministros e governadores em além-mar ('os Minésios') desobedecem às leis justas e governam como tiranos cruéis; com isso, a sátira legitima a resistência da população contra o mau governo local sem romper retoricamente com a fidelidade à Coroa."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "O conceito retórico da 'imitação dos antigos' no Arcadismo diferencia-se radicalmente da cópia servil ou plágio mecânico. Essa distinção teórica funda-se no princípio de que:",
        "alternativas": {
            "a": "O poeta árcade assimila os modelos clássicos de Homero, Virgílio e Horácio para absorver seus princípios universais de equilíbrio, clareza e proporção, recriando essas virtudes estéticas em composições originais adaptadas à sensibilidade e língua de sua época.",
            "b": "O escritor deve traduzir literalmente frases gregas antigas sem alterar a ordem das palavras no dicionário.",
            "c": "A literatura deve abandonar a língua portuguesa e adotar exclusivamente o latim clássico em todas as publicações.",
            "d": "O autor é proibido de inventar novos versos, devendo apenas decorar e repetir estrofes antigas em jantares públicos.",
            "e": "As obras do passado devem ser destruídas e esquecidas para que a literatura comece inteiramente do zero."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir a 'mímesis clássica': na teoria neoclássica das Luzes, a Antiguidade era vista como a idade de ouro em que a arte atingira a perfeição por imitar fielmente a Natureza harmoniosa.\n- **Etapa 2:** Evidenciar a emulação criativa: imitar os antigos significava aprender com os mestres como atingir a sobriedade e o bom gosto; Cláudio e Gonzaga retomam Horácio e Virgílio não para repetir o passado, mas para fundar uma linguagem letrada madura em Minas colonial."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A respeito do papel desempenhado pelas ideias da Independência dos Estados Unidos (1776) na conspiração da Inconfidência Mineira, os depoimentos da Devassa comprovam que:",
        "alternativas": {
            "a": "Os inconfidentes possuíam cópias clandestinas da Constituição norte-americana e das leis da Virgínia trazidas da Europa por estudantes como José Joaquim Maia, inspirando o projeto de proclamar uma República independente nas Minas Gerais.",
            "b": "O presidente George Washington enviou regimentos armados de fuzileiros navais para ocuparem os portos do Rio de Janeiro.",
            "c": "Os líderes mineiros rejeitaram qualquer influência estrangeira por considerarem as nações americanas inferiores aos reinos europeus.",
            "d": "Os revolucionários pretendiam entregar a soberania do Brasil ao império colonial britânico em troca de empréstimos bancários.",
            "e": "As ideias norte-americanas foram queimadas em praça pública pelos poetas árcades por considerá-las heréticas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar os canais de circulação das Luzes: jovens brasileiros que estudavam na Universidade de Coimbra ou em Montpellier (como José Joaquim Maia, que se reuniu com Thomas Jefferson na França) mantinham contato direto com o ideário republicano revolucionário.\n- **Etapa 2:** Analisar a apropriação pelos inconfidentes: o exemplo prático de treze colônias que haviam derrotado a maior potência militar do mundo provava que a emancipação de Portugal era uma possibilidade histórica concreta, inspirando o projeto republicano em Vila Rica."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Analise a oposição temporal construída na Lira XXXIII da Parte II de 'Marília de Dirceu':\n\n'Aqui estou, Marília, desterrado,\nSem ver a luz do sol, sem ver a lua;\nAqui gemendo vivo encarcerado,\nEnquanto a vida pela dor recua:\nMas ainda neste horror que me devora,\nMinha alma amante a tua imagem adora.'\n\nA resolução dramática desse poema funda-se na primazia de qual valor ético-estético do Neoclassicismo?",
        "alternativas": {
            "a": "O triunfo moral da fidelidade da alma e da integridade da razão sobre a opressão física do cativeiro: mesmo que os tiranos acorrentem o corpo do poeta, não têm poder sobre a liberdade de sua imaginação e a pureza de seu afeto imortal.",
            "b": "A aceitação passiva do castigo penal régio como punição justa e devida pelo pecado de orgulho civil.",
            "c": "A decisão do prisioneiro de renegar o amor de Marília para negociar o perdão judicial de sua pena com os carcereiros.",
            "d": "A fuga covarde da realidade mediante o consumo de bebidas alcoólicas destiladas contrabandeadas na prisão.",
            "e": "A promessa solene de que o poeta iria liderar uma rebelião sangrenta de presos para queimar a cidade do Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a cisão entre corpo e consciência: o poder despótico pode trancar o corpo de Dirceu na masmorra úmida da Ilha das Cobras ('sem ver a luz do sol, sem ver a lua'), privando-o de seus direitos civis.\n- **Etapa 2:** Afirmar a soberania do espírito iluminista: a mente e o sentimento amoroso pertencem à esfera inviolável da liberdade interior; ao manter a adoração a Marília intacta no meio do horror, Dirceu proclama a vitória moral do indivíduo esclarecido sobre a violência arbitrária do Estado tirânico."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A respeito da figura histórica de Tiradentes (Joaquim José da Silva Xavier) e sua relação com os poetas árcades inconfidentes, a historiografia destaca o seguinte contraste social e judicial durante o desfecho da Devassa régia:",
        "alternativas": {
            "a": "Enquanto os poetas e magistrados da elite (como Gonzaga e Alvarenga) tiveram suas penas de morte comutadas em degredo perpétuo para as colônias africanas, o alferes Tiradentes, pertencente a um estrato militar e social mais modesto, foi o único condenado à forca e ao esquartejamento público como exemplo aterrorizador da Coroa.",
            "b": "Tiradentes conseguiu fugir a cavalo para as matas do interior goiano e nunca foi capturado pelas forças militares.",
            "c": "Todos os poetas inconfidentes foram executados na forca no mesmo dia na praça principal de Vila Rica.",
            "d": "A rainha D. Maria I perdoou todos os líderes e nomeou Tiradentes como governador da capitania de Minas.",
            "e": "Os inconfidentes venceram as forças do exército português e proclamaram a independência imediata da república mineira."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Observar a seletividade penal da Coroa: a rainha D. Maria I usou a clemência para poupar os magistrados e juristas de famílias influentes formados em Coimbra (Gonzaga foi deportado para Moçambique, Alvarenga para Angola; Cláudio morrera misteriosamente antes).\n- **Etapa 2:** Evidenciar o sacrifício exemplar de Tiradentes: Silva Xavier assumiu com altivez e bravura toda a responsabilidade pelo levante; pertencendo a uma camada militar intermediária sem conexões nobres na corte, tornou-se o bode expiatório sobre o qual o Estado monárquico descarregou todo o peso do espetáculo sangrento da forca e do esquartejamento pedagógico."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No soneto 'Quem deixa o trato das campinas amenas', de Cláudio Manuel da Costa, o eu lírico lamenta a escolha imprudente de trocar a vida campestre pacífica pelas ilusões da ambição citadina. Essa reflexão expressa a atualização lírica do princípio de:",
        "alternativas": {
            "a": "'Aurea mediocritas' e 'Fugere urbem', advertindo que a busca febril por honras, títulos e ouro nos centros urbanos apenas corrompe a pureza da alma e precipita o homem na inquietação e no arrependimento tardio.",
            "b": "Hedonismo sensual desregrado que incentiva o gasto imoderado de riquezas em festas palacianas de salão.",
            "c": "Revolução comunista agrária exigindo a desapropriação imediata de todas as fazendas da capitania de Minas.",
            "d": "Panteísmo místico oriental que defende a extinção completa de todas as ciências humanas racionais.",
            "e": "Proibição formal de que qualquer morador de aldeias rurais aprenda a ler poemas em língua portuguesa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o núcleo moral do soneto: quem abandona as campinas bucólicas pela ilusão da corte perde o tesouro supremo da paz de espírito; a cidade é o reino da hipocrisia, da intriga e da vaidade insaciável.\n- **Etapa 2:** Compreender a lição horaciana: a felicidade não reside na opulência exterior, mas na medida justa da vida frugal; o poema opera como advertência ética aos que se deixam deslumbrar pelas promessas passageiras do poder mundano."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Em 'O Uraguai', Basílio da Gama constrói a cena da queima do templo dos Sete Povoados das Missões com notável dinamismo descritivo. Sob o ponto de vista ideológico, o incêndio do templo simboliza:",
        "alternativas": {
            "a": "O colapso definitivo da teocracia jesuítica retratada como obscurantista e manipuladora, abrindo espaço para a expansão da autoridade das monarquias esclarecidas que prometiam integrar o território à modernidade e à razão.",
            "b": "A vitória total dos povos indígenas que conseguiram expulsar definitivamente todas as tropas portuguesas e espanholas.",
            "c": "A assinatura de um tratado comercial que transferia a posse das fazendas de gado para mercadores franceses.",
            "d": "A decisão dos padres jesuítas de adotarem o protestantismo calvinista e fundarem seminários na Alemanha.",
            "e": "Um acidente casual provocado por raios de tempestades sem qualquer ligação com os acontecimentos militares da guerra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a carga simbólica do fogo: o templo erguido pelos jesuítas arde em chamas, consumindo as imagens sacras que serviam para fascinar e dominar os indígenas guaranis.\n- **Etapa 2:** Evidenciar o propósito pombalino da obra: para os iluministas do século XVIII, as Missões eram um enclave medieval anacrônico que impedia a modernização das colônias; o incêndio marca a queda do império teocrático jesuítico perante o avanço da Razão de Estado luso-espanhola."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Na Carta Quarta das 'Cartas Chilenas', Critilo descreve a perseguição implacável e as prisões arbitrárias ordenadas pelo Fanfarrão Minésio contra cidadãos honestos de Vila Rica. A denúncia formulada pelo narrador condena:",
        "alternativas": {
            "a": "A instrumentalização corrupta dos tribunais e das cadeias públicas como armas de vingança pessoal do governante despótico, violando o devido processo legal e a presunção de inocência garantidos pela ordem jurídica das nações justas.",
            "b": "A fuga de prisioneiros das celas municipais auxiliados por corsários piratas vindos do mar das Antilhas.",
            "c": "A falta de colchões de algodão e travesseiros de pluma para o conforto dos encarcerados nas masmorras.",
            "d": "A proibição de que os réus contratassem advogados formados nas universidades da Inglaterra e da França.",
            "e": "A cobrança de mensalidades financeiras dos parentes dos presos para custear os salários dos juízes reais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a anatomia do arbítrio: Cunha Meneses mandava encarcerar desafetos sem provas formais, mantendo-os incomunicáveis em masmorras fétidas para humilhar famílias nobres locais.\n- **Etapa 2:** Articular com o Iluminismo jurídico: influenciado por Cesare Beccaria ('Dos Delitos e das Penas', 1764), Gonzaga utiliza a sátira para defender os direitos fundamentais do cidadão contra as torturas e o abuso de poder dos governantes absolutistas, consolidando o caráter humanitário de sua obra."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "A respeito do destino final de Tomás Antônio Gonzaga após o julgamento da Inconfidência Mineira, a documentação histórica registra que o poeta foi desterrado para Moçambique, na África Oriental. Na colônia africana, Gonzaga:",
        "alternativas": {
            "a": "Reconstruiu sua vida profissional como advogado e magistrado de destaque, casou-se com uma nobre senhora rica local (D. Juliana de Sousa Mascarenhas) e prosperou economicamente, encerrando a sua existência física longe do Brasil.",
            "b": "Morreu afogado nas praias de Moçambique poucas horas após o desembarque do navio de degredo militar.",
            "c": "Conseguiu fugir de navio para a França e participou ativamente dos acontecimentos da Revolução Francesa.",
            "d": "Retornou clandestinamente a Vila Rica e casou-se em segredo com Marília na igreja do Pilar de Ouro Preto.",
            "e": "Ingressou em uma ordem religiosa de jesuítas e passou o resto de seus dias ensinando latim arcaico na Ásia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar a biografia real da lenda poética romântica: no imaginário popular, Gonzaga teria morrido louco ou definhado de amor solitário em uma praia africana chorando por Marília.\n- **Etapa 2:** Reconstituir os fatos históricos: em Moçambique, Gonzaga fez valer sua competência de jurista respeitado; foi nomeado promotor e juiz da alfândega de Moçambique, casou-se com uma herdeira abastada da terra e viveu confortavelmente até sua morte por volta de 1810, enquanto Maria Doroteia permaneceu solteira em Vila Rica até a velhice."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "Ao comparar o topos do 'locus amoenus' no Classicismo europeu com a sua realização na poesia de Cláudio Manuel da Costa em Minas Gerais, percebe-se uma radical singularidade formal. Essa originalidade consiste em:",
        "alternativas": {
            "a": "O fato de a paisagem campestre idealizada ser constantemente tensionada pela rudeza áspera dos penhascos reais de Vila Rica, convertendo a montanha dura em espelho da própria solidão e melancolia do sujeito lírico colonial.",
            "b": "A substituição total de todas as árvores e riachos por monumentos de ferro fundido das indústrias fabris modernas.",
            "c": "A afirmação dogmática de que a natureza da América era idêntica em tudo aos campos de oliveiras da Grécia antiga.",
            "d": "A recusa de qualquer menção a elementos da geografia física para compor poesias estritamente abstratas e geométricas.",
            "e": "O elogio à facilidade de navegação marítima das caravelas pelos lagos de água doce do interior de Goiás."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar os modelos geográficos: os manuais árcades europeus mandavam cantar prados verdejantes, rebanhos alvos e ninfas dançantes; no entanto, ao olhar pela janela em Vila Rica, Cláudio via abismos, escarpas cinzentas e o cascalho do ouro revirado.\n- **Etapa 2:** Avaliar a conquista poética: ao incorporar os 'penhascos' e as 'pedras brutas' ao cânone neoclássico, Cláudio não comete imperfeição técnica; ele enraíza o poema na geologia dramática de sua terra, criando a primeira paisagem lírica com identidade geográfica brasileira indelével."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "arcadismo-iluminismo-inconfidencia-ouro-preto",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio (EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49 e EM13LP50), o estudo do Arcadismo brasileiro e do grupo mineiro da Inconfidência consolida na formação cidadã dos estudantes contemporâneos:",
        "alternativas": {
            "a": "A compreensão crítica das relações fundamentais entre a criação literária, o pensamento filosófico das Luzes e as lutas políticas históricas pela liberdade e pelos direitos fundamentais, capacitando o jovem a identificar o valor perene da sátira e da palavra poética no combate ao autoritarismo e na construção da soberania democrática.",
            "b": "O treinamento mecânico e passivo para memorizar datas históricas da colônia sem reflexão crítica sobre a cidadania.",
            "c": "A obrigação de que todos os estudantes brasileiros passem a adotar nomes e pseudônimos de pastores gregos em suas redes sociais.",
            "d": "A defesa apaixonada da censura governamental e da proibição da circulação de livros críticos à administração pública.",
            "e": "A exclusão do ensino de literatura das escolas públicas para priorizar apenas cursos técnicos de mineração de ferro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Articular as competências pedagógicas da BNCC: estudar Cláudio Manuel da Costa e Tomás Antônio Gonzaga é compreender o nascimento da consciência crítica e republicana em solo brasileiro; a literatura de Vila Rica não foi mero passatempo acadêmico, mas veículo de contestação cívica e afirmação da dignidade humana.\n- **Etapa 2:** Evidenciar o legado ético para o presente: das liras pungentes da prisão às cartas anônimas contra o Fanfarrão Minésio, o estudante contemporâneo aprende que a literatura e a liberdade caminham sempre juntas; a palavra poética torna-se instrumento indispensável de resistência contra todas as formas de tirania e opressão na sociedade democrática."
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
    print(f"Distribuição de Gabarito Cap 43: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "O Arcadismo no Brasil: Iluminismo, Convenções Pastorais Latinas e o Grupo Mineiro da Inconfidência"')
    md.append('ebook_fonte: "em-lp-c43-obj1-arcadismo-iluminismo-inconfidencia-ouro-preto.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Arcadismo no Brasil: Iluminismo, Convenções Pastorais Latinas e o Grupo Mineiro da Inconfidência")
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
    md.append("- COSTA, Cláudio Manuel da. *Poemas*. Edição crítica com introdução e notas de Manuel Rodrigues Lapa. Rio de Janeiro: INL, 1965.")
    md.append("- GONZAGA, Tomás Antônio. *Marília de Dirceu e Cartas Chilenas*. Edição de Joaci Pereira Furtado. São Paulo: Martins Fontes, 2006.")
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
    draft_path = "temp_draft_lp_em_c43.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-43-arcadismo-neoclassicismo-inconfidencia/ebooks/em-lp-c43-obj1-arcadismo-iluminismo-inconfidencia-ouro-preto-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 43 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

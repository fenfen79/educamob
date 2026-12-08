# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 45: O Romantismo em Prosa: O Projeto Nacional de José de Alencar, a Malandragem Urbana e o Pioneirismo Abolicionista de Maria Firmina dos Reis
Objeto de Conhecimento: O Romantismo em Prosa: O Projeto Nacional de José de Alencar, a Malandragem Urbana e o Pioneirismo Abolicionista de Maria Firmina dos Reis
E-book Fonte: em-lp-c45-obj1-prosa-romantica-alencar-maria-firmina-dos-reis.md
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
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No século XIX, o formato editorial impresso no rodapé dos jornais diários que popularizou o romance no Brasil denominava-se:",
        "alternativas": {
            "a": "Folhetim.",
            "b": "Panfleto político.",
            "c": "Gazeta oficial.",
            "d": "Almanaque de feira.",
            "e": "Boletim monárquico."
        },
        "gabarito": "a",
        "resolucao": "O folhetim era o espaço no rodapé dos jornais diários onde os capítulos de romances eram publicados em capítulos sequenciais, fidelizando o público leitor."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O projeto literário monumental de José de Alencar teve como meta central cartografar o Brasil por meio de quatro vertentes narrativas:",
        "alternativas": {
            "a": "Indianista, urbana, regionalista e histórica.",
            "b": "Parnasiana, naturalista, simbolista e modernista.",
            "c": "Trovadoresca, humanista, classicista e barroca.",
            "d": "Trágica, cômica, farsesca e melodramática.",
            "e": "Fabulística, mitológica, apocalíptica e utópica."
        },
        "gabarito": "a",
        "resolucao": "José de Alencar concebeu a totalidade de sua ficção em quatro vertentes canônicas: indianista, urbana (perfis de mulher), regionalista (sertões) e histórica (passado colonial)."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A célebre trilogia de romances indianistas escrita por José de Alencar é composta pelas seguintes obras:",
        "alternativas": {
            "a": "'O Guarani', 'Iracema' e 'Ubirajara'.",
            "b": "'Senhora', 'Lucíola' e 'Diva'.",
            "c": "'O Sertanejo', 'O Gaúcho' e 'O Tronco do Ipê'.",
            "d": "'As Minas de Prata', 'Guerra dos Mascatos' e 'Cinco Minutos'.",
            "e": "'Til', 'A Pata da Gazela' e 'Encarnação'."
        },
        "gabarito": "a",
        "resolucao": "A vertente indianista de José de Alencar é constituída pela trilogia canônica formada por 'O Guarani' (1857), 'Iracema' (1865) e 'Ubirajara' (1874)."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No romance 'Iracema' (1865), de José de Alencar, o nome da protagonista nativa é um perfeito anagrama da palavra:",
        "alternativas": {
            "a": "América.",
            "b": "Maresia.",
            "c": "Moacir.",
            "d": "Ipanema.",
            "e": "Amorosa."
        },
        "gabarito": "a",
        "resolucao": "O nome 'Iracema' é formado pela transposição exata das letras da palavra 'América', simbolizando a virgem virgem do continente cortejada pelo colonizador europeu."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O romance urbano 'Senhora' (1875), de José de Alencar, apresenta sua narrativa estruturada em quatro partes que simbolizam etapas de:",
        "alternativas": {
            "a": "Um contrato comercial e financeiro (O Preço, Quitação, Posse e Resgate).",
            "b": "Um julgamento criminal inquisitorial (Denúncia, Prisão, Tortura e Pena).",
            "c": "Uma missa fúnebre cristã (Intróito, Ofertório, Consagração e Comunhão).",
            "d": "Uma expedição de bandeirantes pelo sertão (Partida, Travessia, Combate e Retorno).",
            "e": "As quatro estações climáticas europeias (Primavera, Verão, Outono e Inverno)."
        },
        "gabarito": "a",
        "resolucao": "Alencar estruturou 'Senhora' sob a metáfora de uma transação financeira: O Preço, Quitação, Posse e Resgate, expondo o casamento mercantil na sociedade burguesa da corte."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Em 'Senhora', a protagonista Aurélia Camargo decide humilhar publicamente Fernando Seixas porque este rapaz:",
        "alternativas": {
            "a": "Havia abandonado o noivado com ela quando ela era pobre, interessado no dote de outra noiva rica.",
            "b": "Havia traído a pátria brasileira durante as batalhas navais da Guerra do Paraguai.",
            "c": "Havia roubado as joias de família de sua mãe viúva em um cassino clandestino da corte.",
            "d": "Havia fugido para o sertão de Minas Gerais para se juntar a contrabandistas de ouro.",
            "e": "Havia denunciado o pai de Aurélia à polícia imperial por conspirar contra o imperador."
        },
        "gabarito": "a",
        "resolucao": "Fernando Seixas abandonou Aurélia quando ela não possuía fortuna, preferindo o dote financeiro de Adelaide Amaral; ao herdar grande riqueza, Aurélia compra Fernando para desmascará-lo."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Dentre as opções abaixo, assinale a que apresenta exclusivamente romances regionalistas de José de Alencar:",
        "alternativas": {
            "a": "'O Sertanejo', 'O Gaúcho' e 'O Tronco do Ipê'.",
            "b": "'O Guarani', 'Iracema' e 'Ubirajara'.",
            "c": "'Senhora', 'Lucíola' e 'Diva'.",
            "d": "'Memórias de um Sargento de Milícias' e 'Úrsula'.",
            "e": "'A Escrava Isaura' e 'O Seminarista'."
        },
        "gabarito": "a",
        "resolucao": "'O Sertanejo' (Ceará), 'O Gaúcho' (Rio Grande do Sul) e 'O Tronco do Ipê' (interior fluminense) constituem exemplares marcantes do projeto regionalista de Alencar."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O romance de reconstituição histórica em que José de Alencar retrata o século XVII colonial e os bandeirantes paulistas intitula-se:",
        "alternativas": {
            "a": "'As Minas de Prata'.",
            "b": "'Memórias Póstumas de Brás Cubas'.",
            "c": "'Casa de Pensão'.",
            "d": "'O Mulato'.",
            "e": "'Os Maias'."
        },
        "gabarito": "a",
        "resolucao": "'As Minas de Prata' (1865-1866) é a principal obra da vertente histórica de Alencar, dedicada à saga das expedições de bandeirantes em busca de jazidas de prata na colônia."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O romance urbano 'Memórias de um Sargento de Milícias' (1852-1853) foi escrito pelo jornalista e escritor carioca:",
        "alternativas": {
            "a": "Manuel Antônio de Almeida.",
            "b": "Joaquim Manuel de Macedo.",
            "c": "Bernardo Guimarães.",
            "d": "Visconde de Taunay.",
            "e": "Franklin Távora."
        },
        "gabarito": "a",
        "resolucao": "Manuel Antônio de Almeida (1830-1861) é o autor de 'Memórias de um Sargento de Milícias', publicado originariamente sob pseudônimo de 'Um Brasileiro' nos folhetins do jornal Correio Mercantil."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A frase célebre 'Era no tempo do rei', que abre 'Memórias de um Sargento de Milícias', situa a narrativa histórica no período de:",
        "alternativas": {
            "a": "D. João VI no Rio de Janeiro (período joanino, 1808 a 1821).",
            "b": "D. Pedro II durante a Proclamação da República de 1889.",
            "c": "Maurício de Nassau no Recife durante o domínio holandês.",
            "d": "Tomé de Sousa na fundação de Salvador no século XVI.",
            "e": "D. Afonso Henriques nas batalhas de fundação do reino de Portugal."
        },
        "gabarito": "a",
        "resolucao": "A expressão 'tempo do rei' faz referência à permanência da corte portuguesa e do rei D. João VI no Rio de Janeiro, recriando o ambiente colonial do início do século XIX."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Em 'Memórias de um Sargento de Milícias', o protagonista Leonardo é considerado pela crítica literária como:",
        "alternativas": {
            "a": "O primeiro grande anti-herói e malandro popular da literatura brasileira.",
            "b": "Um guerreiro fidalgo medieval movido pelo culto heroico da cavalaria cristã.",
            "c": "Um poeta místico que renuncia aos bens materiais para se recolher em um convento.",
            "d": "Um tirano absolutista implacável que condena os revoltosos à forca sem julgamento.",
            "e": "Um cientista iluminista focado exclusivamente em pesquisas botânicas laboratoriais."
        },
        "gabarito": "a",
        "resolucao": "Leonardo foge de todos os padrões do herói nobre e virtuoso do romantismo: avesso ao trabalho, trapaceiro simpático e vadio, inaugura a figura do malandro em nossas letras."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A gênese do relacionamento amoroso entre os pais de Leonardo (Leonardo Pataca e Maria da Hortaliça) resulta de:",
        "alternativas": {
            "a": "Uma pisadela no pé e um beliscão no braço a bordo do navio que vinha de Portugal.",
            "b": "Uma troca solene de juras eternas em um baile de gala no palácio de Queluz.",
            "c": "Um duelo de espadas na praia de Botafogo para defender a honra familiar.",
            "d": "Um acordo diplomático celebrado entre reis europeus para unificar coroas.",
            "e": "Uma revelação sobrenatural em um templo religioso durante a Quaresma."
        },
        "gabarito": "a",
        "resolucao": "Manuel Antônio de Almeida desmistifica o amor romântico idealizado ao narrar que a atração entre os pais de Leonardo nasceu de uma pisadela disfarçada no pé e um beliscão carnal."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Em 'Memórias de um Sargento de Milícias', a autoridade policial temida que encarna a ordem severa e persegue os vadios é:",
        "alternativas": {
            "a": "O Major Vidigal.",
            "b": "O Padre Diogo Feijó.",
            "c": "O Marquês de Pombal.",
            "d": "O Barão de Mauá.",
            "e": "O Alferes Tiradentes."
        },
        "gabarito": "a",
        "resolucao": "O Major Vidigal, figura histórica real ficcionalizada na obra, é o chefe de polícia que comanda os granadeiros e personifica a ordem pública severa na corte colonial."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A escritora maranhense, mulher negra e professora que publicou o romance pioneiro 'Úrsula' no ano de 1859, foi:",
        "alternativas": {
            "a": "Maria Firmina dos Reis.",
            "b": "Carolina Maria de Jesus.",
            "c": "Auta de Souza.",
            "d": "Júlia Lopes de Almeida.",
            "e": "Rachel de Queiroz."
        },
        "gabarito": "a",
        "resolucao": "Maria Firmina dos Reis (1822-1917) nasceu no Maranhão e é autora de 'Úrsula' (1859), um marco histórico fundamental na literatura brasileira e latino-americana."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No panorama literário brasileiro e latino-americano, a relevância histórica de Maria Firmina dos Reis decorre do fato de ela ser:",
        "alternativas": {
            "a": "A primeira mulher negra a publicar um romance e pioneira da literatura abolicionista no Brasil.",
            "b": "A fundadora da primeira academia de ciências naturais na cidade de São Paulo.",
            "c": "A diretora geral da Imprensa Régia de D. João VI durante as guerras napoleônicas.",
            "d": "A poetisa parnasiana que traduziu os clássicos gregos diretamente em sonetos franceses.",
            "e": "A primeira mulher a ocupar o cargo de Ministra da Fazenda no governo imperial."
        },
        "gabarito": "a",
        "resolucao": "Maria Firmina dos Reis é a primeira romancista negra da América Latina e inaugurou o romance abolicionista brasileiro com 'Úrsula' em 1859, quase três décadas antes da abolição legal."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No romance 'Úrsula', as personagens negras escravizadas que assumem dignidade moral e voz ativa na narrativa são:",
        "alternativas": {
            "a": "Mãe Susana, Túlio e Antero.",
            "b": "Peri, Ceci e Martim.",
            "c": "Leonardo Pataca, Vidigal e Maria da Hortaliça.",
            "d": "Aurélia Camargo e Fernando Seixas.",
            "e": "Simão Bacamarte e Dona Evarista."
        },
        "gabarito": "a",
        "resolucao": "Mãe Susana, o jovem Túlio e o cativo Antero são os personagens negros de 'Úrsula' que ganham dimensão humana complexa, sensibilidade moral e voz ativa contra a escravidão."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No comovente capítulo 'Recordações da Infância', de 'Úrsula', a personagem Mãe Susana narra a dor profunda causada por:",
        "alternativas": {
            "a": "Ter sido arrancada de sua pátria livre na África, confinada no porão do navio negreiro e separada de seus filhos.",
            "b": "Ter naufragado em um navio de piratas corsários ingleses nas costas gélidas da Patagônia.",
            "c": "Ter perdido suas economias de herança financeira após a falência de bancos na Inglaterra.",
            "d": "Ter sido rejeitada em um concurso lírico de piano na corte de Lisboa por nobres lusitanos.",
            "e": "Ter sido banida de sua congregação religiosa por discordar de dogmas teológicos no convento."
        },
        "gabarito": "a",
        "resolucao": "Mãe Susana faz um relato contundente em primeira pessoa: relembra sua liberdade na África, os tormentos do porão do navio negreiro e a violência brutal de ter seus filhos arrancados dos braços."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A célebre controvérsia literária e linguística travada entre José de Alencar e o escritor português Feliciano de Castilho girou em torno de:",
        "alternativas": {
            "a": "O direito de os escritores brasileiros criarem uma linguagem literária própria adaptada ao falar do Brasil.",
            "b": "A cobrança de taxas aduaneiras sobre a importação de máquinas tipográficas de Paris.",
            "c": "A definição das fronteiras marítimas entre Portugal e Brasil na Bacia do Rio da Prata.",
            "d": "A obrigatoriedade de todas as escolas públicas ensinarem gramática latina clássica.",
            "e": "A censura imperial prévia sobre peças dramáticas encenadas no Teatro Municipal."
        },
        "gabarito": "a",
        "resolucao": "Alencar defendeu com firmeza a soberania linguística do Brasil, argumentando que a língua falada e escrita nos trópicos tinha particularidades legítimas que não deviam obediência cega aos puristas de Lisboa."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Na galeria de perfis urbanos criada por José de Alencar no Rio de Janeiro imperial, a personagem-título do romance 'Lucíola' (1862) encarna a trajetória dramática de:",
        "alternativas": {
            "a": "Uma cortesã da corte imperial que busca a regeneração e a purificação de sua alma por meio do amor sincero.",
            "b": "Uma freira de clausura que lidera uma rebelião armada contra o bispado do Rio de Janeiro.",
            "c": "Uma guerreira indígena que comanda flecheiros para expulsar navios franceses da Baía de Guanabara.",
            "d": "Uma imigrante italiana que funda as primeiras tecelagens fabris na cidade de São Paulo.",
            "e": "Uma comerciante gananciosa que enriquece comprando títulos da dívida pública inglesa."
        },
        "gabarito": "a",
        "resolucao": "Em 'Lucíola', José de Alencar investiga a redenção espiritual pela força do afeto sincero, retratando o drama íntimo de uma cortesã da alta sociedade que busca purificar seu passado."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Considerando os conceitos da imprensa e da ficção oitocentista, é correto afirmar sobre a distinção entre folhetim e romance que:",
        "alternativas": {
            "a": "O folhetim era o espaço ou veículo editorial de publicação seriada no jornal, enquanto o romance é o gênero literário narrativo.",
            "b": "O folhetim era um estilo poético rimado em decassílabos, enquanto o romance era uma crônica histórica verídica.",
            "c": "O folhetim destinava-se exclusivamente à corte régia, enquanto o romance circulava unicamente entre a população rural iletrada.",
            "d": "O folhetim exigia aprovação eclesiástica papal, ao passo que o romance era uma obra teatral sem diálogos.",
            "e": "O folhetim foi extinto na Idade Média, enquanto o romance foi inventado pelos modernistas de 1922."
        },
        "gabarito": "a",
        "resolucao": "O folhetim não é um gênero literário autônomo, mas sim o suporte material e espaço tipográfico do jornal onde obras de ficção (romances) eram publicadas em capítulos periódicos."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Relações de causa-efeito, comparação entre modelos e contextualização socioliterária.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No trecho clássico 'Iracema, a virgem dos lábios de mel, que tinha os cabelos mais negros que a asa da graúna', Alencar utiliza recursos estilísticos para:",
        "alternativas": {
            "a": "Fundir a beleza física da indígena aos elementos nativos da fauna e da flora tropical brasileira.",
            "b": "Criticar o isolamento das comunidades originárias em relação ao comércio atlântico europeu.",
            "c": "Demonstrar a superioridade tecnológica das armas de fogo portuguesas sobre os guerreiros tabajaras.",
            "d": "Ironizar o visual das mulheres da corte imperial que seguiam figurinos de revistas parisienses.",
            "e": "Copiar a métrica épica da poesia renascentista portuguesa sem incorporar traços nacionais."
        },
        "gabarito": "a",
        "resolucao": "Alencar constrói uma metáfora corpórea da terra: os traços físicos de Iracema (lábios de mel da jati, cabelos de asa de graúna, talhe de palmeira) corporificam a própria exuberância da natureza do Brasil."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Ao conceber a morte de Iracema nos braços de Martim logo após ela dar à luz Moacir, o projeto alegórico de José de Alencar simboliza:",
        "alternativas": {
            "a": "O sacrifício trágico da cultura indígena primitiva para possibilitar a gênese mestiça da civilização brasileira.",
            "b": "A vitória militar das tribos pitiguaras contra os navios de corsários holandeses na costa cearense.",
            "c": "A reprovação moral da Igreja Católica contra uniões matrimoniais celebradas fora dos templos da corte.",
            "d": "A incapacidade de sobrevivência de colonos europeus diante de epidemias tropicais da selva.",
            "e": "O triunfo das monarquias europeias sobre os ideais liberais surgidos após a Revolução Francesa."
        },
        "gabarito": "a",
        "resolucao": "Iracema perece para que Moacir (o fruto da miscigenação entre a nativa e o europeu) sobreviva e represente a nova nacionalidade brasileira nascente."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No ensaio 'A Dialética da Malandragem', o crítico Antonio Candido aponta que 'Memórias de um Sargento de Milícias' retrata uma sociedade estruturada em:",
        "alternativas": {
            "a": "Uma oscilação contínua entre o polo da ordem (leis, Vidigal) e o polo da desordem (festas, vadiagem, malandragem).",
            "b": "Uma luta de classes sangrenta e irreversível travada entre operários do porto e banqueiros aristocratas.",
            "c": "Um fanatismo religioso cego que submetia todas as decisões cívicas à vontade dos tribunais do Santo Ofício.",
            "d": "Um rígido sistema de castas hereditárias hindus que impedia qualquer contato físico entre cidadãos.",
            "e": "Uma utopia republicana perfeita onde não existiam crimes, miséria nem desigualdades sociais."
        },
        "gabarito": "a",
        "resolucao": "Antonio Candido demonstrou que a obra gira em torno da dialética entre o mundo da ordem (representado pelo Major Vidigal) e o mundo da desordem (festas, malandros, capoeiras), sem rigidez punitiva."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Ao relatar que o nascimento de Leonardo derivou de uma pisadela e um beliscão carnal entre Maria da Hortaliça e Leonardo Pataca, o narrador estabelece:",
        "alternativas": {
            "a": "Um tom cômico e desmistificador que se distancia da nobreza sentimental e aristocrática dos heróis românticos tradicionais.",
            "b": "Uma denúncia sombria sobre os horrores da fome e da miséria extrema nas periferias industriais da Europa.",
            "c": "Um tratado científico determinista comprovando anomalias genéticas através de teorias do crânio humano.",
            "d": "Uma apologia cívica à disciplina rígida das famílias da aristocracia imperial do Segundo Reinado.",
            "e": "Um cântico lírico fúnebre inspirado na poesia fúnebre do ultrarromantismo de Lord Byron."
        },
        "gabarito": "a",
        "resolucao": "Manuel Antônio de Almeida recusa o sentimentalismo sublime da corte e opta por um tom pedestre, bem-humorado e picaresco, desprovido de qualquer idealização cavalheiresca."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Em 'Senhora', ao pagar cem contos de réis pelo casamento com Fernando Seixas e revelar o contrato na noite de núpcias, Aurélia Camargo expõe criticamente:",
        "alternativas": {
            "a": "A degradação moral da sociedade burguesa carioca, na qual o casamento se reduzia a uma transação comercial.",
            "b": "A recusa da jovem da elite em aprender regras de etiqueta social e danças de salão da nobreza.",
            "c": "A intenção de financiar uma tropa militar clandestina para invadir a província de São Pedro do Sul.",
            "d": "O desejo de renunciar a todos os seus bens e ingressar na ordem das irmãs carmelitas descalças.",
            "e": "A necessidade de prestar contas financeiras ao Ministério da Guerra para aquisição de munição naval."
        },
        "gabarito": "a",
        "resolucao": "O casamento por interesse financeiro é desnudado impiedosamente por Aurélia: ela mostra a Fernando que o comprou com seu dote milionário, transformando a relação íntima em cobrança mercantil."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Na fala de Mãe Susana em 'Úrsula' ('quem deu a esse homem o direito de escravizar o seu semelhante?'), a autora Maria Firmina dos Reis sustenta sua crítica na premissa de que:",
        "alternativas": {
            "a": "A liberdade é um dom divino sagrado e inalienável a todos os seres humanos, tornando a escravidão uma aberração moral injustificável.",
            "b": "O trabalho escravo deveria ser mantido apenas nas províncias do norte onde a agricultura canavieira era mais produtiva.",
            "c": "Apenas escravizados idosos deveriam ser alforriados mediante indenização financeira aos barões do café.",
            "d": "As leis coloniais do cativeiro eram justas, desde que os feitores respeitassem os horários de repouso dominical.",
            "e": "A compra e venda de pessoas era um hábito natural que não causava danos psíquicos ou laços familiares rompidos."
        },
        "gabarito": "a",
        "resolucao": "Maria Firmina constrói um argumento ético e cristão incontestável: a liberdade foi concedida igualmente por Deus a todos os homens, e o homem branco que escraviza o semelhante comete transgressão vil."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Ao comparar 'Úrsula' (1859) com romances abolicionistas posteriores como 'A Escrava Isaura' (1875), a crítica literária contemporânea destaca como distinção crucial:",
        "alternativas": {
            "a": "O fato de 'Úrsula' conceder voz em primeira pessoa a personagens negros retintos, enquanto Isaura era uma heroína branca retratada sob olhar senhorial.",
            "b": "A preferência de Maria Firmina pela poesia épica latina em vez de narrativas de prosa romântica.",
            "c": "A defesa que 'Úrsula' faz da monarquia parlamentar portuguesa contra a independência da República brasileira.",
            "d": "A ausência total de conflitos amorosos e dramas passionais na estrutura romanesca de Maria Firmina dos Reis.",
            "e": "O uso exclusivo de dialetos germânicos nos diálogos das personagens de Bernardo Guimarães."
        },
        "gabarito": "a",
        "resolucao": "Enquanto Bernardo Guimarães suavizou o drama conferindo à escravizada Isaura traços de mulher branca e nobre, Maria Firmina colocou negros retintos (Mãe Susana e Túlio) como sujeitos éticos com voz."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O surgimento de um novo público leitor urbano no século XIX foi decisivo para a expansão do romance folhetinesco, constituído predominantemente por:",
        "alternativas": {
            "a": "Mulheres de classe média urbana letradas e jovens estudantes que liam jornais no ambiente doméstico.",
            "b": "Operários analfabetos que compravam jornais diários para colecionar gravuras e xilogravuras de feira.",
            "c": "Monges beneditinos isolados em monastérios rurais dedicados à cópia manual de códices em pergaminho.",
            "d": "Comandantes da armada imperial que precisavam de manuais de tiro balístico nos navios de guerra.",
            "e": "Trabalhadores rurais que viajavam a cavalo para negociar gado bovino nas províncias do interior."
        },
        "gabarito": "a",
        "resolucao": "A ampliação da alfabetização nas cidades brasileiras oitocentistas formou um contingente expressivo de leitoras femininas e estudantes, cujo consumo cultural sustentava as tiragens dos folhetins."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Na criação de sua prosa poética, José de Alencar assumiu a proposta pioneira de enriquecer o idioma português literário ao:",
        "alternativas": {
            "a": "Incorporar vocábulos tupi da flora e da fauna tropical e legitimar construções sintáticas próprias da oralidade brasileira.",
            "b": "Eliminar todas as vogais nasais da língua para simplificar a grafia impressa nos manuais tipográficos.",
            "c": "Exigir que todos os diálogos de nobres da corte fossem redigidos exclusivamente no idioma francês castiço.",
            "d": "Substituir os pronomes pessoais por numerais arábicos em todos os capítulos de seus romances históricos.",
            "e": "Proibir o uso de quaisquer termos de origem africana ou indígena nas falas das personagens sertanejas."
        },
        "gabarito": "a",
        "resolucao": "Alencar integrou elementos da língua tupi e da sensibilidade tropical à sintaxe, desafiando a rigidez dos gramáticos portugueses para erguer uma autêntica língua literária brasileira."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Em 'Memórias de um Sargento de Milícias', a sobrevivência de Leonardo e sua salvação diante das perseguições do Major Vidigal dependem fundamentalmente:",
        "alternativas": {
            "a": "Da rede de solidariedade, favores e apadrinhamento do barbeiro e das comadres influentes da vizinhança.",
            "b": "De sua bravura militar demonstrada nos campos de tiro e condecorações heróicas recebidas da nobreza.",
            "c": "De sua dedicação diurna aos estudos acadêmicos de jurisprudência no convento de Santo Antônio.",
            "d": "De uma herança em libras esterlinas enviada por uma tia distante residente nas colônias da Índia.",
            "e": "De sua nomeação formal como primeiro-ministro do imperador durante a crise de maioridade."
        },
        "gabarito": "a",
        "resolucao": "Na sociedade colonial carioca descrita por Almeida, a rede de favores pessoais, as súplicas da comadre parmeira e a influência afetuosa junto ao Major Vidigal garantem o livramento de Leonardo."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Uma característica essencial da narrativa de Manuel Antônio de Almeida que contrasta vivamente com o tom moralizante do Romantismo é:",
        "alternativas": {
            "a": "A ausência de condenação moral aos desvios de conduta dos personagens populares, que são tratados com humor tolerante.",
            "b": "A imposição de castigos bíblicos imediatos para qualquer personagem que deixasse de comparecer à igreja.",
            "c": "O julgamento severo das famílias pobres que não possuíam carruagens luxuosas para circular na corte.",
            "d": "A exaltação patriótica ufanista dos grandes feitos militares da monarquia nas colônias ultramarinas.",
            "e": "O uso de linguagem excessivamente rebuscada e pedante para descrever as brincadeiras de rua."
        },
        "gabarito": "a",
        "resolucao": "O narrador de 'Memórias de um Sargento de Milícias' observa a malandragem, as festas e os pequenos golpes de Leonardo com comicidade relaxada e cumplicidade, sem discursos de sermão moralista."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Nos romances urbanos 'Lucíola' e 'Diva', José de Alencar explora a psicologia feminina da corte sob a ótica de:",
        "alternativas": {
            "a": "Mulheres complexas que enfrentam o preconceito social e vivenciam o dilema entre a pureza espiritual e as convenções da época.",
            "b": "Rainhas medievais despóticas que decretavam guerras civis para conquistar castelos vizinhos.",
            "c": "Bandeirantes destemidas que lideravam tropas a cavalo para escravizar indígenas nos sertões de Goiás.",
            "d": "Cientistas que renunciavam ao convívio familiar para trabalhar no desenvolvimento de vacinas.",
            "e": "Escravizadas rebeldes que planejavam fugas coletivas para erguer quilombos na Serra da Barriga."
        },
        "gabarito": "a",
        "resolucao": "Os chamados 'perfis de mulher' alencarianos investigam a alma feminina diante dos julgamentos da alta sociedade fluminense, oscilando entre o peso da convenção e a busca do afeto verdadeiro."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No romance regionalista 'O Sertanejo' (1875), José de Alencar constrói a figura do vaqueiro Arnaldo caracterizando-o como:",
        "alternativas": {
            "a": "Um homem destemido, perito no trato da terra e do gado, leal aos senhores da fazenda e integrado à paisagem seca do sertão.",
            "b": "Um filósofo iluminista que pretendia alfabetizar os coronéis e extinguir os latifúndios rurais.",
            "c": "Um operário anarquista recém-chegado da Europa que incitava os vaqueiros à greve no campo.",
            "d": "Um soldado desertor que roubava fazendas do interior para financiar o contrabando de café.",
            "e": "Um marinheiro inglês que naufragou na costa do Ceará e adotou vestimentas de couro por capricho."
        },
        "gabarito": "a",
        "resolucao": "Arnaldo é o herói sertanejo idealizado: corajoso, mestre na lida com o touro bravo, profundamente fiel à família senhorial e perfeitamente adaptado ao bioma sertanejo."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No romance 'Úrsula', a figuração do vilão Fernando P. cumpre na trama a função estética e dramática de:",
        "alternativas": {
            "a": "Representar o patriarca despótico e tirânico que abusa do poder para subjugar a jovem órfã e manter o domínio da fazenda.",
            "b": "Simbolizar o cientista cético que traz novas descobertas industriais para modernizar as lavouras do Maranhão.",
            "c": "Personificar o corsário francês que tenta invadir o porto de São Luís para saquear os depósitos de algodão.",
            "d": "Atuar como o missionário jesuíta piedoso que tenta conciliar os nobres em conflito pela posse de terras.",
            "e": "Encarnar o escrivão humilde que registra os testamentos da comarca sem interferir nas heranças."
        },
        "gabarito": "a",
        "resolucao": "Fernando P. é o antagonista melodramático: tio e algoz que pretende desposar Úrsula à força, simbolizando o autoritarismo patriarcal impiedoso da elite agrária escravocrata."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A atitude do cativo Túlio ao resgatar Tancredo gravemente ferido no início de 'Úrsula' revela, na concepção da autora:",
        "alternativas": {
            "a": "A generosidade e a nobreza moral inata do escravizado, que arrisca a própria vida para salvar um semelhante desamparado.",
            "b": "O medo de punições físicas e açoites caso o senhor de terras encontrasse um viajante morto na estrada.",
            "c": "A intenção premeditada de extorquir bens e dinheiro da família do jovem fidalgo resgatado.",
            "d": "A obediência cega às ordens dadas pelo capataz da fazenda para capturar forasteiros.",
            "e": "O cumprimento de um contrato comercial previamente assinado em cartório municipal."
        },
        "gabarito": "a",
        "resolucao": "Ao contrário da visão senhorial racista que negava qualidades morais aos escravizados, Maria Firmina apresenta Túlio como um homem de compaixão pura, coragem e dignidade exemplar."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No grandioso desfecho de 'O Guarani', quando a fazenda é destruída e as águas do dilúvio sobem, a cena de Peri e Ceci sobre a palmeira simboliza:",
        "alternativas": {
            "a": "O mito fundador de um novo povo nascido da fusão sagrada entre o heroísmo indígena e a pureza europeia.",
            "b": "O fim absoluto de qualquer esperança de sobrevivência humana na América colonial.",
            "c": "A fuga desesperada de fugitivos da justiça que pretendiam escapar para as ilhas do Caribe.",
            "d": "O castigo divino aos navegadores que violaram os tratados comerciais da corte de Madri.",
            "e": "A celebração cívica da vitória dos bandeirantes paulistas contra os guerreiros aimorés."
        },
        "gabarito": "a",
        "resolucao": "Peri (o indígena cristianizado) e Ceci (a sinhazinha branca) sobrevivem isolados no topo da palmeira no seio das águas, compondo a imagem mítica dos novos Adão e Eva tropicais."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A expansão das oficinas tipográficas e da imprensa periódica durante o Segundo Reinado no Rio de Janeiro impulsionou:",
        "alternativas": {
            "a": "A circulação rápida e diária de produções literárias nacionais, viabilizando a profissionalização inicial dos romancistas.",
            "b": "A proibição de importação de livros didáticos e impressos originários de tipografias francesas.",
            "c": "A extinção definitiva dos manuscritos eclesiais guardados nas bibliotecas da corte imperial.",
            "d": "A obrigatoriedade de que todos os cidadãos do Império publicassem crônicas diárias nos jornais.",
            "e": "A estatização completa de todas as gráficas do país pelo Ministério da Agricultura."
        },
        "gabarito": "a",
        "resolucao": "A modernização técnica dos jornais viabilizou o comércio de folhetins, permitindo que escritores como Alencar, Almeida e Macedo conquistassem público massivo e remuneração regular."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Ao contrário de outros romances românticos em que os personagens são rigidamente divididos entre totalmente virtuosos ou perversos, 'Memórias de um Sargento de Milícias' adota:",
        "alternativas": {
            "a": "Personagens de conduta ambígua e humanizada, cujas ações oscilam entre pequenas transgressões e gestos de camaradagem.",
            "b": "Santos perfeitos com auréolas divinas que operavam milagres nos becos sombrios da cidade colonial.",
            "c": "Monstros diabólicos sobrenaturais que assombravam os marinheiros durante as noites de tempestade.",
            "d": "Aristocratas impassíveis que nunca demonstravam sentimentos de raiva, medo ou compaixão.",
            "e": "Heróis clássicos dotados de superpoderes físicos invencíveis nas batalhas travadas em praça pública."
        },
        "gabarito": "a",
        "resolucao": "Manuel Antônio de Almeida recusa o maniqueísmo moral romântico: seus personagens são tipos populares reais, cheios de defeitos, malandragens, fraquezas e simpatia cotidiana."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O longo silenciamento de Maria Firmina dos Reis pela historiografia literária tradicional do século XIX e início do século XX deve-se essencialmente a:",
        "alternativas": {
            "a": "Preconceitos estruturais de raça e gênero e ao fato de sua obra denunciar de frente as chagas da escravidão em uma sociedade senhorial.",
            "b": "O desaparecimento voluntário da autora que se mudou para a Suíça para fundar clínicas médicas privadas.",
            "c": "A recusa da escritora em permitir que seus textos fossem lidos por cidadãos alfabetizados do Maranhão.",
            "d": "A ausência de qualidade estilística e ao uso exclusivo de dialetos germânicos em suas publicações.",
            "e": "O fato de a autora defender a monarquia absolutista e a manutenção perpétua das senzalas."
        },
        "gabarito": "a",
        "resolucao": "Por ser mulher, negra, periférica (Maranhão) e abolicionista radical em pleno cativeiro, os manuais canônicos e patriarcais do século XIX apagaram deliberadamente sua relevância histórica."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Na construção do romance histórico 'As Minas de Prata', José de Alencar mobiliza documentos e lendas do período colonial com o propósito de:",
        "alternativas": {
            "a": "Forjar raízes heróicas para a ocupação territorial do país, valorizando o espírito desbravador dos bandeirantes paulistas.",
            "b": "Demonstrar a incompetência dos colonizadores na exploração de diamantes nas serras de Minas Gerais.",
            "c": "Criticar a abertura dos portos brasileiros decretada por D. João VI após a chegada da família real.",
            "d": "Defender a submissão irrestrita das jazidas de ouro do Brasil ao controle fiscal da corte britânica.",
            "e": "Provar que as expedições ao interior do continente tinham como única meta a caça de baleias marinhas."
        },
        "gabarito": "a",
        "resolucao": "Alencar buscava na história colonial os esteios de grandeza da nação, conferindo aos bandeirantes de 'As Minas de Prata' uma aura mítica de coragem desbravadora."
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
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Analise a abertura poética de 'Iracema' ('Verdes mares bravios de minha terra natal, onde canta a jandaia nas frondes da carnaúba...'). Considere a resolução em duas etapas analíticas:",
        "alternativas": {
            "a": "A prosa assume ritmo melódico e cadência de poema lírico, enquanto a incorporação de termos nativos constrói a linguagem literária nacional.",
            "b": "O texto copia as regras estritas da tragédia clássica grega, rejeitando quaisquer menções à natureza da província do Ceará.",
            "c": "O narrador relata friamente dados estatísticos de navegação militar, dispensando o uso de figuras de linguagem ou musicalidade.",
            "d": "A descrição foca a degradação urbana de capitais europeias, lamentando a ausência de indústrias modernas no território colonial.",
            "e": "O trecho constitui uma sátira aos hábitos alimentares das populações indígenas que habitavam as margens dos rios costeiros."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar os recursos estilísticos da abertura: Alencar utiliza frases compassadas, inversões rítmicas e sonoridade aliterativa típica do poema em prosa.\n- **Etapa 2:** Reconhecer a função identitária do léxico: o uso de vocábulos autóctones ('jandaia', 'carnaúba') cumpre o projeto estético de forjar o português brasileiro lírico e orgulhosamente nacional."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Ao examinar o contrato de casamento entre Aurélia Camargo e Fernando Seixas em 'Senhora', avalie a estratégia narrativa e ideológica de Alencar dividida em duas etapas:",
        "alternativas": {
            "a": "A transação financeira espelha a mercantilização do matrimônio burguês, permitindo a Aurélia usar o poder econômico para desmascarar a venalidade de Seixas.",
            "b": "O casamento representa a submissão total da mulher aos interesses masculinos, celebrando a inferioridade civil feminina perante o Código Imperial.",
            "c": "A transação comercial visa arrecadar recursos para financiar o movimento armado republicano contra o imperador D. Pedro II.",
            "d": "O dote oferecido por Aurélia destina-se a pagar dívidas de jogo acumuladas por seus tios nos cassinos da corte de Petrópolis.",
            "e": "O contrato formaliza a compra de escravizados para trabalhar nas plantações de café do Vale do Paraíba pertencentes a Seixas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a crítica social: Alencar estrutura o romance como um contrato financeiro para denunciar que, na sociedade da corte, o afeto havia sido subordinado à cobiça material.\n- **Etapa 2:** Analisar a inversão de papéis: ao assumir o controle do capital herdado, Aurélia compra o homem que a desprezara, desmascarando a baixeza moral de Seixas e forçando-o a buscar sua redenção pelo trabalho."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Considere a tese de Antonio Candido sobre a 'dialética da malandragem' em 'Memórias de um Sargento de Milícias'. Resolva o problema analítico em duas etapas:",
        "alternativas": {
            "a": "A obra retrata a porosidade social carioca colonial, na qual o trânsito entre lei e desregramento se dá sem traumas ou conversões morais severas.",
            "b": "O romance descreve o triunfo implacável do estado absolutista militar, que condena todos os capoeiras e malandros ao fuzilamento sumário.",
            "c": "A narrativa opera uma crítica dogmática ao catolicismo popular, exigindo a expulsão dos barbeiros e parteiras da cidade do Rio de Janeiro.",
            "d": "O livro apresenta uma apologia do trabalho assalariado fabril britânico, condenando o ócio como pecado punível com prisão perpétua.",
            "e": "A trama demonstra a impossibilidade de convívio pacífico entre portugueses e brasileiros durante as festividades religiosas da corte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o movimento de Leonardo entre a ordem e a desordem: o protagonista não é um monstro nem um santo; ele transita com naturalidade entre as regras do Major Vidigal e a vida folgazã das ruas.\n- **Etapa 2:** Compreender a conclusão integradora da obra: ao se tornar sargento de milícias por influência e apadrinhamento afetuoso, Leonardo acomoda-se à ordem sem precisar passar por nenhuma expiação trágica."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No comovente monólogo de Mãe Susana em 'Úrsula', a denúncia da travessia no porão do navio negreiro ganha força singular. Avalie as duas etapas discursivas:",
        "alternativas": {
            "a": "A dor individual da mãe escravizada corporifica o genocídio do tráfico atlântico, questionando frontalmente a hipocrisia cristã dos senhores de escravizados.",
            "b": "O relato descreve a travessia como um passeio marítimo ameno que facilitou a adaptação dos imigrantes às feitorias agrícolas da América.",
            "c": "O discurso foca exclusivamente questões de comércio financeiro e cotações de câmbio entre os banqueiros de Lisboa e Amsterdã.",
            "d": "A fala busca convencer as jovens aristocratas a investirem na compra de navios a vapor para acelerar o transporte de café para a Europa.",
            "e": "A personagem isenta o regime escravocrata de culpa e atribui seus sofrimentos exclusivamente às correntes marítimas do Atlântico Sul."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o impacto do testemunho em primeira pessoa: Mãe Susana não é um objeto silencioso; ela relata o horror desumanizador do porão ('essa sepultura') e a destruição dos laços maternos com o rapto dos filhos.\n- **Etapa 2:** Reconhecer o alcance ético e político da denúncia: Maria Firmina desconstrói a farsa paternalista da 'escravidão branda', mostrando que o cativeiro era uma barbárie que feria as leis de Deus e a dignidade humana universal."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Sobre a célebre polêmica travada entre José de Alencar e o lusitano Feliciano de Castilho em 1870, examine o conflito ideológico em duas etapas:",
        "alternativas": {
            "a": "Alencar defendeu que a emancipação política de 1822 legitimava a independência linguística do Brasil perante a tirania dos gramáticos portugueses.",
            "b": "Castilho exigia a abolição da língua portuguesa no Brasil e a adoção imediata do francês como idioma obrigatório nas escolas públicas.",
            "c": "Alencar concordava com a correção estrita dos puristas lusitanos e prometeu reescrever todos os seus romances seguindo a sintaxe de Camões.",
            "d": "O embate decorria de disputas comerciais sobre os direitos autorais da venda de dicionários escolares na cidade de Coimbra.",
            "e": "A controvérsia visava proibir a circulação de jornais e periódicos diários impressos no Rio de Janeiro durante o Segundo Reinado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a crítica purista portuguesa: Feliciano de Castilho atacava os romances brasileiros acusando-os de 'corromper' o idioma português por utilizarem próclises iniciais e termos indígenas da terra.\n- **Etapa 2:** Apreender a resposta soberana de Alencar: o autor cearense proclamou que uma nação politicamente independente não poderia permanecer vassala linguística de Portugal, devendo criar sua própria norma culta e literária adaptada ao Brasil."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Compare a arquitetura estilística de 'Iracema' de José de Alencar com 'Memórias de um Sargento de Milícias' de Manuel Antônio de Almeida em duas etapas:",
        "alternativas": {
            "a": "Enquanto Alencar eleva a prosa a um poema lírico épico e mítico, Almeida emprega o registro cronístico, coloquial e dessacralizador da oralidade urbana.",
            "b": "Alencar adota uma linguagem vulgar e grosseira das ruas, ao passo que Almeida utiliza exclusivamente versos decassílabos latinos clássicos.",
            "c": "Ambos os autores rejeitam a língua portuguesa e optaram por publicar seus romances traduzidos diretamente do idioma espanhol arcaico.",
            "d": "Alencar foca as disputas de rua entre capoeiras e malandros, enquanto Almeida descreve minuciosamente os rituais religiosos dos pajés na floresta.",
            "e": "Os dois romances compartilham a exaltação irrestrita da corte joanina, glorificando a nobreza fidalga e a monarquia absoluta dos reis de Portugal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar as propostas estéticas: Alencar busca a solenidade do mito fundador através da prosa poética ricamente adjetivada e cadenciada.\n- **Etapa 2:** Analisar a singularidade de Manuel Antônio de Almeida: este prefere a agilidade do cronista de jornal, o humor despretensioso, a fluidez das conversas de rua e o distanciamento irônico da vida popular."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A atuação intelectual de Maria Firmina dos Reis no Maranhão do século XIX desconstrói visões historiográficas redutoras. Considere as duas etapas da análise:",
        "alternativas": {
            "a": "A autora desmente o estereótipo da mulher oitocentista reclusa ao atuar como professora, jornalista combativa e fundadora de escola pública gratuita mista.",
            "b": "A escritora confirma a tese de que a literatura maranhense era subserviente à coroa portuguesa e hostil à educação das populações pobres.",
            "c": "A romancista limitou sua atividade ao ensino doméstico particular para as filhas de senhores abastados da corte régia de Lisboa.",
            "d": "A produção literária da autora restringiu-se a sermões teológicos medievais em apoio à Inquisição e ao dízimo compulsório paroquial.",
            "e": "A trajetória de Maria Firmina prova que o analfabetismo era inexistente nas províncias do norte do Império do Brasil."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a invisibilidade histórica: Maria Firmina dos Reis foi uma figura pública atuante, fundadora da primeira escola pública gratuita mista do Maranhão e colaboradora assídua de periódicos culturais.\n- **Etapa 2:** Reconhecer o ineditismo de sua voz: sua produção provou que mulheres negras não eram apenas objeto passivo da violência colonial, mas sujeitos históricos conscientes que utilizavam as letras para combater o cativeiro."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No romance 'O Guarani', de José de Alencar, a caracterização de Peri como o 'bom selvagem' suscita reflexões críticas em duas etapas:",
        "alternativas": {
            "a": "O guerreiro nativo é idealizado com virtudes cavaleirescas medievais, culminando em sua submissão voluntária ao código cristão e senhorial por devoção a Ceci.",
            "b": "Peri é retratado como um bárbaro traiçoeiro que planeja o massacre dos habitantes da fazenda para roubar armas de fogo europeias.",
            "c": "A obra recusa qualquer idealização do indígena e apresenta uma descrição sociológica minuciosa baseada no darwinismo social europeu.",
            "d": "A conduta de Peri espelha o pragmatismo de um comerciante de pau-brasil interessado apenas em lucros comerciais com navios franceses.",
            "e": "O protagonista abandona a floresta e se torna bispo da Igreja Anglicana após viajar em uma fragata britânica para Londres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o modelo de representação: Peri não é retratado segundo a antropologia real dos goitacazes, mas segundo o molde do cavaleiro medieval idealizado do Romantismo europeu.\n- **Etapa 2:** Analisar a ideologia civilizatória de Alencar: para ser digno do amor da fidalga Ceci e salvar a herdeira branca, Peri renuncia à sua religião ancestral e é batizado, selando a supremacia do projeto civilizador cristão."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A inversão de papéis de poder econômico estabelecida por Aurélia Camargo em 'Senhora' é examinada em duas etapas interpretativas:",
        "alternativas": {
            "a": "Aurélia apropria-se das armas mercantis da sociedade patriarcal para humilhar o homem venal, mas busca a redenção amorosa sincera no final.",
            "b": "A protagonista abdica voluntariamente de seu patrimônio para viver na miséria nos cortiços do bairro de Santa Teresa.",
            "c": "Fernando Seixas recusa o cheque de cem contos de réis no altar e foge para o interior do país como guerrilheiro monarquista.",
            "d": "O desfecho do livro consagra a vitória dos preconceitos da corte, e Aurélia é condenada à prisão perpétua por usura financeira.",
            "e": "A trama demonstra que o dinheiro não tinha nenhuma influência nas decisões matrimoniais das famílias abastadas do Segundo Reinado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o uso vingativo do capital: Aurélia utiliza a herança do avô milionário para colocar Seixas na posição de mercadoria comprada, desmascarando a baixeza do cálculo financeiro das elites da época.\n- **Etapa 2:** Compreender a resolução romântica: o desfecho só se consolida quando Fernando Seixas devolve a quantia recebida com o fruto de seu próprio trabalho honesto, restabelecendo a igualdade moral entre os amantes."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Ao analisar a atuação do Major Vidigal em 'Memórias de um Sargento de Milícias', a sociologia literária destaca duas etapas de funcionamento institucional:",
        "alternativas": {
            "a": "A autoridade policial exerce repressão rigorosa nas ruas, mas cede facilmente a apelos de amizade pessoal e pedidos sentimentais de comadres.",
            "b": "O comandante obedece a um código penal burocrático e inflexível, punindo igualmente nobres e plebeus sem distinção de favores.",
            "c": "As milícias urbanas atuam subordinadas exclusivamente a tribunais militares holandeses instalados nas províncias do nordeste.",
            "d": "O major renuncia ao seu posto policial militar para fundar uma companhia teatral de comédias satíricas no centro do Rio de Janeiro.",
            "e": "A polícia joanina mantinha celas climatizadas e respeitava tratados internacionais modernos de direitos humanos do cidadão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o rigor ostensivo: o Major Vidigal aterroriza os vadios com rondas noturnas e prisões imediatas para manter a ordem formal nas ruas.\n- **Etapa 2:** Evidenciar o personalismo das relações: diante dos pedidos insistentes das comadres e vizinhas do bairro, a lei rígida do Estado cede ao compadrio, demonstrando como a ordem institucional colonial era moldada por laços de favor pessoal."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Avalie a originalidade estética de 'Úrsula' na representação do sofrimento dos cativos em oposição ao idílio romântico tradicional em duas etapas:",
        "alternativas": {
            "a": "O texto expõe com crueza a violência corporal dos castigos físicos e o trauma da escravidão, rompendo com a visão edênica do campo brasileiro.",
            "b": "A narrativa descreve as senzalas como vilas aristocráticas bucólicas onde os cativos desfrutavam de concertos barrocos e bailes franceses.",
            "c": "A autora adota uma perspectiva neutra e impassível inspirada nas pesquisas científicas das ciências exatas da Academia Francesa.",
            "d": "A obra celebra os feitores de escravizados como heróis bondosos que protegiam os cativos dos ataques de feras carnívoras da floresta.",
            "e": "O livro focaliza exclusivamente as transações aduaneiras e contratos de navegação mercantil do porto fluvial do Maranhão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar a denúncia do suplício físico e mental: Maria Firmina descreve a carne dilacerada pelo chicote, o sol escaldante, a desumanização e as marcas indeléveis do trauma nos corpos escravizados.\n- **Etapa 2:** Dimensionar o rompimento estético: ao expor as feridas abertas do sistema escravocrata, a escritora desmente a falácia romântica da harmonia colonial e institui a primeira grande narrativa realista de protesto social."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O anagrama Iracema / América e o papel de Moacir na fundação mítica do Brasil exigem uma leitura crítica desdobrada em duas etapas:",
        "alternativas": {
            "a": "Iracema simboliza a América virgem que se entrega generosamente ao colonizador Martim, gerando em Moacir o primeiro fruto da mestiçagem nacional.",
            "b": "O anagrama expressa a intenção de Alencar de defender a compra de terras americanas por parte de negociantes da corte de Lisboa.",
            "c": "A personagem Moacir personifica o conquistador português que retorna à Europa para fundar academias militares de cavalaria pesada.",
            "d": "A transposição de letras é uma coincidência linguística involuntária sem qualquer conexão com a temática simbólica da obra alencariana.",
            "e": "A narrativa prova que a colonização do Ceará ocorreu sem conflitos entre as nações tabajaras e os soldados lusitanos da costa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Decifrar o simbolismo do anagrama: Iracema representa a própria América tropical em seu estado de pureza e exuberância antes da chegada do conquistador branco.\n- **Etapa 2:** Analisar a figuração de Moacir: filho de Iracema e Martim, Moacir ('nascido da dor') é o primeiro brasileiro mestiço, congregando no próprio sangue a fusão trágica entre o elemento nativo sacrificial e o elemento europeu civilizador."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A dinâmica de publicação seriada dos folhetins interferia diretamente na estrutura narrativa dos romances oitocentistas. Examine essa relação em duas etapas:",
        "alternativas": {
            "a": "A exigência de prender a atenção do público impunha ganchos de suspense ao final dos capítulos e permitia alterar rumos da trama conforme a reação dos leitores.",
            "b": "O formato do folhetim impedia que os autores criassem mais de três personagens em cada romance para não encarecer a tinta de impressão dos jornais.",
            "c": "Os capítulos diários deveriam conter exatamente vinte rimas cruzadas em versos decassílabos para cumprir regras da comissão de censura.",
            "d": "A publicação em jornais determinava que todos os romances tivessem como desfecho a prisão do herói pelas tropas da marinha de guerra.",
            "e": "O público leitor não tinha permissão para enviar cartas às redações com comentários sobre os rumos dos personagens das histórias seriadas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o dispositivo do 'suspense' (gancho narrativo): como o leitor comprava o jornal no dia seguinte, cada capítulo precisava encerrar com um clímax ou revelação misteriosa para garantir a fidelização do público.\n- **Etapa 2:** Perceber o retorno interativo do leitor: autores como José de Alencar recebiam cartas de leitores que protestavam ou elogiavam as condutas das personagens, ajustando nuances do enredo à sensibilidade da opinião pública urbana."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No romance 'Ubirajara' (1874), que encerra a trilogia indianista de José de Alencar, o autor adota uma perspectiva singular sobre o passado pré-cabralino. Avalie a proposta romanesca em duas etapas:",
        "alternativas": {
            "a": "A trama é ambientada na América pré-colonial antes da chegada dos portugueses, concebendo o indígena como cavaleiro honrado regido por códigos guerreiros próprios.",
            "b": "A narrativa retrata os povos originários como grupos desprovidos de linguagem ou leis, justificando a intervenção militar dos exércitos reais europeus.",
            "c": "O romance descreve expedições de marinheiros espanhóis navegando pelo Rio Amazonas em busca de fontes da juventude eterna.",
            "d": "A obra foca as disputas de voto nas assembleias parlamentares provinciais da cidade de Olinda no período da regência trina.",
            "e": "O texto narra a construção de ferrovias inglesas atravessando as aldeias nativas para escoar a produção mineradora do Planalto Central."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o ineditismo temporal da ambientação: diferentemente de 'O Guarani' e 'Iracema', 'Ubirajara' passa-se integralmente antes do contato com a civilização europeia, sem a presença de personagens brancos.\n- **Etapa 2:** Analisar a idealização da cavalaria nativa: Alencar confere aos guerreiros tocantins e araguaias uma nobreza moral sublime e códigos de honra estritos, erguendo o passado indígena como a autêntica era épica e clássica do Brasil."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O conto abolicionista 'A Escrava', publicado por Maria Firmina dos Reis em 1887 na 'Revista Maranhense', confirma seu projeto literário em duas etapas:",
        "alternativas": {
            "a": "A autora reafirma sua coerência cívica e estética de quase trinta anos, narrando a fuga desesperada de uma mãe cativa para salvar seu filho da escravização.",
            "b": "O texto renega os ideais emancipacionistas de 'Úrsula' e celebra a manutenção do regime servil nas plantações de cana-de-açúcar do nordeste.",
            "c": "A obra adota uma perspectiva neutra e distante, limitando-se a transcrever tabelas de preços de alforrias fixadas pelo tribunal da província.",
            "d": "A escritora defende a expulsão imediata de todos os negros libertos para colônias penais situadas na Oceania britânica.",
            "e": "O conto narra a fundação de bancos de investimento mercantil para financiar a compra de carruagens pela nobreza do Maranhão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a continuidade temática: assim como em 'Úrsula' (1859), no conto 'A Escrava' (1887) Maria Firmina coloca a mulher negra escravizada no centro dramático da narrativa de dor e dignidade.\n- **Etapa 2:** Analisar a força do desfecho: a protagonista do conto prefere o esgotamento fatal antes de ver seu filho devolvido aos grilhões do feitor, transformando o texto em libelo contra a barbárie do cativeiro na véspera da Lei Áurea."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A correlação entre o projeto literário de José de Alencar e as diretrizes políticas do Império do Brasil é interpretada em duas etapas:",
        "alternativas": {
            "a": "Alencar forneceu os mitos fundadores e os símbolos culturais necessários para conferir unidade imaginária e orgulho nacional à jovem monarquia.",
            "b": "O romancista planejava a fragmentação do Império em pequenos estados republicanos autônomos sem governo centralizado.",
            "c": "O escritor se recusava a participar da política partidária e nunca exerceu cargos públicos na administração do Segundo Reinado.",
            "d": "A produção ficcional de Alencar visava acelerar a submissão das finanças brasileiras ao controle do Parlamento britânico.",
            "e": "Os romances de Alencar defendiam a devolução das terras da corte fluminense à soberania da dinastia de Bragança em Portugal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a missão cívica da literatura oitocentista: recém-saído da tutela colonial, o Brasil precisava de narrativas monumentais que criassem uma memória compartilhada e uma identidade patriótica unificada.\n- **Etapa 2:** Identificar o papel de Alencar: como homem público e deputado monarquista, Alencar assumiu a responsabilidade de dotar o Império de um imaginário próprio, erguendo o índio, o sertanejo e a corte como marcos da civilização brasileira."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "O regionalismo na prosa romântica de José de Alencar antecipa movimentos da ficção brasileira. Examine essa contribuição em duas etapas:",
        "alternativas": {
            "a": "Alencar desbravou cenários do interior nacional (sertões e pampas), abrindo caminho para o regionalismo moderno de autores do século XX.",
            "b": "O escritor proibiu a ambientação de narrativas de ficção fora dos limites geográficos do centro histórico do Rio de Janeiro.",
            "c": "A prosa regionalista alencariana defendia a superioridade moral dos fazendeiros britânicos sobre os vaqueiros nordestinos.",
            "d": "O projeto regionalista consistia na cópia fiel de folhetins de capa e espada ambientados na Escócia medieval de Walter Scott.",
            "e": "Alencar considerava os hábitos culturais dos sertanejos retrógrados e indignos de registro em obras de arte literária."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a expansão geográfica do romance: com 'O Gaúcho' (sul) e 'O Sertanejo' (nordeste), Alencar retirou a literatura do confinamento dos salões cariocas e colocou o interior do país no mapa cultural.\n- **Etapa 2:** Dimensionar o legado para a tradição posterior: ao mapear tipos humanos, falas regionais e costumes dos sertões, Alencar lançou as bases que seriam reelaboradas pelo Realismo, pelo Pré-Modernismo e pelo Modernismo de 1930."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "A redescoberta de 'Úrsula' por Horácio de Almeida e sua consagração nos estudos universitários decoloniais ressignificaram o cânone oitocentista. Avalie esse impacto em duas etapas:",
        "alternativas": {
            "a": "A pesquisa desmantelou o mito de que mulheres eram apenas leitoras passivas no século XIX, comprovando a autoria negra pioneira na vanguarda do pensamento abolicionista.",
            "b": "Os estudos contemporâneos concluíram que Maria Firmina copiou fielmente os manuais de retórica colonial sem expressar pensamento crítico próprio.",
            "c": "A investigação acadêmica restringiu a importância da obra a curiosidades tipográficas de folhetins publicados na cidade de Paris.",
            "d": "O projeto universitário demonstrou que o romance abolicionista surgiu apenas após a proclamação da República com os poetas parnasianos.",
            "e": "A redescoberta acadêmica comprovou a submissão voluntária dos intelectuais maranhenses aos dogmas da corte britânica de Londres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir teses patriarcais tradicionais: os estudos decoloniais provaram que mulheres no século XIX não viviam alienadas do debate público, mas lideravam a criação literária combativa e fundavam espaços educacionais inovadores.\n- **Etapa 2:** Consolidar a relevância estética de Maria Firmina: ao comprovar que 'Úrsula' antecipou em quase três décadas o romance abolicionista no Brasil, a crítica contemporânea reposicionou a escritora maranhense como figura central da literatura brasileira."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "Em 'Úrsula', Maria Firmina dos Reis combina a intriga sentimental burguesa à causa abolicionista. Considere essa convergência em duas etapas:",
        "alternativas": {
            "a": "A autora adota a estrutura do melodrama amoroso da época como veículo atraente para engajar o público e introduzir a denúncia política da escravidão.",
            "b": "O romance rejeita qualquer enredo afetivo e compõe-se exclusivamente de artigos jurídicos e petições forenses protocoladas em cartórios.",
            "c": "A intriga amorosa visa convencer o leitor de que a escravidão era uma condição indispensável para a felicidade matrimonial dos jovens amantes.",
            "d": "O enredo sentimental foca a rivalidade comercial entre negociantes de algodão e corretores de títulos públicos do Banco do Brasil.",
            "e": "A autora utiliza o romance de amor apenas para ridicularizar as noivas que desejavam receber anéis de ouro e festas de casamento."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a moldura romântica de época: para alcançar o público leitor do século XIX formado em folhetins sentimentais, a autora utiliza a história de amor entre Úrsula e Tancredo ameaçada pelo vilão Fernando P.\n- **Etapa 2:** Identificar a subversão consciente do gênero: no interior dessa fórmula melodramática, Maria Firmina insere os relatos viscerais de Mãe Susana e Túlio, transformando o romance em poderosa arma política de denúncia da barbárie escravista."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "prosa-romantica-alencar-maria-firmina-dos-reis",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio, o estudo das vertentes da prosa romântica brasileira articula duas etapas de reflexão cidadã:",
        "alternativas": {
            "a": "Compreender os projetos de formação nacional do século XIX e valorizar as vozes pioneiras e dissidentes que ampliaram a representatividade e a justiça social.",
            "b": "Memorizar datas de nascimento e nomes de gráficas do século XIX para testes formais de admissão em cartórios judiciais.",
            "c": "Declarar a inutilidade dos estudos de literatura de ficção, priorizando exclusivamente manuais técnicos de informática e engenharia civil.",
            "d": "Exaltar exclusivamente os autores da corte do Rio de Janeiro, silenciando para sempre a produção literária das províncias do norte e do nordeste.",
            "e": "Restringir o estudo literário a análises sintáticas de orações subordinadas substantivas sem qualquer conexão com a cidadania e os direitos humanos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a construção da memória coletiva: o estudante compreende como Alencar forjou símbolos cívicos e como Almeida retratou a cultura popular urbana na corte imperial.\n- **Etapa 2:** Desenvolver o senso crítico e a cidadania: ao resgatar o pioneirismo abolicionista de Maria Firmina dos Reis, o educando reconhece o papel fundamental das mulheres negras na luta pela dignidade e desmantela visões eurocêntricas da história literária."
    }
]

# Matriz determinística padrão 20 para balanceamento perfeito (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def aplicar_balanceamento(questoes):
    assert len(GABARITO_ALVO) == 60
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 45: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "O Romantismo em Prosa: O Projeto Nacional de José de Alencar, a Malandragem Urbana e o Pioneirismo Abolicionista de Maria Firmina dos Reis"')
    md.append('ebook_fonte: "em-lp-c45-obj1-prosa-romantica-alencar-maria-firmina-dos-reis.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Romantismo em Prosa: O Projeto Nacional de José de Alencar, a Malandragem Urbana e o Pioneirismo Abolicionista de Maria Firmina dos Reis")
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
    md.append("- ALENCAR, José de. *Obra Completa*. Rio de Janeiro: José Aguilar, 1965. v. 1 e 2.")
    md.append("- ALMEIDA, Manuel Antônio de. *Memórias de um Sargento de Milícias*. Edição crítica com introdução e notas de Cecília de Lara. São Paulo: Martins Fontes, 2003.")
    md.append("- BOSI, Alfredo. *História Concisa da Literatura Brasileira*. 50. ed. São Paulo: Cultrix, 2015.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *Formação da Literatura Brasileira: Momentos Decisivos*. 14. ed. Rio de Janeiro: Ouro sobre Azul, 2014.")
    md.append("- CANDIDO, Antonio. Dialética da malandragem. In: *Do cortiço ao cortiço*. São Paulo: Duas Cidades, 1993.")
    md.append("- REIS, Maria Firmina dos. *Úrsula*. Edição comemorativa com introdução de Eduardo de Assis Duarte. Belo Horizonte: PUC Minas, 2004.")
    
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
    draft_path = "temp_draft_lp_em_c45.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-45-romantismo-prosa-vozes-pioneiras/ebooks/em-lp-c45-obj1-prosa-romantica-alencar-maria-firmina-dos-reis-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 45 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

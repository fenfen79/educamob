# -*- coding: utf-8 -*-
"""
Script de automação para construção e validação da lista de exercícios de História - EM:
Capítulo 35: A Nova Ordem Mundial, Conflitos no Oriente Médio e a Crise Global dos Refugiados
"""

import os
import re
import subprocess

questions = [
    # --- BLOCO 1: QUESTÕES BÁSICAS (Q01 a Q20) ---
    {
        "id": "em-his-c35-q01",
        "difficulty": "baixa",
        "enunciado": "A dissolução formal da União Soviética em dezembro de 1991 selou o encerramento da Guerra Fria e provocou profundas transformações no equilíbrio geopolítico do planeta. No início da década de 1990, essa nova configuração internacional caracterizou-se inicialmente por:",
        "alternativas": {
            "A": "um momento de unipolaridade estratégica liderado pelos Estados Unidos, que emergiram como a única superpotência global militar, econômica e ideológica.",
            "B": "uma divisão pacífica do território norte-americano em cinco repúblicas socialistas autônomas supervisionadas por Cuba.",
            "C": "o retorno imediato de todas as monarquias dinásticas feudais do período medieval nas capitais da Europa Ocidental.",
            "D": "a extinção de todas as instituições financeiras internacionais e o fechamento compulsório de bolsas de valores mundiais.",
            "E": "um pacto de desarmamento naval assinado voluntariamente por todas as repúblicas da América do Sul e da Escandinávia."
        },
        "gabarito": "A",
        "resolucao": "Com a queda do bloco soviético, os Estados Unidos alcançaram um período de hegemonia inconteste conhecido como unipolaridade, projetando seu poder bélico, financeiro e cultural em escala planetária."
    },
    {
        "id": "em-his-c35-q02",
        "difficulty": "baixa",
        "enunciado": "Em 1989, no contexto da queda do Muro de Berlim e da desagregação do socialismo real, o cientista político norte-americano Francis Fukuyama publicou o ensaio 'O Fim da História?'. A tese central sustentada por Fukuyama postulava que:",
        "alternativas": {
            "A": "a humanidade seria compulsoriamente destruída por uma chuva de meteoritos atômicos antes do ano 2000.",
            "B": "o ponto final da evolução ideológica da humanidade havia sido alcançado com a universalização definitiva da democracia liberal e da economia de mercado capitalista como forma final de governo humano.",
            "C": "os registros escritos de todas as bibliotecas do mundo deveriam ser queimados para apagar as lembranças do século XX.",
            "D": "o modelo das fazendas coletivas da Sibéria soviética havia triunfado sobre as manufaturas ocidentais.",
            "E": "a história deixaria de existir devido à paralisação compulsória de todos os relógios mecânicos e digitais do planeta."
        },
        "gabarito": "B",
        "resolucao": "Fukuyama sustentou a tese triunfalista do 'Fim da História', afirmando que a democracia liberal ocidental aliada ao livre mercado representava o ápice insuperável da organização política humana."
    },
    {
        "id": "em-his-c35-q03",
        "difficulty": "baixa",
        "enunciado": "Nas primeiras décadas do século XXI, a ilusão de uma ordem unipolar perene liderada com exclusividade por Washington desfez-se rapidamente, dando lugar a uma ordem multipolar caracterizada por:",
        "alternativas": {
            "A": "a restauração do Império Otomano sob liderança militar de generais da marinha sueca.",
            "B": "a desmilitarização completa de todos os exércitos regulares das grandes potências mundiais.",
            "C": "a rápida arrancada econômica e tecnológica da China, a assertividade geopolítica da Rússia e a consolidação do bloco dos BRICS no Sul Global.",
            "D": "a unificação territorial de todas as nações da América Central sob a tutela administrativa do Japão.",
            "E": "o fechamento de todas as rotas marítimas de comércio no Oceano Índico e no Mar Mediterrâneo."
        },
        "gabarito": "C",
        "resolucao": "A ordem multipolar contemporânea expressa a dispersão do poder global com a ascensão produtiva da China, a projeção militar da Rússia e a articulação diplomática e financeira dos países emergentes dos BRICS."
    },
    {
        "id": "em-his-c35-q04",
        "difficulty": "baixa",
        "enunciado": "No final do século XIX, sob o impacto do crescente antissemitismo na Europa (como no infame Caso Dreyfus na França e nos violentos pogroms czaristas na Rússia), o jornalista Theodor Herzl organizou um movimento político que defendia:",
        "alternativas": {
            "A": "a conversão compulsória de todas as comunidades judaicas da Europa ao protestantismo luterano.",
            "B": "a transferência de todas as famílias judaicas para fazendas agrícolas de chá no interior da Austrália.",
            "C": "a renúncia definitiva a quaisquer manifestações de identidade religiosa e a adoção de costumes puritanos ingleses.",
            "D": "a criação de um Estado nacional soberano para o povo judeu em sua terra bíblica e ancestral na Palestina, fundando as bases do movimento Sionista moderno.",
            "E": "a construção de uma muralha militar permanente de arame farpado ao redor do Vaticano."
        },
        "gabarito": "D",
        "resolucao": "Theodor Herzl fundou o movimento sionista moderno, sustentando que a única proteção real contra o antissemitismo estrutural europeu residia na fundação de um Estado soberano para o povo judeu na Palestina."
    },
    {
        "id": "em-his-c35-q05",
        "difficulty": "baixa",
        "enunciado": "Em novembro de 1947, a Assembleia Geral da Organização das Nações Unidas (presidida pelo diplomata brasileiro Osvaldo Aranha) aprovou a histórica Resolução 181 sobre o futuro da Palestina. Essa resolução internacional deliberou sobre:",
        "alternativas": {
            "A": "a entrega de toda a Palestina ao controle administrativo perpétuo da monarquia da Grã-Bretanha.",
            "B": "a desocupação imediata de todas as cidades portuárias do Mediterrâneo por marinheiros mercantes civis.",
            "C": "a conversão compulsória de todas as mesquitas e templos em quartéis da cavalaria francesa.",
            "D": "a transferência de toda a população árabe da região para as planícies agrícolas da Patagônia argentina.",
            "E": "a partilha da Palestina em dois Estados independentes (um Estado Judeu e um Estado Árabe Palestino), colocando a cidade sagrada de Jerusalém sob regime de administração internacional neutra."
        },
        "gabarito": "E",
        "resolucao": "A Partilha da Palestina da ONU em 1947 previu a criação de dois Estados soberanos e a internacionalização de Jerusalém; o plano foi aceito pelas lideranças sionistas, mas rejeitado pelos países árabes e lideranças palestinas."
    },
    {
        "id": "em-his-c35-q06",
        "difficulty": "baixa",
        "enunciado": "Em 14 de maio de 1948, data do encerramento do Mandato Britânico, David Ben-Gurion proclamou oficialmente o nascimento do Estado de Israel. Esse ato político provocou como reação imediata no dia seguinte:",
        "alternativas": {
            "A": "a invasão militar do território por tropas de cinco nações árabes vizinhas (Egito, Síria, Jordânia, Líbano e Iraque), deflagrando a Primeira Guerra Árabe-Israelense.",
            "B": "a dissolução voluntária de todas as forças armadas do Oriente Médio em favor de tribunais de paz de Genebra.",
            "C": "a celebração de um pacto perpétuo de união alfandegária e cambial assinado com o governo do Vaticano.",
            "D": "a rendição imediata de todas as companhias petrolíferas norte-americanas que operavam no Golfo Pérsico.",
            "E": "a entrega formal da cidade de Tel Aviv para corporações de navegação comercial do império português."
        },
        "gabarito": "A",
        "resolucao": "A proclamação do Estado de Israel em 1948 deflagrou imediatamente a Primeira Guerra Árabe-Israelense, saindo Israel vitorioso e ampliando suas fronteiras para além do previsto no plano inicial da ONU."
    },
    {
        "id": "em-his-c35-q07",
        "difficulty": "baixa",
        "enunciado": "Para o povo árabe palestino, o desfecho da guerra de 1948–1949 consagrou-se na memória histórica como a Nakba ('A Catástrofe'). Esse trauma coletivo caracterizou-se fundamentalmente por:",
        "alternativas": {
            "A": "uma geada severa que destruiu todas as plantações de oliveiras da bacia do Rio Jordão.",
            "B": "a expulsão forçada ou fuga aterrorizada de mais de 750 mil palestinos de suas casas ancestrais e a destruição de mais de quatrocentas aldeias árabes, transformando-os em refugiados permanentes.",
            "C": "um decreto monárquico que proibiu a realização de cerimônias de casamento civil em Damasco.",
            "D": "a obrigatoriedade de adotar o idioma russo nas transações comerciais de todas as lojas de Jerusalém.",
            "E": "o confisco voluntário de todos os barcos pesqueiros da baía de Haifa por marinheiros da França."
        },
        "gabarito": "B",
        "resolucao": "A Nakba (A Catástrofe) de 1948 representou a desestruturação da sociedade palestina: centenas de milhares de civis foram desapossados de suas terras e lares, originando a persistente questão dos refugiados palestinos."
    },
    {
        "id": "em-his-c35-q08",
        "difficulty": "baixa",
        "enunciado": "Em junho de 1967, Israel desferiu um ataque aéreo preventivo devastador contra forças egípcias, sírias e jordanianas, no conflito que ficou conhecido como a Guerra dos Seis Dias. A consequência territorial direta dessa vitória militar israelense foi:",
        "alternativas": {
            "A": "a anexação territorial definitiva de todo o território continental do Sudão e da Somália.",
            "B": "a perda de todas as bases aéreas israelenses para a marinha militar da União Soviética.",
            "C": "a conquista e o início da ocupação militar israelense da Cisjordânia, de Jerusalém Oriental, da Faixa de Gaza, das Colinas de Golã e da Península do Sinai.",
            "D": "a transferência compulsória da capital de Israel para uma ilha deserta no sul do Mar Vermelho.",
            "E": "a entrega de todas as refinarias de combustível de Haifa ao governo monárquico da Arábia Saudita."
        },
        "gabarito": "C",
        "resolucao": "Na Guerra dos Seis Dias (1967), Israel conquistou a Cisjordânia e Jerusalém Oriental (da Jordânia), Gaza e Sinai (do Egito) e Golã (da Síria), iniciando uma ocupação militar que redefiniu o conflito Israel-Palestina."
    },
    {
        "id": "em-his-c35-q09",
        "difficulty": "baixa",
        "enunciado": "Nas décadas de 1980 e 2000, a população palestina sob ocupação militar israelense na Cisjordânia e na Faixa de Gaza protagonizou levantes populares de resistência conhecidos como as Intifadas ('A Revolta das Pedras'). Essas insurreições caracterizaram-se por:",
        "alternativas": {
            "A": "o uso exclusivo de bombardeios atômicos submarinos lançados contra plataformas de petróleo em alto-mar.",
            "B": "greves de fome de oficiais britânicos que exigiam o retorno do mandato colonial à Coroa inglesa.",
            "C": "ataques de cavalaria montada medieval liderados por nobres da corte de Versalhes.",
            "D": "manifestações massivas de jovens e civis palestinos atirando pedras contra blindados e soldados armados do exército de ocupação israelense, combinando greves gerais, protestos de rua e desobediência civil.",
            "E": "um pacto de silêncio absoluto no qual todos os habitantes de Gaza abandonaram o uso de smartphones."
        },
        "gabarito": "D",
        "resolucao": "As Intifadas (a Primeira em 1987 e a Segunda em 2000) expressaram o desespero e a resistência popular de jovens civis palestinos arremessando pedras contra tanques do exército israelense para desafiar a ocupação militar."
    },
    {
        "id": "em-his-c35-q10",
        "difficulty": "baixa",
        "enunciado": "Em setembro de 1993, na Casa Branca, o líder palestino Yasser Arafat e o primeiro-ministro israelense Yitzhak Rabin selaram um histórico acordo de paz mediado pelos Estados Unidos. Trata-se dos Acordos de Oslo, que estabeleceram:",
        "alternativas": {
            "A": "a anexação pacífica de toda a península do Sinai ao território metropolitano da França.",
            "B": "a desmilitarização completa de todas as capitais do Oriente Médio sob supervisão da Cruz Vermelha.",
            "C": "a entrega imediata da gestão das águas do Rio Jordão para bancos privados de Londres.",
            "D": "a transferência de todas as famílias de Tel Aviv para fazendas no interior da Ucrânia.",
            "E": "o reconhecimento mútuo entre Israel e a OLP, somado à criação da Autoridade Nacional Palestina (ANP) para exercer autogoverno transitório em partes da Cisjordânia e Faixa de Gaza."
        },
        "gabarito": "E",
        "resolucao": "Os Acordos de Oslo (1993) geraram imensa esperança ao prever o reconhecimento recíproco e a criação da Autoridade Palestina (ANP), iniciando um processo de paz que acabou sabotado pela ascensão de extremismos e colonização."
    },
    {
        "id": "em-his-c35-q11",
        "difficulty": "baixa",
        "enunciado": "Na manhã de 11 de setembro de 2001, o território dos Estados Unidos sofreu os atentados terroristas mais mortíferos de sua história moderna. O ataque, planejado e executado pela organização terrorista Al-Qaeda de Osama bin Laden, consistiu em:",
        "alternativas": {
            "A": "sequestrar quatro aviões comerciais de passageiros e colidi-los contra as Torres Gêmeas do World Trade Center em Nova York e o Pentágono em Washington, ceifando a vida de quase três mil pessoas.",
            "B": "lançar mísseis balísticos atômicos de longo alcance a partir de submarinos ancorados no Polo Sul.",
            "C": "detonar explosivos químicos nos trilhos do metrô de Paris durante as comemorações da Tomada da Bastilha.",
            "D": "destruir a infraestrutura de telecomunicações do Japão por meio de ataques cibernéticos a usinas térmicas.",
            "E": "envenenar os reservatórios de água potável da cidade de Chicago utilizando bactérias artificiais da peste negra."
        },
        "gabarito": "A",
        "resolucao": "Os atentados de 11 de setembro de 2001 perpetrados pela Al-Qaeda contra os símbolos do poder econômico e militar norte-americano (Torres Gêmeas e Pentágono) alteraram drasticamente o rumo da geopolítica mundial no século XXI."
    },
    {
        "id": "em-his-c35-q12",
        "difficulty": "baixa",
        "enunciado": "Em resposta imediata aos atentados de 11 de setembro de 2001, a administração do presidente norte-americano George W. Bush formulou a chamada Doutrina Bush, cuja principal diretriz estratégica na esfera da segurança internacional era:",
        "alternativas": {
            "A": "a renúncia definitiva ao uso de frotas de aviação militar em todas as missões de patrulha no exterior.",
            "B": "a doutrina da 'Guerra Global ao Terror' e dos ataques preventivos unilaterais, arrogando aos EUA o direito de atacar qualquer país ou grupo suspeito de abrigar terroristas sem necessidade de autorização prévia da ONU.",
            "C": "a subordinação de todas as tropas terrestres norte-americanas ao comando de oficiais do exército da Dinamarca.",
            "D": "a concessão de asilo diplomático irrestrito a todos os líderes guerrilheiros fundamentalistas do Oriente Médio.",
            "E": "a destruição voluntária de todo o arsenal de armas convencionais do Pentágono para investir em hospitais na África."
        },
        "gabarito": "B",
        "resolucao": "A Doutrina Bush redefiniu o direito internacional ao consagrar o unilateralismo belicista: os Estados Unidos arrogaram-se o direito de deflagrar 'ataques preventivos' contra ameaças potenciais ao redor do planeta."
    },
    {
        "id": "em-his-c35-q13",
        "difficulty": "baixa",
        "enunciado": "A primeira ação bélica direta deflagrada pelos Estados Unidos e seus aliados da OTAN na esteira da 'Guerra ao Terror' ocorreu em outubro de 2001, voltada para:",
        "alternativas": {
            "A": "a invasão da península da Coreia para restabelecer monarquias budistas tradicionais.",
            "B": "a desocupação forçada das ilhas havaianas por fazendeiros cultivadores de abacaxi.",
            "C": "a invasão do Afeganistão para derrubar o regime fundamentalista do Talibã, que concedia refúgio e bases de treinamento aos líderes da Al-Qaeda.",
            "D": "o bombardeio naval contra portos mercantes da Espanha no Mar Mediterrâneo.",
            "E": "a tomada militar de minas de prata no norte do Chile por companhias privadas canadenses."
        },
        "gabarito": "C",
        "resolucao": "A invasão do Afeganistão (Operação Liberdade Duradoura, 2001) teve como objetivo declarado derrubar o governo do Talibã por abrigar Osama bin Laden e desmantelar a rede terrorista da Al-Qaeda."
    },
    {
        "id": "em-his-c35-q14",
        "difficulty": "baixa",
        "enunciado": "Em março de 2003, as forças armadas dos Estados Unidos e da Grã-Bretanha invadiram militarmente o território do Iraque, derrubando o regime de Saddam Hussein. Essa invasão foi publicamente justificada pela Casa Branca sob a alegação — posteriormente comprovada como inteiramente falsa — de que:",
        "alternativas": {
            "A": "o exército iraquiano havia invadido as fronteiras litorâneas do Canadá com navios couraçados.",
            "B": "o governo de Bagdá havia proibido a exportação de tâmaras para supermercados de Nova York.",
            "C": "o presidente Saddam Hussein planejava doar todas as suas reservas de petróleo para cooperativas de Cuba.",
            "D": "o regime iraquiano possuía estoques secretos de 'Armas de Destruição em Massa' (químicas e biológicas) prontas para uso e mantinha conexões operacionais ativas com os atentados da Al-Qaeda.",
            "E": "o Iraque pretendia extinguir o uso da moeda de ouro no comércio marítimo da Ásia Central."
        },
        "gabarito": "D",
        "resolucao": "A invasão do Iraque em 2003 ocorreu sem autorização do Conselho de Segurança da ONU e baseou-se no pretexto falso de que Bagdá possuía armas de destruição em massa, desestabilizando profundamente o Oriente Médio."
    },
    {
        "id": "em-his-c35-q15",
        "difficulty": "baixa",
        "enunciado": "No final de 2010, na cidade tunisiana de Sidi Bouzid, o jovem vendedor ambulante Mohamed Bouazizi ateou fogo ao próprio corpo em praça pública em protesto desesperado contra a opressão policial e a miséria econômica. Esse sacrifício funcionou como o estopim da:",
        "alternativas": {
            "A": "Revolução Cultural Chinesa de camponeses no interior da Manchúria.",
            "B": "Revolta dos Boxers contra embaixadas estrangeiras em Pequim.",
            "C": "Semana de Arte Moderna e das reformas sindicais de operários em São Paulo.",
            "D": "Insurreição de Praga contra a presença militar de divisões blindadas soviéticas.",
            "E": "Primavera Árabe, uma onda de revoltas populares de massas por democracia, dignidade e justiça social que varreu países do Norte da África e do Oriente Médio a partir de 2011."
        },
        "gabarito": "E",
        "resolucao": "O ato de Mohamed Bouazizi incendiou o descontentamento popular reprimido por décadas no mundo árabe, deflagrando a Primavera Árabe na Tunísia, Egito, Líbia, Iêmen, Bahrein e Síria."
    },
    {
        "id": "em-his-c35-q16",
        "difficulty": "baixa",
        "enunciado": "Durante as primeiras semanas da Primavera Árabe em 2011, a mobilização popular multitudinária nas ruas e praças públicas (com destaque para a histórica ocupação da Praça Tahrir no Cairo) alcançou vitórias políticas rápidas ao forçar a queda dos ditadores:",
        "alternativas": {
            "A": "Ben Ali (na Tunísia) e Hosni Mubarak (no Egito), que governavam seus países de forma autocrática havia décadas.",
            "B": "Charles de Gaulle (na França) e Winston Churchill (na Grã-Bretanha).",
            "C": "António de Oliveira Salazar (em Portugal) e Francisco Franco (na Espanha).",
            "D": "Fidel Castro (em Cuba) e Daniel Ortega (na Nicarágua).",
            "E": "Getúlio Vargas (no Brasil) e Juan Domingo Perón (na Argentina)."
        },
        "gabarito": "A",
        "resolucao": "Na Tunísia e no Egito, a pressão popular desarmada forçou a fuga de Ben Ali e a renúncia de Hosni Mubarak (no poder há quase 30 anos), marcando as primeiras vitórias democráticas da Primavera Árabe."
    },
    {
        "id": "em-his-c35-q17",
        "difficulty": "baixa",
        "enunciado": "A Primavera Árabe conheceu seu desfecho mais sangrento e trágico na Síria. Em março de 2011, protestos populares pacíficos de jovens exigindo liberdade e reformas foram recebidos com brutalidade pelo regime ditatorial do presidente:",
        "alternativas": {
            "A": "Muammar al-Gaddafi.",
            "B": "Bashar al-Assad.",
            "C": "Saddam Hussein.",
            "D": "Yasser Arafat.",
            "E": "Gamal Abdel Nasser."
        },
        "gabarito": "B",
        "resolucao": "O regime autocrático de Bashar al-Assad reprimiu protestos pacíficos com disparos de munição real e torturas, desencadeando a militarização da oposição e a sangrenta Guerra Civil Síria."
    },
    {
        "id": "em-his-c35-q18",
        "difficulty": "baixa",
        "enunciado": "Em meio ao vácuo de poder e ao caos violento provocado pelas guerras civis na Síria e no Iraque, uma organização extremista fundamentalista islâmica emergiu com extrema violência em 2014, proclamando um 'Califado' transfronteiriço. Trata-se de:",
        "alternativas": {
            "A": "a Irmandade Muçulmana de Alexandria.",
            "B": "o Movimento dos Países Não Alinhados de Belgrado.",
            "C": "o Estado Islâmico (Daesh ou ISIS), notabilizado por decapitações filmadas, atentados globais e perseguição genocida a minorias.",
            "D": "a Frente Sandinista de Libertação Nacional.",
            "E": "o Exército de Resistência do Senhor de Uganda."
        },
        "gabarito": "C",
        "resolucao": "O Estado Islâmico (ISIS/Daesh) aproveitou a desestruturação do Iraque e da Síria para instaurar um regime terrorista transfronteiriço, perpetrando crimes contra a humanidade e o genocídio do povo Yazidi."
    },
    {
        "id": "em-his-c35-q19",
        "difficulty": "baixa",
        "enunciado": "Segundo a Convenção das Nações Unidas sobre o Estatuto dos Refugiados de 1951, a condição jurídica de 'refugiado' aplica-se a toda pessoa que se encontra fora de seu país de nacionalidade devido a:",
        "alternativas": {
            "A": "desejos pessoais de realizar turismo em cidades históricas da Europa Ocidental.",
            "B": "viagens de negócios temporárias para compra de maquinários agrícolas e grãos.",
            "C": "transferência espontânea de residência com a finalidade de cursar pós-graduação acadêmica.",
            "D": "fundado temor de perseguição por motivos de raça, religião, nacionalidade, grupo social ou opiniões políticas, ou devido a grave e generalizada violação de direitos humanos, estando protegida pelo princípio do Non-Refoulement (proibição de devolução compulsória ao local de perigo).",
            "E": "falência comercial de pequenas cooperativas familiares de comércio de artesanato."
        },
        "gabarito": "D",
        "resolucao": "O estatuto de refugiado (Convenção de 1951) protege indivíduos forçados a fugir por fundado temor de perseguição ou violência generalizada, garantindo o direito inalienável de non-refoulement (não expulsão)."
    },
    {
        "id": "em-his-c35-q20",
        "difficulty": "baixa",
        "enunciado": "A expressão sociopolítica 'Fortaleza Europa' tem sido amplamente empregada por sociólogos e defensores dos direitos humanos para descrever:",
        "alternativas": {
            "A": "o programa de restauração arquitetônica de palácios renascentistas nas cidades da Bélgica.",
            "B": "a construção de usinas nucleares flutuantes para abastecer portos no Mar Báltico.",
            "C": "a aliança comercial que unificou a produção vinícola entre a Itália, a Espanha e a Grécia.",
            "D": "o envio de voluntários europeus desarmados para realizar missões de paz no Polo Ártico.",
            "E": "o conjunto de políticas securitárias agressivas, fechamento de fronteiras com arame farpado, vigilância por drones (agência Frontex) e acordos de terceirização adotados pela União Europeia para bloquear a entrada de requerentes de asilo e refugiados."
        },
        "gabarito": "E",
        "resolucao": "A 'Fortaleza Europa' traduz a arquitetura de militarização e fechamento de fronteiras do continente europeu contra fluxos migratórios do Sul Global, convertendo o Mediterrâneo em uma fronteira mortal."
    },

    # --- BLOCO 2: QUESTÕES MÉDIAS (Q21 a Q40) ---
    {
        "id": "em-his-c35-q21",
        "difficulty": "media",
        "enunciado": "Lançada pela liderança da República Popular da China na presidência de Xi Jinping a partir de 2013, a iniciativa global da 'Nova Rota da Seda' (Belt and Road Initiative) expressa uma nova fase na projeção de poder internacional caracterizada por:",
        "alternativas": {
            "A": "um gigantesco plano de financiamento e construção de portos, ferrovias, rodovias, oleodutos e telecomunicações conectando a Ásia, a Europa, a África e a América Latina, consolidando a influência comercial e política chinesa na governança global.",
            "B": "um tratado de desarmamento geral imediato que determinou o fechamento de todas as indústrias fabris da província de Sichuan.",
            "C": "uma aliança militar defensiva perpétua subordinada ao comando supremo da guarda real da Noruega.",
            "D": "a proibição de circulação de moedas eletrônicas e a conversão de todo o comércio asiático à troca de seda natural.",
            "E": "a transferência de todas as empresas estatais chinesas para corporações bancárias privadas de Nova York."
        },
        "gabarito": "A",
        "resolucao": "A Nova Rota da Seda chinesa constitui o maior megaprojeto de infraestrutura e diplomacia econômica da história moderna, rearticulando as rotas de comércio globais em torno do dinamismo da economia de Pequim."
    },
    {
        "id": "em-his-c35-q22",
        "difficulty": "media",
        "enunciado": "Nas famílias de refugiados palestinos dispersas por campos no Oriente Médio e na diáspora mundial, o costume tradicional de guardar e transmitir de geração em geração a pesada 'Chave da Casa de 1948' possui profundo significado simbólico e político. Esse objeto representa:",
        "alternativas": {
            "A": "uma autorização fiscal concedida por autoridades coloniais britânicas para o cultivo de cevada.",
            "B": "a certidão material inalienável do Direito de Retorno dos refugiados aos seus lares e terras de origem (consagrado na Resolução 194 da ONU), rejeitando o esquecimento histórico perante a ocupação territorial imposta.",
            "C": "um instrumento de trabalho utilizado exclusivamente por carpinteiros navais do porto de Haifa.",
            "D": "um símbolo de submissão incondicional das famílias camponesas perante decretos militares de Tel Aviv.",
            "E": "uma relíquia religiosa que proíbe qualquer tipo de diálogo pacífico com povos de outras confissões."
        },
        "gabarito": "B",
        "resolucao": "A chave palestina simboliza a memória inabalável da Nakba e o Direito de Retorno (Awda) às casas de onde milhares de famílias foram expulsas em 1948, constituindo um dos esteios da identidade nacional palestina."
    },
    {
        "id": "em-his-c35-q23",
        "difficulty": "media",
        "enunciado": "Em novembro de 1995, o processo de paz no Oriente Médio sofreu um revés traumático e decisivo com o assassinato do primeiro-ministro israelense Yitzhak Rabin após um comício pela paz em Tel Aviv. O assassino de Rabin, Yigal Amir, pertencia à extrema-direita ultranacionalista judaica e justificou o ato alegando que:",
        "alternativas": {
            "A": "o primeiro-ministro planejava transferir toda a frota aérea de Israel para embaixadas diplomáticas da Suécia.",
            "B": "o governante pretendia impor o idioma francês como língua obrigatória no parlamento do Knesset.",
            "C": "a assinatura dos Acordos de Oslo e a concessão de terras na Cisjordânia aos palestinos constituíam uma 'traição imperdoável' ao projeto sagrado da 'Grande Israel' e à soberania judaica.",
            "D": "o líder israelense havia determinado o desarmamento voluntário de todos os marinheiros da marinha mercante.",
            "E": "o primeiro-ministro havia firmado um pacto secreto de união federativa com a corte monárquica da Jordânia."
        },
        "gabarito": "C",
        "resolucao": "O assassinato de Rabin por um extremista judeu expôs a radicalização interna israelense contra as concessões territoriais de Oslo, desestabilizando gravemente o processo de paz e abrindo caminho para lideranças contrárias a concessões."
    },
    {
        "id": "em-his-c35-q24",
        "difficulty": "media",
        "enunciado": "A despeito das resoluções internacionais do Conselho de Segurança da ONU e de decisões judiciais do Tribunal Internacional de Justiça de Haia, a realidade territorial na Cisjordânia palestina ocupada foi drasticamente alterada ao longo das últimas décadas por:",
        "alternativas": {
            "A": "a construção de uma extensa rede de canais marítimos para transportar icebergues do Oceano Antártico.",
            "B": "a desocupação voluntária de todas as instalações militares israelenses e a entrega de armamentos pesados à ANP.",
            "C": "a conversão compulsória de todas as fazendas camponesas em mosteiros contemplativos de monges beneditinos.",
            "D": "a expansão contínua de assentamentos coloniais civis israelenses ilegais, entrecortados por rodovias segregadas de uso exclusivo e pelo imenso Muro de Separação em concreto armado, fragmentando a Cisjordânia em enclaves isolados.",
            "E": "a proibição de construções residenciais em todo o território entre o Rio Jordão e o Mar Mediterrâneo."
        },
        "gabarito": "D",
        "resolucao": "A proliferação de assentamentos de colonos israelenses na Cisjordânia e o Muro de Separação criaram uma fragmentação territorial e infraestrutural que inviabilizou na prática a contiguidade de um futuro Estado palestino soberano."
    },
    {
        "id": "em-his-c35-q25",
        "difficulty": "media",
        "enunciado": "A invasão e ocupação militar do Iraque pelos Estados Unidos a partir de 2003 desencadeou profundos abalos estruturais no tecido político e social do Oriente Médio. O colapso do Estado iraquiano decorreu diretamente da decisão da administração norte-americana de:",
        "alternativas": {
            "A": "entregar o controle administrativo de Bagdá aos generais da marinha mercante da Dinamarca.",
            "B": "manter intactas todas as estruturas do antigo exército e dos ministérios públicos sob supervisão da Liga Árabe.",
            "C": "impor a conversão forçada de toda a população de Mosul ao confucionismo clássico chinês.",
            "D": "proibir a extração de petróleo em todo o território nacional durante o período de cem anos fiscais.",
            "E": "promover a desbaathificação radical e a dissolução completa das Forças Armadas iraquianas, lançando centenas de milhares de homens armados e burocratas no desemprego e abrindo as comportas para a sangrenta guerra civil sectária entre sunitas e xiitas que gestou o Estado Islâmico."
        },
        "gabarito": "E",
        "resolucao": "Ao dissolver o Exército iraquiano e expurgar membros do Partido Baath, o comando norte-americano pulverizou a ordem estatal e alimentou a insurgência armada sectária que culminou no fortalecimento do Estado Islâmico (ISIS)."
    },
    {
        "id": "em-his-c35-q26",
        "difficulty": "media",
        "enunciado": "A Guerra Civil Síria (iniciada em 2011) converteu-se no mais complexo cenário de guerra por procuração internacional do século XXI. A sobrevivência militar do regime de Bashar al-Assad perante a insurgência rebelde foi viabilizada decisivamente por:",
        "alternativas": {
            "A": "a intervenção direta e maciça da aviação militar da Rússia a partir de 2015, somada ao envio de tropas terrestres do Hezbollah libanês e ao apoio financeiro e de assessoria militar do Irã.",
            "B": "um desembarque aeronaval de divisões de infantaria da marinha de guerra do Japão nas praias de Beirute.",
            "C": "a celebração de um tratado de assistência bélica incondicional firmado com a corte imperial da Espanha.",
            "D": "um acordo de desmilitarização geral assinado voluntariamente pelos comandos da OTAN e de Damasco.",
            "E": "a doação de frotas de carruagens blindadas concedida por ordens monásticas da Suíça neutra."
        },
        "gabarito": "A",
        "resolucao": "A intervenção militar russa de Vladimir Putin (com bombardeios aéreos estratégicos) e o suporte terrestre do Irã e do Hezbollah foram determinantes para conter o avanço rebelde e manter Bashar al-Assad no poder em Damasco."
    },
    {
        "id": "em-his-c35-q27",
        "difficulty": "media",
        "enunciado": "Em agosto de 2014, as milícias do Estado Islâmico perpetraram um dos episódios mais bárbaros e atrozes da história recente nas montanhas de Sinjar, no norte do Iraque. Trata-se do genocídio cometido contra o povo:",
        "alternativas": {
            "A": "Basco.",
            "B": "Yazidi (uma minoria étnico-religiosa ancestral, cujos homens foram executados em massa e cujas mulheres e crianças foram sequestradas e vendidas como escravas sexuais).",
            "C": "Catalão.",
            "D": "Sami.",
            "E": "Inuit."
        },
        "gabarito": "B",
        "resolucao": "O Estado Islâmico promoveu um massacre genocida contra a minoria Yazidi em Sinjar, assassinando milhares de homens e submetendo milhares de mulheres e meninas yazidis a um sistema brutal de escravidão sexual teocrática."
    },
    {
        "id": "em-his-c35-q28",
        "difficulty": "media",
        "enunciado": "Na madrugada de 3 de outubro de 2013, o naufrágio catastrófico de uma embarcação pesqueira de madeira superlotada com mais de quinhentos refugiados africanos a menos de um quilômetro do litoral italiano provocou mais de trezentas e sessenta mortes. Essa tragédia humanitária ocorreu nas proximidades da ilha de:",
        "alternativas": {
            "A": "Maiorca.",
            "B": "Córsega.",
            "C": "Lampedusa.",
            "D": "Creta.",
            "E": "Chipre."
        },
        "gabarito": "C",
        "resolucao": "O naufrágio de Lampedusa em 2013 tornou-se o símbolo da rota mortal do Mediterrâneo Central, expondo a tragédia de milhares de migrantes e refugiados que se afogam tentando alcançar o solo europeu."
    },
    {
        "id": "em-his-c35-q29",
        "difficulty": "media",
        "enunciado": "Em setembro de 2015, a fotografia do corpo sem vida do menino sírio-curdo Alan Kurdi, de apenas três anos de idade, encontrado em uma praia da Turquia após o naufrágio do bote inflável em que sua família tentava alcançar a Grécia, produziu enorme comoção internacional porque:",
        "alternativas": {
            "A": "comprovava que as crianças sírias eram treinadas como comandantes de aviação por ordens governamentais.",
            "B": "provocou o fechamento imediato de todos os estaleiros de barcos a vapor da Europa Ocidental.",
            "C": "motivou a renúncia espontânea de todos os generais do exército de ocupação de Damasco.",
            "D": "conferiu um rosto humano e doloroso à tragédia cotidiana de milhões de refugiados da Guerra Civil Síria, desnudando a indiferença burocrática dos governos europeus e mobilizando pressões civis de solidariedade.",
            "E": "determinou a proibição do uso de sapatos ortopédicos infantis em todo o continente asiático."
        },
        "gabarito": "D",
        "resolucao": "A imagem trágica de Alan Kurdi comoveu a opinião pública mundial, tornando-se o símbolo visceral da crise dos refugiados sírios e da negligência das nações desenvolvidas em fornecer rotas legais e seguras de refúgio."
    },
    {
        "id": "em-his-c35-q30",
        "difficulty": "media",
        "enunciado": "Em março de 2016, a União Europeia celebrou um polêmico e bilionário acordo diplomático e financeiro com o governo da Turquia presidido por Recep Tayyip Erdoğan. O objetivo principal desse pacto consistia em:",
        "alternativas": {
            "A": "adotar a língua turca como idioma oficial obrigatório nas sessões do parlamento de Bruxelas.",
            "B": "financiar a imigração de milhões de operários gregos para trabalhar nas tecelagens de Ancara.",
            "C": "transferir as reservas de ouro do Banco Central Europeu para cofres bancários em Istambul.",
            "D": "estabelecer uma aliança militar anfíbia para patrulhar as praias do Canal da Mancha.",
            "E": "conter o fluxo migratório em direção à Europa, permitindo que a Turquia interceptasse e retivesse requerentes de asilo e refugiados sírios em troca de bilhões de euros em ajuda financeira e facilitação de vistos para cidadãos turcos."
        },
        "gabarito": "E",
        "resolucao": "O Acordo UE-Turquia de 2016 consagrou a política de 'terceirização de fronteiras': a Europa repassou verbas vultosas a Ancara para estancar a rota migratória do Mar Egeu, confinando milhões de refugiados em território turco."
    },
    {
        "id": "em-his-c35-q31",
        "difficulty": "media",
        "enunciado": "A reação política e eleitoral à chegada de imigrantes e refugiados no Norte Global a partir de 2015 alimentou o fortalecimento de partidos de extrema-direita nos países ocidentais. Esses movimentos populistas disseminam amplamente a teoria conspiratória racista conhecida como:",
        "alternativas": {
            "A": "a 'Grande Substituição' (Le Grand Remplacement), segundo a qual elites liberais e globalistas estariam orquestrando deliberadamente uma invasão de populações muçulmanas e não-brancas para substituir e apagar os povos brancos e cristãos europeus.",
            "B": "a 'Doutrina Monroe Reversa', defendendo a submissão dos portos americanos à marinha chinesa.",
            "C": "o 'Plano Schlieffen Digital', que propõe o desligamento de todas as antenas de televisão aberta na França.",
            "D": "o 'Pacto dos Balcãs Elétricos', que busca restaurar o império czarista nas margens do Rio Danúbio.",
            "E": "a 'Teoria do Éter Luminífero', que defende a extinção de automóveis a combustão na Escandinávia."
        },
        "gabarito": "A",
        "resolucao": "A teoria supremacista da 'Grande Substituição' instrumentaliza o medo da alteridade, propagando falsamente que a imigração é uma invasão orquestrada para aniquilar as identidades nacionais ocidentais."
    },
    {
        "id": "em-his-c35-q32",
        "difficulty": "media",
        "enunciado": "Criada no âmbito da União Europeia para gerenciar a segurança e o controle das fronteiras externas do bloco comunitário, a agência Frontex tem sido objeto de severas investigações e denúncias de organizações internacionais de direitos humanos em razão de:",
        "alternativas": {
            "A": "distribuir passaportes comunitários gratuitos a todos os passageiros de barcos mercantes no Oceano Atlântico.",
            "B": "sua cumplicidade ativa ou omissão deliberada na prática de devoluções forçadas e ilegais de refugiados em alto-mar (conhecidas internacionalmente como 'pushbacks'), violando o princípio fundamental do Non-Refoulement.",
            "C": "financiar expedições arqueológicas submarinas em busca de tesouros de galeões espanhóis do século XVI.",
            "D": "proibir o uso de uniformes por agentes de patrulha aduaneira nas cidades fronteiriças da Alemanha.",
            "E": "doar suas frotas de helicópteros e lanchas para companhias de turismo ecológico do Mar Cáspio."
        },
        "gabarito": "B",
        "resolucao": "A Frontex tem sido repetidamente denunciada pela prática ilegal de pushbacks (rechaço violento de embarcações de refugiados no Mar Egeu e Mediterrâneo sem análise de pedidos de asilo), violando normas internacionais."
    },
    {
        "id": "em-his-c35-q33",
        "difficulty": "media",
        "enunciado": "Em sua aclamada obra Necropolítica (2018), o filósofo e teórico camaronês Achille Mbembe formula uma poderosa categoria analítica contemporânea para investigar a gestão do espaço e das populações. Mbembe define a Necropolítica como:",
        "alternativas": {
            "A": "o estudo botânico de espécies vegetais fósseis encontradas em sítios arqueológicos do norte da Europa.",
            "B": "a política fiscal de isenção de impostos sobre vendas de urnas funerárias em cidades da Suíça.",
            "C": "o poder soberano de ditar quem importa e quem não importa, quem pode viver e quem deve ser deixado para morrer, transformando territórios periféricos, zonas de fronteira e campos de refugiados em espaços de exceção e morte lenta.",
            "D": "um programa de computador desenvolvido por engenheiros da marinha russa para monitorar redes elétricas.",
            "E": "uma teoria arquitetônica que propõe a construção de cemitérios ecológicos verticais em Tóquio."
        },
        "gabarito": "C",
        "resolucao": "Achille Mbembe cunhou o conceito de Necropolítica: uma mutação da soberania onde o poder do Estado não se manifesta na proteção da vida, mas na produção deliberada da morte e de populações consideradas descartáveis."
    },
    {
        "id": "em-his-c35-q34",
        "difficulty": "media",
        "enunciado": "Em Vidas Desperdiçadas (2005) e Estranhos à Nossa Porta (2017), o sociólogo polonês Zygmunt Bauman reflete sobre a crise contemporânea dos refugiados na modernidade líquida globalizada. Bauman sustenta que os refugiados personificam:",
        "alternativas": {
            "A": "uma aristocracia de investidores transnacionais que comanda os fluxos de câmbio nas bolsas de Wall Street.",
            "B": "comissões de burocratas enviadas por embaixadas diplomáticas para inspecionar fazendas de trigo.",
            "C": "um grupo esportivo dedicado à prática de saltos ornamentais em canais marítimos fluviais.",
            "D": "o lixo humano e os 'danos colaterais' inevitáveis da globalização econômica excludente, despertando o pânico existencial das classes médias ocidentais porque corporificam a precariedade e a vulnerabilidade que todos temem sofrer.",
            "E": "uma corporação militar secreta financiada pela marinha britânica para restaurar monarquias absolutistas."
        },
        "gabarito": "D",
        "resolucao": "Bauman explica que os refugiados assustam os cidadãos dos países ricos porque trazem para a sua porta a materialização concreta da fragilidade da condição humana: mostram como a vida pode perder tudo de uma hora para outra."
    },
    {
        "id": "em-his-c35-q35",
        "difficulty": "media",
        "enunciado": "No clássico ensaio A Questão Palestina (1979), o intelectual e crítico cultural Edward Said analisa as raízes da persistência do conflito no Oriente Médio, denunciando que a grande imprensa ocidental e as narrativas oficiais dominantes promoveram:",
        "alternativas": {
            "A": "uma exaltação irrestrita e diária da sabedoria dos generais da marinha mercante de Damasco.",
            "B": "a conversão compulsória de todos os leitores de jornais franceses à prática de ritos budistas tibetanos.",
            "C": "um boicote sistemático à publicação de livros e enciclopédias que contivessem mapas da Europa Central.",
            "D": "a proibição absoluta de imprimir poemas em língua árabe em gráficas de Nova York.",
            "E": "o apagamento da memória e da identidade dos palestinos, retratados frequentemente como 'refugiados invisíveis' ou 'terroristas bárbaros', sonegando-lhes a condição de sujeitos humanos legítimos possuidores de direitos históricos."
        },
        "gabarito": "E",
        "resolucao": "Edward Said denunciou a invisibilização sistemática do povo palestino na cultura ocidental: a perda de sua terra foi acompanhada pela privação de sua voz e de sua humanidade na narrativa geopolítica dominante."
    },
    {
        "id": "em-his-c35-q36",
        "difficulty": "media",
        "enunciado": "A devastadora Guerra Civil do Iêmen (iniciada em 2014) desencadeou uma das piores crises humanitárias e de fome crônica do planeta, segundo relatórios da ONU. Esse conflito configurou-se como uma sangrenta guerra por procuração regional entre:",
        "alternativas": {
            "A": "os rebeldes Houthis (de orientação xiita, apoiados pelo Irã) contra o governo iemenita sustentado por uma violenta coalizão militar liderada pela Arábia Saudita e apoiada por potências ocidentais.",
            "B": "a marinha militar da Argentina contra esquadrilhas de bombardeiros da Suécia.",
            "C": "tribos nômades pastoris do deserto contra companhias de pesca artesanal da Dinamarca.",
            "D": "comissões de astrônomos do Chile contra fazendeiros de milho do interior da Polônia.",
            "E": "sindicatos operários têxteis da Bélgica contra corporações mineradoras de carvão de Genebra."
        },
        "gabarito": "A",
        "resolucao": "A Guerra do Iêmen espelha a rivalidade geopolítica e religiosa entre o Irã (apoiando os rebeldes Houthis) e a Arábia Saudita (liderando bombardeios com apoio ocidental), impondo fome extrema e cólera a milhões de civis."
    },
    {
        "id": "em-his-c35-q37",
        "difficulty": "media",
        "enunciado": "Em março de 2011, sob a invocação da doutrina da 'Responsabilidade de Proteger' (R2P), forças aéreas da OTAN lideradas pela França, Grã-Bretanha e EUA lançaram bombardeios maciços contra a Líbia, culminando no linchamento do ditador Muammar al-Gaddafi. O desfecho geopolítico dessa intervenção consistiu em:",
        "alternativas": {
            "A": "a consolidação imediata de uma democracia parlamentar estável e próspera em todo o norte da África.",
            "B": "o colapso das instituições estatais líbias, a fragmentação do território em milícias armadas tribais rivais, o ressurgimento de mercados abertos de escravos africanos e a transformação do país na maior rota de tráfico humano para a Europa.",
            "C": "a entrega de todas as refinarias de petróleo líbias para cooperativas agrícolas de camponeses da Noruega.",
            "D": "a extinção completa de qualquer rota marítima de travessia migratória no Mar Mediterrâneo.",
            "E": "a unificação territorial pacífica entre a Líbia e o império monárquico da Espanha."
        },
        "gabarito": "B",
        "resolucao": "A queda de Gaddafi em 2011 destruiu o Estado líbio, mergulhando o país na anarquia de milícias armadas, tráfico de armas e mercadorias humanas, transformando a Líbia no epicentro da tragédia dos refugiados no Mediterrâneo."
    },
    {
        "id": "em-his-c35-q38",
        "difficulty": "media",
        "enunciado": "Nas análises contemporâneas sobre fluxos migratórios forçados no século XXI, sociólogos e climatologistas chamam a atenção para o crescimento exponencial dos chamados 'refugiados climáticos'. Essa nova categoria de deslocamento humano decorre de:",
        "alternativas": {
            "A": "quedas repentinas de meteoros gigantescos que congelam cidades industriais da Alemanha.",
            "B": "um aumento temporário da umidade relativa do ar em parques florestais da Escócia.",
            "C": "impactos extremos do aquecimento global antropogênico (secas severas e prolongadas no Sahel africano, avanço da desertificação, elevação do nível dos mares que submerge ilhas do Pacífico e tempestades tropicais recorrentes), destruindo as condições de sobrevivência material.",
            "D": "ordens emitidas por tribunais civis de Genebra proibindo o uso de aparelhos de ar-condicionado em residências particulares.",
            "E": "uma recusa voluntária de camponeses em colher frutas durante as estações de outono no hemisfério sul."
        },
        "gabarito": "C",
        "resolucao": "A emergência climática global já expulsa milhões de pessoas de suas terras de origem devido à quebra de safras, escassez hídrica extrema e aumento do nível dos oceanos, desafiando as definições tradicionais de refúgio da ONU."
    },
    {
        "id": "em-his-c35-q39",
        "difficulty": "media",
        "enunciado": "A reconfiguração geopolítica do leste europeu nas últimas três décadas colocou em choque direto a Federação Russa de Vladimir Putin e as potências ocidentais agrupadas na OTAN. A principal raiz estrutural de tensão geopolítica entre Moscou e o Ocidente residiu em:",
        "alternativas": {
            "A": "uma disputa aduaneira sobre o comércio de artesanato de madeira entre cidades litorâneas da Dinamarca.",
            "B": "a imposição de taxas fiscais proibitivas sobre a exportação de queijos suíços para os portos da Crimeia.",
            "C": "um pacto de cavalaria assinado por duques medievais da Baviera para desmatar a floresta da Romênia.",
            "D": "a expansão progressiva da OTAN em direção ao Leste Europeu absorvendo antigas repúblicas soviéticas e ex-membros do Pacto de Varsóvia, interpretada pelo Kremlin como uma quebra de promessas de segurança e uma ameaça existencial ao seu espaço estratégico, culminando nas invasões da Crimeia (2014) e da Ucrânia (2022).",
            "E": "a conversão compulsória de todas as indústrias bélicas de Moscou ao uso exclusivo de motores a vapor em 1999."
        },
        "gabarito": "D",
        "resolucao": "O avanço da OTAN rumo às fronteiras da Rússia e a recusa de Moscou em aceitar a Ucrânia na esfera militar ocidental formam o núcleo estrutural do confronto geopolítico que explodiu na invasão russa da Ucrânia."
    },
    {
        "id": "em-his-c35-q40",
        "difficulty": "media",
        "enunciado": "O fortalecimento e a expansão institucional do grupo dos BRICS (originado por Brasil, Rússia, Índia, China e África do Sul) expressam as demandas das grandes nações emergentes do Sul Global por uma reconfiguração da governança planetária. Essa atuação manifesta-se prioritariamente por meio de:",
        "alternativas": {
            "A": "a exigência de restauração do padrão monetário baseado na prata colonial espanhola e o fechamento do Canal de Suez.",
            "B": "a criação de uma guarda militar global desarmada gerida por diplomatas da corte do Vaticano.",
            "C": "a proibição de transações comerciais entre países com sistemas jurídicos de tradição romana.",
            "D": "a transferência de todas as sedes de tribunais de direitos humanos para ilhas desertas no Mar Ártico.",
            "E": "a criação do Novo Banco de Desenvolvimento (NBD), a busca pela desdolarização gradual do comércio internacional mediante o uso de moedas locais e a cobrança por reformas democratizantes no Fundo Monetário Internacional e no Conselho de Segurança da ONU."
        },
        "gabarito": "E",
        "resolucao": "Os BRICS buscam construir uma arquitetura financeira e diplomática multilateral menos dependente do dólar e das instituições de Bretton Woods, dando voz e representatividade ao Sul Global na ordem multipolar."
    },

    # --- BLOCO 3: QUESTÕES AVANÇADAS (Q41 a Q60) ---
    {
        "id": "em-his-c35-q41",
        "difficulty": "alta",
        "enunciado": "Analise a célebre formulação de Francis Fukuyama em O Fim da História e o Último Homem (1992):\n\n'O que podemos estar testemunhando não é apenas o fim da Guerra Fria, mas o fim da história como tal: isto é, o ponto final da evolução ideológica da humanidade e a universalização da democracia liberal ocidental como a forma final de governo humano. Isso não significa que não haverá mais eventos nos jornais, mas que as grandes questões estruturais sobre o modelo de organização política e econômica estão essencialmente resolvidas.'\n(FUKUYAMA, Francis. O Fim da História e o Último Homem, 1992. Adaptado).\n\nCom base na leitura crítica contemporânea das relações internacionais, assinale a alternativa que desmistifica a tese de Fukuyama:",
        "alternativas": {
            "A": "A tese de Fukuyama revelou-se um triunfalismo ideológico prematuro, desmentido pela ascensão de regimes autoritários de capitalismo de Estado (como a China), a emergência do fundamentalismo religioso, o recrudescimento de nacionalismos xenófobos e as sucessivas crises estruturais do capitalismo globalizado.",
            "B": "A tese de Fukuyama confirmou-se plenamente em todos os países do mundo, consolidando democracias parlamentares perfeitas e a total ausência de disputas econômicas no século XXI.",
            "C": "O autor demonstrou com precisão cirúrgica que todas as nações da África adotariam a monarquia absolutista como modelo final de civilização.",
            "D": "A proposição de Fukuyama apoiava-se na tese do colapso inevitável da democracia americana em virtude de ataques da marinha britânica.",
            "E": "O cientista político comprovou que a história encerrou-se em razão da proibição universal da circulação de jornais impressos."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão da conjuntura pós-1989 em que Fukuyama elaborou sua tese (o triunfalismo liberal com o colapso soviético).\n- **Etapa 2:** Análise das refutações históricas: o século XXI desmentiu a universalização unilinear da democracia liberal; a China provou o sucesso de um capitalismo de Estado sob regime de partido único, e o mundo assistiu à multiplicação de guerras, terrorismo e crises democráticas.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A sintetiza com precisão historiográfica o anacronismo e as falhas estruturais do postulado de Fukuyama."
    },
    {
        "id": "em-his-c35-q42",
        "difficulty": "alta",
        "enunciado": "Leia atentamente o fragmento teórico do pensador Achille Mbembe em Necropolítica (2018):\n\n'A soberania consiste na capacidade de ditar quem pode viver e quem deve morrer. A expressão máxima da soberania reside no poder de fabricar mundos de morte, campos de concentração a céu aberto onde populações inteiras são submetidas a condições de vida que lhes conferem o status de mortos-vivos. A ocupação colonial contemporânea na Palestina ilustra perfeitamente essa dinâmica: nela, o espaço, as estradas elevadas, os muros e os postos de controle militar operam como tecnologias de asfixia territorial, confinamento e gestão calculada da destruição humana.'\n(MBEMBE, Achille. Necropolítica, 2018. Adaptado).\n\nA partir do pensamento de Mbembe, é correto inferir que a Necropolítica:",
        "alternativas": {
            "A": "constitui um conjunto de medidas pacíficas de preservação florestal e plantio de hortas comunitárias em áreas desérticas.",
            "B": "opera como uma racionalidade política moderna na qual o poder do Estado e a tecnologia bélica são instrumentalizados para gerir o território, subordinar a vida à morte e desumanizar populações subalternizadas e refugiadas em zonas de exceção permanente.",
            "C": "fundamenta-se na concessão voluntária de cidadania e direitos plenos de voto a todas as minorias étnicas em territórios ocupados.",
            "D": "consiste em um programa médico de distribuição gratuita de vacinas para pastores nômades do norte da África.",
            "E": "restringe-se a rituais de sepultamento dinásticos praticados exclusivamente por imperadores medievais do Extremo Oriente."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do referencial teórico de Achille Mbembe e de sua releitura do conceito foucaultiano de biopoder.\n- **Etapa 2:** Exame da tese da necropolítica: nas ocupações coloniais e nas fronteiras contemporâneas, o poder não visa proteger ou disciplinar a vida, mas produzir sistematicamente espaços de morte lenta, confinamento e descarte de vidas humanas consideradas sem valor.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B traduz rigorosamente os postulados mbembianos sobre a governança da morte e das populações sobrantes."
    },
    {
        "id": "em-his-c35-q43",
        "difficulty": "alta",
        "enunciado": "Em sua obra Estranhos à Nossa Porta (2017), o sociólogo Zygmunt Bauman investiga as raízes do pânico moral desencadeado na Europa diante da chegada de centenas de milhares de refugiados oriundos do Oriente Médio e da África. Bauman argumenta que:",
        "alternativas": {
            "A": "os refugiados são acolhidos com entusiasmo universal por todas as classes sociais porque trazem consigo grandes reservas de diamantes industriais.",
            "B": "o medo e a hostilidade contra os refugiados derivam de preconceitos ancestrais religiosos que não guardam qualquer relação com a economia de mercado.",
            "C": "os requerentes de asilo personificam aos olhos das populações ocidentais a terrível e incontrolável precariedade gerada pelas forças cegas da globalização, tornando-se bodes expiatórios convenientes sobre os quais governantes canalizam as ansiedades, o medo do desemprego e o ressentimento social.",
            "D": "a crise migratória foi inteiramente fabricada por cooperativas sindicais de artesãos têxteis da Dinamarca para reduzir os salários industriais.",
            "E": "os países do hemisfério norte aboliram totalmente o uso de passaportes e fronteiras nacionais para cumprir mandamentos da caridade laica."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Contextualização da análise sociológica de Zygmunt Bauman no auge da crise de refugiados de 2015–2016 na Europa.\n- **Etapa 2:** Identificação dos mecanismos psíquicos e políticos: o refugiado atua como um espelho incômodo das incertezas da modernidade líquida; incapazes de controlar as corporações transnacionais, governos e populações descarregam sua angústia sobre os mais vulneráveis através de barreiras e xenofobia.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com fidelidade o cerne da interpretação baumaniana sobre a fabricação do bode expiatório contemporâneo."
    },
    {
        "id": "em-his-c35-q44",
        "difficulty": "alta",
        "enunciado": "Em O Império Americano: Hegemonia ou Sobrevivência (2004), o linguista e pensador norte-americano Noam Chomsky desenvolve uma crítica contundente à conduta externa dos Estados Unidos após os atentados de 11 de setembro de 2001. Chomsky sustenta que a invasão do Iraque em 2003 caracterizou-se por:",
        "alternativas": {
            "A": "uma operação estritamente humanitária e desinteressada que respeitou todas as convenções de Genebra e as deliberações unânimes do Conselho de Segurança da ONU.",
            "B": "uma tentativa desesperada da marinha dos EUA de proteger poços de petróleo que haviam sido doados ao governo monárquico da Suécia.",
            "C": "uma rebelião popular de camponeses iraquianos que exigiam a incorporação do país como estado federativo dos Estados Unidos.",
            "D": "um ato flagrante de agressão militar unilateral e ilegal, motivado pelo desejo geopolítico imperial de controlar as fabulosas reservas petrolíferas do Oriente Médio, estabelecer bases militares permanentes na região e consolidar uma ordem internacional na qual as regras jurídicas universais não se aplicam a Washington.",
            "E": "uma manobra militar concebida exclusivamente para capturar obras de arte babilônicas destinadas a museus de Paris."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da crítica de Noam Chomsky ao imperialismo norte-americano no pós-Guerra Fria.\n- **Etapa 2:** Exame dos fundamentos da invasão do Iraque: Chomsky demonstra que a guerra de 2003 violou o direito internacional (Carta da ONU) e visou consolidar a supremacia dominante dos EUA sobre os nós energéticos mundiais sob a justificativa falaciosa da 'guerra preventiva'.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D sintetiza os elementos da contundente análise estrutural apresentada na obra de Chomsky."
    },
    {
        "id": "em-his-c35-q45",
        "difficulty": "alta",
        "enunciado": "Em sua obra seminal A Limpeza Étnica da Palestina (2006), o historiador israelense Ilan Pappé investiga a documentação militar e os planos operacionais concebidos pelas lideranças sionistas durante a guerra de 1948 (com foco no célebre 'Plano Dalet'). Pappé sustenta a tese de que a Nakba palestina:",
        "alternativas": {
            "A": "constituiu um evento imprevisto e espontâneo gerado exclusivamente pelo pânico meteorológico de tempestades de areia no deserto.",
            "B": "decorreu de apelos voluntários feitos por generais britânicos que pediram a todas as famílias árabes que passassem férias na Jordânia.",
            "C": "foi um conflito puramente comercial no qual os camponeses venderam suas terras espontaneamente a bancos alemães em troca de marcos.",
            "D": "encerrou-se sem a destruição de qualquer residência ou expulsão de civis graças à atuação neutra da Cruz Vermelha.",
            "E": "configurou uma deliberada e sistemática operação de limpeza étnica planejada e executada pelo comando militar sionista (David Ben-Gurion e o alto comando da Haganah), visando despopulacionar aldeias e cidades árabes para garantir uma maioria demográfica e territorial judaica inconteste no recém-criado Estado de Israel."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre a produção dos 'Novos Historiadores' israelenses a partir da abertura dos arquivos militares da guerra de 1948.\n- **Etapa 2:** Análise da tese de Ilan Pappé sobre o Plano Dalet: a expulsão dos palestinos e a demolição calculada de mais de 400 aldeias não foram acidentes colaterais, mas uma política de engenharia demográfica premeditada para viabilizar um Estado judeu homogêneo.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E expõe com fidelidade metodológica a tese da limpeza étnica documentada na obra de Ilan Pappé."
    },
    {
        "id": "em-his-c35-q46",
        "difficulty": "alta",
        "enunciado": "Em A Questão Palestina (1979), o intelectual Edward Said articula a crítica cultural à historiografia política para demonstrar que o drama do povo palestino apresenta uma dolorosa singularidade existencial. Segundo Said, essa singularidade reside no fato de que:",
        "alternativas": {
            "A": "os palestinos tornaram-se as 'vítimas das vítimas': foram desapossados de suas terras ancestrais por um povo que havia acabado de sofrer a mais aterradora perseguição genocida da história europeia (o Holocausto nazista), fazendo com que a denúncia de sua opressão fosse silenciada e interditada moralmente no Ocidente por medo de acusações de antissemitismo.",
            "B": "o povo palestino recusou-se a aprender qualquer idioma estrangeiro para proteger a pureza de suas canções nômades.",
            "C": "os habitantes de Gaza possuíam os maiores arsenais nucleares do planeta e ameaçavam destruir portos da marinha espanhola.",
            "D": "as aldeias árabes foram demolidas voluntariamente por seus próprios moradores para construir ferrovias circulares no deserto.",
            "E": "a Palestina mantinha alianças de comércio marítimo exclusivo com piratas que navegavam no Mar do Caribe."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da perspectiva ético-política de Edward Said sobre o desenraizamento palestino pós-1948.\n- **Etapa 2:** Identificação do paradoxo trágico: os palestinos foram compelidos a pagar com sua terra o preço de uma monstruosidade histórica (o Holocausto) cometida por europeus cristãos na Europa, gerando um impasse moral onde a crítica à colonização é frequentemente bloqueada pela má consciência ocidental.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A formula perfeitamente a tese de Said sobre as 'vítimas das vítimas' no cenário palestino."
    },
    {
        "id": "em-his-c35-q47",
        "difficulty": "alta",
        "enunciado": "O historiador britânico Eric Hobsbawm, em Globalização, Democracia e Terrorismo (2007), analisa os limites estruturais da hegemonia norte-americana após a invasão do Iraque. Hobsbawm conclui que:",
        "alternativas": {
            "A": "os Estados Unidos haviam unificado todas as nações do planeta em um império parlamentar estável e perpétuo governado a partir de Washington.",
            "B": "o império norte-americano do século XXI sofria de uma ilusão de onipotência perigosa: embora dispusesse de uma superioridade militar convencional incomparável, carecia de recursos econômicos, políticos e de legitimidade moral suficientes para impor sua vontade e reconstruir sociedades devastadas, acelerando a perda de sua liderança e fomentando a desordem global.",
            "C": "a marinha dos EUA transferiu todas as suas divisões terrestres para o controle exclusivo do parlamento da Dinamarca.",
            "D": "o terrorismo internacional havia sido extinto em definitivo logo após os primeiros bombardeios aéreos no Afeganistão.",
            "E": "a economia mundial deixara de utilizar o petróleo para abastecer navios em virtude da invenção de motores solares manuais."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Exame do diagnóstico histórico de Eric Hobsbawm sobre a política imperial dos EUA pós-11 de setembro.\n- **Etapa 2:** Análise da assimetria do poder militar: canhões e bombas de precisão conseguem derrubar regimes, mas são impotentes para criar estabilidade política duradoura ou conter dinâmicas sociais complexas, expondo o colapso da 'Pax Americana'.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B sintetiza com maestria as conclusões de Hobsbawm sobre os limites práticos do poder unilateral dos EUA."
    },
    {
        "id": "em-his-c35-q48",
        "difficulty": "alta",
        "enunciado": "No âmbito do Direito Internacional Humanitário, a expansão de assentamentos civis israelenses na Cisjordânia e em Jerusalém Oriental viola expressamente o Artigo 49 da Quarta Convenção de Genebra de 1949. O dispositivo proíbe terminantemente que:",
        "alternativas": {
            "A": "embarcações de pesca transitem por águas territoriais durante tempestades tropicais.",
            "B": "soldados feridos recebam atendimento médico em hospitais geridos pela Cruz Vermelha.",
            "C": "uma potência militar ocupante transfira ou deporte parcelas de sua própria população civil para os territórios que se encontram sob sua ocupação militar, consagrando essa conduta como crime de guerra.",
            "D": "nações soberanas exportem cereais agrícolas para cooperativas rurais de países vizinhos.",
            "E": "cidades costeiras utilizem postes de iluminação pública com lâmpadas incandescentes."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação das normas jurídicas internacionais que regulam territórios sob ocupação militar bélica estrangeira.\n- **Etapa 2:** Análise do Artigo 49 da IV Convenção de Genebra: a norma visa impedir que a potência ocupante altere a composição demográfica de uma terra ocupada pela força; a transferência de centenas de milhares de colonos israelenses para a Cisjordânia constitui uma violação direta desse preceito.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com precisão técnica o dispositivo legal internacional infringido pelos assentamentos."
    },
    {
        "id": "em-his-c35-q49",
        "difficulty": "alta",
        "enunciado": "A arquitetura jurídica e institucional montada nos Estados Unidos no contexto da 'Guerra Global ao Terror' produziu severas distorções no Estado de Direito democrático, tanto interna quanto internacionalmente. Entre essas distorções estruturais sobressaem:",
        "alternativas": {
            "A": "o fechamento de todas as bolsas de valores de Nova York para proteger fazendas agrícolas de trigo.",
            "B": "a obrigação de todos os cidadãos norte-americanos aprenderem o idioma árabe em escolas primárias comunitárias.",
            "C": "a renúncia imediata de todos os juízes da Suprema Corte para priorizar assembleias de oficiais da marinha sueca.",
            "D": "a aprovação do Patriot Act (autorizando vigilância em massa, quebra de sigilo e detenções sem mandato) e a criação de prisões secretas da CIA (black sites) e do campo de detenção de Guantánamo em Cuba, onde prisioneiros foram mantidos sem julgamento formal e submetidos a 'técnicas aprimoradas de interrogatório' (tortura física e psicológica).",
            "E": "a dissolução definitiva do Pentágono e a entrega das armas convencionais a comissões municipais de paz."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Exame dos desdobramentos securitários da Doutrina Bush no plano dos direitos humanos e das liberdades civis.\n- **Etapa 2:** Identificação dos mecanismos de exceção: o Patriot Act reduziu garantias constitucionais internas nos EUA, enquanto prisões extraterritoriais como Guantánamo e Abu Ghraib institucionalizaram o confinamento indefinido e a tortura em flagrante desrespeito às convenções internacionais.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D contempla as mutações institucionais e abusos jurídicos deflagrados pela Guerra ao Terror."
    },
    {
        "id": "em-his-c35-q50",
        "difficulty": "alta",
        "enunciado": "A política de contenção migratória executada pela União Europeia no Mar Mediterrâneo tem sido qualificada por organizações humanitárias como uma prática de 'terceirização e exportação da morte'. Essa conduta materializa-se concretamente por meio de:",
        "alternativas": {
            "A": "doações trilionárias em ouro concedidas a universidades africanas para formar engenheiros florestais.",
            "B": "instalação de faróis de iluminação solar ao longo de todas as praias do norte da Tunísia.",
            "C": "concessão de passagens aéreas gratuitas e habitação social imediata a todos os migrantes em solo europeu.",
            "D": "acordos de cooperação e treinamento militar concedidos a guardas florestais da Suíça neutra.",
            "E": "financiamento e entrega de barcos e equipamentos a milícias armadas costeiras da Líbia e da Tunísia para que interceptem botes precários em alto-mar e reconduzam forçadamente os refugiados a campos de detenção clandestinos marcados por torturas, extorsões e trabalhos forçados, contornando a responsabilidade jurídica direta dos Estados europeus."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre os mecanismos de gestão de fronteiras da União Europeia com Estados periféricos da bacia do Mediterrâneo.\n- **Etapa 2:** Análise da terceirização do controle: ao pagar milícias líbias e forças costeiras tunisianas para interceptar pessoas antes que toquem o solo da UE, os governos europeus evitam a aplicação das normas de asilo, sabendo que os capturados são devolvidos a centros de detenção desumanos na África.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E denuncia com rigor factual a engenharia política e moral da terceirização de fronteiras."
    },
    {
        "id": "em-his-c35-q51",
        "difficulty": "alta",
        "enunciado": "A iniciativa transcontinental da Nova Rota da Seda chinesa (Belt and Road Initiative) não se limita a investimentos materiais em infraestrutura; ela redefine a geopolítica global do século XXI ao propor:",
        "alternativas": {
            "A": "um modelo de cooperação e dependência baseado na 'diplomacia de infraestrutura', criando alternativas financeiras às condicionalidades liberais e aos ajustes fiscais rígidos tradicionalmente exigidos pelo FMI e Banco Mundial, consolidando a liderança comercial e geopolítica da China sobre corredores estratégicos euroasiáticos e do Sul Global.",
            "B": "a imposição da língua mandarim como idioma único em todas as repartições públicas do continente americano.",
            "C": "o cancelamento imediato de todas as dívidas financeiras de bancos da União Europeia perante corporações da Inglaterra.",
            "D": "a desmilitarização permanente de todas as frotas de navios comerciais que operam no Estreito de Malaca.",
            "E": "a conversão compulsória de todas as fábricas têxteis da África ao uso de rodas de tear manuais medievais."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da estratégia macroeconômica e geopolítica da China sob o governo de Xi Jinping.\n- **Etapa 2:** Identificação dos impactos estruturais: a Nova Rota da Seda oferece financiamento para portos (Pireu, Hambantota) e malhas ferroviárias sem exigir reformas de desregulamentação ocidentais, ampliando a influência sinocêntrica na governança global e construindo uma rede de comércio transcontinental alternativa.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A resume as dimensões de infraestrutura, poder financeiro e governança alternativa da BRI chinesa."
    },
    {
        "id": "em-his-c35-q52",
        "difficulty": "alta",
        "enunciado": "O desenrolar da sangrenta Guerra Civil Síria (2011 em diante) operou como um gigantesco laboratório de novas tecnologias e táticas operacionais bélicas assimétricas no século XXI. Entre essas inovações destacou-se:",
        "alternativas": {
            "A": "o uso exclusivo de catapultas de cerco construídas com madeira de carvalho nos bairros históricos de Alepo.",
            "B": "o emprego massivo de drones de combate e reconhecimento aéreo não tripulados, operações cibernéticas, barris de explosivos incendiários lançados indiscriminadamente de helicópteros pelo regime contra bairros residenciais civis e o emprego criminoso de armas químicas (gás sarin e cloro em Ghouta e Khan Sheikhoun).",
            "C": "a mobilização compulsória de ordens religiosas budistas para combater guerrilhas na fronteira com a Turquia.",
            "D": "a rendição pacífica de todas as milícias armadas diante de comissões de embaixadores da Liga das Nações.",
            "E": "o banimento internacional definitivo do uso de fuzis automáticos e a adoção de espadas de ferro fundido."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre as características materiais e o emprego da violência contra populações civis na Guerra da Síria.\n- **Etapa 2:** Documentação dos crimes de guerra: o uso de bombas de barril pelo regime de Assad, os ataques comprovados com agentes químicos neurotóxicos (gás sarin) sobre subúrbios civis e a guerra tecnológica de drones transformaram a Síria em um cenário de destruição total e impunidade internacional.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B retrata com fidelidade as táticas devastadoras e armas ilegais documentadas por investigações internacionais."
    },
    {
        "id": "em-his-c35-q53",
        "difficulty": "alta",
        "enunciado": "A trajetória da Primavera Árabe no Egito (2011–2013) é emblemática das enormes contradições enfrentadas pelos processos de transição democrática no mundo árabe. Essa trajetória desenrolou-se através de:",
        "alternativas": {
            "A": "uma incorporação pacífica do território egípcio ao reino monárquico da Arábia Saudita sem eleições legislativas.",
            "B": "a desmilitarização voluntária de todo o exército nacional e a destruição de todas as suas frotas de tanques blindados.",
            "C": "a derrubada popular da ditadura de Hosni Mubarak em 2011, seguida pela realização de eleições democráticas livres que elegeram Mohamed Morsi (da Irmandade Muçulmana) e, em julho de 2013, um novo golpe de Estado militar liderado pelo general Abdel Fattah al-Sisi que restaurou uma ditadura autoritária ainda mais repressiva com apoio de setores das elites e de potências externas.",
            "D": "a conversão compulsória de toda a população do Cairo ao catolicismo espanhol por decreto ministerial.",
            "E": "a entrega de todas as cidades turísticas do Rio Nilo a corporações bancárias privadas de Genebra."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do ciclo político egípcio entre a Revolução da Praça Tahrir em 2011 e a consolidação do regime do general al-Sisi em 2013–2014.\n- **Etapa 2:** Exame da dialética revolução/contrarrevolução: a vitória eleitoral do conservadorismo islâmico de Morsi gerou protestos sociais massivos que o exército aproveitou para deflagrar um golpe de Estado, reprimindo brutalmente opositores (massacre da Praça Rabaa) e sepultando as esperanças democráticas da Primavera Árabe.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com rigor histórico os encadeamentos que fecharam o ciclo revolucionário egípcio."
    },
    {
        "id": "em-his-c35-q54",
        "difficulty": "alta",
        "enunciado": "Em agosto de 2017, mais de setecentos mil membros da minoria muçulmana Rohingya foram forçados a fugir de suas aldeias no estado de Rakhine (em Mianmar/Birmânia) para o vizinho Bangladesh após uma brutal ofensiva das forças armadas birmanesas (Tatmadaw). O caso foi levado ao Tribunal Internacional de Justiça em Haia sob a acusação de:",
        "alternativas": {
            "A": "disputas fiscais sobre o cultivo comunitário de arroz de terras baixas.",
            "B": "prática de pesca clandestina de camarões em águas territoriais do Mar da China Meridional.",
            "C": "recusa em pagar taxas alfandegárias de circulação a companhias de navegação da Holanda.",
            "D": "crime de genocídio e limpeza étnica, caracterizados pela queima sistemática de centenas de aldeias rohingyas, assassinatos sumários em massa, estupros coletivos e privação intencional de cidadania e direitos humanos fundamentais contra uma minoria histórica desprotegida.",
            "E": "tentativa de restaurar dinastias imperiais chinesas em templos funerários budistas."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre a crise humanitária da população Rohingya em Mianmar em 2017.\n- **Etapa 2:** Análise das denúncias internacionais: a operação militar birmanesa utilizou táticas de terra arrasada com o objetivo manifesto de expulsar a população rohingya para Bangladesh; o relatório da Missão de Apuração da ONU classificou os atos como limpeza étnica com intenção genocida.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D sintetiza os elementos jurídicos e factuais do genocídio rohingya em Mianmar."
    },
    {
        "id": "em-his-c35-q55",
        "difficulty": "alta",
        "enunciado": "A governança financeira e econômica planetária tem sido desafiada pelas crescentes iniciativas de desdolarização do comércio exterior encabeçadas por países dos BRICS e outras potências emergentes. Esse movimento geopolítico fundamenta-se na busca de:",
        "alternativas": {
            "A": "extinguir totalmente as moedas soberanas nacionais para adotar certificados de crédito agrícola em sal marinho.",
            "B": "subordinar todos os bancos centrais do planeta à supervisão de oficiais da guarda costeira da Dinamarca.",
            "C": "proibir a realização de transações bancárias eletrônicas para priorizar carruagens postais de cartas de crédito.",
            "D": "entregar o controle dos sistemas de pagamentos internacionais à corte monárquica do principado de Mônaco.",
            "E": "reduzir a dependência estratégica em relação ao dólar e ao sistema de mensageria SWIFT controlado pelo Ocidente — historicamente utilizados pelos EUA como armas de sanções financeiras unilaterais e bloqueios econômicos —, fomentando o comércio em moedas locais e fortalecendo mecanismos de financiamento multilaterais autônomos."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão das razões que impulsionam o debate sobre a desdolarização no século XXI.\n- **Etapa 2:** Identificação dos fatores críticos: a instrumentalização do dólar como arma geopolítica (congelamento de reservas russas em 2022, sanções a Irã e Venezuela) levou potências emergentes a liquidar comércios em yuans, rúpias e rublos para resguardar sua autonomia frente a embargos da Casa Branca.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume com exatidão a motivação geopolítica de blindagem e diversificação monetária do Sul Global."
    },
    {
        "id": "em-his-c35-q56",
        "difficulty": "alta",
        "enunciado": "A gestão das fronteiras e das rotas migratórias nas Américas, com foco na fronteira sul dos Estados Unidos com o México, tem se caracterizado por uma severa militarização física e tecnológica. Ao analisar as consequências dessa política fronteiriça securitária, a sociologia contemporânea destaca que:",
        "alternativas": {
            "A": "a construção de muros de aço, a vigilância por sensores térmicos e drones e as deportações em massa não interromperam os fluxos de migrantes forçados a fugir da miséria e da violência de cartéis na América Central, mas canalizaram as travessias para rotas desérticas extremamente perigosas e mortíferas, fortalecendo a dependência e os lucros de redes criminosas transnacionais de contrabando humano (os 'coiotes').",
            "B": "o fechamento das fronteiras norte-americanas erradicou completamente a pobreza no continente latino-americano em menos de dois anos.",
            "C": "as patrulhas de fronteira dos EUA foram dissolvidas por determinação de tribunais municipais de Genebra.",
            "D": "a população mexicana recusou-se a consumir produtos industriais norte-americanos em virtude de proibições religiosas.",
            "E": "todos os imigrantes latino-americanos receberam propriedades agrícolas no Alasca com direito a salários em ouro."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise crítica das políticas securitárias na fronteira México-EUA ao longo das últimas décadas.\n- **Etapa 2:** Identificação do paradoxo securitário: muros e patrulhas militarizadas não extinguem os fatores de expulsão (violência, miséria, crise climática); apenas empurram famílias vulneráveis para áreas desérticas hostis onde milhares morrem de desidratação, alimentando o cartel de coiotes.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A expõe com rigor sociológico o impacto perverso e ineficaz da militarização fronteiriça."
    },
    {
        "id": "em-his-c35-q57",
        "difficulty": "alta",
        "enunciado": "Assinados em 2020 sob a mediação da administração de Donald Trump nos Estados Unidos, os 'Acordos de Abraham' formalizaram a normalização das relações diplomáticas entre Israel e nações árabes como os Emirados Árabes Unidos, Bahrein, Marrocos e Sudão. A crítica de analistas internacionais a esses acordos enfatiza que eles:",
        "alternativas": {
            "A": "garantiram a criação imediata e soberana do Estado palestino com capital em Jerusalém Oriental.",
            "B": "ignoram deliberadamente e marginalizaram a resolução do núcleo central do conflito no Oriente Médio — a questão da autodeterminação e do fim da ocupação da Palestina —, buscando integrar Israel regionalmente e isolar o Irã sem exigir qualquer concessão substantiva em favor dos direitos do povo palestino.",
            "C": "provocaram a renúncia compulsória de todos os líderes políticos da marinha francesa no Mediterrâneo.",
            "D": "determinaram o cancelamento imediato de todas as exportações de petróleo do Golfo Pérsico para os EUA.",
            "E": "estabeleceram que todas as decisões jurídicas do Oriente Médio seriam tomadas pela corte real da Dinamarca."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão do escopo diplomático dos Acordos de Abraham (2020) no Oriente Médio.\n- **Etapa 2:** Análise de sua limitação estrutural: os acordos abandonaram a premissa tradicional da Iniciativa de Paz Árabe de 2002 (paz em troca de terras palestinas), normalizando laços econômicos e de inteligência com monarquias do Golfo enquanto a ocupação militar na Cisjordânia e em Gaza continuava a aprofundar-se.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B articula com clareza o diagnóstico crítico sobre o bypass da causa palestina nos acordos."
    },
    {
        "id": "em-his-c35-q58",
        "difficulty": "alta",
        "enunciado": "Relatórios internacionais detalhados publicados por respeitadas organizações mundiais de direitos humanos (como a Anistia Internacional e a Human Rights Watch) em 2021 e 2022 passaram a qualificar o regime legal e territorial imposto pelo Estado de Israel sobre as populações palestinas como crime de 'Apartheid'. A fundamentação jurídica dessa qualificação baseia-se em:",
        "alternativas": {
            "A": "uma disputa tributária sobre a importação de queijos finos da bacia fluvial do Rio Reno.",
            "B": "a imposição da língua sueca nas repartições consulares de todas as cidades da Jordânia.",
            "C": "a existência de um sistema institucionalizado e sistemático de dominação e opressão de um grupo racial/nacional sobre outro em todo o território controlado por Israel (incluindo cidadãos de Israel, Cisjordânia e Gaza), caracterizado por leis de nacionalidade segregadoras, fragmentação geográfica deliberada, tribunais militares diferenciados e confisco de terras ancestrais.",
            "D": "um decreto papal que declarava as florestas de pinheiros propriedade exclusiva de monges beneditinos.",
            "E": "uma decisão da corte de Haia que proibia a navegação de veleiros civis na baía de Acaba."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação da categoria jurídica internacional de Apartheid (definida no Estatuto de Roma do Tribunal Penal Internacional).\n- **Etapa 2:** Análise dos relatórios da Anistia Internacional e Human Rights Watch: o crime de Apartheid não é restrito à África do Sul histórica; caracteriza-se pela fragmentação jurídica e espacial que concede cidadania plena e privilégios a colonos judeus e submete palestinos sob a mesma autoridade a leis marciais e confinamento.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com rigor terminológico e conceitual as bases da tipificação jurídica de Apartheid."
    },
    {
        "id": "em-his-c35-q59",
        "difficulty": "alta",
        "enunciado": "Ao analisar o papel das tecnologias digitais e das redes sociais nos movimentos de contestação social do século XXI (desde a Primavera Árabe de 2011 até protestos contemporâneos), teóricos da comunicação e cientistas políticos apontam para uma transição do 'ciberotimismo ingênuo' para a constatação de novos perigos autoritários. Essa reavaliação decorre de:",
        "alternativas": {
            "A": "todas as redes de computadores do mundo terem sido desativadas por mandamento laico da ONU.",
            "B": "o uso de celulares ter sido banido de todas as cidades do continente europeu e da Ásia Central.",
            "C": "a constatação de que as ferramentas digitais foram substituídas inteiramente por pombos-correios manuais.",
            "D": "compreender que, embora as redes facilitem a convocação rápida de protestos e quebrem censuras tradicionais, elas mostraram-se vulneráveis à vigilância biométrica estatal em massa, ao rastreamento policial de ativistas, à propagação de desinformação algorítmica e à manipulação de pânicos morais por forças autoritárias para desarticular movimentos cívicos.",
            "E": "uma ordem judicial que proibiu o uso de eletricidade em repartições jornalísticas públicas de Nova York."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Evolução da teoria sociopolítica sobre ativismo digital e governança da internet entre 2011 e os dias atuais.\n- **Etapa 2:** Análise da dialética tecnológica: o otimismo das redes como ferramentas libertadoras na Praça Tahrir colidiu com a capacidade de regimes autoritários de monitorar cidadãos, fechar acessos à rede e disseminar desinformação massiva para esvaziar a esfera pública cívica.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D sintetiza de modo impecável a ambivalência crítica contemporânea das tecnologias digitais."
    },
    {
        "id": "em-his-c35-q60",
        "difficulty": "alta",
        "enunciado": "O balanço histórico macroestrutural das primeiras décadas do século XXI revela que a 'Nova Ordem Mundial' delineou-se como um período de profunda instabilidade e transição sistêmica. Assinale a alternativa que sintetiza com precisão essas transformações globais:",
        "alternativas": {
            "A": "A restauração de monarquias absolutistas de direito divino em todas as capitais do planeta e a total extinção da democracia representativa.",
            "B": "A consolidação de um governo planetário harmonioso e pacífico sediado em Genebra que aboliu todas as fronteiras nacionais e forças armadas.",
            "C": "O isolamento autárquico completo de todos os continentes do mundo e o retorno universal à economia feudal de subsistência.",
            "D": "A descentralização das decisões de política externa internacional para cooperativas de pescadores artesanais no Polo Ártico.",
            "E": "O ocaso da supremacia unipolar dos Estados Unidos e a emergência de uma complexa multipolaridade assimétrica (disputa EUA-China, ascensão dos BRICS), entrecruzada pelo ressurgimento de guerras territoriais violentas, a tragédia contínua do desapossamento no Oriente Médio e a emergência da maior crise humanitária de refugiados da história moderna, desafiando a civilização a repensar a ética da hospitalidade e os limites das fronteiras nacionais perante a crise ecológica e social planetária."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Balanço conclusivo das grandes tendências geopolíticas, territoriais e humanas da contemporaneidade.\n- **Etapa 2:** Avaliação das variáveis convergentes: o esgotamento do triunfalismo unipolar de 1991 deu lugar a uma multipolaridade tensa; os conflitos persistentes no Oriente Médio e as mais de cem milhões de pessoas deslocadas por guerras e emergência climática recolocam as fronteiras e a dignidade humana no centro dos dilemas históricos do século XXI.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E articula de forma magistral e panorâmica as grandes linhas estruturais que definem o nosso tempo presente."
    }
]

def check_gab_distribution(qs):
    counts = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    prev = None
    streak = 1
    max_streak = 1
    for i, q in enumerate(qs):
        g = q["gabarito"]
        counts[g] += 1
        if g == prev:
            streak += 1
            if streak > max_streak:
                max_streak = streak
        else:
            streak = 1
        prev = g
    print(f"Gabarito distribution: {counts}, Max streak: {max_streak}")
    assert counts == {"A": 12, "B": 12, "C": 12, "D": 12, "E": 12}, f"Contagem incorreta: {counts}"
    assert max_streak == 1, f"Streak excedido: {max_streak}"

def generate_markdown(qs):
    lines = []
    lines.append("---")
    lines.append('série: "Ensino Médio"')
    lines.append('disciplina: "História"')
    lines.append('objeto_de_conhecimento: "A Geopolítica Pós-Queda do Muro de Berlim e Fim da URSS (1991): Da Bipolaridade para a Supremacia Unipolar dos EUA e a Posterior Multipolaridade (Ascensão da China, União Europeia e os BRICS); As Raízes Históricas do Conflito Israel-Palestina (Criação de Israel em 1947, As Guerras Árabe-Israelenses, A Ocupação e os Acordos Fracassados); A Invasão do Iraque (2003) e a \'Guerra ao Terror\'; A Primavera Árabe (2011) e a Tragédia da Guerra Civil na Síria; As Grandes Rotas Migratórias Contemporâneas: Deslocamentos Forçados, Xenofobia, Muros nas Fronteiras e a Crise Global Humanitária de Refugiados."')
    lines.append('ebook_fonte: "em-his-c35-nova-ordem-mundial-oriente-medio-crise-global-refugiados.md"')
    lines.append('habilidades: "EM13CHS102, EM13CHS201, EM13CHS204, EM13CHS206, EM13CHS603"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: A Nova Ordem Mundial, Conflitos no Oriente Médio e a Crise Global dos Refugiados")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS102", "EM13CHS201", "EM13CHS204", "EM13CHS206", "EM13CHS603"]
    slug_objeto = "nova-ordem-mundial-oriente-medio-crise-global-refugiados"
    
    # Nível Básico
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")
    for i in range(20):
        q = qs[i]
        q_num = i + 1
        hab = habs[i % len(habs)]
        lines.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {q_num}")
        lines.append("")
        lines.append(q["enunciado"])
        lines.append("")
        for key in ["A", "B", "C", "D", "E"]:
            lines.append(f"{key.lower()}) {q['alternativas'][key]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito'].lower()}")
        lines.append("")
        lines.append(f"**Resolução:** {q['resolucao']}")
        lines.append("")
        
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i in range(20, 40):
        q = qs[i]
        q_num = i + 1
        hab = habs[i % len(habs)]
        lines.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {q_num}")
        lines.append("")
        lines.append(q["enunciado"])
        lines.append("")
        for key in ["A", "B", "C", "D", "E"]:
            lines.append(f"{key.lower()}) {q['alternativas'][key]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito'].lower()}")
        lines.append("")
        lines.append(f"**Resolução:** {q['resolucao']}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i in range(40, 60):
        q = qs[i]
        q_num = i + 1
        hab = habs[i % len(habs)]
        lines.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {q_num}")
        lines.append("")
        lines.append(q["enunciado"])
        lines.append("")
        for key in ["A", "B", "C", "D", "E"]:
            lines.append(f"{key.lower()}) {q['alternativas'][key]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito'].lower()}")
        lines.append("")
        resol = q["resolucao"]
        if "##### Resolução Detalhada:" in resol:
            resol = resol.replace("##### Resolução Detalhada:", "**Resolução Detalhada:**")
        elif not resol.startswith("**Resolução Detalhada:**"):
            resol = "**Resolução Detalhada:**\n" + resol
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- BAUMAN, Zygmunt. *Estranhos à Nossa Porta*. Rio de Janeiro: Zahar, 2017.")
    lines.append("- BAUMAN, Zygmunt. *Vidas Desperdiçadas*. Rio de Janeiro: Jorge Zahar, 2005.")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- CHOMSKY, Noam. *O Império Americano: Hegemonia ou Sobrevivência*. Rio de Janeiro: Record, 2004.")
    lines.append("- FUKUYAMA, Francis. *O Fim da História e o Último Homem*. Rio de Janeiro: Rocco, 1992.")
    lines.append("- HOBSBAWM, Eric J. *Globalização, Democracia e Terrorismo*. São Paulo: Companhia das Letras, 2007.")
    lines.append("- MBEMBE, Achille. *Necropolítica*. São Paulo: n-1 edições, 2018.")
    lines.append("- PAPPÉ, Ilan. *A Limpeza Étnica da Palestina*. São Paulo: Sundermann, 2016.")
    lines.append("- SAID, Edward W. *A Questão Palestina*. São Paulo: Editora Unesp, 2012.")

    return "\n".join(lines)

def main():
    check_gab_distribution(questions)
    md_content = generate_markdown(questions)
    
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c35.md"
    dest_path = r"content/medio/volume-unico/historia/eixo-3-territorio-fronteiras/cap-35-nova-ordem-mundial-oriente-medio-crise-global-refugiados/ebooks/em-his-c35-nova-ordem-mundial-oriente-medio-crise-global-refugiados-exercicios.md"

    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Rascunho gravado em: {draft_path}")

    # Checagem de hífens com maiúsculas
    hyphen_upper = set(re.findall(r'\b([A-ZÁÉÍÓÚ][a-z]+-[A-ZÁÉÍÓÚ][a-z]+)\b', md_content))
    print(f"Atenção: Palavras com hífen e maiúsculas encontradas: {hyphen_upper}")

    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print("Executando validador oficial...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:\n" + res.stdout)
    if res.stderr:
        print("STDERR:\n" + res.stderr)
    
    if res.returncode == 0:
        print("Sucesso absoluto! Capítulo 35 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {res.returncode}). Verifique os erros acima.")

if __name__ == "__main__":
    main()

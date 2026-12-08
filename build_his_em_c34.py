# -*- coding: utf-8 -*-
"""
Script de automação para construção e validação da lista de exercícios de História - EM:
Capítulo 34: A Descolonização Afro-Asiática: Conferência de Bandung, Não Alinhamento e Guerras de Libertação
"""

import os
import re
import subprocess

questions = [
    # --- BLOCO 1: QUESTÕES BÁSICAS (Q01 a Q20) ---
    {
        "id": "em-his-c34-q01",
        "difficulty": "baixa",
        "enunciado": "Nas três décadas posteriores ao encerramento da Segunda Guerra Mundial (1945–1975), os impérios coloniais europeus na África e na Ásia ruíram rapidamente. Entre os fatores estruturais determinantes desse processo de descolonização, destaca-se:",
        "alternativas": {
            "A": "o esgotamento econômico e militar das metrópoles europeias devastadas pela guerra, aliado à consagração do Princípio da Autodeterminação dos Povos no Artigo 1º da Carta da ONU.",
            "B": "a imposição militar da marinha japonesa que ocupou permanentemente todos os portos das capitais do norte da África.",
            "C": "um decreto papal que declarou todas as colônias ultramarinas propriedades perpétuas da corte do Vaticano.",
            "D": "a assinatura de um pacto entre as nações colonizadoras para doar todas as suas terras tropicais a companhias mineradoras suíças.",
            "E": "a recusa unânime e voluntária de todos os povos asiáticos e africanos em consumir manufaturas importadas da Europa."
        },
        "gabarito": "A",
        "resolucao": "A derrocada dos impérios coloniais derivou da debilidade financeira e bélica das metrópoles europeias após 1945, somada à deslegitimação internacional do colonialismo pela Carta da ONU e à pressão das lutas anticoloniais."
    },
    {
        "id": "em-his-c34-q02",
        "difficulty": "baixa",
        "enunciado": "A participação de centenas de milhares de combatentes africanos e asiáticos nas frentes de batalha da Segunda Guerra Mundial produziu profundos reflexos políticos em suas sociedades natais. Esse impacto decorreu principalmente do fato de que:",
        "alternativas": {
            "A": "os soldados recrutados receberam terras agrícolas gratuitas na Normandia francesa e recusaram-se a retornar aos seus países de origem.",
            "B": "a experiência de combater o nazi-fascismo racista e presenciar a vulnerabilidade militar das potências colonizadoras desmistificou o mito da superioridade europeia e fortaleceu a consciência nacional anticolonial.",
            "C": "todos os veteranos indígenas foram nomeados governadores-gerais das províncias metropolitanas por decreto britânico.",
            "D": "o alto comando militar alemão financiou cooperativas de carruagens em todas as cidades costeiras da Índia.",
            "E": "os combatentes coloniais adotaram o idioma sueco como língua oficial obrigatória para comunicações militares na Ásia."
        },
        "gabarito": "B",
        "resolucao": "Lutar na Segunda Guerra desfez a ilusão da invencibilidade europeia: veteranos que haviam arriscado suas vidas contra o fascismo recusaram-se a continuar submetidos à opressão colonial em suas terras natais."
    },
    {
        "id": "em-his-c34-q03",
        "difficulty": "baixa",
        "enunciado": "Realizada em abril de 1955 na Indonésia, a Conferência de Bandung reuniu representantes de vinte e nove nações recém-independentes da Ásia e da África. Essa histórica conferência destacou-se por:",
        "alternativas": {
            "A": "formalizar um tratado de subordinação voluntária das nações asiáticas à marinha de guerra dos Estados Unidos.",
            "B": "declarar que a colonização europeia havia sido inteiramente benéfica para a unificação religiosa do continente africano.",
            "C": "condenar de maneira veemente todas as formas de colonialismo e discriminação racial, proclamando a emergência política do 'Terceiro Mundo' e a defesa da cooperação mútua entre os povos do Sul Global.",
            "D": "assinar um acordo monetário fixando o rublo soviético como moeda exclusiva para o comércio de especiarias no Oceano Índico.",
            "E": "exigir o fechamento das fronteiras marítimas da Índia contra a navegação de embarcações civis de qualquer nação."
        },
        "gabarito": "C",
        "resolucao": "A Conferência de Bandung (1955) foi o divisor de águas anticolonial, condenando o imperialismo e o racismo e afirmando o protagonismo político do Terceiro Mundo contra a lógica polarizadora da Guerra Fria."
    },
    {
        "id": "em-his-c34-q04",
        "difficulty": "baixa",
        "enunciado": "Fundado oficialmente na Conferência de Belgrado em 1961 sob a liderança de Josip Broz Tito, Jawaharlal Nehru, Gamal Abdel Nasser e Kwame Nkrumah, o Movimento dos Países Não Alinhados propunha como princípio basilar:",
        "alternativas": {
            "A": "a integração militar imediata e compulsória de todas as repúblicas africanas às divisões terrestres da OTAN.",
            "B": "a criação de uma monarquia parlamentar unificada para governar conjuntamente a Europa Oriental e a Ásia Central.",
            "C": "a entrega de todas as refinarias de petróleo do Oriente Médio ao controle de bancos de investimento de Londres.",
            "D": "a recusa ao alinhamento militar compulsório tanto com o bloco capitalista liderado pelos EUA quanto com o bloco socialista liderado pela URSS, defendendo a autonomia política e o desenvolvimento soberano.",
            "E": "a proibição de qualquer relação comercial pacífica entre nações com regimes políticos republicanos."
        },
        "gabarito": "D",
        "resolucao": "O Não Alinhamento proclamou a recusa em converter os países recém-emancipados em peões no tabuleiro nuclear entre Washington e Moscou, buscando uma política externa independente e o desarmamento mundial."
    },
    {
        "id": "em-his-c34-q05",
        "difficulty": "baixa",
        "enunciado": "No processo de libertação do subcontinente indiano perante o império colonial britânico, a liderança de Mahatma Gandhi notabilizou-se pela formulação e aplicação dos princípios da Satyagraha e da Ahimsa. Esses princípios traduziam-se na prática política como:",
        "alternativas": {
            "A": "a formação de esquadrões de bombardeiros aéreos clandestinos financiados por corporações mercantis de Calcutá.",
            "B": "o uso generalizado de ataques de guerrilha armada contra postos de infantaria do exército metropolitano britânico.",
            "C": "a celebração de duelos medievais de esgrima entre oficiais coloniais e príncipes hindus nas praças centrais de Déli.",
            "D": "a renúncia a quaisquer reivindicações de independência territorial em troca da concessão de passaportes britânicos às elites locais.",
            "E": "a resistência baseada na 'força da verdade' através da não violência ativa e da desobediência civil em massa contra leis coloniais consideradas injustas."
        },
        "gabarito": "E",
        "resolucao": "Gandhi transformou a Satyagraha (força da verdade/alma) e a Ahimsa (não violência ativa) em instrumentos de luta de massas, mobilizando o boicote, greves e desobediência pacífica contra o poder imperial inglês."
    },
    {
        "id": "em-his-c34-q06",
        "difficulty": "baixa",
        "enunciado": "Um dos episódios mais célebres e impactantes de desobediência civil pacífica conduzidos por Mahatma Gandhi contra a dominação colonial britânica na Índia ocorreu na primavera de 1930 e ficou conhecido como:",
        "alternativas": {
            "A": "a Marcha do Sal, na qual Gandhi e milhares de seguidores caminharam centenas de quilômetros até o Mar Arábico para recolher sal marinho natural e quebrar o monopólio tributário imperial britânico.",
            "B": "a Tomada da Bastilha de Bombaim, que libertou prisioneiros políticos por meio de cercos militares terrestres.",
            "C": "a Revolta das Especiarias de Goa, na qual camponeses atearam fogo a depósitos de pimenta e noz-moscada.",
            "D": "o Cerco dos Elefantes de Jaipur, operação de cavalaria destinada a expulsar diplomatas de embaixadas estrangeiras.",
            "E": "a Batalha das Sedas de Madras, conflito comercial motivado pela falsificação de tecidos industriais franceses."
        },
        "gabarito": "A",
        "resolucao": "A Marcha do Sal (1930) desafiou a lei colonial britânica que proibia os indianos de colher o sal de suas próprias praias, transformando um ato simples de desobediência pacífica em um símbolo mundial de emancipação."
    },
    {
        "id": "em-his-c34-q07",
        "difficulty": "baixa",
        "enunciado": "Durante as campanhas de não cooperação econômica promovidas por Mahatma Gandhi na Índia, a utilização diária da charkha (a tradicional roda de tear manual de fiar madeira) assumiu um poderoso significado simbólico e político, representando:",
        "alternativas": {
            "A": "um instrumento de tortura utilizado por comandos imperiais ingleses contra operários tecelões de Calcutá.",
            "B": "a defesa da autossuficiência econômica e do boicote aos tecidos industriais britânicos, incentivando os indianos a produzirem suas próprias roupas de algodão cru (khadi).",
            "C": "uma arma mecânica de longo alcance capaz de disparar projéteis de ferro contra canhoneiras coloniais no Rio Ganges.",
            "D": "um símbolo de submissão incondicional dos camponeses indianos perante os decretos fiscais da rainha Vitória.",
            "E": "uma ferramenta de uso exclusivo de sacerdotes brâmanes destinada à impressão de moedas de prata imperiais."
        },
        "gabarito": "B",
        "resolucao": "A roca de fiar (charkha) converteu-se no ícone da resistência gandhiana: fiar o próprio tecido significava romper a dependência das tecelagens britânicas de Manchester e resgatar a dignidade da produção camponesa nativa."
    },
    {
        "id": "em-his-c34-q08",
        "difficulty": "baixa",
        "enunciado": "A conquista da independência da Índia em agosto de 1947 foi acompanhada por uma tragédia humanitária e demográfica decorrente da 'Partição da Índia'. Esse processo consistiu em:",
        "alternativas": {
            "A": "dividir todo o subcontinente indiano em pequenas províncias agrícolas administradas por diplomatas de Portugal.",
            "B": "transferir compulsory toda a população budista da Índia para as montanhas geladas do norte do Tibete.",
            "C": "dividir a antiga colônia britânica em dois Estados independentes antagônicos — a República da Índia (de maioria hindu) e o Paquistão (de maioria muçulmana) —, deflagrando migrações forçadas de milhões de pessoas e violentos confrontos sectários.",
            "D": "unificar politicamente toda a Índia com o governo monárquico do Nepal sob uma mesma constituição imperial.",
            "E": "anexar as cidades portuárias de Déli e Bombaim ao território comercial dos Países Baixos."
        },
        "gabarito": "C",
        "resolucao": "A Partição de 1947 cindiu o território colonial em Índia (hindu) e Paquistão (muçulmano), provocando migrações caóticas de quinze milhões de refugiados e massacres intercomunitários que deixaram centenas de milhares de mortos."
    },
    {
        "id": "em-his-c34-q09",
        "difficulty": "baixa",
        "enunciado": "Diferentemente de outras possessões coloniais africanas, a Argélia ocupava um lugar singular na estrutura política e imaginária da França. A recusa terminante do governo francês em abrir mão da Argélia decorria do fato de que:",
        "alternativas": {
            "A": "o território argelino havia sido comprado em leilão público de mercadores alemães após a Primeira Guerra Mundial.",
            "B": "a Argélia era governada por uma ordem religiosa de cavaleiros templários vinculados à catedral de Paris.",
            "C": "toda a população nativa da Argélia havia renunciado voluntariamente à fé islâmica para adotar o luteranismo.",
            "D": "o Estado francês considerava a Argélia não como uma colônia ultramarina comum, mas como três departamentos soberanos integrantes do próprio território nacional da França, abrigando mais de um milhão de colonos europeus (os Pieds-Noirs).",
            "E": "a marinha francesa mantinha todas as suas reservas de ouro monetário depositadas em cavernas do Saara argelino."
        },
        "gabarito": "D",
        "resolucao": "A Argélia fora integrada legalmente ao território metropolitano francês como departamentos da República e abrigava uma numerosa população de colonos europeus (Pieds-Noirs) que controlavam as melhores terras e a economia."
    },
    {
        "id": "em-his-c34-q10",
        "difficulty": "baixa",
        "enunciado": "A eclosão da sangrenta Guerra da Argélia deu-se em novembro de 1954, quando militantes anticoloniais organizados na Frente de Libertação Nacional (FLN) deflagraram atentados e ataques contra instalações coloniais francesas. O objetivo central e irrenunciável da FLN era:",
        "alternativas": {
            "A": "a obtenção de subsídios fiscais para importar vinhos de cooperativas vinícolas do sul da Itália.",
            "B": "a restauração do império colonial otomano sob tutela de governadores turcos sediados em Istambul.",
            "C": "a concessão de cargos executivos no Ministério da Fazenda de Paris a chefes tribais berberes.",
            "D": "a entrega de todas as cidades litorâneas argelinas para a marinha militar dos Estados Unidos.",
            "E": "a conquista incondicional da independência política e da soberania nacional da Argélia por meio da luta armada revolucionária."
        },
        "gabarito": "E",
        "resolucao": "A FLN iniciou em 1954 uma guerra de libertação nacional popular e intransigente, sustentando que apenas a via armada arrancaria a soberania argelina contra o colonialismo de povoamento francês."
    },
    {
        "id": "em-his-c34-q11",
        "difficulty": "baixa",
        "enunciado": "Durante a épica e dramática Batalha de Argel em 1957, o confronto entre as forças de ocupação francesas e os combatentes da FLN atingiu o coração urbano da capital. Nesse episódio, a atuação de mulheres argelinas militantes (como Djamila Bouhired) destacou-se por:",
        "alternativas": {
            "A": "adotar roupas e penteados ocidentais modernos para cruzar postos militares coloniais sem levantar suspeitas e transportar bombas para atentados na zona europeia.",
            "B": "construir navios a vapor artesanais para resgatar soldados feridos nos manguezais do Rio Sena.",
            "C": "redigir cartas pastorais em latim clássico dirigidas aos embaixadores da Liga das Nações em Roma.",
            "D": "organizar torneios recreativos de xadrez para entreter paraquedistas da Legião Estrangeira nos quartéis.",
            "E": "recusar qualquer ação contra o poder colonial e transferir suas famílias para mosteiros budistas da China."
        },
        "gabarito": "A",
        "resolucao": "Jovens mulheres da FLN retiravam o véu islâmico e vestiam roupas europeias elegantes para burlar as barreiras militares da Casbah e detonar explosivos em cafés e postos coloniais no centro europeu de Argel."
    },
    {
        "id": "em-his-c34-q12",
        "difficulty": "baixa",
        "enunciado": "Para reprimir a insurreição popular e a guerrilha urbana da FLN durante a Guerra da Argélia, o alto comando do exército francês chefiado pelo general Jacques Massu recorreu a métodos repressivos brutais, incluindo:",
        "alternativas": {
            "A": "a desmilitarização imediata de todas as bases navais e a soltura incondicional de prisioneiros.",
            "B": "o emprego sistemático da tortura física e psicológica (choques elétricos, afogamentos e estupros) contra militantes e civis argelinos suspeitos de colaboração com a resistência.",
            "C": "a concessão de cidadania e aposentadorias de alto valor em francos a todos os camponeses árabes.",
            "D": "o envio de professores primários de Genebra para alfabetizar gratuitamente crianças na floresta.",
            "E": "a distribuição pública de medalhas de honra militar concedidas a todos os membros da FLN."
        },
        "gabarito": "B",
        "resolucao": "A institucionalização da tortura pelo exército francês (especialmente pela 10ª Divisão Paraquedista) durante a Batalha de Argel chocou o mundo e abalou profundamente a autoridade moral e democrática da França."
    },
    {
        "id": "em-his-c34-q13",
        "difficulty": "baixa",
        "enunciado": "O desgaste insustentável da Guerra da Argélia provocou a queda da Quarta República na França e a convocação do general Charles de Gaulle de volta ao poder em 1958. A independência formal da Argélia foi finalmente reconhecida em 1962 com a assinatura dos:",
        "alternativas": {
            "A": "Tratados de Westfália.",
            "B": "Pactos de Varsóvia.",
            "C": "Acordos de Évian.",
            "D": "Acordos de Camp David.",
            "E": "Protocolos de Genebra."
        },
        "gabarito": "C",
        "resolucao": "Os Acordos de Évian (março de 1962), negociados pelo governo de Charles de Gaulle com a FLN, reconheceram o direito soberano da Argélia à independência após quase oito anos de guerra devastadora."
    },
    {
        "id": "em-his-c34-q14",
        "difficulty": "baixa",
        "enunciado": "Entre as potências colonizadoras europeias, a ditadura fascista do Estado Novo em Portugal (liderada por António de Oliveira Salazar) destacou-se por sua intransigência radical em relação à África. A justificativa oficial salazarista para recusar a independência das colônias baseava-se em:",
        "alternativas": {
            "A": "sustentar que a marinha de guerra portuguesa desarmara todas as suas tropas e operava sob a tutela da Cruz Vermelha.",
            "B": "declarar que Portugal pertencia ao bloco comunista soviético e devia proteger as jazidas minerais de Moscou.",
            "C": "afirmar que as terras africanas haviam sido doadas formalmente pelo imperador da China aos navegadores medievais.",
            "D": "classificar todas as colônias como 'Províncias Ultramarinas' juridicamente integradas e inalienáveis da nação portuguesa pluricontinental, amparada pela ideologia do 'Luso-Tropicalismo'.",
            "E": "adotar uma constituição socialista que previa a entrega de todas as empresas estatais a sindicatos operários de Luanda."
        },
        "gabarito": "D",
        "resolucao": "O regime salazarista rejeitou qualquer via pacífica de descolonização, sustentando a ficção jurídica de que Angola, Moçambique e Guiné eram 'Províncias Ultramarinas' de um Portugal 'uno e indivisível'."
    },
    {
        "id": "em-his-c34-q15",
        "difficulty": "baixa",
        "enunciado": "Na luta armada de libertação nacional da Guiné-Bissau e de Cabo Verde contra o domínio colonial português, o movimento revolucionário PAIGC foi fundado e liderado por uma das mentes políticas mais brilhantes da África contemporânea. Trata-se do líder anticolonial:",
        "alternativas": {
            "A": "Nelson Mandela.",
            "B": "Jomo Kenyatta.",
            "C": "Léopold Sédar Senghor.",
            "D": "Patrice Lumumba.",
            "E": "Amílcar Cabral."
        },
        "gabarito": "E",
        "resolucao": "Amílcar Cabral, engenheiro agrônomo e teórico revolucionário, liderou o PAIGC, construindo zonas libertadas nas matas da Guiné-Bissau com escolas e postos de saúde, tornando-se uma referência teórica do pensamento anticolonial."
    },
    {
        "id": "em-his-c34-q16",
        "difficulty": "baixa",
        "enunciado": "A guerra de independência de Angola (1961–1975) contra as tropas coloniais portuguesas caracterizou-se pela rivalidade interna e ideológica entre três movimentos nacionalistas armados concorrentes. Esses movimentos eram denominados:",
        "alternativas": {
            "A": "MPLA (orientação marxista), FNLA (apoiada pelo Zaire e EUA) e UNITA (liderada por Jonas Savimbi).",
            "B": "Frente de Libertação Nacional, Vietcongue e Partido do Congresso.",
            "C": "Mau-Mau, Congresso Nacional Africano e Irmandade Muçulmana.",
            "D": "Hamas, Brigadas Vermelhas e guerrilhas camponesas.",
            "E": "Exército Zapatista, Sandinistas e Tupamaros."
        },
        "gabarito": "A",
        "resolucao": "Em Angola, a luta anticolonial fraturou-se entre o MPLA (apoiado pela URSS e Cuba), a FNLA e a UNITA (apoiada pelos EUA e pela África do Sul do Apartheid), desdobrando-se após a independência em uma sangrenta guerra civil."
    },
    {
        "id": "em-his-c34-q17",
        "difficulty": "baixa",
        "enunciado": "Em Moçambique, a luta armada revolucionária contra o exército colonial português iniciou-se em setembro de 1964 sob a coordenação de uma frente guerrilheira que assumiu o poder estatal após a independência em 1975. Essa organização denominava-se:",
        "alternativas": {
            "A": "RENAMO.",
            "B": "FRELIMO (Frente de Libertação de Moçambique).",
            "C": "PAIGC.",
            "D": "SWAPO.",
            "E": "ANC."
        },
        "gabarito": "B",
        "resolucao": "A FRELIMO, fundada sob liderança de Eduardo Mondlane e continuada por Samora Machel, conduziu a guerra de guerrilhas no norte de Moçambique até a capitulação do colonialismo português."
    },
    {
        "id": "em-his-c34-q18",
        "difficulty": "baixa",
        "enunciado": "A insustentabilidade material e humana da Guerra Colonial travada pelo regime salazarista em três frentes na África (Angola, Moçambique e Guiné) culminou na insurreição dos jovens capitães do exército em Lisboa em 25 de abril de 1974. Esse movimento histórico denominou-se:",
        "alternativas": {
            "A": "Semana de Arte Moderna.",
            "B": "Revolta da Chibata.",
            "C": "Revolução dos Cravos.",
            "D": "Insurreição de Praga.",
            "E": "Jornadas de Maio de 1968."
        },
        "gabarito": "C",
        "resolucao": "A Revolução dos Cravos (1974), conduzida pelo Movimento das Forças Armadas (MFA), derrubou a ditadura fascista em Portugal e permitiu o encerramento imediato da Guerra Colonial e a independência das nações africanas em 1975."
    },
    {
        "id": "em-his-c34-q19",
        "difficulty": "baixa",
        "enunciado": "Um dos legados estruturais mais trágicos e destrutivos deixados pelo colonialismo europeu no continente africano reside na chamada 'maldição das fronteiras artificiais'. Esse problema histórico derivou diretamente:",
        "alternativas": {
            "A": "da obrigatoriedade de construir ferrovias circulares ao redor de templos funerários no Egito antigo.",
            "B": "de terremotos contínuos que alteraram a rota dos cursos de rios navegáveis em todo o deserto do Saara.",
            "C": "da extinção de todas as árvores frutíferas nativas provocada por secas repentinas no Vale do Nilo.",
            "D": "do traçado geométrico arbitrário de fronteiras estabelecido pelas potências imperialistas europeias na Conferência de Berlim (1885), que dividiu povos e etnias históricas homogêneas e aprisionou grupos rivais dentro dos mesmos limites estatais, alimentando guerras civis no pós-independência.",
            "E": "de um acordo de livre comércio firmado pacificamente pelos reinos tradicionais africanos com o parlamento da Suécia."
        },
        "gabarito": "D",
        "resolucao": "As fronteiras coloniais desenhadas com régua em Berlim (1885) desrespeitaram as realidades étnicas e linguísticas da África, criando Estados multinacionais frágeis que mergulharam em conflitos separatistas (como a Guerra de Biafra e Ruanda)."
    },
    {
        "id": "em-his-c34-q20",
        "difficulty": "baixa",
        "enunciado": "Em sua obra seminal Neocolonialismo: Último Estágio do Imperialismo (1965), o líder pan-africanista e primeiro presidente de Gana, Kwame Nkrumah, formulou o conceito de Neocolonialismo. Nkrumah alertava que:",
        "alternativas": {
            "A": "a África deveria ser dividida em reinos feudais governados por príncipes católicos franceses.",
            "B": "o continente africano alcançara a autossuficiência tecnológica total imediatamente após o ano de 1957.",
            "C": "os novos Estados deveriam proibir qualquer tipo de exploração de minérios de ouro em seu subsolo.",
            "D": "as antigas colônias deveriam subordinar suas forças armadas à guarda real da marinha britânica.",
            "E": "a conquista da soberania política formal e da bandeira nacional não garantia a libertação real, pois os novos Estados continuavam economicamente subordinados e espoliados pelas potências ocidentais e corporações transnacionais por meio da dependência primária e de dívidas externas."
        },
        "gabarito": "E",
        "resolucao": "Nkrumah diagnosticou o Neocolonialismo: o poder imperial continuava operando através do controle econômico, financeiro e comercial sobre Estados formalmente independentes mas dependentes de corporações e credores internacionais."
    },

    # --- BLOCO 2: QUESTÕES MÉDIAS (Q21 a Q40) ---
    {
        "id": "em-his-c34-q21",
        "difficulty": "media",
        "enunciado": "A formulação da expressão 'Terceiro Mundo' pelo demógrafo francês Alfred Sauvy em 1952 apoiava-se em uma conhecida analogia histórica com a Revolução Francesa de 1789. Essa analogia fundamentava-se na constatação de que:",
        "alternativas": {
            "A": "assim como o Terceiro Estado na França absolutista era a imensa maioria desprovida de privilégios mas que nada contava na ordem política tradicional, as nações descolonizadas da África, Ásia e América Latina compunham a maior parte da humanidade, mas eram ignoradas e exploradas na ordem bipolar dominada pelas superpotências.",
            "B": "os países recém-independentes possuíam frotas de carruagens idênticas às utilizadas pela corte de Versalhes.",
            "C": "as colônias africanas pretendiam reinstalar os reis da dinastia dos Bourbon no comando da navegação do Oceano Índico.",
            "D": "o sistema jurídico dos povos asiáticos baseava-se estritamente nas decisões dos tribunais eclesiásticos medievais.",
            "E": "os camponeses africanos adotaram a guilhotina como ferramenta agrícola principal na colheita do algodão cru."
        },
        "gabarito": "A",
        "resolucao": "Sauvy comparou as nações pobres e colonizadas ao 'Terceiro Estado' de Sieyès: 'pois finalmente este Terceiro Mundo ignorado, explorado, desprezado, como o Terceiro Estado, deseja também ser alguma coisa'."
    },
    {
        "id": "em-his-c34-q22",
        "difficulty": "media",
        "enunciado": "Na década de 1950, o império colonial britânico enfrentou no Quênia a feroz insurgência armada anticolonial conhecida como a Revolta dos Mau-Mau, deflagrada predominantemente por camponeses da etnia Kikuyu. A reação das forças metropolitanas britânicas caracterizou-se por:",
        "alternativas": {
            "A": "conceder empréstimos imediatos sem juros e passagens marítimas gratuitas para as famílias camponesas se fixarem em Londres.",
            "B": "uma repressão impiedosa que confinou mais de cem mil kikuyus em campos de detenção cercados de arame farpado, com recurso a torturas sistemáticas e execuções sumárias para debelar a revolta.",
            "C": "uma aliança pacífica celebrada com as lideranças tribais para fundar uma federação de artesãos de tecidos de lã.",
            "D": "a transferência de todo o efetivo policial colonial para a ilha de Madagascar sob mediação francesa.",
            "E": "a doação formal de todas as fazendas cafeeiras das Terras Altas quenianas aos veteranos nativos da Segunda Guerra."
        },
        "gabarito": "B",
        "resolucao": "A repressão britânica aos Mau-Mau no Quênia foi de extrema brutalidade: dezenas de milhares de suspeitos foram torturados e encarcerados em campos de concentração ('o gulag britânico'), manchando o mito da descolonização pacífica de Londres."
    },
    {
        "id": "em-his-c34-q23",
        "difficulty": "media",
        "enunciado": "No Congo recém-independente da Bélgica (1960), a ascensão do líder nacionalista e pan-africanista Patrice Lumumba ao cargo de primeiro-ministro foi seguida por uma grave crise política internacional. O assassinato de Lumumba em janeiro de 1961 derivou de:",
        "alternativas": {
            "A": "um motim de pescadores fluviais que disputavam o controle do comércio de tilápias no Rio Congo.",
            "B": "uma ordem direta do papa que determinava a prisão de todos os parlamentares congoleses de confissão católica.",
            "C": "uma conspiração articulada entre a ex-metrópole belga, a CIA norte-americana e elites secessionistas da rica província mineradora de Catanga, que temiam que Lumumba nacionalizasse o urânio e o cobre congoleses e aproximasse o país da União Soviética.",
            "D": "um conflito fronteiriço deflagrado pela marinha do Uruguai em virtude do não pagamento de fretes de trigo.",
            "E": "uma epidemia de cólera que desorientou completamente os soldados da guarda republicana na capital Léopoldville."
        },
        "gabarito": "C",
        "resolucao": "Patrice Lumumba foi brutalmente torturado e assassinado em 1961 com cumplicidade ativa de agentes belgas e da CIA, que apoiaram a secessão de Catanga e a posterior ditadura pró-ocidental do coronel Mobutu Sese Seko."
    },
    {
        "id": "em-his-c34-q24",
        "difficulty": "media",
        "enunciado": "A proposta do Pan-Africanismo defendida por líderes como Kwame Nkrumah apontava para a necessidade de superar a fragmentação territorial do continente através da criação dos 'Estados Unidos da África'. Essa visão geopolítica sustentava que:",
        "alternativas": {
            "A": "a África deveria fundar uma monarquia hereditária com trono central localizado no deserto do Saara.",
            "B": "as nações africanas deveriam adotar a língua alemã como idioma unificado para transações bancárias.",
            "C": "o território africano deveria ser administrado por companhias mercantis da marinha dos Países Baixos.",
            "D": "apenas uma federação política e econômica continental unificada teria força geopolítica e escala produtiva para gerir coletivamente as riquezas minerais africanas e resistir à recolonização neocolonial promovida por corporações estrangeiras.",
            "E": "as fronteiras coloniais traçadas com régua em Berlim deveriam ser mantidas e reforçadas com muros de concreto."
        },
        "gabarito": "D",
        "resolucao": "Nkrumah defendia a unidade pan-africana como único antídoto contra a fraqueza estrutural dos pequenos Estados pós-coloniais, alertando que a divisão deixaria o continente vulnerável à pilhagem neocolonial."
    },
    {
        "id": "em-his-c34-q25",
        "difficulty": "media",
        "enunciado": "A comoção provocada pela Guerra da Argélia (1954–1962) desestabilizou o próprio regime constitucional na metrópole francesa. A crise culminou em maio de 1958, quando generais franceses extremistas em Argel ameaçaram marchar sobre Paris, resultando em:",
        "alternativas": {
            "A": "a entrega da presidência francesa aos comandantes guerrilheiros da FLN argelina.",
            "B": "a restauração da monarquia francesa da dinastia capetíngia sob tutela do parlamento de Roma.",
            "C": "a convocação de eleições municipais exclusivas para colonos que residissem em fazendas de trigo na Córsega.",
            "D": "o desarmamento de toda a polícia metropolitana francesa e a renúncia imediata de todos os juízes civis.",
            "E": "o colapso da Quarta República, a convocação do general Charles de Gaulle de volta ao poder e a promulgação da Constituição de 1958, fundando a Quinta República com forte regime presidencialista."
        },
        "gabarito": "E",
        "resolucao": "A ameaça de guerra civil e de golpe militar pelos generais da Argélia derrubou a Quarta República parlamentarista, abrindo caminho para De Gaulle retornar, redigir a constituição da Quinta República e encaminhar a descolonização."
    },
    {
        "id": "em-his-c34-q26",
        "difficulty": "media",
        "enunciado": "A ideologia oficial do salazarismo em Portugal utilizou de forma instrumental e deturpada a teoria do 'Luso-Tropicalismo', formulada pelo sociólogo brasileiro Gilberto Freyre. A máquina de propaganda da ditadura de Lisboa utilizava essa tese para propagar que:",
        "alternativas": {
            "A": "o colonizador português possuía uma singular e fraternal vocação humanista para integrar-se e miscigena-se harmoniosamente com as populações dos trópicos, justificando a recusa à descolonização e ocultando a exploração cruel e o trabalho forçado nas colônias africanas.",
            "B": "o idioma português deveria ser imediatamente extinto de todas as escolas metropolitanas para priorizar dialetos locais.",
            "C": "os povos da Europa deveriam migrar compulsoriamente para os desertos do sul de Angola para cultivar oliveiras.",
            "D": "a presença portuguesa no além-mar representava uma agressão militar criminosa a ser indenizada com toneladas de café.",
            "E": "o império português havia sido derrotado em definitivo pelas armadas mercantes da marinha espanhola em 1933."
        },
        "gabarito": "A",
        "resolucao": "O regime salazarista apropriou-se do 'Luso-Tropicalismo' para construir a falsa narrativa de que o colonialismo português era fraternal, especial e não racista, mascarando o trabalho forçado (chibalo) e a violência colonial em Angola e Moçambique."
    },
    {
        "id": "em-his-c34-q27",
        "difficulty": "media",
        "enunciado": "Após a proclamação unilateral de independência de Angola pelo MPLA em 11 de novembro de 1975, o país foi imediatamente tragado por uma violenta guerra civil internacionalizada. A preservação do governo do MPLA na capital Luanda foi viabilizada decisivamente por:",
        "alternativas": {
            "A": "um corpo expedicionário de marinheiros do Japão que assumiu a patrulha dos rios angolanos.",
            "B": "um envio maciço de tropas combatentes e equipes médicas de Cuba (Operação Carlota), somado a armamentos pesados da União Soviética, para repelir a invasão das tropas do regime racista do Apartheid da África do Sul.",
            "C": "um desembarque aeronaval de divisões blindadas britânicas que protegeram portos de exportação de diamantes.",
            "D": "um acordo de desmilitarização geral assinado com os governadores coloniais de Lisboa.",
            "E": "uma doação de frotas de cavalos de montanha concedida pela corte real da Suécia a pastores nômades."
        },
        "gabarito": "B",
        "resolucao": "A Operação Carlota mobilizou dezenas de milhares de soldados cubanos enviados por Fidel Castro a Angola em 1975, detendo a invasão do exército racista sul-africano do Apartheid e assegurando o poder ao MPLA em Luanda."
    },
    {
        "id": "em-his-c34-q28",
        "difficulty": "media",
        "enunciado": "A Partição da Índia em 1947 não encerrou as tensões territoriais no subcontinente asiático. Em 1971, uma nova e sangrenta crise regional resultou na fragmentação do próprio território paquistanês, decorrente de:",
        "alternativas": {
            "A": "uma anexação pacífica do território de Goa pelas autoridades coloniais do império português.",
            "B": "um plebiscito municipal que transferiu a soberania de Calcutá para embaixadas diplomáticas do Nepal.",
            "C": "a guerra de libertação do Paquistão Oriental (de etnia e língua bengali) contra o domínio do Paquistão Ocidental, que, com apoio militar decisivo das forças armadas da Índia, culminou no nascimento da nação independente de Bangladesh.",
            "D": "um motim de generais britânicos que tentaram reconquistar a cidade de Lahore através de bombardeios marítimos.",
            "E": "uma invasão territorial massiva de divisões de cavalaria da Mongólia através dos desfiladeiros do Himalaia."
        },
        "gabarito": "C",
        "resolucao": "Em 1971, a revolta popular em Bengala Oriental contra a opressão política e linguística do Paquistão Ocidental deflagrou a Guerra de Independência de Bangladesh, vitoriosa após a intervenção armada da Índia de Indira Gandhi."
    },
    {
        "id": "em-his-c34-q29",
        "difficulty": "media",
        "enunciado": "No plano intelectual e estético, as lutas de libertação anticoloniais foram profundamente influenciadas pelo movimento cultural da Negritude, fundado em Paris na década de 1930 por poetas e pensadores como Léopold Sédar Senghor (Senegal) e Aimé Césaire (Martinica). O objetivo basilar da Negritude era:",
        "alternativas": {
            "A": "adotar compulsoriamente os cânones da poesia clássica grega em todas as cerimônias tribais africanas.",
            "B": "promover a restauração de linhagens monárquicas absolutas originárias do Antigo Egito faraônico.",
            "C": "proibir a publicação de livros escritos em francês ou em qualquer língua ocidental no território da Martinica.",
            "D": "afirmar o orgulho, a dignidade, os valores humanos e a riqueza estética da civilização e da identidade negra contra o racismo, a assimilação cultural forçada e a opressão colonial europeia.",
            "E": "estabelecer taxas alfandegárias proibitivas sobre a circulação de revistas ilustradas infantis em Dacar."
        },
        "gabarito": "D",
        "resolucao": "A Negritude combateu a alienação e a vergonha cultural inculcadas pela dominação imperialista, resgatando a autoestima histórica e a beleza das tradições e culturas do mundo negro diaspórico e africano."
    },
    {
        "id": "em-his-c34-q30",
        "difficulty": "media",
        "enunciado": "Na África Austral, a descolonização da Rodésia do Sul (atual Zimbábue) enfrentou uma anomalia política em 1965, quando o primeiro-ministro colono Ian Smith proclamou unilateralmente a independência da colônia em relação à Coroa britânica. Essa manobra colonial visava:",
        "alternativas": {
            "A": "instaurar um regime republicano socialista com reforma agrária imediata e distribuição de terras à maioria negra Shona.",
            "B": "integrar o território da Rodésia como colônia ultramarina subordinada à marinha militar da Bélgica.",
            "C": "transferir toda a administração das minas de ouro para oficiais do Ministério da Fazenda da Suíça.",
            "D": "restituir o poder soberano às cortes tradicionais do reino de Monomotapa sem necessidade de eleições.",
            "E": "preservar o monopólio exclusivo do poder político e econômico nas mãos de uma diminuta minoria colona branca racista, barrando o sufrágio universal e a ascensão da maioria negra da população."
        },
        "gabarito": "E",
        "resolucao": "A Declaração Unilateral de Independência de Ian Smith em 1965 procurou blindar a supremacia da minoria branca contra a política britânica de 'não independência antes da regra da maioria', deflagrando uma longa guerra de guerrilhas (a Guerra de Bush)."
    },
    {
        "id": "em-his-c34-q31",
        "difficulty": "media",
        "enunciado": "A complexidade da descolonização e a herança das fronteiras coloniais manifestaram-se de forma aguda no Chifre da África. Um dos exemplos mais prolongados dessa tensão territorial desenrolou-se na Guerra de Libertação da Eritreia (1961–1991), que combateu:",
        "alternativas": {
            "A": "a anexação territorial e a tutela autoritária exercidas pelo império e pelo posterior governo militar da Etiópia, que haviam incorporado unilateralmente a antiga colônia italiana da Eritreia.",
            "B": "a invasão marítima permanente lançada por frotas de veleiros pesqueiros da marinha real da Dinamarca.",
            "C": "um decreto papal que declarava o litoral do Mar Vermelho patrimônio exclusivo de monges da Baviera.",
            "D": "a imposição da língua sueca nas repartições alfandegárias de todas as cidades do porto de Massawa.",
            "E": "a criação de uma zona de livre comércio de trigo gerida por bancos cooperativos da Nova Zelândia."
        },
        "gabarito": "A",
        "resolucao": "Após o desmonte do império colonial italiano, a ONU federou a Eritreia à Etiópia; o imperador Haile Selassie anexou-a em 1962, deflagrando três décadas de guerrilha anticolonial até a independência eritreia em 1993."
    },
    {
        "id": "em-his-c34-q32",
        "difficulty": "media",
        "enunciado": "Em 8 de maio de 1945, exatamente no mesmo dia em que as capitais ocidentais comemoravam o Dia da Vitória contra a Alemanha nazista na Europa, eclodiram manifestações populares na Argélia exigindo a independência. As manifestações foram seguidas pelo infame Massacre de Sétif e Guelma, no qual:",
        "alternativas": {
            "A": "oficiais alemães da Gestapo distribuíram bandeiras francesas para estudantes das faculdades de Argel.",
            "B": "as forças armadas coloniais francesas e milícias de colonos reprimiram brutalmente a população civil nativa, assassinando milhares de argelinos indefesos e sepultando qualquer esperança de reformas pacíficas sob a égide da metrópole.",
            "C": "as tropas britânicas bombardearam acidentalmente a frota pesqueira espanhola no Mar Mediterrâneo.",
            "D": "o governo de Paris decretou a cessão imediata de todas as cidades argelinas ao controle do rei de Marrocos.",
            "E": "as lideranças muçulmanas renunciaram à soberania e entregaram suas terras a companhias de mineração suíças."
        },
        "gabarito": "B",
        "resolucao": "O Massacre de Sétif em 1945 (com saldo de milhares a dezenas de milhares de civis argelinos mortos pelas tropas coloniais francesas) demonstrou a hipocrisia imperial e funcionou como o estopim moral da futura insurreição armada da FLN."
    },
    {
        "id": "em-his-c34-q33",
        "difficulty": "media",
        "enunciado": "Na África do Sul, a consolidação formal do regime racista do Apartheid a partir de 1948 institucionalizou a segregação racial e a privação de direitos civis da maioria negra pelo Partido Nacional afrikaner. A atuação histórica de Nelson Mandela e do Congresso Nacional Africano (CNA) caracterizou-se por:",
        "alternativas": {
            "A": "apoiar incondicionalmente a expulsão de todos os operários negros das cidades industriais de Johannesburgo.",
            "B": "organizar ligas de futebol exclusivas para a elite colona branca descendente de marinheiros holandeses.",
            "C": "uma longa trajetória de luta de massas, campanhas de desobediência pacífica e, após o massacre de Sharpeville (1960), a criação do braço armado Umkhonto we Sizwe, culminando na vitória democrática e na eleição de Mandela em 1994.",
            "D": "assinar um tratado internacional subordinando toda a África Austral à tutela colonial do império português.",
            "E": "recusar o diálogo político e defender a conversão compulsória de toda a sociedade sul-africana ao feudalismo."
        },
        "gabarito": "C",
        "resolucao": "Mandela e o CNA lideraram a resistência antirracista; diante do fechamento violento do Apartheid, fundaram a ala armada em 1961; após 27 anos de cárcere, Mandela conduziu a transição pacífica para a democracia multirracial em 1994."
    },
    {
        "id": "em-his-c34-q34",
        "difficulty": "media",
        "enunciado": "Durante as décadas de 1940 e 1950, a diplomacia dos Estados Unidos adotou, em diversas conjunturas, uma postura favorável ao desmantelamento dos antigos impérios coloniais europeus tradicionais da Grã-Bretanha e da França. Esse posicionamento norte-americano decorria de:",
        "alternativas": {
            "A": "uma adesão sincera do governo de Washington aos postulados do marxismo-leninismo da Internacional Comunista.",
            "B": "uma ordem direta do Conselho de Segurança da ONU que obrigava os EUA a desocupar suas bases militares no Alasca.",
            "C": "um acordo de desarmamento naval que extinguia todos os porta-aviões da marinha americana no Atlântico.",
            "D": "interesses econômicos em quebrar as tarifas e monopólios aduaneiros coloniais fechados (preferências imperiais) para abrir novos mercados mundiais às transnacionais dos EUA, associados ao receio de que o colonialismo empurrasse os povos para o comunismo soviético.",
            "E": "uma decisão judicial da Suprema Corte americana determinando a transferência de indústrias para o deserto do Saara."
        },
        "gabarito": "D",
        "resolucao": "Os EUA viam os impérios coloniais como barreiras ao livre comércio global e focos de radicalização revolucionária; abrir esses mercados aos capitais norte-americanos e cooptar as novas nações para a esfera capitalista orientou a postura de Washington."
    },
    {
        "id": "em-his-c34-q35",
        "difficulty": "media",
        "enunciado": "Em agosto de 1959, um evento trágico e sangrento ocorrido nas docas portuárias de Bissau marcou a inflexão definitiva da estratégia política do PAIGC liderado por Amílcar Cabral. Trata-se do Massacre de Pidjiguiti, no qual:",
        "alternativas": {
            "A": "marinheiros britânicos afundaram navios pesqueiros franceses no Canal da Mancha.",
            "B": "comissões da Cruz Vermelha distribuíram remédios gratuitos para pastores nômades do deserto do Saara.",
            "C": "fazendeiros holandeses desapropriaram terras agrícolas no interior do arquipélago de Cabo Verde.",
            "D": "oficiais do exército norte-americano estabeleceram bases permanentes de mineração de urânio na Guiné.",
            "E": "tropas da marinha portuguesa e da polícia colonial abriram fogo contra marinheiros e estivadores em greve pacífica por melhores salários, assassinando mais de cinquenta trabalhadores e demonstrando a inviabilidade da luta puramente legal contra o fascismo colonial."
        },
        "gabarito": "E",
        "resolucao": "O Massacre de Pidjiguiti (1959) convenceu Amílcar Cabral e o PAIGC de que o salazarismo jamais negociaria reformas trabalhistas ou pacíficas, impulsionando a transferência da militância para o campo e o início da guerra de guerrilhas em 1963."
    },
    {
        "id": "em-his-c34-q36",
        "difficulty": "media",
        "enunciado": "Ao analisar a estratégia operacional da Frente de Libertação Nacional (FLN) argelina durante a Batalha de Argel (1957), os historiadores destacam que a campanha de atentados a bomba em cafés e alvos civis europeus tinha como finalidade primordial:",
        "alternativas": {
            "A": "quebrar o cerco de invisibilidade e silenciamento imposto pela censura da metrópole, provocando uma repressão colonial violenta e desmedida que expusesse perante a opinião pública mundial e a ONU a barbárie do domínio francês.",
            "B": "atrair investimentos de corporações hoteleiras dos Estados Unidos para a baía de Argel.",
            "C": "destruir a infraestrutura de ferrovias para impedir a chegada de carregamentos de livros clássicos gregos.",
            "D": "forçar a população islâmica nativa a abandonar as cidades para fixar residência permanente no deserto.",
            "E": "promover a unificação das tarifas aduaneiras do norte da África com as normas da marinha imperial japonesa."
        },
        "gabarito": "A",
        "resolucao": "A guerrilha urbana da FLN calculou estrategicamente que a violência levaria o exército colonial a cometer abusos generalizados contra a população árabe, internacionalizando a questão argelina e quebrando a ilusão de que a Argélia era 'França'."
    },
    {
        "id": "em-his-c34-q37",
        "difficulty": "media",
        "enunciado": "Em 30 de janeiro de 1948, apenas alguns meses após a conquista da independência da Índia, Mahatma Gandhi foi assassinado a tiros durante uma reunião de orações em Nova Déli. O assassino de Gandhi, Nathuram Godse, pertencia a um grupo fanático extremista hindu que justificou o crime alegando que:",
        "alternativas": {
            "A": "Gandhi planejava entregar o governo da Índia à corte monárquica do império colonial britânico.",
            "B": "o líder pacifista estaria sendo excessivamente tolerante e benevolente com a minoria muçulmana e com o Estado do Paquistão, enfraquecendo a hegemonia da religião e da identidade hindu no subcontinente.",
            "C": "Gandhi havia determinado a cobrança de impostos confiscatórios sobre a produção camponesa de sal marinho.",
            "D": "o Mahatma havia ordenado a mobilização obrigatória de tropas hindus para combater na Guerra da Coreia.",
            "E": "o líder nacionalista pretendia abolir o uso da língua inglesa em todas as embaixadas do continente asiático."
        },
        "gabarito": "B",
        "resolucao": "O extremista hindu Nathuram Godse assassinou Gandhi por considerar suas pregações de fraternidade e seus jejuns em defesa dos direitos dos muçulmanos uma 'traição' aos interesses do nacionalismo hindu radical."
    },
    {
        "id": "em-his-c34-q38",
        "difficulty": "media",
        "enunciado": "A inserção econômica dos novos Estados soberanos da África e da Ásia no mercado global pós-colonial caracterizou-se pela persistência de uma severa vulnerabilidade estrutural. Essa vulnerabilidade decorria diretamente:",
        "alternativas": {
            "A": "da falta de portos fluviais e da recusa dos povos nativos em utilizar embarcações a vela.",
            "B": "da unificação compulsória de suas moedas com o padrão monetário baseado na prata colonial espanhola.",
            "C": "da dependência crônica da exportação de uma ou duas monoculturas agrícolas ou minerais brutos, sujeitos a termos de troca historicamente desiguais e oscilações bruscas de preços fixados nas bolsas de mercadorias das metrópoles ocidentais.",
            "D": "da proibição internacional de importar maquinários elétricos para indústrias metalúrgicas tropicais.",
            "E": "do fechamento irrevogável de todas as rotas marítimas de navegação comercial no Oceano Atlântico."
        },
        "gabarito": "C",
        "resolucao": "A economia pós-colonial herdou a deformação imperial: monoculturas primárias (cacau, cobre, petróleo, café) e ausência de base industrial, perpetuando a transferência líquida de riquezas para o centro desenvolvido do capitalismo."
    },
    {
        "id": "em-his-c34-q39",
        "difficulty": "media",
        "enunciado": "A Iugoslávia liderada pelo marechal Josip Broz Tito desempenhou um papel singular e de vanguarda na diplomacia da Guerra Fria e na consolidação do Terceiro Mundo. Essa liderança iugoslava expressou-se por meio de:",
        "alternativas": {
            "A": "uma adesão incondicional às diretrizes militares impostas pelo alto comando do Exército Vermelho soviético.",
            "B": "uma aliança militar perpétua celebrada com a corte imperial da Espanha franquista no Mar Mediterrâneo.",
            "C": "a fundação de monarquias parlamentares nos territórios das antigas províncias do Império Austro-Húngaro.",
            "D": "sua ruptura com Stalin em 1948 e a articulação diplomática com líderes como Nehru e Nasser, sediando a Conferência de Belgrado em 1961 que fundou oficialmente o Movimento dos Países Não Alinhados.",
            "E": "a doação de todos os seus arsenais de fuzis e tanques a companhias de comércio marítimo da Suécia."
        },
        "gabarito": "D",
        "resolucao": "Tito rompeu com o comando monolítico de Moscou em 1948, abrindo caminho para uma via socialista autogestionária e tornando a Iugoslávia a anfitriã e uma das líderes do Movimento dos Não Alinhados em Belgrado (1961)."
    },
    {
        "id": "em-his-c34-q40",
        "difficulty": "media",
        "enunciado": "A trágica e estarrecedora explosão do Genocídio de Ruanda em 1994, no qual mais de oitocentos mil tútsis e hutus moderados foram assassinados em cem dias, esteve profundamente ancorada nas raízes do colonialismo europeu. Essa matriz colonial remontava a:",
        "alternativas": {
            "A": "uma invasão territorial massiva de divisões blindadas norte-americanas em busca de jazidas de prata.",
            "B": "uma disputa militar entre marinhas de guerra pelo controle das rotas de navegação comercial do Mar Cáspio.",
            "C": "uma ordem expressa de tribunais de Genebra proibindo a circulação de carruagens em fazendas de chá.",
            "D": "uma rebelião operária de tecelões de algodão que exigiam a expulsão de pastores de ovelhas do interior do país.",
            "E": "políticas coloniais da Alemanha e sobretudo da Bélgica que institucionalizaram a divisão artificial entre Hutus e Tútsis através de teorias raciais pseudocientíficas e cartões de identidade étnicos compulsórios, favorecendo uma minoria e gerando ressentimentos explosivos."
        },
        "gabarito": "E",
        "resolucao": "Os colonizadores belgas transformaram diferenças socioeconômicas fluidas em categorias raciais rígidas (cartões de etnia), favorecendo a minoria tútsi para governar; essa clivagem fabricada pelo colonialismo explodiu no genocídio de 1994."
    },

    # --- BLOCO 3: QUESTÕES AVANÇADAS (Q41 a Q60) ---
    {
        "id": "em-his-c34-q41",
        "difficulty": "alta",
        "enunciado": "Analise a reflexão teórica do psiquiatra martinicano Frantz Fanon em Os Condenados da Terra (1961):\n\n'O colonialismo não é uma máquina pensante, não é um corpo dotado de razão. Ele é a violência em estado de natureza e só pode curvar-se perante uma violência maior. Para o colonizado, a violência armada da libertação tem um papel desintoxicante: livra o colonizado de seu complexo de inferioridade, do desespero e da inação; torna-o intrépido e reabilita-o a seus próprios olhos.'\n(FANON, Frantz. Os Condenados da Terra, 1961. Adaptado).\n\nA partir da análise fanoniana sobre o papel da violência descolonizadora, é correto inferir que:",
        "alternativas": {
            "A": "a violência revolucionária anticolonial é compreendida não apenas como um instrumento tático militar de tomada do poder, mas como uma práxis psíquica e existencial de libertação interior que reconstrói a dignidade humana do colonizado subjugado pela barbárie colonial.",
            "B": "as populações colonizadas deveriam aceitar a tutela civilizatória europeia e aguardar que os tribunais de Paris concedessem a independência graciosa por via jurídica.",
            "C": "a violência deve ser dirigida exclusivamente contra monumentos artísticos e catedrais religiosas desprovidas de valor imobiliário.",
            "D": "a libertação nacional depende da submissão unânime dos movimentos guerrilheiros ao controle militar de embaixadores da marinha britânica.",
            "E": "o colonialismo consistia em um sistema moralmente benéfico de cooperação técnica que apenas necessitava de correções na distribuição de sementes de trigo."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão da teoria descolonial de Frantz Fanon e de sua experiência clínica com combatentes e civis durante a Guerra da Argélia.\n- **Etapa 2:** Análise da violência como práxis libertadora: Fanon demonstra que a colonização desumanizou o colonizado por meio da violência sistemática; logo, a insurreição armada coletiva funciona como ato de cura psicológica e afirmação política de uma nova humanidade.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A capta a densidade ética e psicopolítica da célebre tese de Fanon sobre a desintoxicação colonial."
    },
    {
        "id": "em-his-c34-q42",
        "difficulty": "alta",
        "enunciado": "Leia o fragmento seminal do líder anticolonial Amílcar Cabral em seu célebre ensaio A Arma da Teoria (1966):\n\n'A libertação nacional de um povo é o restabelecimento do processo histórico de sua própria cultura. Não há libertação sem a reconquista da iniciativa histórica pelo povo colonizado. Mas para que a pequena burguesia nativa cumpra seu papel revolucionário na aliança com os camponeses, ela deve ser capaz de 'suicidar-se como classe' para renascer na condição de trabalhadora revolucionária, inteiramente identificada com as aspirações do povo.'\n(CABRAL, Amílcar. A Arma da Teoria, 1966. Adaptado).\n\nCom base no texto de Cabral, assinale a interpretação correta sobre os fundamentos da revolução anticolonial:",
        "alternativas": {
            "A": "A vitória na guerra colonial dispensa qualquer elaboração teórica ou resgate cultural, dependendo apenas da compra de armamentos norte-americanos.",
            "B": "A libertação nacional constitui fundamentalmente um ato de refundação e continuidade cultural, exigindo que a liderança intelectual nativa abandone seus privilégios de classe para fundir-se organicamente às massas populares trabalhadoras.",
            "C": "As elites letradas africanas devem governar as repúblicas pós-coloniais como herdeiras legítimas dos privilégios dos funcionários metropolitanos coloniais.",
            "D": "O campesinato africano é considerado por Cabral uma classe social reacionária e incapaz de participar de movimentos de guerrilha anticolonial.",
            "E": "A descolonização encerra-se formalmente com a assinatura de acordos alfandegários favoráveis às empresas de navegação de Lisboa."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do pensamento sociopolítico de Amílcar Cabral e de sua originalidade dentro da tradição marxista e pan-africanista.\n- **Etapa 2:** Identificação dos dois pilares do texto: a centralidade da cultura como motor da história e o imperativo ético do 'suicídio de classe' da pequena burguesia para evitar que a elite nativa se transforme em nova casta opressora no pós-independência.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B traduz com rigor os conceitos de continuidade cultural e transformação sociopolítica formulados por Cabral."
    },
    {
        "id": "em-his-c34-q43",
        "difficulty": "alta",
        "enunciado": "Ao fundamentar a tese do Neocolonialismo em meados da década de 1960, Kwame Nkrumah formulou uma advertência profética sobre o destino das soberanias africanas pós-independência. Segundo Nkrumah:",
        "alternativas": {
            "A": "os Estados africanos deveriam abrir mão de suas forças policiais para serem tutelados por governadores da monarquia britânica.",
            "B": "as nações pós-coloniais precisavam privatizar seus rios navegáveis e vendê-los a corporações mercantis da Dinamarca.",
            "C": "a independência política formal representava uma soberania puramente nominal e de fachada se a estrutura de produção e o comércio internacional continuassem geridos de fora por transnacionais ocidentais, tornando o neocolonialismo a forma mais sutil e perversa de dominação imperialista.",
            "D": "o continente africano deveria banir permanentemente o uso de máquinas térmicas para retornar à agricultura manual pré-histórica.",
            "E": "a libertação econômica havia sido plenamente consolidada em todos os países da África logo após as primeiras eleições legislativas."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre o conceito de Neocolonialismo cunhado por Kwame Nkrumah em 1965.\n- **Etapa 2:** Exame do mecanismo de exploração: sem controle sobre preços, moedas e cadeias produtivas, os governos locais tornavam-se 'fachadas' que gerenciavam a ordem interna enquanto os lucros continuavam sendo extraídos pelo centro capitalista global.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com clareza o diagnóstico nkrumahista sobre a soberania formal desprovida de soberania econômica."
    },
    {
        "id": "em-his-c34-q44",
        "difficulty": "alta",
        "enunciado": "Em Cultura e Imperialismo (1993), o crítico literário e intelectual palestino Edward Said investiga a íntima correlação entre o poder imperial europeu e as produções culturais do Ocidente. Said argumenta que:",
        "alternativas": {
            "A": "os povos asiáticos acolheram pacificamente o domínio britânico em virtude da leitura obrigatória de obras de poetas renascentistas ingleses.",
            "B": "os romances clássicos europeus foram inteiramente inspirados por lendas e tradições orais preservadas no interior do deserto do Saara.",
            "C": "o poder militar dos impérios ultramarinos expandiu-se sem qualquer apoio de jornais, academias científicas ou romances literários metropolitanos.",
            "D": "a literatura, as artes e as expedições científicas ocidentais não eram manifestações neutras ou desinteressadas, mas funcionavam como suportes estruturais que preparavam, legitimavam e normalizavam no imaginário coletivo a dominação e a submissão dos povos colonizados considerados 'exóticos' e 'inferiores'.",
            "E": "a cultura literária representava uma ameaça à ordem colonial e por isso foi proibida de circular em todas as capitais da Europa Ocidental."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão das teses de Edward Said em 'Orientalismo' e 'Cultura e Imperialismo' sobre os laços entre saber, narrativa e poder imperial.\n- **Etapa 2:** Análise da cumplicidade cultural: romances de autores como Jane Austen, Conrad e Kipling reproduziam a premissa incontestada da supremacia europeia e do direito metropolitano sobre territórios além-mar.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D reflete com precisão crítica as conexões entre literatura, representação e poder apontadas por Said."
    },
    {
        "id": "em-his-c34-q45",
        "difficulty": "alta",
        "enunciado": "O historiador Eric Hobsbawm, em A Era dos Extremos, qualifica a descolonização afro-asiática como uma das mais espetaculares e rápidas transformações da história universal. Hobsbawm observa que o desfecho desse processo gerou um paradoxo geopolítico caracterizado por:",
        "alternativas": {
            "A": "o renascimento imediato de todas as monarquias dinásticas pré-coloniais e a total extinção das instituições de modelo ocidental na Ásia.",
            "B": "a conversão unânime de todas as sociedades africanas ao padrão econômico do capitalismo financeiro suíço.",
            "C": "o isolamento completo das nações do Terceiro Mundo em relação às decisões da Organização das Nações Unidas.",
            "D": "o desarmamento compulsório de todas as forças armadas do planeta sob supervisão de juízes de paz da corte de Haia.",
            "E": "a proliferação de dezenas de novos Estados nacionais soberanos que, embora tenham conquistado o reconhecimento diplomático universal e assentos na ONU, herdaram economias desarticuladas, fronteiras conflitivas e aparelhos estatais frágeis diante das pressões da Guerra Fria."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Exame do panorama global da descolonização traçado por Eric Hobsbawm no breve século XX.\n- **Etapa 2:** Identificação do paradoxo estrutural: politicamente, a humanidade descolonizou-se e multiplicou os Estados na ONU; materialmente, as novas repúblicas viram-se confrontadas com a pobreza herdada, rivalidades étnicas instigadas pela colonização e o assédio das superpotências bipolares.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume fielmente as conclusões de Hobsbawm sobre as contradições do mundo pós-colonial."
    },
    {
        "id": "em-his-c34-q46",
        "difficulty": "alta",
        "enunciado": "Em sua obra clássica A Savage War of Peace: Algeria 1954-1962, o historiador britânico Alistair Horne examina as lições militares e políticas da Batalha de Argel (1957). A conclusão fundamental de Horne sobre esse confronto demonstra que:",
        "alternativas": {
            "A": "a vitória tática e militar conquistada pelo exército francês mediante a destruição das células da FLN e o uso indiscriminado da tortura transformou-se em uma derrota estratégica, política e moral irreversível para a França, isolando o país na ONU e unindo a população argelina na causa da independência.",
            "B": "o exército francês conseguiu manter o controle pacífico e definitivo da Argélia por meio de eleições parlamentares limpas e universais.",
            "C": "a Batalha de Argel encerrou todas as hostilidades no Norte da África e levou à dissolução voluntária das forças armadas da França.",
            "D": "as brigadas de paraquedistas franceses abandonaram voluntariamente seus fuzis e converteram-se a ordens monásticas sufis.",
            "E": "os colonos europeus conseguiram expulsar toda a população muçulmana da Casbah e transformaram a capital em um porto de pesca sueco."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Avaliação da historiografia de Alistair Horne sobre a guerra contrassubversiva francesa na Argélia.\n- **Etapa 2:** Análise da assimetria entre sucesso tático e desastre político: o general Massu desmantelou militarmente a rede urbana da FLN em Argel através da tortura, mas o custo moral destruiu a legitimidade da presença francesa e consolidou a vitória final dos nacionalistas argelinos.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A explicita a clássica lição de Horne sobre a vitória militar pírrica que gerou a derrota política total."
    },
    {
        "id": "em-his-c34-q47",
        "difficulty": "alta",
        "enunciado": "O historiador Raymond F. Betts, em A Descolonização (2004), adverte os pesquisadores contra a tendência de reduzir o processo de descolonização a um evento pontual de cerimônia de descida e subida de bandeiras. Betts propõe compreender a descolonização como:",
        "alternativas": {
            "A": "um acontecimento exclusivamente militar restrito à assinatura de armistícios alfandegários entre almirantes navais de potências neutras.",
            "B": "um processo histórico complexo, prolongado e multidimensional, que engloba não apenas a transferência formal da administração política, mas a profunda e dolorosa reconfiguração das identidades culturais, a busca pela descolonização mental e a superação das dependências materiais que persistem no tempo presente.",
            "C": "uma celebração esportiva realizada quadrienalmente nas capitais da Europa Ocidental para festejar o fim da escravidão.",
            "D": "uma medida burocrática temporária concebida por diplomatas de Genebra para facilitar o turismo em praias tropicais.",
            "E": "um pacto financeiro estipulando que todas as fazendas cafeeiras da África deveriam ser geridas por bancos de Nova York."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão da abordagem metodológica de Raymond Betts sobre os estudos do pós-colonialismo e da descolonização.\n- **Etapa 2:** Distinção conceitual: descolonização não é um dia no calendário (a independência formal), mas uma revolução em curso que envolve desatar amarras psicológicas, econômicas e teóricas e culturais legadas por séculos de império.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B traduz com perfeição a acepção abrangente e processual defendida por Betts."
    },
    {
        "id": "em-his-c34-q48",
        "difficulty": "alta",
        "enunciado": "A filosofia da não violência (Ahimsa) e a força da verdade (Satyagraha) articuladas por Mahatma Gandhi não devem ser confundidas com mera passividade resignada ou covardia diante do opressor. Ao analisar essa dialética da resistência gandhiana, a historiografia política salienta que:",
        "alternativas": {
            "A": "Gandhi recomendava a rendição imediata de suas tropas sempre que navios militares ingleses se aproximassem das costas indianas.",
            "B": "a não violência consistia em uma técnica de propaganda financiada pela marinha militar do Japão para facilitar a conquista da Ásia.",
            "C": "a não violência de Gandhi configurava uma forma de combate ativo de imensa coragem moral e sacrifício físico deliberado, concebida para desarmar a legitimidade do dominador perante a opinião pública e forçá-lo a confrontar o espelho de sua própria violência injusta sem sucumbir ao ódio destrutivo.",
            "D": "a doutrina de Gandhi permitia o uso de venenos químicos em poços d'água desde que os atos fossem executados em segredo absoluto.",
            "E": "o método pacifista foi abandonado por Gandhi logo após a Marcha do Sal para priorizar ataques de artilharia pesada."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação do fundamento filosófico e estratégico da Satyagraha no pensamento de Mahatma Gandhi.\n- **Etapa 2:** Análise da força moral: receber golpes de cassetete sem revidar e marchar desarmado exigiam uma coragem física superior; a recusa em odiar retirava do colonizador britânico qualquer justificativa moral para o uso da força, desestabilizando o império no plano ético e político.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com profundidade o caráter radical e ativo da não violência gandhiana."
    },
    {
        "id": "em-his-c34-q49",
        "difficulty": "alta",
        "enunciado": "Instituído em 1966 pelo filósofo britânico Bertrand Russell e pelo filósofo francês Jean-Paul Sartre, o Tribunal Russell (ou Tribunal Internacional sobre Crimes de Guerra) reuniu intelectuais e juristas internacionais independentes com o propósito de:",
        "alternativas": {
            "A": "conceder medalhas de honra militar aos generais que lideraram a repressão na Batalha de Argel.",
            "B": "anular os julgamentos de Nuremberg para absolver líderes do nazismo derrotado em 1945.",
            "C": "julgar disputas fiscais entre corporações petrolíferas privadas da Holanda e companhias mineradoras da Bélgica.",
            "D": "investigar e denunciar publicamente os crimes de agressão, o uso de armas químicas (Napalm e desfolhantes) e as violações sistemáticas do direito humanitário cometidas pelas forças armadas dos Estados Unidos na Guerra do Vietnã.",
            "E": "estabelecer regras aduaneiras para regular o transporte marítimo de trigo no Mar do Norte."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Contextualização do papel do Tribunal Russell no auge dos protestos globais contra a intervenção militar norte-americana na Indochina.\n- **Etapa 2:** Análise de sua autoridade moral: desprovido de poder estatal coercitivo, o tribunal funcionou como instância de julgamento ético global, documentando atrocidades e mobilizando a consciência cívica internacional contra a impunidade das grandes potências.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D descreve com precisão a missão e o legado do Tribunal Russell."
    },
    {
        "id": "em-his-c34-q50",
        "difficulty": "alta",
        "enunciado": "A conexão causal e dialética entre as guerras de libertação anticolonial na África e a redemocratização de Portugal na década de 1970 é amplamente enfatizada pelos historiadores das transições políticas contemporâneas. Essa conexão manifestou-se no fato de que:",
        "alternativas": {
            "A": "o governo salazarista decidiu democratizar o país voluntariamente após assinar tratados de paz com a marinha sueca.",
            "B": "as tropas guerrilheiras da FRELIMO invadiram as cidades do Porto e de Lisboa e dissolveram a polícia metropolitana portuguesa.",
            "C": "a marinha militar dos Estados Unidos realizou um bloqueio naval permanente contra as costas portuguesas para exigir a restauração da monarquia.",
            "D": "a ditadura portuguesa ruiu em decorrência de revoltas camponesas que exigiam a expulsão de operários industriais da capital.",
            "E": "a eficácia militar e política das guerrilhas revolucionárias africanas (PAIGC, FRELIMO e MPLA) inviabilizou a vitória de Lisboa, desgastou o orçamento estatal e radicalizou os próprios oficiais intermediários do exército português (o Movimento das Forças Armadas - MFA), que derrubaram a ditadura na Revolução dos Cravos para pôr fim à guerra colonial."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da mútua determinação entre a Guerra Colonial e o fim da ditadura fascista mais longa da Europa ocidental (1926–1974).\n- **Etapa 2:** Identificação dos fatores críticos: os capitães portugueses perceberam na África a futilidade moral e militar de morrer por uma ditadura anacrônica; a vitória das guerrilhas no front acelerou diretamente a tomada do poder pelo MFA em 25 de abril de 1974.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E articula com rigor a interdependência histórica entre a luta africana e a liberdade portuguesa."
    },
    {
        "id": "em-his-c34-q51",
        "difficulty": "alta",
        "enunciado": "Ao fundarem a Organização da Unidade Africana (OUA) na cúpula de Adis Abeba em 1963, os chefes de Estado dos países africanos recém-independentes adotaram uma decisão diplomática crucial e pragmática: consagrar o princípio do 'uti possidetis' (a intangibilidade das fronteiras coloniais). O fundamento dessa decisão residia em:",
        "alternativas": {
            "A": "reconhecer que, apesar de arbitrárias e injustas, tentar redesenhar as fronteiras herdadas da colonização europeia para fazer coincidir etnias e Estados abriria uma caixa de Pandora de reivindicações territoriais sem fim, mergulhando todo o continente africano em um caos permanente de guerras intestinas generalizadas.",
            "B": "declarar que as fronteiras coloniais haviam sido traçadas por mandamento divino transmitido a sacerdotes etíopes.",
            "C": "entregar o redesenho das linhas limítrofes a uma comissão permanente de engenheiros navais da Bélgica.",
            "D": "estabelecer a extinção compulsória de todas as cidades capitais do continente para priorizar a vida nômade no deserto.",
            "E": "exigir que todos os países africanos adotassem as fronteiras territoriais dos impérios babilônicos da Antiguidade."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre os dilemas territoriais da diplomacia africana pós-colonial na fundação da OUA em 1963.\n- **Etapa 2:** Análise da escolha pragmática: líderes como Nyerere e Nasser sabiam que alterar as fronteiras provocaria milhares de conflitos étnicos; manter as fronteiras imperiais foi o preço amargo pago para evitar a anarquia bélica continental imediata.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A resume com perfeição a justificativa diplomática da aceitação do 'uti possidetis' na África."
    },
    {
        "id": "em-his-c34-q52",
        "difficulty": "alta",
        "enunciado": "Durante as primeiras décadas após a independência de Moçambique (1975), o governo socialista da FRELIMO foi confrontado por uma devastadora guerra civil travada contra a RENAMO (Resistência Nacional Moçambicana). A historiografia contemporânea demonstra que a RENAMO foi inicialmente:",
        "alternativas": {
            "A": "um movimento financiado por cooperativas de pescadores do Mar do Norte para proteger baleias encalhadas.",
            "B": "uma força paramilitar criada e patrocinada pelos serviços de inteligência dos regimes de supremacia branca racista da Rodésia e da África do Sul do Apartheid com o propósito de sabotar o Estado moçambicano e impedir que ele apoiasse guerrilheiros do CNA e da ZANU.",
            "C": "um sindicato de camponeses operários que defendiam a unificação de Moçambique com as províncias agrícolas da Islândia.",
            "D": "uma frota de navegadores a vela que buscava restaurar a monarquia portuguesa nas margens do Rio Zambeze.",
            "E": "uma aliança de mosteiros budistas que exigia a proibição da eletricidade em todas as cidades de Maputo."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da desestabilização regional promovida pelos regimes de minoria branca na África Austral contra os governos da Linha de Frente.\n- **Etapa 2:** Identificação das origens da RENAMO: criada pelos serviços de segurança da Rodésia de Ian Smith e posteriormente assumida por Pretória, atuou como instrumento de terra arrasada para punir Moçambique por acolher militantes que combatiam o Apartheid.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B explicita a dinâmica de intervenção externa que alimentou a sangrenta guerra civil moçambicana."
    },
    {
        "id": "em-his-c34-q53",
        "difficulty": "alta",
        "enunciado": "No famoso prefácio escrito para a obra Os Condenados da Terra (1961) de Frantz Fanon, o filósofo francês Jean-Paul Sartre desferiu um ataque impiedoso contra a má consciência do homem europeu ocidental. Sartre advertiu que:",
        "alternativas": {
            "A": "a cultura literária da França deveria ser adotada compulsoriamente em todas as aldeias da África Central.",
            "B": "os colonizadores franceses mereciam receber indenizações financeiras perpétuas pagas pelos governos do Terceiro Mundo.",
            "C": "a hipocrisia humanista europeia que falava em valores universais, razão e direitos do homem em suas capitais enquanto massacrava e escravizava os povos colonizados havia sido desmascarada, de modo que a violência anticolonial funcionava como a devolução inevitável da barbárie que a Europa exportara ao mundo.",
            "D": "as guerras de libertação anticoloniais deveriam ser interrompidas imediatamente para permitir o retorno de tropas imperiais a Argel.",
            "E": "as universidades europeias deveriam banir todos os livros que contivessem reflexões sobre o pensamento de Karl Marx."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Compreensão da intervenção filosófica de Jean-Paul Sartre no prefácio à obra máxima de Fanon.\n- **Etapa 2:** Análise da denúncia do humanismo burguês colonial: Sartre argumenta que a Europa forjou sua riqueza e suas belas teorias à custa da opressão colonial; os disparos dos colonizados nada mais eram do que o eco da violência imperialista voltando-se contra a metrópole.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com fidelidade o teor demolidor da crítica sartreana à hipocrisia colonial europeia."
    },
    {
        "id": "em-his-c34-q54",
        "difficulty": "alta",
        "enunciado": "A trágica Guerra de Biafra (1967–1970) na Nigéria tornou-se um dos primeiros conflitos pós-coloniais a chocar a opinião pública mundial através de imagens televisivas de milhares de crianças morrendo de inanição sob bloqueio militar. Esse conflito derivou do entrecruzamento entre:",
        "alternativas": {
            "A": "uma invasão territorial massiva deflagrada por frotas da marinha de guerra de Portugal.",
            "B": "uma revolta de camponeses cultivadores de trigo que exigiam a entrega de seus silos para companhias mercantis suíças.",
            "C": "uma disputa dinástica entre imperadores da dinastia Meiji e príncipes tradicionais da Índia ocidental.",
            "D": "a tentativa de secessão da região sudeste nigeriana (povoada majoritariamente pela etnia Ibo), motivada por perseguições étnicas e pelo controle das fabulosas jazidas de petróleo do Delta do Níger, reprimida com extrema dureza pelo governo federal com apoio de potências estrangeiras.",
            "E": "um decreto papal que declarava as florestas tropicais da Nigéria patrimônio perpétuo da coroa espanhola."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre as raízes da Guerra de Biafra no contexto pós-independência da Nigéria.\n- **Etapa 2:** Identificação dos fatores críticos: a artificialidade das fronteiras que uniu etnias distintas (Ibo, Hauçá e Iorubá), os pogroms contra os Ibos no norte e a disputa geoestratégica pelo petróleo atraíram interesses de empresas petrolíferas e resultaram no bloqueio da República de Biafra, ceifando mais de um milhão de vidas por fome.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D articula perfeitamente os elementos étnicos, econômicos e geopolíticos da tragédia de Biafra."
    },
    {
        "id": "em-his-c34-q55",
        "difficulty": "alta",
        "enunciado": "A política externa conduzida pelo primeiro-ministro indiano Jawaharlal Nehru no período pós-1947 buscou projetar a Índia como líder moral do Terceiro Mundo através da formulação dos 'Cinco Princípios da Coexistência Pacífica' (Panchsheel). Contudo, essa diplomacia idealista enfrentou um severo colapso em 1962 com:",
        "alternativas": {
            "A": "a invasão marítima das praias de Bombaim por divisões blindadas anfíbias dos Estados Unidos.",
            "B": "a dissolução compulsória do parlamento de Nova Déli decretada por comissões da Liga das Nações.",
            "C": "a entrega de todas as cidades do Himalaia ao controle aduaneiro de bancos mercantis de Londres.",
            "D": "a declaração unilateral de independência de todas as províncias do sul em favor do governo militar de Taiwan.",
            "E": "a eclosão da guerra fronteiriça sino-indiana de 1962 nas regiões montanhosas do Himalaia, na qual as forças militares chinesas derrotaram o exército indiano em disputas fronteiriças, quebrando a ilusão de fraternidade asiática incondicional."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise da política externa de Nehru e dos princípios do Panchsheel que pretendiam guiar a cooperação pacífica entre nações asiáticas.\n- **Etapa 2:** Exame do choque de 1962: divergências sobre a Linha McMahon no Himalaia e o asilo concedido pela Índia ao Dalai Lama levaram a China de Mao a atacar a fronteira, desferindo uma humilhante derrota militar em Nehru e sepultando o mito da harmonia pan-asiática automática.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E resume com propriedade o impacto geopolítico desestabilizador da guerra fronteiriça de 1962."
    },
    {
        "id": "em-his-c34-q56",
        "difficulty": "alta",
        "enunciado": "Historiadores contemporâneos dedicados à história ambiental colonial destacam que o processo de ocupação imperialista europeu na África e na Ásia impôs uma profunda degradação ecológica aos territórios dominados. Esse fenômeno caracterizou-se por:",
        "alternativas": {
            "A": "a introdução predatória de monoculturas de exportação em larga escala, o desmatamento massivo de florestas nativas para pastagens e ferrovias coloniais, a expulsão de populações camponesas ancestrais para solos áridos e esgotados e a apropriação predatória de reservas de caça, desestruturando os equilíbrios socioecológicos milenares dos povos nativos.",
            "B": "a obrigação de reflorestar todas as áreas desérticas com espécies exclusivas de pinheiros da Sibéria polar.",
            "C": "a proibição de caça comercial e a entrega de todas as florestas virgens à supervisão de ordens monásticas luteranas.",
            "D": "o fechamento compulsório de todas as minas de cobre e carvão na bacia do Rio Congo para proteger aves migratórias.",
            "E": "a conversão imediata de todas as cidades costeiras da Ásia ao uso exclusivo de energia eólica e solar em 1900."
        },
        "gabarito": "A",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação sobre a dimensão ambiental da dominação imperialista e da descolonização.\n- **Etapa 2:** Análise do impacto ecológico: a conversão de policulturas de subsistência sustentáveis em monoculturas predatórias voltadas à exportação esgotou nutrientes do solo, provocou erosão severa e tornou as sociedades nativas vulneráveis a secas e crises alimentares crônicas.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa A sintetiza os postulados da história ecológica crítica sobre o legado do colonialismo."
    },
    {
        "id": "em-his-c34-q57",
        "difficulty": "alta",
        "enunciado": "Em março de 1960, na cidade de Sharpeville, na África do Sul, a polícia do regime do Apartheid disparou contra uma multidão de manifestantes negros desarmados que protestavam pacificamente contra a infame 'Lei do Passe' (obrigatoriedade de carregar cadernetas de controle de trânsito interno), matando 69 pessoas. O impacto histórico desse massacre consistiu em:",
        "alternativas": {
            "A": "provocar a renúncia imediata de todos os governantes brancos e a extinção pacífica do Apartheid naquele mesmo ano.",
            "B": "convencer as lideranças do Congresso Nacional Africano (CNA), como Nelson Mandela, de que a resistência exclusivamente não violenta tornara-se inútil contra um regime despótico implacável, impulsionando a fundação da ala armada Umkhonto we Sizwe ('A Lança da Nação') e a deflagração da luta clandestina e de sabotagem.",
            "C": "determinar a entrega de todas as cidades sul-africanas à administração de tropas paraquedistas da França.",
            "D": "gerar um pacto voluntário de desarmamento geral assinado por sindicatos operários em favor de bancos suíços.",
            "E": "impor a conversão compulsória de toda a população da África do Sul ao catolicismo medieval espanhol."
        },
        "gabarito": "B",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Análise do divisor de águas provocado pelo Massacre de Sharpeville em 1960 na trajetória da resistência sul-africana.\n- **Etapa 2:** Exame da mudança de rota estratégica: a proibição do CNA e o assassinato de manifestantes civis fecharam os canais legais de contestação, levando Mandela e o comitê central do CNA a concluir que apenas a sabotagem e a luta armada forçariam o regime racista a ceder.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa B explicita com precisão histórica as repercussões políticas e táticas imediatas de Sharpeville."
    },
    {
        "id": "em-his-c34-q58",
        "difficulty": "alta",
        "enunciado": "A descolonização da Indonésia perante o império colonial dos Países Baixos (Holanda) entre 1945 e 1949 assumiu o caráter de uma sangrenta guerra de libertação nacional. A resistência indonésia liderada pelo patriota Sukarno destacou-se por:",
        "alternativas": {
            "A": "adotar o idioma holandês como língua obrigatória e entregar todas as minas de estanho a banqueiros de Londres.",
            "B": "renunciar a quaisquer forças armadas terrestres para depender exclusivamente de sentenças judiciais da corte de Haia.",
            "C": "proclamar a independência logo após a rendição do Japão em agosto de 1945 e resistir heroicamente a quatro anos de tentativas militares violentas da Holanda de reconquistar a colônia ('ações policiais'), até que a pressão internacional e o custo da guerrilha forçaram Haia a reconhecer a soberania nacional indonésia em 1949.",
            "D": "propor a divisão definitiva de todo o arquipélago indonésio em pequenas capitanias feudais administradas por Portugal.",
            "E": "estabelecer uma aliança militar formal unindo comandos da SS alemã a pescadores artesanais de Java."
        },
        "gabarito": "C",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Investigação da Guerra de Independência da Indonésia (1945–1949) contra o colonialismo holandês.\n- **Etapa 2:** Análise do desfecho: após a ocupação japonesa, Sukarno declarou a República; os holandeses tentaram esmagar a nova nação recorrendo a extrema violência, mas a guerrilha indonésia e ameaças de corte de fundos do Plano Marshall pelos EUA forçaram o reconhecimento da independência em 1949.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa C expõe com exatidão documental os episódios decisivos da libertação indonésia."
    },
    {
        "id": "em-his-c34-q59",
        "difficulty": "alta",
        "enunciado": "Ao refletir sobre a trajetória histórica do conceito de 'Terceiro Mundo' ao longo da segunda metade do século XX, os cientistas políticos e economistas contemporâneos observam que o conceito passou por profunda perda de homogeneidade analítica em virtude de:",
        "alternativas": {
            "A": "todas as nações asiáticas terem sido absorvidas pelo padrão monetário de cooperativas agrícolas da Escandinávia.",
            "B": "a extinção de qualquer fronteira alfandegária no hemisfério sul decretada por votação unânime da Liga das Nações.",
            "C": "a conversão compulsória de todas as cidades da África ao modelo de planejamento burocrático da Sibéria soviética.",
            "D": "a crescente diferenciação socioeconômica entre os próprios países periféricos — com a ascensão dos petro-Estados enriquecidos da OPEP, a rápida industrialização e modernização tecnológica dos 'Tigres Asiáticos' e de potências emergentes como China e Índia, em dramático contraste com nações empobrecidas e endividadas da África Subsaariana —, desfazendo a ilusão de um bloco econômico uniforme.",
            "E": "o encerramento de todas as transações comerciais oceânicas após a invenção de cabos submarinos telegráficos manuais."
        },
        "gabarito": "D",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Exame crítico da evolução do conceito de 'Terceiro Mundo' desde Bandung (1955) até a globalização do final do século XX.\n- **Etapa 2:** Análise da fragmentação econômica: enquanto alguns países saltaram para potências exportadoras de manufaturas e tecnologia de ponta ou gigantes do petróleo, outros enfrentaram fomes crônicas e Estados fragilizados, tornando a categoria genérica de 'Terceiro Mundo' obsoleta perante a complexidade do 'Sul Global'.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa D sintetiza de modo impecável a diversificação estrutural das periferias globais."
    },
    {
        "id": "em-his-c34-q60",
        "difficulty": "alta",
        "enunciado": "O balanço histórico global do processo de descolonização afro-asiática consagrou transformações estruturais definitivas na ordem internacional contemporânea. Assinale a proposição que sintetiza com precisão essas transformações:",
        "alternativas": {
            "A": "A restauração de monarquias absolutistas de confissão luterana em todas as capitais do Leste Europeu e a extinção de partidos operários.",
            "B": "A unificação territorial do continente asiático sob a tutela da marinha real da Grã-Bretanha e a cobrança de tributos em chá.",
            "C": "O isolamento completo da economia dos Estados Unidos e a conversão de todos os portos mundiais ao escambo feudal de sal.",
            "D": "A proibição de quaisquer investigações universitárias sobre sociologia e antropologia em todo o hemisfério sul.",
            "E": "O sepultamento definitivo da legitimidade da dominação colonial direta, a universalização do princípio da soberania nacional com a expansão da representatividade de povos outrora subalternizados na ONU, coexistindo com a persistência de assimetrias econômicas globais e a necessidade de descolonizar as matrizes epistêmicas e culturais do saber."
        },
        "gabarito": "E",
        "resolucao": "##### Resolução Detalhada:\n- **Etapa 1:** Síntese conclusiva dos legados históricos macroestruturais da descolonização afro-asiática.\n- **Etapa 2:** Avaliação das continuidades e rupturas: a dominação territorial e formal desfez-se, a maioria da população do mundo conquistou bandeira e assento na comunidade global; contudo, a emancipação plena segue incompleta, desafiada pelas estruturas do neocolonialismo e pelo imperativo de descolonização do pensamento.\n- **Etapa 3:** Conclusão e justificação da alternativa correta: a alternativa E contempla harmonicamente a magnitude política da vitória anticolonial e os desafios epistêmicos e materiais contemporâneos."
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
    lines.append('objeto_de_conhecimento: "O Fim dos Impérios Coloniais Europeus na África e na Ásia: O Enfraquecimento das Metrópoles Pós-Segunda Guerra e o Princípio de Autodeterminação dos Povos da Carta da ONU; A Conferência de Bandung (1955) na Indonésia e o Nascimento do Movimento dos Países Não Alinhados (\'Terceiro Mundo\'); As Vias de Emancipação: A Desobediência Civil e Não Violência de Mahatma Gandhi na Índia; As Guerras Sangrentas de Libertação: A Guerra da Argélia contra a França e as Guerras nas Colônias Portuguesas (Angola, Moçambique e Guiné-Bissau liderada por Amílcar Cabral); O Peso das Fronteiras Artificiais e as Guerras Civis Pós-Coloniais."')
    lines.append('ebook_fonte: "em-his-c34-descolonizacao-afro-asiatica-bandung-guerras-libertacao.md"')
    lines.append('habilidades: "EM13CHS102, EM13CHS201, EM13CHS204, EM13CHS502, EM13CHS603"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: A Descolonização Afro-Asiática: Conferência de Bandung, Não Alinhamento e Guerras de Libertação")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS102", "EM13CHS201", "EM13CHS204", "EM13CHS502", "EM13CHS603"]
    slug_objeto = "descolonizacao-afro-asiatica-bandung-guerras-libertacao"
    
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
    lines.append("- BETTS, Raymond F. *A Descolonização*. Lisboa: Edições 70, 2004.")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- CABRAL, Amílcar. *A Arma da Teoria: Textos Escolhidos*. São Paulo: Expressão Popular, 2023.")
    lines.append("- FANON, Frantz. *Os Condenados da Terra*. Juiz de Fora: Editora UFJF, 2005.")
    lines.append("- GANDHI, Mahatma. *Autobiografia: Minha Vida e Minhas Experiências com a Verdade*. São Paulo: Palas Athena, 1999.")
    lines.append("- HOBSBAWM, Eric J. *A Era dos Extremos: O Breve Século XX (1914-1991)*. São Paulo: Companhia das Letras, 1995.")
    lines.append("- HORNE, Alistair. *A Savage War of Peace: Algeria 1954-1962*. Nova York: New York Review Books, 2006.")
    lines.append("- NKRUMAH, Kwame. *Neocolonialism: The Last Stage of Imperialism*. Londres: Thomas Nelson & Sons, 1965.")
    lines.append("- SAID, Edward W. *Cultura e Imperialismo*. São Paulo: Companhia das Letras, 1995.")

    return "\n".join(lines)

def main():
    check_gab_distribution(questions)
    md_content = generate_markdown(questions)
    
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c34.md"
    dest_path = r"content/medio/volume-unico/historia/eixo-3-territorio-fronteiras/cap-34-descolonizacao-afro-asiatica-bandung-guerras-libertacao/ebooks/em-his-c34-descolonizacao-afro-asiatica-bandung-guerras-libertacao-exercicios.md"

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
        print("Sucesso absoluto! Capítulo 34 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {res.returncode}). Verifique os erros acima.")

if __name__ == "__main__":
    main()

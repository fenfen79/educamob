import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "O período compreendido entre 1871 e 1914 na Europa Ocidental ficou consagrado na história como a 'Paz Armada'. Esse conceito expressa a contradição caracterizada por:",
        [
            "Um longo intervalo sem conflitos militares diretos entre as grandes potências no solo europeu, coexistindo com uma corrida armamentista frenética e a formação de blocos militares antagônicos.",
            "A extinção total de todos os exércitos regulares europeus em benefício de tribunais internacionais de arbitragem laica.",
            "Um pacto de desarmamento naval assinado voluntariamente por todas as repúblicas da América do Sul e pela marinha da China.",
            "O fechamento de todas as fundições de aço e ferro na Alemanha para priorizar a fabricação exclusiva de brinquedos infantis.",
            "A conversão de todos os generais de cavalaria da França e da Prússia ao pacifismo religioso franciscano."
        ],
        "A",
        "A 'Paz Armada' combinou a aparente calmaria diplomática da Belle Époque europeia com gastos bélicos desmedidos (canhões Krupp, fuzis de repetição e navios couraçados), gerando uma atmosfera de vigilância e desconfiança mútua que desembocaria na guerra."
    ),
    # Q02 (B)
    (
        "A rivalidade econômica e geopolítica entre o Império Britânico e o Império Alemão no final do século XIX e início do século XX decorreu principalmente de:",
        [
            "Disputas religiosas entre o anglicanismo britânico e o calvinismo suíço na bacia do Rio Tâmisa.",
            "O vertiginoso crescimento industrial e siderúrgico da Alemanha unificada, somado ao projeto naval do kaiser Guilherme II de construir uma esquadra capaz de rivalizar com a Royal Navy.",
            "Tentativas do parlamento de Londres de transformar a cidade de Berlim em um protetorado colonial britânico.",
            "A proibição do uso de tecidos de algodão nos uniformes militares de todos os soldados do exército prussiano.",
            "A recusa da marinha alemã em exportar carvão mineral para as caravelas mercantes do reino de Portugal."
        ],
        "B",
        "Após 1871, a pujança industrial alemã superou as indústrias inglesas em setores de ponta; a decisão do Kaiser Guilherme II de adotar a Weltpolitik e disputar o domínio dos mares desafiou frontalmente a supremacia naval e comercial secular da Grã-Bretanha."
    ),
    # Q03 (C)
    (
        "O revanchismo francês contra a Alemanha, alimentado pela sociedade e pelo sistema escolar da França antes de 1914, teve como causa primordial:",
        [
            "A recusa dos livreiros alemães em publicar edições traduzidas dos poemas épicos de Homero.",
            "O apoio militar francês à expansão dos impérios nômades no deserto da Ásia Central.",
            "A derrota na Guerra Franco-Prussiana (1870-1871), que resultou na perda das ricas províncias industriais da Alsácia-Lorena e na proclamação humilhante do Império Alemão em Versalhes.",
            "A destruição total de todas as catedrais góticas da cidade de Paris por esquadrões de balões a vapor prussianos.",
            "A assinatura de um tratado secreto que transferia o porto de Marselha para armadores da marinha espanhola."
        ],
        "C",
        "A perda traumática da Alsácia e da Lorena e as pesadas indenizações impostas pela Prússia em 1871 criaram na cultura política francesa uma obsessão nacionalista de desforra militar e recuperação das províncias perdidas."
    ),
    # Q04 (D)
    (
        "A Península Balcânica era qualificada na geopolítica europeia pré-1914 como o 'Barril de Pólvora da Europa'. Essa instabilidade explosiva resultava de:",
        [
            "Secas climáticas extremas que congelavam permanentemente a foz do Rio Danúbio durante o verão.",
            "Um excesso de fábricas automatizadas de armas de fogo construídas por cooperativas de camponeses da Grécia.",
            "A ausência total de diversidade étnica ou religiosa em todos os povoados situados ao sul da cordilheira dos Cárpatos.",
            "O choque de interesses expansionistas entre a Áustria-Hungria e a Rússia, somado ao fervor nacionalista de povos eslavos (como os sérvios) que lutavam pela independência.",
            "A decisão do Papa de transformar toda a região em uma diocese autônoma desprovida de fronteiras civis."
        ],
        "D",
        "A decadência do Império Otomano abriu espaço para o avanço dos Habsburgos austríacos e o pan-eslavismo dos czares russos, colidindo com o nacionalismo sérvio que ambicionava unificar os eslavos do sul, gerando conflitos crônicos na região."
    ),
    # Q05 (E)
    (
        "O estopim conjuntural que acionou o sistema de alianças e provocou o início da Primeira Guerra Mundial em 28 de junho de 1914 foi:",
        [
            "O naufrágio do navio de passageiros Titanic após colidir com um bloco de gelo no Atlântico Norte.",
            "A explosão acidental de uma fábrica de fogos de artifício na capital do Império Russo em São Petersburgo.",
            "A invasão das praias da Normandia por destacamentos de mercenários da marinha imperial japonesa.",
            "O bombardeio de portos civis ingleses por dirigíveis Zeppelin que sobrevoavam o canal da Mancha.",
            "O assassinato do arquiduque Francisco Ferdinando, herdeiro do trono austro-húngaro, em Sarajevo, pelo nacionalista sérvio Gavrilo Princip."
        ],
        "E",
        "O atentado fatal contra Francisco Ferdinando e sua esposa em Sarajevo desatou a Crise de Julho: a Áustria-Hungria declarou guerra à Sérvia, ativando as mobilizações automáticas em cadeia da Rússia, Alemanha, França e Grã-Bretanha."
    ),
    # Q06 (A)
    (
        "As duas grandes coalizões militares que se enfrentaram no início da Primeira Guerra Mundial em agosto de 1914 eram:",
        [
            "A Tríplice Aliança (Alemanha, Áustria-Hungria e inicialmente Itália) e a Tríplice Entente (Grã-Bretanha, França e Rússia).",
            "A Liga das Nações e o Pacto de Varsóvia sob a liderança de embaixadores da corte de Madri.",
            "O Eixo Roma-Tóquio e os Aliados anglo-americanos liderados pelo general Douglas MacArthur.",
            "A Santa Aliança absolutista e a Internacional Comunista dos operários industriais de Chicago.",
            "A Confederação do Reno e a Armada Invencível comandada por vice-reis católicos de Lisboa."
        ],
        "A",
        "A Tríplice Aliança fora forjada por Bismarck nos anos 1880 (embora a Itália tenha mudado de lado em 1915 pelo Tratado de Londres), enquanto a Tríplice Entente consolidou-se em 1907 unindo Grã-Bretanha, França e Rússia em oposição ao poder germânico."
    ),
    # Q07 (B)
    (
        "Após o fracasso do Plano Schlieffen alemão e a interrupção do avanço germânico na Batalha do Marne (setembro de 1914), a frente ocidental entrou em uma nova fase caracterizada como:",
        [
            "Guerra de movimentos rápidos com uso de cavalarias ligeiras em manobras relâmpago pelas planícies.",
            "Guerra de Trincheiras (ou guerra de posição), na qual milhões de soldados viveram entrincheirados ao longo de 700 quilômetros sob bombardeios e lamaçal fétido.",
            "Guerra exclusivamente naval travada por submarinos nucleares nas águas profundas do Mar Báltico.",
            "Conflito aéreo travado unicamente por satélites e mísseis teleguiados nos céus da Europa Central.",
            "Cessar-fogo permanente que garantiu a assinatura imediata de um armistício definitivo na cidade de Genebra."
        ],
        "B",
        "Diante do poder devastador das metralhadoras e da artilharia, os exércitos cavaram valas contínuas do Mar do Norte à Suíça, transformando a guerra em um terrível impasse de atrito estático que durou de 1915 a 1918."
    ),
    # Q08 (C)
    (
        "A Primeira Guerra Mundial marcou a estreia do massacre humano em escala industrial. Dentre as inovações bélicas de destruição em massa introduzidas ou generalizadas no conflito, destacam-se:",
        [
            "Espadas de ferro forjado e armaduras medievais completas de placas de aço.",
            "Arcos longos de madeira de teixo e catapultas de pedras incandescentes.",
            "Metralhadoras automáticas de tiro rápido, gases asfixiantes tóxicos (como o gás mostarda), canhões pesados de longo alcance e tanques de guerra blindados.",
            "Armas laser com miras ópticas digitais desenvolvidas em laboratórios de informática de Berlim.",
            "Canoas de madeira monóxilas com remos manuais utilizadas nos combates oceânicos."
        ],
        "C",
        "O avanço da indústria e da química pesada transformou o campo de batalha: metralhadoras ceifavam infantarias abertas, a artilharia pulverizava defesas, e armas químicas (gás cloro e mostarda) asfixiavam combatentes nas trincheiras."
    ),
    # Q09 (D)
    (
        "O trauma psíquico e neurológico grave que acometeu centenas de milhares de combatentes nas trincheiras, provocado pelo impacto contínuo de dias de bombardeios ensurdecedores de artilharia, foi denominado na época de:",
        [
            "Delírio febril de trópicos.",
            "Tifo exantemático de campanha.",
            "Meningite epidêmica de casamata.",
            "Choque de granada (shell shock).",
            "Insolação solar de deserto."
        ],
        "D",
        "O 'shell shock' (choque de granada) foi uma das marcas mais desoladoras da violência industrializada: soldados apresentavam paralisias histéricas, tremores incontroláveis, mutismo e pânico crônico causados pelo terror incessante das explosões."
    ),
    # Q10 (E)
    (
        "As batalhas de Verdun e do Somme, travadas em 1916 no front ocidental, transformaram-se em símbolos supremos do horror da Primeira Guerra Mundial porque:",
        [
            "Resultaram na rendição voluntária e pacífica de todos os generais da corte imperial de Berlim.",
            "Foram decididas por meio de torneios esportivos entre soldados britânicos e alemães no Natal.",
            "Provaram a inutilidade de ferrovias e armas de fogo nos combates em terrenos acidentados.",
            "Culminaram na assinatura de um tratado de desarmamento geral mediado pelo governo da Suíça.",
            "Constituíram sangrias de desgaste humano estarrecedoras, ceifando mais de um milhão de baixas militares sem que as linhas de frente avançassem mais do que poucos quilômetros."
        ],
        "E",
        "Em Verdun, os alemães tentaram 'sangrar a França até a morte', custando mais de setecentas mil baixas de ambos os lados; no Somme, os britânicos perderam quase vinte mil homens no primeiro dia, demonstrando o custo humano desumano do atrito nas trincheiras."
    ),
    # Q11 (A)
    (
        "O ano de 1917 representou uma reviravolta decisiva no curso da Grande Guerra através de dois eventos fundamentais. Esses acontecimentos históricos foram:",
        [
            "A eclosão da Revolução Russa que culminou na saída da Rússia da guerra pelo Tratado de Brest-Litovsk, e a entrada militar e financeira dos Estados Unidos ao lado da Tríplice Entente.",
            "A declaração de guerra do Império do Japão contra os Estados Unidos e a invasão da Península Ibérica pela armada russa.",
            "A renúncia voluntária do rei da Grã-Bretanha em favor de um comitê de operários têxteis da cidade de Manchester.",
            "A anexação de toda a América do Sul pelas forças armadas imperiais da Áustria-Hungria.",
            "A abolição de todas as armas de fogo no continente europeu por determinação expressa do tribunal de Haia."
        ],
        "A",
        "A saída da Rússia bolchevique libertou tropas alemãs no front oriental, mas a entrada dos Estados Unidos forneceu um fluxo avassalador de novos soldados, créditos financeiros e suprimentos industriais que selou a derrota da Alemanha."
    ),
    # Q12 (B)
    (
        "A justificativa imediata que levou o presidente norte-americano Woodrow Wilson a solicitar ao Congresso a declaração de guerra contra a Alemanha em abril de 1917 esteve relacionada a:",
        [
            "Um ataque aéreo de aviões alemães que destruiu as pontes suspensas da cidade de Nova York.",
            "A decretação pela Alemanha da guerra submarina irrestrita que afundava navios mercantes neutros no Atlântico, somada à interceptação do Telegrama Zimmermann.",
            "A exigência das cortes de Londres para que os bancos dos EUA assumissem as dívidas da coroa espanhola.",
            "Uma invasão de tropas austro-húngaras que desembarcaram nas praias do estado da Califórnia.",
            "A recusa do governo de Berlim em aceitar o pagamento de empréstimos em barras de prata boliviana."
        ],
        "B",
        "O afundamento de navios mercantes norte-americanos por submarinos alemães e a descoberta do Telegrama Zimmermann (onde a Alemanha oferecia apoio ao México para recuperar o Texas caso entrasse na guerra contra os EUA) arrastaram Washington para o conflito."
    ),
    # Q13 (C)
    (
        "O colapso interno da Alemanha em outubro e novembro de 1918, que precipitou a assinatura do Armistício, foi deflagrado fundamentalmente por:",
        [
            "A invasão maciça de tropas da infantaria russa que tomaram a chancelaria imperial de Berlim.",
            "Um terremoto de alta magnitude que destruiu todas as indústrias químicas do vale do Rio Ruhr.",
            "O esgotamento econômico, a fome provocada pelo bloqueio naval britânico e o motim de marinheiros em Kiel que desencadeou a Revolução Alemã e a fuga do Kaiser.",
            "A ordem do Papa proibindo os soldados alemães de comparecerem aos postos de combate nas trincheiras.",
            "A doação voluntária de todas as fábricas alemãs para os bancos de investimento da cidade de Chicago."
        ],
        "C",
        "Estrangulada pelo bloqueio marítimo britânico e com a população passando fome, a Alemanha explodiu em revolta quando os marinheiros de Kiel se amotinaram; conselhos operários proclamaram a República, forçando a fuga de Guilherme II e o Armistício em 11 de novembro."
    ),
    # Q14 (D)
    (
        "A Primeira Guerra Mundial provocou a desintegração definitiva de quatro impérios dinásticos milenares que dominavam a Europa e o Oriente Médio. Foram eles os Impérios:",
        [
            "Britânico, Francês, Espanhol e Português.",
            "Japonês, Chinês, Coreano e Mongol.",
            "Sueco, Dinamarquês, Holandês e Belga.",
            "Russo, Alemão, Austro-Húngaro e Otomano.",
            "Romano, Bizantino, Persa e Carolíngio."
        ],
        "D",
        "A conflagração destruiu quatro coroas imperiais históricas: os Romanov na Rússia (1917), os Hohenzollern na Alemanha (1918), os Habsburgos na Áustria-Hungria (1918) e a dinastia otomana na Turquia (1922), redesenhando o mapa da Eurásia."
    ),
    # Q15 (E)
    (
        "O Tratado de Versalhes, assinado em 28 de junho de 1919 pelas potências vencedoras, continha cláusulas punitivas draconianas contra a Alemanha. A cláusula que gerou maior revolta moral no povo alemão foi:",
        [
            "A obrigação de adotar o idioma francês como língua oficial em todas as universidades públicas de Berlim.",
            "A exigência de que todos os cidadãos alemães trabalhassem gratuitamente na colheita de arroz na Ásia.",
            "A proibição do consumo de batatas e cereais em todo o território da Europa Central por cinquenta anos.",
            "A entrega perpétua de todas as crianças alemãs para adoção obrigatória em lares do Reino Unido.",
            "O Artigo 231 (a Cláusula da Culpa Única), que declarava a Alemanha a única responsável por todas as perdas e danos causados pela guerra."
        ],
        "E",
        "O Artigo 231 estabeleceu que a Alemanha era a culpada exclusiva pela conflagração, servindo de justificativa jurídica para impor-lhe reparações astronômicas (132 bilhões de marcos-ouro), perda de colônias e duras amputações territoriais."
    ),
    # Q16 (A)
    (
        "Dentre as imposições territoriais e militares estabelecidas contra a Alemanha no Tratado de Versalhes (1919), inclui-se:",
        [
            "A devolução da Alsácia-Lorena à França, a criação do Corredor Polonês e a redução do exército a no máximo 100 mil soldados profissionais sem aviação ou tanques.",
            "A anexação imediata de todo o território da Áustria e da Hungria sob a tutela de generais prussianos.",
            "A doação de todas as fábricas têxteis da Saxônia para as companhias de comércio do porto de Lisboa.",
            "A transferência da capital federal alemã para uma base naval britânica no Mar do Norte.",
            "A permissão para que o exército alemão construísse a maior frota de submarinos nucleares do planeta."
        ],
        "A",
        "Versalhes desarmou a Alemanha (exército limitado a 100 mil homens, renânia desmilitarizada, sem frota militar de submarinos ou força aérea), devolveu a Alsácia-Lorena aos franceses e abriu o Corredor Polonês até Danzig, isolando a Prússia Oriental."
    ),
    # Q17 (B)
    (
        "O Acordo Secreto Sykes-Picot, firmado em maio de 1916 entre os diplomatas Mark Sykes (Grã-Bretanha) e François Georges-Picot (França), teve como consequência geopolítica maior no Oriente Médio:",
        [
            "A criação pacífica e soberana de um único grande império árabe democrático e secular liderado pelo Xarife de Meca.",
            "A partilha arbitrária do espólio territorial do Império Otomano entre as duas potências coloniais, gerando o Sistema de Mandatos e inventando fronteiras artificiais como as do Iraque e da Síria.",
            "A entrega de todos os poços de petróleo da península arábica ao controle militar da marinha da Rússia czarista.",
            "A proibição de instalação de qualquer tipo de ferrovia ou porto moderno em todo o território da Mesopotâmia.",
            "A expulsão de todos os funcionários e diplomatas ocidentais de cidades sagradas como Jerusalém e Bagdá."
        ],
        "B",
        "Ao traçar linhas retas no mapa sem respeitar povos e etnias locais, Sykes-Picot rasgou as promessas de independência feitas aos árabes e dividiu o Oriente Médio em mandatos: a França ficou com Síria e Líbano, e a Inglaterra com Iraque, Transjordânia e Palestina."
    ),
    # Q18 (C)
    (
        "A Declaração Balfour, emitida pelo ministro das relações exteriores britânico Arthur Balfour em novembro de 1917, gerou repercussões históricas duradouras ao anunciar:",
        [
            "O apoio oficial do governo britânico à devolução da ilha de Chipre para a soberania do Império Otomano.",
            "A renúncia de todas as potências europeias à posse de canais fluviais e portos mercantes no Mar Vermelho.",
            "O favorecimento da Coroa britânica ao estabelecimento na Palestina de um 'Lar Nacional para o Povo Judeu', sem prejuízo dos direitos civis e religiosos das comunidades não-judaicas existentes.",
            "A proibição terminantemente de qualquer migração humana entre os continentes europeu e asiático.",
            "A transferência perpétua do controle da cidade de Jerusalém para a administração direta da marinha francesa."
        ],
        "C",
        "A Declaração Balfour legitimou politicamente as aspirações do movimento sionista internacional, ao mesmo tempo em que semeou tensões territoriais insolúveis com as populações árabes palestinas locais ao longo de todo o século XX."
    ),
    # Q19 (D)
    (
        "O romance clássico 'Nada de Novo no Front' (1929), escrito pelo veterano alemão Erich Maria Remarque, consagrou-se como uma das maiores obras da literatura sobre a guerra ao retratar:",
        [
            "A exaltação triunfalista da coragem militar dos generais que planejavam ataques nas capitais metropolitanas.",
            "A defesa da expansão territorial germânica como um dever sagrado de purificação de todas as raças humanas.",
            "A superioridade tecnológica dos tanques britânicos como prova da racionalidade moral do capitalismo ocidental.",
            "A desilusão existencial, o horror cotidiano do massacre nas trincheiras e a destruição interior de uma 'geração perdida' de jovens manipulados pela propaganda patriótica.",
            "A vitória dos conselhos operários sobre os sistemas industriais na fabricação de fardas de camuflagem de inverno."
        ],
        "D",
        "Narrado sob a ótica do soldado Paul Bäumer, o livro desconstrói a farsa cívica dos professores e líderes que empurraram a juventude para o moedor de carne das trincheiras, revelando o trauma incurável e a perda de sentido da geração sobrevivente."
    ),
    # Q20 (E)
    (
        "Em sua obra 'A Era dos Extremos', o historiador britânico Eric Hobsbawm conceitua o período inaugurado em 1914 como o início do 'Breve Século XX' e a 'Era da Catástrofe' porque a Primeira Guerra Mundial:",
        [
            "Promoveu a imediata harmonia pacífica entre todas as classes sociais em todos os países do continente europeu.",
            "Eliminou todas as dívidas bancárias internacionais e erradicou a pobreza nas periferias do planeta.",
            "Restaurou a autoridade moral incontestável das potências coloniais perante as populações exploradas da África e Ásia.",
            "Foi um confronto de curta duração com baixas humanas desprezíveis que fortaleceu as dinastias absolutistas do século XIX.",
            "Destruiu as certezas do liberalismo burguês oitocentista, converteu a vida humana em estatística de moedores industriais e abriu as portas para as convulsões revolucionárias e os totalitarismos do século XX."
        ],
        "E",
        "Hobsbawm assinala que a Grande Guerra encerrou o longo século XIX liberal e otimista: ao naturalizar a morte em massa e a militarização total da sociedade e da economia, forjou o terreno fértil para a violência desmedida dos fascismos e da Segunda Guerra."
    )
]

inter_list = [
    # Q21 (A)
    (
        "Ao analisar a eclosão da Primeira Guerra Mundial, o historiador francês Marc Ferro destaca o fenômeno do 'entusiasmo guerreiro' de agosto de 1914. Essa mobilização psicológica coletiva das populações europeias decorreu de:",
        [
            "Décadas de condicionamento nacionalista sistemático operado pelos sistemas de ensino público obrigatório, pela imprensa de massas e pelas instituições militares, que incutiram a convicção de que a guerra seria curta, nobre e purificadora.",
            "Um decreto do tribunal internacional de Genebra que obrigava todos os poetas e filósofos a se alistarem na marinha sob pena de morte.",
            "A promessa formal dos banqueiros de Londres de que todos os soldados que fossem ao combate receberiam barras de ouro puríssimo no Natal.",
            "Uma rebelião operária transnacional que pretendia abolir todas as fronteiras nacionais e fundar comunas socialistas no Cáucaso.",
            "A distribuição gratuita de aparelhos de rádio e televisores modernos que transmitiam desfiles militares nas praças das vilas rurais."
        ],
        "A",
        "Marc Ferro demonstrou como o chauvinismo patriótico inculcado desde a infância pelas escolas laicas e pela imprensa fez com que até partidos socialistas (que juravam greve geral contra o conflito) votassem créditos de guerra, e jovens corressem cantando para as trincheiras."
    ),
    # Q22 (B)
    (
        "O Plano Schlieffen, concebido pelo alto comando militar alemão para ser executado no início das hostilidades em 1914, baseava-se na seguinte premissa estratégica:",
        [
            "Invadir a Rússia em uma marcha relâmpago de inverno antes de realizar qualquer movimento militar na fronteira francesa.",
            "Derrotar a França em uma campanha ofensiva fulminante em poucas semanas mediante a invasão da Bélgica neutra, para em seguida transferir todas as forças de ferrovia para o front oriental contra a lenta mobilização do Império Russo.",
            "Aguardar passivamente que a marinha britânica desembarcasse seus fuzileiros nos portos industriais da cidade de Hamburgo.",
            "Bombardear unicamente as cidades portuárias do sul da Itália para forçar o governo de Roma a abandonar a neutralidade armada.",
            "Construir uma muralha contínua de concreto ao longo de todo o curso do Rio Reno para impedir o trânsito de trens a vapor."
        ],
        "B",
        "O general Alfred von Schlieffen projetou evitar a guerra em duas frentes simultâneas: nocautear a França rapidamente passando pela Bélgica e cercar Paris em quarenta dias; com a França subjugada, o exército alemão voltaria suas forças contra o colosso russo atrasado."
    ),
    # Q23 (C)
    (
        "A eclosão da Primeira Guerra Mundial colocou em xeque o internacionalismo operário preconizado pela Segunda Internacional Socialista. Essa crise política manifestou-se no fato de que:",
        [
            "Todos os sindicatos fabris da Europa Ocidental decidiram apoiar militarmente o governo do imperador da Áustria-Hungria.",
            "Os líderes socialistas organizaram um levante armado conjunto que tomou o controle de todos os portos mercantes do Mar do Norte.",
            "A maioria esmagadora dos partidos social-democratas europeus traiu seus juramentos pacifistas prévios e votou a favor dos créditos de guerra de seus próprios governos burgueses nacionais, sucumbindo à onda de histeria nacionalista.",
            "Os operários das indústrias químicas alemãs destruíram voluntariamente todos os seus arsenais para doar matérias-primas aos soldados da França.",
            "A Segunda Internacional foi dissolvida por determinação direta de uma comissão de generais reformados da cavalaria russa."
        ],
        "C",
        "Antes de 1914, os congressos socialistas prometiam responder à guerra com uma greve geral revolucionária internacional. Em agosto de 1914, a solidariedade de classe ruiu perante o patriotismo cego: socialistas franceses e alemães votaram o orçamento da guerra ('União Sagrada')."
    ),
    # Q24 (D)
    (
        "A Batalha de Gallipoli (1915), travada na península dos Dardanelos, opôs tropas do Império Britânico (com grande participação de australianos e neozelandeses do corpo ANZAC) e da França ao Império Otomano. O objetivo estratégico aliado frustrado nessa campanha era:",
        [
            "Anexar a capital do Japão para abrir uma rota de exportação de seda para os portos da Austrália.",
            "Destruir a totalidade das reservas de carvão mineral existentes no território da África do Sul.",
            "Conquistar as minas de diamantes de Kimberley e transferir seus lucros para a corte de Lisboa.",
            "Conquistar o controle dos estreitos de Bósforo e Dardanelos, tomar Istambul e reabrir uma rota marítima segura de abastecimento direto para o Império Russo no Mar Negro.",
            "Impor o desarmamento imediato de todas as esquadras navais pertencentes às repúblicas da América Latina."
        ],
        "D",
        "Concebida por Winston Churchill, a ofensiva em Gallipoli visava derrubar o Império Otomano e abrir os estreitos turcos para socorrer a combalida Rússia czarista; contudo, a tenaz resistência turca (liderada por Mustafa Kemal Atatürk) infligiu uma derrota humilhante aos aliados."
    ),
    # Q25 (E)
    (
        "O conceito de 'Guerra Total', que se consolidou historicamente durante a Primeira Guerra Mundial, diferenciava-se dos conflitos convencionais anteriores do século XIX porque:",
        [
            "Os combates eram travados unicamente por cavaleiros profissionais sem o uso de armas de fogo ou equipamentos mecânicos.",
            "As potências envolvidas concordaram em poupar integralmente a economia e as instalações industriais de todas as cidades.",
            "Os governos proibiram a participação de qualquer mulher no mercado de trabalho fabril ou em serviços de retaguarda médica.",
            "A guerra durou apenas três semanas e resolveu-se mediante um torneio oratório pacífico na sede da Liga Hanseática.",
            "Toda a sociedade, a indústria, a ciência, as finanças e a força de trabalho civil (com maciça entrada feminina nas fábricas de munições) foram mobilizadas integralmente para o esforço bélico, apagando a distinção clássica entre combatentes e civis."
        ],
        "E",
        "Na Guerra Total, a retaguarda industrial tornou-se tão vital quanto o front: governos controlaram matérias-primas, racionaram alimentos, censuraram a imprensa e empregaram milhões de mulheres nas indústrias bélicas (as 'munitionettes'), enquanto o bloqueio naval mirava matar civis de inanição."
    ),
    # Q26 (A)
    (
        "A participação do Brasil na Primeira Guerra Mundial (1917-1918) esteve diretamente associada a acontecimentos navais e geopolíticos atlânticos. Essa intervenção brasileira caracterizou-se por:",
        [
            "O envio de uma Divisão Naval em Operações de Guerra (DNOG) ao Atlântico e de uma missão médica militar à França, após o afundamento de navios mercantes nacionais (como o vapor Paraná) por submarinos alemães.",
            "O desembarque de cinquenta mil soldados da infantaria do exército nas praias da Normandia para assaltar as linhas de trincheiras alemãs.",
            "A anexação definitiva de todas as colônias alemãs na África Ocidental por tropas da marinha do Rio de Janeiro.",
            "A assinatura de um pacto de cooperação bélica secreta entre o presidente Wenceslau Brás e o kaiser Guilherme II da Alemanha.",
            "O fechamento de todos os portos marítimos do litoral sudeste para embarcações mercantes dos Estados Unidos e da Grã-Bretanha."
        ],
        "A",
        "Após o afundamento de navios mercantes por submarinos alemães no Atlântico, o Brasil rompeu a neutralidade e declarou guerra à Alemanha em outubro de 1917, enviando a esquadra da DNOG para patrulhar o mar entre Dacar e Gibraltar e uma missão de cirurgiões à Europa."
    ),
    # Q27 (B)
    (
        "O Tratado de Brest-Litovsk, assinado em março de 1918 entre o novo governo soviético bolchevique e as Potências Centrais, impôs duríssimas condições à Rússia revolucionária, consistindo em:",
        [
            "A entrega voluntária da cidade de Moscou para ser administrada por oficiais da marinha imperial japonesa.",
            "A perda de cerca de um terço da população do antigo império czarista, com a cessão territorial da Ucrânia, Polônia, Finlândia e dos Países Bálticos para a esfera de controle germânica.",
            "O retorno imediato do czar Nicolau II ao trono absoluto sob a proteção de generais do exército britânico.",
            "A renúncia dos bolcheviques a qualquer reforma agrária em território soviético para devolver terras a nobres franceses.",
            "A fusão do exército vermelho com as frotas de guerra da armada imperial austro-húngara."
        ],
        "B",
        "Para cumprir o mandato popular de 'Paz, Pão e Terra' e salvar a revolução em perigo, Lênin aceitou assinar o humilhante tratado imposto pela Alemanha, abrindo mão de gigantescas áreas produtivas agrícolas e minerais do leste europeu."
    ),
    # Q28 (C)
    (
        "A crise econômica de hiperinflação que devastou a República de Weimar na Alemanha em 1923 esteve diretamente enraizada nas exigências financeiras do Tratado de Versalhes (1919). Essa conexão manifestou-se na:",
        [
            "Decisão dos bancos alemães de queimar todas as suas reservas de ouro para forçar a adesão ao padrão da prata chinesa.",
            "Proibição do uso de cédulas bancárias decretada por uma comissão militar chefiada por generais da marinha russa.",
            "Incapacidade do Estado alemão de honrar as astronômicas indenizações de guerra de 132 bilhões de marcos-ouro, a invasão militar francesa do vale do Ruhr e a emissão desenfreada de moeda que desvalorizou o marco a zero.",
            "Transferência de todas as linhas férreas do interior da Prússia para cooperativas camponesas da Dinamarca.",
            "Recusa do parlamento britânico em aceitar mercadorias manufaturadas procedentes dos estaleiros de Hamburgo."
        ],
        "C",
        "O peso insuportável das reparações de Versalhes provocou o calote de 1923; tropas francesas ocuparam militarmente o coração industrial do Ruhr, e a resistência passiva dos operários levou o governo a imprimir montanhas de papel-moeda, gerando a hiperinflação catastrófica."
    ),
    # Q29 (D)
    (
        "A criação da Liga das Nações (ou Sociedade das Nações) na Conferência de Paz de Paris em 1919, proposta nos '14 Pontos' do presidente Woodrow Wilson, nasceu fragilizada e incapaz de conter novas agressões imperialistas porque:",
        [
            "O governo do Japão baniu a participação de qualquer diplomata que não pertencesse à nobreza dos samurais imperiais.",
            "A sede da instituição foi construída em uma ilha desabitada no mar Ártico desprovida de linhas de telégrafo.",
            "Todos os países vencedores concordaram em extinguir suas próprias forças armadas logo após a conferência.",
            "Os Estados Unidos recusaram-se a ratificar o Tratado de Versalhes e não ingressaram na entidade devido ao isolacionismo do Senado, e a instituição não possuía forças armadas próprias para impor suas decisões.",
            "A organização subordinou suas resoluções exclusivamente aos decretos clericais emitidos pelos bispos de Roma."
        ],
        "D",
        "O Senado norte-americano rejeitou a adesão à Liga das Nações, recolhendo os EUA ao isolacionismo; somada à exclusão inicial da Alemanha e da União Soviética e à ausência de poder bélico próprio, a Liga revelou-se ineficaz para barrar o militarismo dos anos 1930."
    ),
    # Q30 (E)
    (
        "A célebre lenda da 'punhalada pelas costas' (Dolchstoßlegende), amplamente difundida entre os militares alemães derrotados e explorada pela propaganda nazista de Hitler na década de 1920, sustentava que:",
        [
            "O exército alemão havia sido traído por generais franceses que fingiram aliança militar na Batalha de Verdun.",
            "As forças armadas alemãs haviam sido desarmadas por destacamentos de mercenários espanhóis nos pântanos do Marne.",
            "O kaiser Guilherme II havia vendido suas esquadras navais para armadores do porto de Montevidéu antes do início das hostilidades.",
            "A derrota fora provocada pelo uso de aviões britânicos que lançaram pós soníferos sobre os regimentos de infantaria prussianos.",
            "O exército alemão permanecia invicto no campo de batalha e teria sido traído na retaguarda civil por políticos democratas, socialistas e judeus que proclamaram a República e assinaram o Armistício."
        ],
        "E",
        "Como as tropas alemãs ainda combatiam em solo francês e belga quando o Armistício foi assinado, generais conservadores (como Hindenburg e Ludendorff) forjaram a mentira conspiratória de que a culpa da derrota não fora militar, mas fruto de uma traição interna da retaguarda."
    ),
    # Q31 (A)
    (
        "O impacto da Primeira Guerra Mundial sobre a condição feminina nas sociedades ocidentais produziu profundas transformações socioculturais. Esse desdobramento manifestou-se em:",
        [
            "A entrada massiva de milhões de mulheres nas indústrias fabris de munições, nos transportes públicos e nos serviços administrativos para substituir os homens no front, impulsionando a conquista do direito de voto feminino no pós-guerra em países como a Grã-Bretanha e a Alemanha.",
            "A proibição compulsória de que qualquer mulher exercesse profissões fora do ambiente doméstico aprovada pelos parlamentos europeus.",
            "A obrigação imposta a todas as mães de família de servirem na linha de frente dos batalhões de tanques blindados.",
            "A extinção de todas as escolas e faculdades para moças em todo o território da Europa Ocidental.",
            "O banimento completo do uso de automóveis e telefones por cidadãs do sexo feminino nas capitais aliadas."
        ],
        "A",
        "A mobilização total exigiu os braços femininos para manter as metrópoles funcionando e as armas sendo forjadas; essa ruptura com o confinamento doméstico burguês deslegitimou a exclusão política, culminando na conquista do voto feminino (sufrágio) no pós-guerra imediato."
    ),
    # Q32 (B)
    (
        "A partilha arbitrária do Oriente Médio entre a Grã-Bretanha e a França pelo Acordo Sykes-Picot (1916) desestruturou as sociedades árabes tradicionais ao:",
        [
            "Garantir a total autonomia aduaneira e a distribuição gratuita de terras férteis aos camponeses beduínos.",
            "Inventar fronteiras artificiais desenhadas com régua no mapa que ignoravam laços confessionais, clânicos e históricos, aprisionando sunitas, xiitas e curdos sob o mesmo Estado (como no Iraque) e separando nações milenares.",
            "Promover a conversão forçada de todas as famílias muçulmanas ao cristianismo maronita sob a guarda de bispos de Paris.",
            "Proibir qualquer tipo de extração ou refino de petróleo nas províncias costeiras do Golfo Pérsico.",
            "Subordinar a administração de todas as mesquitas históricas ao controle exclusivo da corte monárquica de Londres."
        ],
        "B",
        "Ao desenhar fronteiras em linhas retas para acomodar a cobiça colonial por petróleo e rotas navais, franceses e britânicos criaram Estados artificialmente heterogêneos (como o Iraque unindo curdos, sunitas e xiitas), plantando as raízes das guerras contemporâneas."
    ),
    # Q33 (C)
    (
        "A famosa advertência do Marechal Ferdinand Foch ao tomar conhecimento dos termos punitivos do Tratado de Versalhes em 1919 — 'Isto não é uma paz; é um armistício de vinte anos' — fundamentava-se na seguinte análise presciente:",
        [
            "O general francês acreditava que a Alemanha se aliaria aos Estados Unidos para invadir militarmente a Grã-Bretanha em cinco anos.",
            "Foch considerava que a devolução da Alsácia-Lorena à França havia enfraquecido as indústrias pesadas do carvão de Lorena.",
            "O tratado humilhava, desarmava e espoliava economicamente a Alemanha sem destruir seu potencial industrial de recuperação futura, criando um sentimento nacionalista de revanche e ressentimento que fatalmente explodiria em uma nova conflagração mundial.",
            "O comandante militar desejava a entrega perpétua de todo o território europeu para ser governado por monarcas espanhóis.",
            "Foch temia que as repúblicas da América do Sul declarassem guerra conjunta à França caso as indenizações fossem cobradas."
        ],
        "C",
        "Foch compreendeu que Versalhes fora dura demais para permitir a conciliação e branda demais para impedir que uma nação de mais de 60 milhões de habitantes, com parque industrial intacto e ódio reprimido, se rearmasse para a desforra — exatamente vinte anos antes de 1939."
    ),
    # Q34 (D)
    (
        "O impacto da Gripe Espanhola de 1918-1919 sobre os exércitos e as populações civis durante a fase final da Grande Guerra caracterizou-se por:",
        [
            "Atingir unicamente os soldados que lutavam nas frotas de guerra da armada imperial do Japão.",
            "Ser erradicada imediatamente após a assinatura de um decreto sanitário promulgado pelo chanceler de Berlim.",
            "Ser uma epidemia transmitida deliberadamente por balões aerostáticos franceses sobre as cidades portuárias dos Estados Unidos.",
            "Uma letalidade avassaladora que vitimou dezenas de milhões de seres humanos pelo globo (mais do que as próprias mortes em combate da guerra), fustigando as tropas nas trincheiras e acelerando a exaustão física e material da Alemanha.",
            "Provocar o encerramento de todas as atividades agrícolas e industriais em todas as províncias do continente africano."
        ],
        "D",
        "A pandemia de gripe viral de 1918 espalhou-se rapidamente pelos canais militares globais; soldados debilitados nas trincheiras enlameadas foram presas fáceis, matando entre cinquenta e cem milhões de pessoas no mundo e golpeando duramente as reservas alemãs."
    ),
    # Q35 (E)
    (
        "A dissolução do Império Austro-Húngaro dos Habsburgos em 1918 resultou em uma profunda reconfiguração do mapa da Europa Central e Oriental, consagrando:",
        [
            "A unificação de todas as províncias do Danúbio sob uma única monarquia parlamentar dinamarquesa.",
            "A entrega perpétua de todas as terras agrícolas húngaras para a administração de bancos da corte de Viena.",
            "O fechamento de todas as fronteiras nacionais e a extinção de qualquer tipo de comércio marítimo no Mar Adriático.",
            "A criação de um império teocrático católico subordinado diretamente às leis eclesiásticas do Vaticano.",
            "O surgimento de novos Estados nacionais soberanos (como a Tchecoslováquia, a Áustria republicana, a Hungria independente e o Reino dos Sérvios, Croatas e Eslovenos — futura Iugoslávia)."
        ],
        "E",
        "O mosaico imperial multinacional dos Habsburgos desintegrou-se em repúblicas e reinos independentes baseados no princípio das nacionalidades (Tchecoslováquia, Iugoslávia, Áustria e Hungria), herdando tensões étnicas e de fronteira que continuariam ao longo do século XX."
    ),
    # Q36 (A)
    (
        "A transformação geopolítica que converteu os Estados Unidos na maior potência credora e financeira do planeta após a Primeira Guerra Mundial decorreu de:",
        [
            "Ter entrado tardiamente na guerra com seu território intacto, exportando trilhões de dólares em manufaturas e alimentos e concedendo vultosos empréstimos a juros para os países europeus devastados, deslocando o centro financeiro mundial de Londres para Wall Street.",
            "Ter confiscado a totalidade das reservas de ouro e diamantes de todas as nações do continente europeu durante o Tratado de Versalhes.",
            "Ter abolido a circulação de moeda fiduciária interna para exigir que todos os pagamentos mundiais fossem efetuados em trigo de exportação.",
            "Ter conquistado militarmente e anexado as ilhas da Grã-Bretanha e o território da França ao final da conferência de Paris.",
            "Ter renunciado a qualquer investimento industrial moderno para se dedicar exclusivamente à agricultura artesanal comunitária."
        ],
        "A",
        "Enquanto a Europa saiu da guerra com suas indústrias destruídas, milhões de mortos e endividada até o pescoço, os EUA lucraram vendendo suprimentos a crédito sem terem sofrido nenhuma destruição física em seu solo, tornando-se o grande credor do mundo."
    ),
    # Q37 (B)
    (
        "O emprego sistemático de gases asfixiantes e vesicantes na Primeira Guerra Mundial (como na Segunda Batalha de Ypres em abril de 1915) expressou o lado mais sinistro da associação entre ciência e militarismo. Esse uso levou a:",
        [
            "Adoção imediata de roupas de praia de algodão cru por todos os batalhões de cavalaria aliada.",
            "A obrigatoriedade do uso universal de máscaras de gás com filtros químicos de carvão ativado nas trincheiras e posterior proibição do uso de armas químicas pelo Protocolo de Genebra de 1925.",
            "A renúncia de todas as faculdades de medicina e química da Alemanha à realização de pesquisas sobre substâncias sintéticas.",
            "O bombardeio voluntário das fábricas de sabão de Paris por marinheiros rebeldes da marinha mercante espanhola.",
            "A substituição definitiva de todas as armas de fogo portáteis por espadas de madeira polida nos campos de batalha."
        ],
        "B",
        "O horror do gás mostarda e cloro (que queimava pulmões, causava sufocamento atroz e cegueira permanente) exigiu máscaras protetoras e chocou a consciência mundial, resultando na condenação internacional de armas químicas no Protocolo de Genebra (1925)."
    ),
    # Q38 (C)
    (
        "A crise do sistema de 'Mandatos da Liga das Nações' no Oriente Médio pós-1919 revelou que esse mecanismo jurídico foi, na prática:",
        [
            "Um modelo revolucionário de autogestão socialista operária administrado por conselhos de trabalhadores beduínos.",
            "Um plano de fraternidade pacífica que entregou todas as jazidas de petróleo para fundações beneficentes da Suíça.",
            "Uma fachada jurídica formal que disfarçou a partilha colonial imperialista tradicional da Grã-Bretanha e da França sobre os povos árabes do antigo Império Otomano.",
            "Uma iniciativa da corte imperial russa para restaurar as rotas da seda do período medieval na Mesopotâmia.",
            "Uma comissão parlamentar com voto paritário entre todos os chefes de tribos que aboliu a exploração de matérias-primas na região."
        ],
        "C",
        "Criados sob o pretexto de preparar 'povos ainda não aptos para governar a si mesmos', os Mandatos operaram como protetorados coloniais clássicos onde ingleses e franceses exploraram petróleo, reprimiram revoltas nacionalistas e ditaram fronteiras."
    ),
    # Q39 (D)
    (
        "O fracasso dos '14 Pontos de Wilson' na Conferência de Paz de Paris em 1919 evidenciou a profunda divergência de interesses entre a diplomacia norte-americana e as potências europeias vencedoras. Essa divergência residiu no fato de que:",
        [
            "Woodrow Wilson exigia a execução sumária de todos os cidadãos alemães nas praças centrais de Berlim.",
            "A Grã-Bretanha e a França exigiam a entrega de todo o território dos Estados Unidos para a corte de Londres.",
            "Wilson defendia a doação de todas as reservas de ouro da Europa para mosteiros budistas do Himalaia.",
            "Enquanto o presidente dos EUA defendia uma 'paz sem vencedores' baseada na autodeterminação dos povos e na redução de barreiras econômicas, a França de Clemenceau e a Grã-Bretanha impuseram uma paz punitiva de espoliação territorial e reparações vingativas.",
            "As potências europeias recusaram-se a aceitar qualquer indenização financeira em marcos da Alemanha imperial."
        ],
        "D",
        "Wilson pregava o liberalismo internacionalista e a reconciliação para evitar novas guerras; contudo, a França (que sofrera o peso da destruição em seu território) e a Inglaterra impuseram termos revanchistas que transformaram Versalhes em um instrumento de ódio."
    ),
    # Q40 (E)
    (
        "Em perspectiva panorâmica da história contemporânea, a Primeira Guerra Mundial (1914-1918) constituiu a grande fratura civilizatória do mundo ocidental porque:",
        [
            "Provocou o enriquecimento espontâneo e uniforme de todos os trabalhadores agrícolas e operários fabris do planeta.",
            "Restaurou a monarquia absolutista em todas as capitais das repúblicas da América do Norte e da Europa.",
            "Eliminou todas as formas de preconceito racial e nacionalismo bélico nos sistemas educacionais das metrópoles.",
            "Foi um evento sem consequências geopolíticas duradouras que preservou intactas as fronteiras imperiais do século XIX.",
            "Desmantelou a ordem burguesa liberal do século XIX, industrializou a morte em massa em escala sem precedentes, derrubou quatro impérios dinásticos e plantou as sementes do ressentimento totalitário que desembocariam na Segunda Guerra Mundial."
        ],
        "E",
        "A Grande Guerra destruiu o otimismo racionalista da Belle Époque: ao matar mais de vinte milhões de pessoas e humilhar os vencidos com fronteiras artificiais e dívidas espoliadoras, abriu a 'Era dos Extremos' e armou o cenário inevitável da guerra de 1939-1945."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere a reflexão do historiador Eric Hobsbawm sobre o significado histórico da Grande Guerra:\n\n'A Primeira Guerra Mundial inaugurou a Era do Massacre. O que surpreendia não era apenas o número inacreditável de mortos — mais de um milhão e meio de franceses, quase dois milhões de alemães, mais de setecentos mil britânicos —, mas a absoluta banalização da matança industrializada nas trincheiras, que destruiu a ilusão de que a civilização burguesa europeia representava o ápice da moralidade e do progresso humano.'\n(HOBSBAWM, Eric J. A Era dos Extremos. Adaptado).\n\nA partir da análise crítica do trecho e dos condicionantes materiais da Primeira Guerra Mundial, conclui-se que:",
        [
            "O conflito representou a quebra civilizatória da modernidade ocidental, ao colocar o aparato técnico, químico e fabril da Segunda Revolução Industrial a serviço da aniquilação sistemática de vidas humanas, desfazendo o mito iluminista do progresso moral contínuo.",
            "A carnificina decorreu da total ausência de armamentos modernos, uma vez que as tropas lutavam exclusivamente com instrumentos agrícolas rústicos nas pradarias.",
            "As mortes de combatentes foram fruto unicamente de epidemias de sarampo trazidas por marinheiros mercantes da América do Sul.",
            "As lideranças militares de ambos os lados demonstraram profundo respeito ético pelos direitos individuais ao proibirem o uso de armas de repetição rápida.",
            "A sociedade burguesa europeia saiu fortalecida moralmente da guerra, consagrando a superioridade ética inabalável dos impérios coloniais perante o resto do mundo."
        ],
        "A",
        "- **Etapa 1:** Hobsbawm identifica na Primeira Guerra Mundial a cesura fundamental da civilização ocidental: a perda da inocência moral do liberalismo burguês.\n- **Etapa 2:** A ciência e a indústria, antes celebradas na Belle Époque como arautos da emancipação humana, foram convertidas em engrenagens de matança mecanizada (metralhadoras, gases venenosos, bombardeios de saturação).\n- **Etapa 3:** A alternativa A expressa com exatidão a tese do autor sobre a falência do mito do progresso contínuo; as demais formulam contradições flagrantes com o registro documental."
    ),
    # Q42 (B)
    (
        "Considere o Artigo 231 do Tratado de Versalhes (1919):\n\n'Os Governos Aliados e Associados declaram, e a Alemanha reconhece, que a Alemanha e seus aliados são responsáveis, por tê-los causado, por todas as perdas e danos sofridos pelos Governos Aliados e Associados e seus nacionais em consequência da guerra que lhes foi imposta pela agressão da Alemanha e de seus aliados.'\n(TRATADO DE VERSALHES, Art. 231. 1919).\n\nA imposição da 'Cláusula da Culpa Única' exerceu qual impacto estrutural sobre a vida política e psicológica da República de Weimar?",
        [
            "Consolidou a reconciliação fraterna imediata entre as juventudes alemã e francesa em torno de ideais socialistas pan-europeus.",
            "Foi vivenciada pela sociedade alemã como um 'Diktat' humilhante e ilegítimo, funcionando como base de ressentimento nacionalista intensamente explorada pela extrema-direita nazista para sabotar a democracia de Weimar e exigir a vingança militar.",
            "Permitiu que o governo republicano de Berlim recebesse empréstimos sem juros concedidos voluntariamente pela presidência da França.",
            "Levou à extinção pacífica de todos os partidos nacionalistas e militaristas da Alemanha nas eleições parlamentares de 1920.",
            "Garantiu a conservação de todas as colônias alemãs na África sob a administração de diplomatas da corte de Viena."
        ],
        "B",
        "- **Etapa 1:** A leitura do Artigo 231 explicita a tentativa das potências vencedoras (especialmente a França) de atribuir à Alemanha a responsabilidade moral e penal exclusiva pelo conflito.\n- **Etapa 2:** O estigma da culpa única e as indenizações astronômicas asfixiaram a frágil República de Weimar, alimentando o mito da 'punhalada pelas costas' e fornecendo a Hitler a matéria-prima ideológica para mobilizar as massas rumo ao rearmamento e à Segunda Guerra.\n- **Etapa 3:** A alternativa B traduz fielmente o consenso historiográfico sobre o impacto destrutivo de Versalhes na política alemã."
    ),
    # Q43 (C)
    (
        "Sobre a partilha do Oriente Médio após o colapso do Império Otomano e o Acordo Sykes-Picot (1916), analise as afirmativas:\n\nI. O diplomata britânico Mark Sykes e o francês François Georges-Picot negociaram secretamente a divisão do espólio otomano, traçando linhas retas artificiais que recortaram o mapa do Oriente Médio em zonas de controle e influência direta de suas respectivas metrópoles.\nII. As potências coloniais honraram integralmente as promessas de unificação e independência soberana feitas aos líderes árabes (como o Xarife Hussein) em troca de sua rebelião armada contra os turcos-otomanos.\nIII. A imposição do Sistema de Mandatos da Liga das Nações concedeu à França o domínio sobre a Síria e o Líbano, e à Grã-Bretanha o controle da Mesopotâmia (Iraque), da Transjordânia e da Palestina, semeando tensões étnicas e religiosas duradouras.\n\nEstá correto o que se afirma em:",
        [
            "I, apenas.",
            "II, apenas.",
            "I e III, apenas.",
            "II e III, apenas.",
            "I, II e III."
        ],
        "C",
        "- **Etapa 1:** A afirmativa I é verdadeira: o Acordo Sykes-Picot de 1916 foi uma convenção secreta imperialista que dividiu a região com caneta e régua antes mesmo do término das hostilidades.\n- **Etapa 2:** A afirmativa II é falsa: a Grã-Bretanha traiu solenemente a liderança árabe de Hussein de Meca e Lawrence da Arábia, frustrando o projeto de um grande Reino Árabe unificado para instalar mandatos coloniais próprios.\n- **Etapa 3:** A afirmativa III é verdadeira: o Sistema de Mandatos legalizou a tutela militar e econômica anglo-francesa na Síria, Líbano, Iraque e Palestina, gerando fronteiras artificiais. Portanto, apenas I e III estão corretas."
    ),
    # Q44 (D)
    (
        "Considere o trecho do romance antibelicista de Erich Maria Remarque, 'Nada de Novo no Front' (1929):\n\n'Nós éramos homens jovens de dezoito ou vinte anos que mal começávamos a amar a vida e o mundo; e tivemos de atirar nisso tudo. A primeira granada que explodiu acertou em cheio os nossos corações. Fomos arrancados de qualquer atividade, do esforço, do progresso. Não acreditamos mais em nada disso; acreditamos unicamente na guerra.'\n(REMARQUE, Erich Maria. Nada de Novo no Front. Adaptado).\n\nA partir da sensibilidade estética e da experiência histórica expressa no romance, constata-se que a obra denuncia:",
        [
            "O despreparo físico dos soldados que recusavam o uso de armas de fogo por razões de afinidade teológica com os generais rivais.",
            "A incompetência da marinha russa que se recusou a navegar pelo Oceano Atlântico para salvar as tropas de infantaria alemãs.",
            "A necessidade imperativa de aumentar os orçamentos de guerra e restaurar os duelos medievais de espadas de ferro nas escolas públicas.",
            "A fraude criminosa dos discursos nacionalistas e patrióticos de mestres e autoridades que doutrinaram a juventude para servir de bucha de canhão nas trincheiras, forjando uma 'geração perdida' mutilada existencialmente pelo trauma bélico.",
            "A superioridade moral da disciplina militar germânica que teria garantido a felicidade incondicional de todos os operários no pós-guerra."
        ],
        "D",
        "- **Etapa 1:** O excerto literário de Remarque capta o niilismo e a devastação psicológica que desabaram sobre a juventude combatente da Primeira Guerra Mundial.\n- **Etapa 2:** A obra critica abertamente a manipulação cívico-pedagógica exercida pelos mais velhos (professores burgueses como Kantorek) que venderam a guerra como aventura heroica e empurraram adolescentes para o desespero do gás e da mutilação.\n- **Etapa 3:** A alternativa D condensa o núcleo da denúncia antimilitarista do romance; as demais trazem leituras desconexas ou apologias militaristas contrárias ao espírito do texto."
    ),
    # Q45 (E)
    (
        "A análise da Batalha do Somme (1916), na qual o exército britânico sofreu quase vinte mil mortos no primeiro dia de ofensiva, elucida as razões do impasse sangrento no front ocidental. Esse impasse tático derivava da:",
        [
            "Superioridade das técnicas de cavalaria clássica montada que derrotavam facilmente metralhadoras e peças de artilharia pesada.",
            "Recusa dos generais aliados em utilizar qualquer tipo de munição real em respeito aos feriados da corte monárquica.",
            "Destruição imediata de todas as ferrovias continentais provocada pela escassez de hulha mineral no vale do Reno.",
            "Assinatura de um pacto secreto de cavalheirismo entre oficiais nobres que proibiam disparos contra tropas a céu aberto.",
            "Assimetria brutal entre uma doutrina militar ofensiva anacrônica (cargas frontais de infantaria em massa a passo firme) e a formidável superioridade das tecnologias defensivas industriais da época (metralhadoras automáticas protegidas em casamatas, arame farpado e barragens de artilharia)."
        ],
        "E",
        "- **Etapa 1:** A tragédia do Somme expôs a cegueira tática do generalato tradicional (como Haig), educado nas doutrinas do século XIX de avanço de infantaria em linha cerrada após bombardeio preparatório.\n- **Etapa 2:** Os defensores alemães abrigavam-se em casamatas subterrâneas de concreto; assim que a artilharia cessava, subiam com metralhadoras automáticas Maxim e fuzilavam com facilidade os soldados que marchavam em campo aberto na Terra de Ninguém.\n- **Etapa 3:** A alternativa E sintetiza com precisão a defasagem mortal entre tática ofensiva arcaica e tecnologia defensiva industrializada; as outras opções contêm disparates históricos."
    ),
    # Q46 (A)
    (
        "A saída da Rússia da Primeira Guerra Mundial após a Revolução Bolchevique de 1917 e a posterior assinatura do Tratado de Brest-Litovsk (1918) decorreram fundamentalmente da:",
        [
            "Incapacidade estrutural do regime czarista de sustentar uma guerra industrializada moderna, que gerou descalabro logístico, fome generalizada nas cidades e colapso das forças armadas, impulsionando a vitória dos bolcheviques sob a bandeira de 'Paz, Pão e Terra'.",
            "Decisão pessoal do czar Nicolau II de coroar o imperador da Alemanha como novo soberano de todas as repúblicas soviéticas.",
            "Recusa voluntária dos soldados russos em combater para fundar comunidades monásticas ortodoxas nas montanhas da Crimeia.",
            "Ordem expedida pelo presidente Woodrow Wilson exigindo a rendição imediata de todas as tropas do exército imperial russo.",
            "Conquista militar da cidade de Petrogrado por esquadras navais enviadas pela marinha de guerra do Uruguai."
        ],
        "A",
        "- **Etapa 1:** A Rússia czarista entrou na guerra como o império mais atrasado e agrário das grandes potências, sofrendo milhões de baixas militares sem armamentos suficientes e com transportes colapsados.\n- **Etapa 2:** A crise de abastecimento e a miséria urbana derrubaram o czarismo em fevereiro de 1917; em outubro, os bolcheviques de Lênin canalizaram o anseio incondicional das massas pela paz imediata para consolidar o poder soviético.\n- **Etapa 3:** A alternativa A expressa com exatidão a dinâmica socioeconômica e revolucionária da saída russa; as outras alternativas trazem hipóteses anacrônicas ou fantasiosas."
    ),
    # Q47 (B)
    (
        "A entrada dos Estados Unidos na Primeira Guerra Mundial em abril de 1917 é frequentemente analisada pela historiografia contemporânea sob a ótica dos interesses financeiros e industriais de Wall Street. Essa perspectiva fundamenta-se no fato de que:",
        [
            "Os bancos norte-americanos haviam financiado com bilhões de marcos a compra de canhões pesados fabricados pela indústria bélica de Berlim.",
            "Bancos e conglomerados dos EUA haviam concedido empréstimos colossais e fornecido montanhas de suprimentos à Grã-Bretanha e à França; uma derrota da Entente causaria um calote financeiro catastrófico na economia norte-americana.",
            "O governo de Washington pretendia anexar militarmente todo o litoral atlântico do continente europeu para fundar novas capitanias hereditárias.",
            "As companhias petrolíferas norte-americanas desejavam impedir que qualquer navio a vapor navegasse nas águas do mar Mediterrâneo.",
            "O presidente Woodrow Wilson pertencia à corte aristocrática dos Hohenzollern e agia secretamente em favor do kaiser da Alemanha."
        ],
        "B",
        "- **Etapa 1:** Durante os primeiros três anos de guerra, os Estados Unidos mantiveram neutralidade formal, mas lucraram fabulosamente exportando petróleo, aço, trigo e munições para a França e a Grã-Bretanha.\n- **Etapa 2:** Os bancos norte-americanos (liderados pela casa J.P. Morgan) tornaram-se os grandes credores da Entente; a ameaça da vitória alemã após o colapso russo colocava em risco o recebimento dessas dívidas bilionárias, tornando a intervenção bélica uma necessidade de segurança econômica nacional.\n- **Etapa 3:** A alternativa B condensa perfeitamente a base material do envolvimento militar norte-americano desmistificando o discurso puramente idealista."
    ),
    # Q48 (C)
    (
        "O impacto da tecnologia química durante a Primeira Guerra Mundial — notadamente na Batalha de Ypres (1915) com a introdução de gases venenosos — gerou uma ruptura nos padrões éticos de combate bélico. A esse respeito, constata-se que:",
        [
            "Os gases foram recebidos com entusiasmo pela opinião pública mundial como armas ecológicas que preservavam as cidades de destruição física.",
            "O uso de armas químicas acelerou a imediata rendição incondicional de todas as marinhas de guerra da Europa Ocidental.",
            "A transformação da indústria química em fabricante de agentes asfixiantes e vesicantes em larga escala inaugurou a guerra biológica e química industrializada, provocando mortes horríveis por asfixia interna e sequelas permanentes nos sobreviventes.",
            "Os compostos químicos utilizados nas trincheiras eram substâncias naturais inofensivas destinadas unicamente a iluminar o campo de batalha durante a noite.",
            "As Convenções de Haia de 1899 e 1907 foram rigorosamente respeitadas por todos os governos, que baniram voluntariamente o uso de gases tóxicos."
        ],
        "C",
        "- **Etapa 1:** A Segunda Batalha de Ypres (abril de 1915) quebrou as proibições internacionais da Convenção de Haia ao liberar nuvens de gás cloro contra as linhas aliadas.\n- **Etapa 2:** O posterior desenvolvimento do gás mostarda pelas indústrias químicas converteu o ar em arma de massacre asfixiante e corrosiva de tecidos biológicos, inaugurando o terror das armas de destruição em massa na era moderna.\n- **Etapa 3:** A alternativa C descreve fielmente a dimensão tecnológica e desumanizadora das armas químicas na Grande Guerra; as demais contêm falsidades notórias."
    ),
    # Q49 (D)
    (
        "A análise da geopolítica dos Bálcãs no período que antecedeu a Primeira Guerra Mundial revela como o choque entre os impérios austro-húngaro e russo articulou-se com o projeto da 'Grande Sérvia'. Essa articulação manifestou-se no fato de que:",
        [
            "A monarquia dos Habsburgos financiava a expansão das sociedades secretas sérvias com o intuito de proclamar a república em Viena.",
            "O Império Russo recusava qualquer contato diplomático com os povos eslavos do sul em virtude de divergências sobre o cultivo do trigo.",
            "O governo imperial da Alemanha mantinha tratados de defesa militar perpétua com todos os líderes camponeses da cidade de Belgrado.",
            "A Sérvia liderava a luta pela unificação dos povos eslavos do sul (iugoslavos) contra o domínio de Viena na Bósnia, contando com o apoio do pan-eslavismo da Rússia dos Romanov que pretendia alcançar uma saída estratégica para o mar Mediterrâneo.",
            "Os países balcânicos assinaram um armistício que transferiu a soberania de toda a península para o parlamento da cidade de Paris."
        ],
        "D",
        "- **Etapa 1:** A Sérvia emergiu das Guerras Balcânicas como o polo de atração nacionalista dos eslavos meridionais, colidindo com a Áustria-Hungria, que havia anexado a Bósnia em 1908.\n- **Etapa 2:** O czarismo russo patrocinava as ambições sérvias em nome da fraternidade pan-eslava e da fé ortodoxa, visando enfraquecer os otomanos e os Habsburgos para assegurar a saída naval russa pelos estreitos de Bósforo e Dardanelos.\n- **Etapa 3:** A alternativa D condensa perfeitamente a dinâmica que transformou os Bálcãs no estopim da guerra mundial."
    ),
    # Q50 (E)
    (
        "O impacto da Primeira Guerra Mundial sobre as colônias africanas e asiáticas dependentes dos impérios britânico e francês abalou as bases do Neocolonialismo porque:",
        [
            "Todas as metrópoles europeias concederam independência imediata e pacífica a todas as suas colônias logo após o Armistício de 1918.",
            "Os povos colonizados recusaram terminantemente fornecer combatentes ou matérias-primas para as metrópoles durante o conflito.",
            "Os soldados africanos e indianos foram proibidos de portar armas de fogo para preservar a autoridade da polícia colonial metropolitana.",
            "As potências europeias transferiram suas capitais administrativas para as cidades de Calcutá e Dacar ao longo do conflito.",
            "Centenas de milhares de africanos e asiáticos lutaram nos fronts europeus defendendo a liberdade das metrópoles, desmitificando a pretensa superioridade invencível do homem branco e impulsionando os primeiros movimentos nacionalistas organizados de descolonização."
        ],
        "E",
        "- **Etapa 1:** Grã-Bretanha e França mobilizaram mais de dois milhões de soldados coloniais (indianos, senegaleses, argelinos, vietnamitas) para lutar nas trincheiras europeias e fornecer matérias-primas essenciais.\n- **Etapa 2:** Ao testemunharem a barbárie autodestrutiva dos 'homens brancos civilizados' matando-se mutuamente na lama, os soldados colonizados perderam a deferência reverencial pelo colonizador e voltaram a suas terras exigindo direitos de cidadania e soberania nacional.\n- **Etapa 3:** A alternativa E expressa com precisão o impacto na gestação dos movimentos anticoloniais do século XX; as outras opções sustentam independências precoces ou recusas inexistentes."
    ),
    # Q51 (A)
    (
        "A imposição do princípio da 'autodeterminação dos povos' na Conferência de Paz de Paris (1919), defendido nos '14 Pontos de Wilson', foi aplicada com flagrante duplicidade e hipocrisia pelas potências imperialistas. Essa duplicidade expressou-se no fato de que:",
        [
            "O princípio foi utilizado para legitimar a desintegração dos impérios centrais derrotados na Europa (Áustria-Hungria e Otomano), mas foi olimpicamente negado às populações coloniais da África, da Ásia e do Oriente Médio, que permaneceram subjugadas sob novos mandatos coloniais.",
            "A Conferência libertou integralmente todas as colônias do Império Britânico, mas manteve as repúblicas da América Latina sob tutela espanhola.",
            "O governo dos Estados Unidos aboliu imediatamente a Doutrina Monroe e retirou todas as suas bases militares da América Central.",
            "A França concordou em ceder a cidade portuária de Marselha para ser administrada por delegados sindicais da Índia britânica.",
            "O imperador da Alemanha foi nomeado presidente vitalício da Liga das Nações com aprovação do Senado norte-americano."
        ],
        "A",
        "- **Etapa 1:** Os '14 Pontos' proclamavam solenemente o direito sagrado de cada nacionalidade escolher seu próprio destino político soberano.\n- **Etapa 2:** Essa regra só valeu para enfraquecer os impérios derrotados na Europa Central (criando Polônia, Tchecoslováquia, etc.); quando delegações de povos coloniais (como os vietnamitas liderados pelo jovem Ho Chi Minh em Paris) reivindicaram a autodeterminação, foram sumariamente ignoradas pelas potências vitoriosas.\n- **Etapa 3:** A alternativa A expressa com exatidão a duplicidade colonialista consagrada em Paris."
    ),
    # Q52 (B)
    (
        "A Revolução Alemã de novembro de 1918, iniciada pelo motim dos marinheiros da frota de Kiel e pela formação de conselhos de operários e soldados ('Räte'), provocou qual alteração política basilar no Estado alemão?",
        [
            "A coroação solene de um novo monarca absolutista pertencente à dinastia dos Habsburgos.",
            "A abdicação do Kaiser Guilherme II, a queda da monarquia dos Hohenzollern e a proclamação da República parlamentar democrática (a República de Weimar).",
            "A fusão da Alemanha com a República da França para formar um império confederado sob comando militar conjunto.",
            "A entrega imediata de todo o território prussiano para ser administrado por generais da marinha russa czarista.",
            "O fechamento de todos os sindicatos operários e a proibição da realização de eleições parlamentares por cinquenta anos."
        ],
        "B",
        "- **Etapa 1:** A recusa dos marinheiros de Kiel em obedecer à ordem suicida dos almirantes de atacar a frota britânica no outono de 1918 deflagrou uma insurreição popular generalizada na Alemanha.\n- **Etapa 2:** Sob a ameaça de uma revolução bolchevique nos moldes russos, o chanceler Max von Baden anunciou a abdicação do Kaiser Guilherme II (que fugiu para o exílio nos Países Baixos) e transferiu o governo para o social-democrata Friedrich Ebert, proclamando a República de Weimar.\n- **Etapa 3:** A alternativa B sintetiza com precisão a queda da monarquia alemã e a emergência da República de Weimar."
    ),
    # Q53 (C)
    (
        "A política britânica de 'Bloqueio Naval' no Mar do Norte durante a Primeira Guerra Mundial estendeu as fronteiras da guerra diretamente contra a população civil alemã. Essa medida caracterizou-se por:",
        [
            "Proibir unicamente a navegação de embarcações que transportassem armamentos de artilharia pesada.",
            "Permitir o livre ingresso de alimentos frescos em todos os portos marítimos do norte da Alemanha.",
            "Minar e interditar as rotas marítimas internacionais para impedir o ingresso de matérias-primas e gêneros alimentícios na Alemanha, provocando a inanição e a morte de mais de setecentos mil civis alemães por desnutrição e doenças crônicas.",
            "Garantir a distribuição gratuita de grãos de trigo para as famílias rurais da província da Baviera.",
            "Transferir a administração das alfândegas navais da Grã-Bretanha para o controle da Sociedade da Cruz Vermelha."
        ],
        "C",
        "- **Etapa 1:** A Royal Navy utilizou seu poderio superior para declarar todo o Mar do Norte como zona militar de guerra, interceptando e confiscando até navios de países neutros que transportavam alimentos para a Alemanha.\n- **Etapa 2:** O chamado 'Bloqueio da Fome' estendeu-se até 1919 (mesmo após o Armistício), gerando uma crise de inanição devastadora (o inverno dos nabos de 1916-1917) que ceifou a vida de centenas de milhares de civis alemães e quebrou o moral da retaguarda.\n- **Etapa 3:** A alternativa C descreve fielmente as consequências humanitárias do bloqueio naval britânico."
    ),
    # Q54 (D)
    (
        "A questão do 'Corredor Polonês' e da cidade livre de Danzig, estipulada no Tratado de Versalhes (1919), constituiu um foco de tensão territorial que repercutiu criticamente no período entreguerras. Essa medida caracterizou-se por:",
        [
            "Unificar pacificamente as economias da Alemanha e da Polônia sob uma única constituição republicana laica.",
            "Ceder à Alemanha a totalidade das bacias carboníferas situadas nas montanhas dos Cárpatos.",
            "Proibir terminantemente que qualquer cidadão polonês pudesse navegar nas águas do Mar Báltico.",
            "Conceder à recém-recriada República da Polônia uma faixa territorial de acesso soberano ao mar, separando geograficamente a Prússia Oriental do restante do território da Alemanha.",
            "Transferir a administração dos portos da cidade de Danzig para o controle direto da armada real da Espanha."
        ],
        "D",
        "- **Etapa 1:** Para cumprir a promessa de Wilson de dar à Polônia restabelecida um acesso independente ao Mar Báltico, Versalhes recortou o território germânico.\n- **Etapa 2:** O Corredor Polonês dividiu a Alemanha em duas partes desconexas, deixando a Prússia Oriental isolada do restante do país e transformando o porto de maioria alemã de Danzig em cidade-livre administrada pela Liga das Nações.\n- **Etapa 3:** A alternativa D condensa a cláusula territorial que gerou ódio constante na sociedade alemã e serviu de pretexto direto para a invasão nazista de 1º de setembro de 1939."
    ),
    # Q55 (E)
    (
        "A transformação do Império Otomano na República da Turquia após o término da Primeira Guerra Mundial esteve diretamente vinculada à liderança do general Mustafa Kemal Atatürk. Essa transição caracterizou-se por:",
        [
            "A restauração do califado islâmico absolutista com subordinação direta das leis civis ao Corão sagrado.",
            "A entrega voluntária da cidade de Istambul para a administração militar permanente da coroa de Portugal.",
            "O retorno pacífico de todas as províncias do Oriente Médio para o comando militar dos sultões otomanos.",
            "A abolição total de todas as escolas laicas e a proibição do uso de caracteres ocidentais na imprensa diária.",
            "A resistência militar vitoriosa contra o Tratado de Sèvres (que retalhava a Anatólia), a abolição do Sultanato e do Califado e a implantação de um Estado republicano, laico, moderno e de feição ocidentalizada."
        ],
        "E",
        "- **Etapa 1:** O Tratado de Sèvres (1920) imposto pelos aliados reduzia a Turquia a um minúsculo enclave no planalto anatólico sob tutela militar estrangeira.\n- **Etapa 2:** Liderando a Guerra de Independência Turca, Atatürk derrotou os invasores gregos e impôs a revisão do acordo no Tratado de Lausanne (1923), fundando a moderna República da Turquia com reformas laicas profundas (adoção do alfabeto latino, voto feminino e laicização do Estado).\n- **Etapa 3:** A alternativa E descreve com rigor a transição republicana e laica da Turquia contemporânea."
    ),
    # Q56 (A)
    (
        "A análise da produção industrial durante a Primeira Guerra Mundial revela uma alteração profunda no papel econômico do Estado liberal clássico do século XIX. Essa mutação manifestou-se no:",
        [
            "Abandono da doutrina do 'laissez-faire' e na intervenção maciça do Estado na economia (planejamento da produção fabril bélica, controle de preços, racionamento alimentar e direcionamento compulsório da mão de obra), inaugurando o chamado 'capitalismo de guerra'.",
            "Fechamento voluntário de todas as indústrias estatais em benefício do comércio livre irrestrito de produtos agrícolas.",
            "Cancelamento de todas as tarifas alfandegárias portuárias em todo o continente europeu durante os anos do conflito.",
            "Confinamento do papel do Estado unicamente à segurança pública urbana e à oração litúrgica nos templos católicos.",
            "Ato de doação de todas as fábricas têxteis da Europa para sindicatos operários instalados na América do Sul."
        ],
        "A",
        "- **Etapa 1:** A magnitude do conflito exigia milhões de projéteis diários e suprimentos gigantescos que o mercado livre concorrencial não conseguia coordenar espontaneamente.\n- **Etapa 2:** Governos como o britânico (Ministério de Munições de Lloyd George) e o alemão (planejamento de Walther Rathenau) assumiram o controle direto da economia, fixando cotas industriais, salários e preços e alocando recursos de forma centralizada.\n- **Etapa 3:** A alternativa A expressa a passagem do liberalismo manchesteriano para o 'capitalismo de guerra' corporativo e intervencionista."
    ),
    # Q57 (B)
    (
        "A intervenção diplomática e territorial das potências imperialistas no Oriente Médio após a Grande Guerra produziu uma fragmentação sociopolítica crônica conhecida pelos historiadores como a 'balcanização árabe'. Esse fenômeno expressou-se em:",
        [
            "Uma federação democrática e estável de repúblicas árabes que aboliu a exploração de petróleo na região.",
            "A criação deliberada de múltiplos pequenos Estados artificiais dependentes, com fronteiras incongruentes traçadas pelas metrópoles europeias para evitar o surgimento de uma grande nação árabe unificada e garantir o controle sobre as rotas petrolíferas e marítimas do Canal de Suez.",
            "A entrega de todo o comércio de trigo da península arábica para companhias privadas da cidade de Copenhague.",
            "O retorno imediato de todas as colônias inglesas do Mediterrâneo para a autoridade monárquica do Império Russo.",
            "A proibição do uso da língua árabe falada em todos os espaços públicos das cidades portuárias de Beirute e Damasco."
        ],
        "B",
        "- **Etapa 1:** O Império Britânico e a França temiam que um grande Estado árabe unificado liderado pelos emires hashemitas se tornasse poderoso demais e ameaçasse seus interesses imperiais e petrolíferos.\n- **Etapa 2:** Para evitar essa hegemonia local, aplicaram a clássica tática imperial de fragmentar a região em monarquias e mandatos frágeis e rivais (Iraque, Transjordânia, Síria, Líbano, Kuwait), gerando a duradoura instabilidade do Oriente Médio contemporâneo.\n- **Etapa 3:** A alternativa B sintetiza com precisão o conceito e os objetivos da 'balcanização árabe'."
    ),
    # Q58 (C)
    (
        "A eclosão do genocídio do povo armênio em 1915, perpetrado pelas autoridades do Império Otomano sob o governo dos Jovens Turcos durante a Primeira Guerra Mundial, representou uma das maiores tragédias humanitárias do século XX. O massacre sistemático caracterizou-se por:",
        [
            "Uma disputa oratória pacífica no parlamento imperial de Istambul sobre os direitos alfandegários do porto de Esmirna.",
            "O resgate de toda a população armênia por frotas de navios a vapor pertencentes à marinha da Suécia.",
            "A deportação compulsória forçada, marchas da morte através do deserto da Síria sob fome e exaustão extrema e execuções sumárias em massa que culminaram no extermínio de mais de um milhão de armênios, acusados de traição e conluio com as tropas do Império Russo.",
            "A concessão de cidadania e cargos ministeriais permanentes aos bispos da Igreja Apostólica Armênia na capital otomana.",
            "A devolução voluntária de todas as terras férteis da Anatólia oriental aos líderes comunitários dos camponeses armênios."
        ],
        "C",
        "- **Etapa 1:** Aproveitando a cortina de fumaça da guerra mundial, o triunvirato dos Jovens Turcos (Enver, Talaat e Djemal Pasha) implementou uma política de limpeza étnica para homogeneizar a Anatólia.\n- **Etapa 2:** Sob a alegação paranoica de que os armênios cristãos conspiravam com a Rússia czarista, populações inteiras foram desarmadas, intelectuais foram fuzilados e centenas de milhares de civis foram empurrados para marchas da morte sem água no deserto sírio.\n- **Etapa 3:** A alternativa C expressa com fidelidade documental o primeiro genocídio moderno do século XX; as outras alternativas falseiam a realidade com negações ou socorros fictícios."
    ),
    # Q59 (D)
    (
        "O impacto da Primeira Guerra Mundial sobre a arte e a cultura ocidentais provocou o surgimento das vanguardas artísticas da ruptura e da indignação estética (com destaque para o Dadaísmo, fundado em Zurique em 1916). O movimento Dadá expressou essa reação histórica por meio de:",
        [
            "Obras pictóricas hiper-realistas destinadas a glorificar a disciplina militar prussiana e os armamentos industriais de aço.",
            "Tratados de arquitetura neoclássica que defendiam a reconstrução fiel de templos e palácios monárquicos em toda a Europa.",
            "Sinfonias corais patrióticas destinadas a celebrar o avanço vitorioso dos exércitos franceses na Batalha de Verdun.",
            "Uma rebelião estética radical que atacava a razão burguesa, a lógica utilitária e o bom gosto acadêmico tradicional, utilizando o absurdo, a colagem e o caos para denunciar que a 'racionalidade' ocidental havia desaguado na carnificina das trincheiras.",
            "Pinturas renascentistas religiosas financiadas exclusivamente por companhias siderúrgicas da cidade de Essen."
        ],
        "D",
        "- **Etapa 1:** Reunidos no Cabaret Voltaire em Zurique (Suíça neutra), artistas e poetas refugiados (Tristan Tzara, Hugo Ball, Jean Arp) presenciaram a catástrofe moral de seus países de origem.\n- **Etapa 2:** Os dadaístas argumentaram que, se a razão, a técnica e a cultura burguesa tradicional haviam produzido a matança industrial de milhões de homens, então a arte devia romper com essa razão podre através do nonsense, da desconstrução e da provocação antiarte.\n- **Etapa 3:** A alternativa D condensa perfeitamente o nexo entre o trauma das trincheiras e o surgimento do Dadaísmo e das vanguardas contemporâneas."
    ),
    # Q60 (E)
    (
        "Em síntese retrospectiva, a Primeira Guerra Mundial (1914-1918) não encerrou as tensões internacionais que a originaram; antes, aprofundou as fissuras geopolíticas e ideológicas do mundo contemporâneo. Essa dinâmica manifestou-se no fato de que o conflito:",
        [
            "Consolidou uma ordem internacional perfeitamente harmoniosa, pacífica e estável garantida pelas decisões da Liga das Nações.",
            "Eliminou todas as rivalidades imperialistas e garantiu o desarmamento voluntário e definitivo de todas as potências industriais do planeta.",
            "Restaurou os antigos impérios monárquicos dinásticos e fortaleceu a confiança inabalável na infalibilidade dos mercados liberais do século XIX.",
            "Limitou-se a um confronto militar regional de pequenas proporções sem qualquer impacto sobre as estruturas econômicas ou políticas do pós-guerra.",
            "Gerou um vácuo geopolítico desastroso, marcado pelo revanchismo alemão contra o Diktat de Versalhes, pela crise de legitimidade da democracia liberal perante as massas empobrecidas, pelo surgimento do primeiro Estado socialista da história (a URSS) e pela ascensão do Fascismo e do Nazismo, armando o pavio inescapável da Segunda Guerra Mundial."
        ],
        "E",
        "- **Etapa 1:** A conferência de paz de 1919 e a ordem de Versalhes fracassaram em construir uma estabilidade duradoura, gerando ressentimentos inflamados entre os vencidos e humilhados.\n- **Etapa 2:** O descalabro econômico, o medo burguês da Revolução Bolchevique e a brutalização da política gerada pelas trincheiras abriram as portas para a violência dos camisas-negras de Mussolini e das tropas de choque de Hitler.\n- **Etapa 3:** A alternativa E sintetiza com precisão e amplitude historiográfica o encadeamento histórico direto entre 1914 e 1939; as outras opções sustentam cenários pacíficos ou restauracionistas contrários aos fatos."
    )
]

def generate_full_markdown():
    lines = []
    lines.append("---")
    lines.append('série: "Ensino Médio"')
    lines.append('disciplina: "História"')
    lines.append('objeto_de_conhecimento: "O Ponto de Ebulição das Rivalidades Imperialistas Europeias: A Corrida Armamentista da \'Paz Armada\' e a Questão dos Bálcãs (\'O Barril de Pólvora da Europa\'); A Rede de Alianças: Tríplice Entente vs. Tríplice Aliança; O Assassinato de Sarajevo e o Efeito Dominó Bélico; A Guerra de Trincheiras e a Matança Industrializada (Gás Tóxico, Metralhadoras, Tanques e Aviação); A Queda de Quatro Impérios Históricos (Russo, Alemão, Austro-Húngaro e Otomano); O Tratado de Versalhes e a Humilhação Alemã; A Partilha Arbitrária do Oriente Médio pela Grã-Bretanha e França (Acordo Sykes-Picot)."')
    lines.append('ebook_fonte: "em-his-c31-primeira-guerra-mundial-choque-imperios-fim-trono.md"')
    lines.append('habilidades: "EM13CHS102, EM13CHS201, EM13CHS204, EM13CHS401, EM13CHS603"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: A Primeira Guerra Mundial: Choque de Impérios, Trincheiras e a Dissolução de Quatro Tronos")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS102", "EM13CHS201", "EM13CHS204", "EM13CHS401", "EM13CHS603"]
    slug_objeto = "primeira-guerra-mundial-choque-imperios-fim-trono"
    
    # Nível Básico
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(basic_list, 1):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(inter_list, 21):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(diff_list, 41):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução Detalhada:**")
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- FERRO, Marc. *A Grande Guerra (1914-1918)*. Lisboa: Edições 70, 1992.")
    lines.append("- HOBSBAWM, Eric J. *A Era dos Extremos: O Breve Século XX (1914-1991)*. São Paulo: Companhia das Letras, 1995.")
    lines.append("- KEEGAN, John. *Uma História da Guerra*. São Paulo: Companhia das Letras, 1995.")
    lines.append("- REMARQUE, Erich Maria. *Nada de Novo no Front*. Porto Alegre: L&PM, 2007.")
    lines.append("- SOUZA, Iara Lis Schiavinatto Carreira de. *Pátria Armada: O Brasil e a Primeira Guerra Mundial*. São Paulo: Alameda, 2018.")
    lines.append("- STRACHAN, Hew. *A Primeira Guerra Mundial*. Rio de Janeiro: Record, 2010.")
    lines.append("- TUCHMAN, Barbara W. *Os Canhões de Agosto*. Rio de Janeiro: Objetiva, 1994.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c31.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Rascunho gravado em: {draft_path}")
    
    # Pre-validation check for banned pedantic words and closed-world entities
    banned_words = [
        "prerrogativa", "intrínseco", "prescindir", "subjacente", "efêmero", 
        "supracitado", "destarte", "precípuo", "consubstancia", "depreende-se", 
        "assertiva", "mormente", "no tocante a", "dirimir", "ensejar", 
        "auferir", "hegemônic", "mitigar", "fomentar", "epistemológic", 
        "ontológico", "hermenêutic", "dicotomi", "anátema"
    ]
    for w in banned_words:
        matches = re.findall(rf"\b{w}\w*", content, re.IGNORECASE)
        if matches:
            print(f"ALERTA: Palavra pedante detectada: {matches}")
            
    # Check hyphenated capitalized words
    hyphen_caps = re.findall(r"\b([A-ZÁÉÍÓÚ][a-z]+-[A-ZÁÉÍÓÚ][a-z]+)\b", content)
    if hyphen_caps:
        print(f"Atenção: Palavras com hífen e maiúsculas encontradas: {set(hyphen_caps)}")
        
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-3-territorio-fronteiras\cap-31-primeira-guerra-mundial-choque-imperios-fim-trono\ebooks\em-his-c31-primeira-guerra-mundial-choque-imperios-fim-trono-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 31 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)

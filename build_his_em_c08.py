# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 08
Objeto: A Crise das Democracias Liberais e a Ascensão dos Totalitarismos
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-08-crise-democracias-ascensao-totalitarismos/ebooks/em-his-c08-crise-democracias-ascensao-totalitarismos-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-08-crise-democracias-ascensao-totalitarismos\ebooks\em-his-c08-crise-democracias-ascensao-totalitarismos-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c08.md")

slug_objeto = "a-crise-das-democracias-e-a-ascensao-dos-totalitarismos"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS102",
        "Qual tratado assinado ao término da Primeira Guerra Mundial impôs duras reparações financeiras e perdas territoriais à Alemanha?",
        [
            "O Tratado de Tordesilhas, que dividiu as colônias africanas entre reinos ibéricos.",
            "O Tratado de Madri, que estabeleceu fronteiras entre as possessões espanholas na América.",
            "O Tratado de Utrecht, responsável por encerrar as disputas de sucessão da coroa espanhola.",
            "O Tratado de Latrão, que reconheceu a independência da Cidade do Vaticano perante o governo italiano.",
            "O Tratado de Versalhes, que declarou a Alemanha culpada pela guerra e gerou forte ressentimento nacionalista."
        ],
        "E",
        "O Tratado de Versalhes de 1919 impôs reparações punitivas e humilhações territoriais que alimentaram o revanchismo alemão."
    ),
    # q02 - Gab A
    (
        "EM13CHS603",
        "Qual episódio marcou a ascensão de Benito Mussolini e do Partido Fascista ao poder na Itália em outubro de 1922?",
        [
            "A Marcha sobre Roma, quando milhares de camisas-negras pressionaram o rei Vítor Emanuel III a nomear Mussolini.",
            "O Incêndio do Reichstag, atribuído falsamente aos comunistas para justificar a suspensão das garantias constitucionais.",
            "A Noite das Facas Longas, que eliminou a liderança das seções de assalto paramilitares rivais.",
            "A Tomada da Bastilha, que derrubou o absolutismo monárquico e libertou prisioneiros políticos.",
            "A Revolta da Chibata, na qual marinheiros rebelados exigiram o fim dos castigos corporais nos navios."
        ],
        "A",
        "A Marcha sobre Roma foi a demonstração de força paramilitar fascista que levou a monarquia italiana a entregar o governo a Mussolini."
    ),
    # q03 - Gab B
    (
        "EM13CHS501",
        "Em 'As Origens do Totalitarismo', a filósofa Hannah Arendt define os dois pilares operacionais essenciais dos regimes totalitários como:",
        [
            "A livre concorrência econômica de mercado e o fortalecimento de parlamentos multipartidários provinciais.",
            "A ideologia oficial totalizante (que explica toda a história humana) e o terror policial permanente.",
            "O respeito irrestrito aos direitos humanos individuais e a alternância periódica de governantes civis.",
            "A descentralização das decisões administrativas em favor de conselhos populares de bairro autônomos.",
            "A subordinação do exército nacional às resoluções emitidas por tribunais arbitrais internacionais."
        ],
        "B",
        "Hannah Arendt demonstra que o totalitarismo combina uma ideologia com pretensão de verdade absoluta e o terror institucionalizado."
    ),
    # q04 - Gab C
    (
        "EM13CHS602",
        "Como a Carta del Lavoro de 1927 estruturou as relações de trabalho na Itália fascista sob a doutrina do corporativismo?",
        [
            "Entregou o controle de todas as indústrias aos sindicatos operários anarquistas eleitos por voto direto.",
            "Aboliu o salário monetário e determinou a troca direta de mercadorias entre camponeses e operários.",
            "Subordinou patrões e empregados a corporações controladas pelo Estado fascista, proibindo o direito de greve.",
            "Incentivou a criação de cooperativas camponesas livres sem nenhuma fiscalização ministerial pública.",
            "Proibiu a presença de fiscais do trabalho nas fábricas de armamentos para agradar empresários estrangeiros."
        ],
        "C",
        "O corporativismo fascista anulou a luta de classes, atrelando sindicatos patronais e de trabalhadores à tutela do Estado ditatorial."
    ),
    # q05 - Gab D
    (
        "EM13CHS603",
        "Qual pretexto imediato foi utilizado por Adolf Hitler em fevereiro de 1933 para suspender direitos civis na Alemanha?",
        [
            "A greve geral dos marinheiros da frota do mar do Norte exigindo a restauração do império prussiano.",
            "A invasão de tropas regulares da França que ocuparam as usinas siderúrgicas da bacia do rio Ruhr.",
            "O assassinato de um embaixador diplomático da Áustria ocorrido nas escadarias da catedral de Colônia.",
            "O incêndio do prédio do Parlamento (Reichstag), atribuído pelo regime nazista a uma conspiração comunista.",
            "A recusa do presidente Hindenburg em assinar acordos de cooperação militar com o governo da União Soviética."
        ],
        "D",
        "O incêndio do Reichstag foi explorado pelos nazistas para aprovar o Decreto de Incêndio do Reichstag, anulando as liberdades fundamentais."
    ),
    # q06 - Gab E
    (
        "EM13CHS503",
        "O que estabeleciam as Leis de Nuremberg promulgadas pelo regime nazista na Alemanha em setembro de 1935?",
        [
            "A distribuição gratuita de terras férteis a todas as famílias camponesas que tivessem mais de três filhos.",
            "A criação de um salário mínimo obrigatório reajustado mensalmente conforme os índices de inflação bancária.",
            "A obrigatoriedade de que todos os operários de indústrias bélicas fossem filiados ao Partido Comunista alemão.",
            "A proibição do consumo de carvão mineral nas residências urbanas para proteger a qualidade do ar atmosférico.",
            "A retirada da cidadania alemã aos judeus e a proibição de casamentos ou relações entre judeus e pessoas de sangue alemão."
        ],
        "E",
        "As Leis de Nuremberg institucionalizaram o racismo biológico nazista, privando os judeus de direitos civis e políticos básicos."
    ),
    # q07 - Gab A
    (
        "EM13CHS602",
        "Qual conceito geopolítico formulado no livro 'Mein Kampf' serviu de justificativa para os planos expansionistas de Hitler?",
        [
            "Espaço vital (Lebensraum), que defendia a conquista territorial a leste para assentamento do povo ariano.",
            "Destino Manifesto, que afirmava a missão divina de colonizar as terras situadas a oeste do rio Mississipi.",
            "O princípio da autodeterminação dos povos, defendendo a autonomia das nações sem interferência armada externa.",
            "Paz Armada, caracterizada por corridas armamentistas secretas sem invasão territorial direta na Europa.",
            "Santa Aliança, destinada a restaurar as dinastias absolutistas derrubadas pelas guerras napoleônicas."
        ],
        "A",
        "A teoria do Lebensraum pregava a expansão territorial violenta sobre a Europa Oriental e a escravização das populações eslavas."
    ),
    # q08 - Gab B
    (
        "EM13CHS603",
        "A Noite dos Cristais (Kristallnacht), ocorrida na Alemanha e na Áustria em novembro de 1938, caracterizou-se por:",
        [
            "Um levante de generais do exército que tentaram assassinar Hitler para assinar a paz com a Grã-Bretanha.",
            "Um violento pogrom orquestrado pelas forças nazistas contra sinagogas, lojas e residências da população judaica.",
            "Uma conferência internacional de paz que reuniu os primeiros-ministros das potências europeias em Munique.",
            "Uma manifestação de milhares de estudantes católicos que distribuíram panfletos pacifistas pelas ruas de Berlim.",
            "A celebração da colheita de trigo comemorada com espetáculos teatrais nos estádios de futebol de Nuremberg."
        ],
        "B",
        "A Noite dos Cristais marcou a escalada do antissemitismo do plano legislativo para a violência física e a destruição massiva de patrimônio judaico."
    ),
    # q09 - Gab C
    (
        "EM13CHS602",
        "No regime stalinista na União Soviética, a política de coletivização forçada do campo a partir de 1928 objetivou:",
        [
            "Restabelecer a propriedade privada da terra com a doação de fazendas a antigos príncipes imperiais russos.",
            "Estimular a imigração de colonos norte-americanos para administrar granjas agrícolas especializadas em milho.",
            "Extinguir as pequenas propriedades camponesas e concentrar a produção em fazendas estatais e coletivas (kolkhozes).",
            "Permitir que os camponeses vendessem livremente seus cereais nos mercados internacionais de grãos de Londres.",
            "Abolir o trabalho agrícola para concentrar toda a população trabalhadora na construção de ferrovias na Sibéria."
        ],
        "C",
        "A coletivização forçada eliminou os pequenos proprietários (kulaks) e subordinou a agricultura ao fornecimento de recursos para a indústria."
    ),
    # q10 - Gab D
    (
        "EM13CHS603",
        "Como a grande fome na Ucrânia soviética (1932–1933), conhecida como Holodomor, é interpretada pela historiografia?",
        [
            "Uma epidemia tropical de cólera transmitida por frotas de navios pesqueiros procedentes do mar Negro.",
            "Um fenômeno climático natural de geadas severas que impediu o nascimento de qualquer lavoura na Europa.",
            "Um boicote comercial promovido por cooperativas operárias da França que recusaram a compra de trigo soviético.",
            "Uma catástrofe alimentar provocada pela apreensão implacável de grãos pelo Estado stalinista, causando milhões de mortes.",
            "Um motim militar de soldados rebelados que incendiaram todos os silos de armazenamento da bacia do rio Volga."
        ],
        "D",
        "O Holodomor resultou do confisco forçado de alimentos e sementes pelo regime de Stalin para cumprir metas fiscais e punir camponeses ucranianos."
    ),
    # q11 - Gab E
    (
        "EM13CHS603",
        "O que foram os Processos de Moscou ocorridos durante o período do Grande Terror stalinista entre 1936 e 1938?",
        [
            "Julgamentos conduzidos por juízes da Liga das Nações para apurar os crimes de guerra travados na Polônia.",
            "Audiências parlamentares abertas nas quais cidadãos comuns votavam anistia para militares dissidentes.",
            "Processos orçamentários nos quais técnicos do banco estatal eram premiados com títulos de nobreza soviética.",
            "Debates universitários teóricos sobre a passagem do capitalismo para o comunismo realizados na Academia de Ciências.",
            "Julgamentos encenados com confissões forjadas sob tortura que resultaram na execução de líderes bolcheviques históricos."
        ],
        "E",
        "Os julgamentos expurgaram antigos companheiros de Lenin (Zinoviev, Kamenev, Bukharin) sob falsas acusações de traição contra Stalin."
    ),
    # q12 - Gab A
    (
        "EM13CHS501",
        "Qual era a função central da rede de campos de trabalho forçado soviéticos administrada pelo órgão estatal conhecido como Gulag?",
        [
            "Isolar opositores políticos e explorar força de trabalho em projetos de infraestrutura sob condições brutais.",
            "Oferecer cursos universitários profissionalizantes para trabalhadores voluntários que desejassem viver no Ártico.",
            "Abrigarem famílias de refugiados que fugiam dos bombardeios aéreos deflagrados pela aviação alemã em 1930.",
            "Funcionar como centros de férias e recuperação de saúde mantidos pelos sindicatos ferroviários de Leningrado.",
            "Organizar quartéis de treinamento militar para oficiais mercenários contratados na Europa ocidental."
        ],
        "A",
        "O Gulag combinava a repressão política sistemática com a exploração desumana de prisioneiros em minas, canais e ferrovias geladas."
    ),
    # q13 - Gab B
    (
        "EM13CHS602",
        "Qual ministro chefiou o Ministério da Propaganda nazista, controlando rádio, imprensa e cinema para criar o culto a Hitler?",
        [
            "Heinrich Himmler, comandante das tropas de elite de segurança e chefe de todas as polícias do Reich.",
            "Joseph Goebbels, responsável por orquestrar espetáculos públicos e manipular os meios de comunicação em massa.",
            "Hermann Göring, comandante da força aérea de guerra e diretor do plano quadrienal de armamentos pesados.",
            "Ernst Röhm, líder das seções paramilitares de assalto que foi fuzilado na Noite das Facas Longas.",
            "Rudolf Hess, assistente pessoal do chanceler que redigiu a transcrição original das cartas de Munique."
        ],
        "B",
        "Goebbels utilizou técnicas de propaganda psicológica e controle das artes para impor a doutrina nazista a toda a sociedade alemã."
    ),
    # q14 - Gab C
    (
        "EM13CHS501",
        "O conceito de 'banalidade do mal', formulado por Hannah Arendt ao acompanhar o julgamento de Adolf Eichmann em 1961, sustenta que:",
        [
            "Crimes contra a humanidade só podem ser cometidos por indivíduos acometidos de demência clínica comprovada.",
            "A violência estatal é inevitável em sociedades industriais que utilizam transportes ferroviários de passageiros.",
            "Indivíduos comuns podem cometer atrocidades massivas quando abdicam do pensamento crítico e cumprem ordens burocráticas.",
            "O ódio racial desaparece espontaneamente assim que os governos aprovam leis que regulamentam o comércio exterior.",
            "Os carrascos totalitários agiam motivados pelo desejo de distribuir suas riquezas materiais com as vítimas de guerra."
        ],
        "C",
        "Arendt observou que Eichmann não era um monstro demoníaco fanático, mas um burocrata medíocre incapaz de refletir sobre as ordens que cumpria."
    ),
    # q15 - Gab D
    (
        "EM13CHS603",
        "Qual tratado assinado entre o governo de Benito Mussolini e a Santa Sé em 1929 pacificou as relações entre o Estado italiano e a Igreja?",
        [
            "O Tratado de Versalhes, que estabeleceu a entrega de navios couraçados italianos aos portos da Grécia.",
            "O Pacto de Varsóvia, que uniu as nações do Leste Europeu sob comando militar do governo de Moscou.",
            "O Tratado de Roma, que fundou o mercado comum europeu e estabeleceu a circulação livre de mercadorias.",
            "O Tratado de Latrão, que reconheceu a soberania do Vaticano e garantiu o ensino religioso católico nas escolas.",
            "A Concordata de Viena, que transferiu o palácio papal de Castel Gandolfo para a corte imperial dos Habsburgo."
        ],
        "D",
        "O Tratado de Latrão encerrou a 'Questão Romana' iniciada em 1870, criando o Estado soberano do Vaticano e aproximando a Igreja do fascismo."
    ),
    # q16 - Gab E
    (
        "EM13CHS603",
        "O massacre das seções de assalto nazistas (SA) ocorrido em junho de 1934 ficou conhecido na história como:",
        [
            "A Noite dos Cristais, quando lojas comerciais e sinagogas foram incendiadas em diversas cidades do país.",
            "A Noite da Agonia, quando tropas imperiais dissolveram a assembleia constituinte brasileira na capital.",
            "O Incêndio do Reichstag, que serviu de justificativa para fechar os diretórios do Partido Comunista.",
            "O Levante do Gueto de Varsóvia, no qual jovens civis armados combateram tropas regulares de infantaria.",
            "A Noite das Facas Longas, quando Hitler eliminou a liderança de Ernst Röhm para garantir o apoio do exército regular."
        ],
        "E",
        "Hitler ordenou a execução da cúpula das SA para apaziguar generais do exército conservador e consolidar seu poder absoluto."
    ),
    # q17 - Gab A
    (
        "EM13CHS102",
        "A Grande Depressão deflagrada pelo colapso da Bolsa de Nova York em 1929 impulsionou a ascensão do totalitarismo porque:",
        [
            "Gerou desemprego em massa e miséria, desmoralizando as democracias liberais e fortalecendo saídas extremistas.",
            "Permitiu que os governos operários da França e da Inglaterra invadissem as fazendas agrícolas da Alemanha.",
            "Provocou o enriquecimento súbito de camponeses poloneses que passaram a financiar grupos paramilitares armados.",
            "Obrigou a Liga das Nações a extinguir todos os tratados de desarmamento naval assinados na cidade de Washington.",
            "Determinou o fechamento permanente de todas as estradas de ferro que ligavam Berlim aos portos da Escandinávia."
        ],
        "A",
        "A ruína econômica global desarticulou a fé no capitalismo liberal, abrindo caminho para o discurso de salvação nacional dos fascistas."
    ),
    # q18 - Gab B
    (
        "EM13CHS501",
        "Qual corrente artística e literária foi oficializada pelo regime stalinista a partir de 1934, proibindo a arte abstrata e de vanguarda?",
        [
            "O Dadaísmo revolucionário, caracterizado pela colagem caótica de jornais velhos e cartazes comerciais.",
            "O Realismo Socialista, que exaltava o operário heroico, a coletivização agrária e a liderança sábia de Stalin.",
            "O Surrealismo onírico, voltado a representar imagens do inconsciente e dos sonhos sem controle racional.",
            "O Expressionismo abstrato, focado em traços geométricos coloridos e ausência de figuras humanas reconhecíveis.",
            "O Parnasianismo clássico, preocupado unicamente com a perfeição métrica e rimas raras em poesias sacras."
        ],
        "B",
        "O Realismo Socialista transformou a arte em instrumento de propaganda cívica, censurando experimentações estéticas consideradas burguesas."
    ),
    # q19 - Gab C
    (
        "EM13CHS503",
        "No romance distópico '1984', George Orwell critica os mecanismos linguísticos dos regimes totalitários através do conceito de:",
        [
            "Livre associação de ideias, permitindo que todo habitante inventasse gírias locais sem censura prévia.",
            "Escrita cuneiforme antiga, recuperando hieróglifos milenares para dificultar o aprendizado das crianças.",
            "Novilíngua, uma linguagem empobrecida intencionalmente para limitar o pensamento e tornar impossível a rebelião.",
            "Polifonia poética, estimulando debates literários públicos em teatros municipais mantidos pela administração.",
            "Gramática universal generativa, destinada a unificar os idiomas de todos os povos sob tratados mundiais."
        ],
        "C",
        "A Novilíngua orwelliana eliminava palavras associadas à liberdade e dissidência para impedir que pensamentos contestatórios fossem formulados."
    ),
    # q20 - Gab D
    (
        "EM13CHS603",
        "Qual foi o desfecho político da Guerra Civil Espanhola (1936–1939), conflito que antecipou as tensões da Segunda Guerra Mundial?",
        [
            "A restauração pacífica da monarquia constitucional parlamentar com a coroação de nobres da dinastia Bourbon.",
            "A vitória dos batalhões operários anarquistas que implantaram a coletivização integral de terras na Catalunha.",
            "A invasão da Península Ibérica por tropas britânicas que transformaram Madri em uma base militar ultramarina.",
            "A vitória das forças fascistas do General Francisco Franco, apoiadas ativamente por tropas da Alemanha nazista e da Itália.",
            "A anexação definitiva de todo o território espanhol pelo governo da União Soviética após o cerco naval da marinha."
        ],
        "D",
        "Com o apoio militar decisivo de Hitler e Mussolini (incluindo o bombardeio de Guernica), Franco derrotou a República e impôs longa ditadura."
    ),
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS501",
        "Hannah Arendt argumenta que a destruição da pluralidade humana e da esfera pública no totalitarismo apoia-se no fenômeno do:",
        [
            "Crescimento de assembleias comunitárias de bairro onde todos os vizinhos decidiam as leis por unanimidade.",
            "Desenvolvimento da educação crítica nas escolas primárias que ensinava a comparar constituições históricas.",
            "Fortalecimento da imprensa independente que publicava denúncias contra juízes e administradores corruptos.",
            "Estimulo governamental à leitura de obras de filósofos iluministas defensores da liberdade de consciência.",
            "Isolamento e desolação social dos indivíduos atomizados, transformados em massa desprovida de laços comunitários autênticos."
        ],
        "E",
        "A filósofa demonstra que regimes totalitários dependem de massas desarticuladas e solitárias, suscetíveis à manipulação de slogans simplistas."
    ),
    # q22 - Gab A
    (
        "EM13CHS603",
        "A crise do pós-Primeira Guerra na Itália gerou o sentimento da 'vitória mutilada', que consistia em:",
        [
            "A frustração nacionalista por não ter recebido os territórios prometidos pelos aliados no Tratado de Londres de 1915.",
            "O desespero dos generais italianos por terem perdido todas as suas colônias na costa norte do continente africano.",
            "A vergonha do monarca por ter assinado a rendição incondicional de suas tropas diante do exército da Turquia.",
            "A imposição pelo papa de que todas as armas de fogo fossem entregues voluntariamente nas paróquias rurais.",
            "A recusa dos bancos britânicos em conceder empréstimos para a reconstrução dos aquedutos da Roma imperial."
        ],
        "A",
        "A insatisfação com a partilha territorial pós-guerra alimentou o discurso revanchista dos fascistas liderados por Mussolini."
    ),
    # q23 - Gab B
    (
        "EM13CHS602",
        "O assassinato do deputado socialista Giacomo Matteotti em 1924 constituiu um momento divisor de águas no fascismo porque:",
        [
            "Provocou a renúncia imediata de Mussolini e o retorno pacífico da democracia multipartidária na península.",
            "Desencadeou a crise que levou Mussolini a assumir abertamente a violência do movimento e decretar a ditadura plena.",
            "Motivou a invasão da Itália por tropas da Liga das Nações que ocuparam a cidade de Nápoles por dois anos.",
            "Forçou o Partido Fascista a dissolver suas milícias de camisas-negras e entregar suas armas ao Vaticano.",
            "Determinou a fuga dos empresários industriais de Milão para bancos de investimento sediados na Suíça."
        ],
        "B",
        "Após o assassinato de Matteotti (que denunciara fraudes eleitorais fascistas), Mussolini promulgou as Leis Fascistíssimas, extinguindo a oposição."
    ),
    # q24 - Gab C
    (
        "EM13CHS503",
        "A política de eugenia e perseguição racial do regime nazista não se limitou à comunidade judaica, vitimando também:",
        [
            "Cientistas nucleares arianos que defendiam o aumento das horas diárias de trabalho nas fábricas de Berlim.",
            "Oficiais generais aposentados que se recusavam a usar medalhas douradas em comemorações militares públicas.",
            "Ciganos (romani), pessoas com deficiência física ou mental (programa T4), homossexuais e Testemunhas de Jeová.",
            "Diplomatas da corte espanhola que visitavam a Alemanha para assinar acordos de livre comércio de frutas cítricas.",
            "Comerciantes mascates que vendiam relógios suíços nas vilas rurais situadas ao longo da fronteira com a Dinamarca."
        ],
        "C",
        "O delírio da pureza racial nazista exterminou sistematicamente grupos considerados 'biologicamente degenerados' ou 'indesejáveis'."
    ),
    # q25 - Gab D
    (
        "EM13CHS603",
        "Durante a República de Weimar (1919–1933), a hiperinflação alemã de 1923 gerou consequências sociais profundas ao:",
        [
            "Enriquecer repentinamente a classe trabalhadora fabril, que comprou todas as minas de carvão do vale do Ruhr.",
            "Forçar o governo alemão a proibir o uso de papel-moeda e adotar o sal marinho como padrão exclusivo de trocas.",
            "Estimular a migração pacífica de metade da população urbana de Berlim para as fazendas de gado da Argentina.",
            "Destruir a poupança e o patrimônio da classe média tradicional, alimentando seu ressentimento e adesão a saídas radicais.",
            "Garantir a estabilidade política perpétua dos governos de centro-esquerda apoiados pelo parlamento britânico."
        ],
        "D",
        "A perda total do valor da moeda corroeu as bases sociais da república democrática, lançando setores médios nos braços da extrema-direita."
    ),
    # q26 - Gab E
    (
        "EM13CHS602",
        "O mecanismo da 'coletivização forçada' na URSS envolveu a liquidação dos chamados 'kulaks', que correspondiam a:",
        [
            "Líderes sindicais operários das oficinas mecânicas de Moscou filiados à Internacional Socialista operária.",
            "Monges da Igreja Ortodoxa Russa encarregados de traduzir textos sagrados para o idioma das tribos da Sibéria.",
            "Generais do exército czarista que comandaram as tropas brancas durante as batalhas travadas na Crimeia.",
            "Comandantes de submarinos da marinha que se amotinaram no mar Báltico contra as ordens de Leon Trotsky.",
            "Camponeses proprietários rurais médios que resistiam à entrega compulsória de suas terras e rebanhos ao Estado."
        ],
        "E",
        "Os kulaks foram categorizados como 'inimigos de classe', sendo deportados em massa para o Gulag ou fuzilados durante a coletivização."
    ),
    # q27 - Gab A
    (
        "EM13CHS501",
        "Na interpretação de Ian Kershaw sobre o nazismo, a expressão 'trabalhar em direção ao Führer' (working towards the Führer) significa que:",
        [
            "A burocracia e a sociedade competiam para antecipar os desejos radicais de Hitler, dispensando ordens formais escritas.",
            "Os trabalhadores industriais eram obrigados a marchar diariamente até a residência presidencial para assinar o livro de ponto.",
            "Os generais do exército realizavam votações democráticas secretas antes de executar qualquer ataque militar de fronteira.",
            "Os diplomatas alemães deviam consultar o parlamento francês antes de emitir vistos consulares em embaixadas europeias.",
            "A administração do Reich funcionava sem ministérios civis, sendo todas as decisões tomadas por conselhos paroquiais."
        ],
        "A",
        "Kershaw demonstra que a radicalização cumulativa do nazismo ocorria porque subordinados competiam para aplicar as diretrizes ideológicas de Hitler."
    ),
    # q28 - Gab B
    (
        "EM13CHS603",
        "A disputa de poder ocorrida na União Soviética após a morte de Lenin em 1924 colocou em confronto duas teses antagônicas, defendidas por:",
        [
            "Lenin (que defendia a volta imediata do czar) e Kerensky (que propunha uma república parlamentar nos moldes ingleses).",
            "Trotsky (defensor da 'revolução permanente' mundial) e Stalin (defensor do 'socialismo em um só país').",
            "Bukharin (que defendia a destruição de todas as fábricas) e Kamenev (que pregava a privatização das estradas de ferro).",
            "Zinoviev (defensor da entrada da URSS na Liga das Nações) e Radek (defensor da aliança militar com o Japão).",
            "Gorki (defensor da literatura clássica grega) e Maiakovski (defensor do abandono total de poemas e cartazes)."
        ],
        "B",
        "Stalin venceu a disputa política ao consolidar a burocracia partidária e defender a industrialização prioritária da URSS antes da expansão mundial."
    ),
    # q29 - Gab C
    (
        "EM13CHS503",
        "A queima de livros promovida por estudantes e militantes nazistas em praça pública em maio de 1933 tinha como objetivo simbólico:",
        [
            "Reciclar o papel impresso para fabricar cadernos escolares destinados aos filhos de operários têxteis de Berlim.",
            "Economizar combustíveis fósseis durante os rigorosos meses de inverno que atingiam o norte do continente europeu.",
            "Expurgar obras de autores judeus, marxistas, pacifistas e liberais consideradas 'não alemãs' e degeneradas.",
            "Impedir que romances românticos franceses fossem lidos por soldados que serviam na guarda de honra do palácio.",
            "Comemorar a assinatura do pacto de cooperação econômica com empresas siderúrgicas da Grã-Bretanha."
        ],
        "C",
        "A fogueira de livros simbolizou o expurgo cultural e anti-intelectual do nazismo, destruindo obras de Freud, Marx, Einstein e Thomas Mann."
    ),
    # q30 - Gab D
    (
        "EM13CHS602",
        "Em 'O Stalinismo Cotidiano', Sheila Fitzpatrick descreve a dinâmica social da sociedade soviética dos anos 1930 destacando:",
        [
            "A abundância contínua de bens de consumo de luxo disponíveis em todos os armazéns comerciais para operários.",
            "A ausência total de vigilância policial e a total liberdade para cidadãos viajarem ao exterior sem passaportes.",
            "O desinteresse completo da população por cargos públicos em ministérios, preferindo o retorno às lavouras tradicionais.",
            "O uso da denúncia anônima como estratégia de sobrevivência e ascensão social em um contexto de escassez e terror.",
            "A celebração espontânea de festivais religiosos católicos em todas as praças públicas das capitais provinciais."
        ],
        "D",
        "A autora revela como os cidadãos comuns utilizavam a retórica stalinista e denúncias contra vizinhos para obter moradia, empregos e evitar prisões."
    ),
    # q31 - Gab E
    (
        "EM13CHS603",
        "A militarização da juventude constituiu elemento central nos regimes totalitários europeus, evidenciada pela atuação de organizações como:",
        [
            "A Guarda Nacional brasileira e as milícias sertanejas comandadas por coronéis latifundiários do café.",
            "A Liga das Nações juvenis e os clubes de debate pacifista mantidos por diplomatas suíços em Genebra.",
            "As companhias teatrais itinerantes de atores amadores que encenavam fábulas infantis nas florestas da Baviera.",
            "Os batalhões de marinheiros conscritos que realizavam pescarias comunitárias nas ilhas da costa escocesa.",
            "A Juventude Hitlerista na Alemanha e a Opera Nazionale Balilla na Itália, voltadas ao doutrinamento e disciplina cívica militar."
        ],
        "E",
        "Ambos os regimes arregimentavam crianças e adolescentes desde tenra idade para inculcar a obediência cega ao líder e a mística da guerra."
    ),
    # q32 - Gab A
    (
        "EM13CHS501",
        "O que caracterizou o fenômeno do culto à personalidade construído em torno de Stalin na União Soviética?",
        [
            "A deificação laica do líder como guia infalível da humanidade, projetado em monumentos, pinturas, poesias e na história oficial.",
            "A exigência de que todos os cidadãos se convertessem formalmente ao islamismo sunita praticado na Ásia Central.",
            "A proibição de que o nome de Stalin fosse pronunciado em emissoras de rádio para preservar a humildade do dirigente.",
            "A recusa sistemática do Partido Comunista em erguer estátuas ou publicar fotos de membros do Politburo nos jornais.",
            "A escolha anual do governante da nação por meio de sorteio matemático de cartões postais em praças de Moscou."
        ],
        "A",
        "O culto a Stalin atingiu dimensões quase religiosas, reescrevendo a história da Revolução Russa para colocá-lo como o único herdeiro legítimo de Lenin."
    ),
    # q33 - Gab B
    (
        "EM13CHS603",
        "O conceito de 'Guerra Total', plenamente materializado durante a Segunda Guerra Mundial e preparado pelos regimes totalitários, implica:",
        [
            "A restrição do combate armado unicamente a duelos entre generais e cavaleiros de armadura em campos neutros.",
            "A mobilização integral de todos os recursos econômicos, industriais, científicos e populacionais para o esforço bélico.",
            "A proibição expressa de bombardeios aéreos sobre instalações fabris, ferrovias e centros habitacionais civis.",
            "A entrega da administração das alfândegas a embaixadores neutros da Cruz Vermelha Internacional de Berna.",
            "O encerramento automático das hostilidades militares sempre que uma das potências registrar déficit orçamentário."
        ],
        "B",
        "Na guerra total, a distinção clássica entre combatentes e civis desaparece, transformando cidades e fábricas em alvos estratégicos de destruição."
    ),
    # q34 - Gab C
    (
        "EM13CHS503",
        "A conferência de Wannsee, realizada nos arredores de Berlim em janeiro de 1942, marcou a história sombria do Holocausto ao planejar:",
        [
            "A libertação imediata de prisioneiros civis mantidos em campos de detenção temporária na fronteira holandesa.",
            "A assinatura de um armistício diplomático definitivo entre o governo nazista e os países aliados ocidentais.",
            "A coordenação burocrática e logística para a execução industrial da 'Solução Final da Questão Judaica'.",
            "A transferência de todas as fábricas alemãs de rolamentos para o território das montanhas da Romênia.",
            "O julgamento de oficiais da Gestapo que cometeram desvios de conduta durante a ocupação da Normandia."
        ],
        "C",
        "Presidida por Reinhard Heydrich, a Conferência de Wannsee estruturou o genocídio industrializado nos campos de extermínio como Auschwitz-Birkenau."
    ),
    # q35 - Gab D
    (
        "EM13CHS603",
        "Durante o período do Grande Terror stalinista (1936–1938), o procedimento rotineiro de expurgo executado pela polícia política (NKVD) caracterizava-se por:",
        [
            "Julgamentos com ampla defesa televisionados e assistência jurídica garantida por advogados britânicos neutros.",
            "A concessão de aposentadorias precoces e passagens de trem gratuitas para os funcionários que discordassem do plano estatal.",
            "A convocação de plebiscitos anuais nos bairros para decidir se engenheiros fabris deveriam ou não ser promovidos de cargo.",
            "Prisões noturnas sumárias, interrogatórios extenuantes com privação de sono e confissões forjadas de sabotagem e traição.",
            "O envio voluntário de técnicos industriais para intercâmbios acadêmicos nas universidades da Europa Ocidental."
        ],
        "D",
        "A repressão stalinista operava através de prisões arbitrárias pela NKVD, tortura psicológica e confissões forçadas de crimes de espionagem."
    ),
    # q36 - Gab E
    (
        "EM13CHS102",
        "Em 'A Era dos Extremos', Eric Hobsbawm conceitua a queda do liberalismo no entreguerras demonstrando que a ascensão fascista foi facilitada por:",
        [
            "A recusa dos operários industriais em aceitar aumentos de salários oferecidos espontaneamente pelos banqueiros.",
            "A vitória incontestada de partidos comunistas em eleições parlamentares diretas em todas as capitais do Ocidente.",
            "A proibição do tráfego de navios cargueiros no Atlântico Norte imposta por tratados diplomáticos na Holanda.",
            "A conversão de todos os generais do exército britânico ao catolicismo medieval pregado por ordens monásticas.",
            "A incapacidade das instituições democráticas tradicionais em resolver o desemprego em massa e conter o medo das elites da revolução social."
        ],
        "E",
        "Hobsbawm evidencia que as elites econômicas preferiram apoiar o autoritarismo fascista a correr o risco de uma insurreição comunista como a de 1917."
    ),
    # q37 - Gab A
    (
        "EM13CHS603",
        "Qual era a função principal da Gestapo (Geheime Staatspolizei) na engrenagem de dominação do Terceiro Reich alemão?",
        [
            "Atuar como polícia secreta de Estado para vigiar, prender e eliminar qualquer dissidência ou oposição ao regime nazista.",
            "Supervisionar a vacinação preventiva contra doenças tropicais nas tripulações da marinha mercante de Hamburgo.",
            "Garantir a contagem transparente das cédulas eleitorais nos municípios rurais situados ao sul de Munique.",
            "Cobrar tarifas alfandegárias sobre produtos manufaturados de seda importados de oficinas da China e do Japão.",
            "Administrar museus de história antiga para catalogar esculturas romanas doadas por colecionadores italianos."
        ],
        "A",
        "A Gestapo operava acima das leis civis e tribunais comuns, constituindo o braço policial do terror e da repressão ideológica nazista."
    ),
    # q38 - Gab B
    (
        "EM13CHS501",
        "O conceito de 'Totalitarismo' segundo a teoria política contemporânea difere de ditaduras autoritárias tradicionais porque:",
        [
            "Permite a existência de partidos de oposição desde que suas lideranças façam juramento público de lealdade ao rei.",
            "Almeja o controle absoluto de todas as esferas da vida (pública, privada, moral e psíquica) mediante mobilização constante das massas.",
            "Renega o uso de forças policiais permanentes, transferindo a ordem pública para tribunais de anciãos camponeses.",
            "Recusa a utilização de tecnologias modernas como rádio, telégrafo e ferrovias em suas administrações estatais.",
            "Respeita a autonomia de igrejas e sindicatos desde que não contestem os impostos cobrados nas alfândegas portuárias."
        ],
        "B",
        "Diferente da ditadura comum (que exige apenas passividade política), o totalitarismo exige adesão ativa e invasão completa da intimidade do indivíduo."
    ),
    # q39 - Gab C
    (
        "EM13CHS602",
        "Os Planos Quinquenais soviéticos, iniciados sob o comando de Stalin em 1928, priorizaram o investimento massivo em:",
        [
            "Indústrias automobilísticas de luxo e fabricação de perfumes destinados à exportação para capitais europeias.",
            "Importação de trigo e carne bovina produzidos em grandes propriedades rurais do sul do Brasil e da Argentina.",
            "Indústria pesada, siderurgia, usinas hidrelétricas, exploração de minérios e maquinário agrícola mecanizado.",
            "Construção de templos e monumentos comemorativos das vitórias militares dos czares da dinastia Romanov.",
            "Subsídios fiscais para pequenos comerciantes particulares que vendiam alimentos em bancas de rua em Moscou."
        ],
        "C",
        "A industrialização forçada acelerou a transformação da URSS agrária em potência industrial e militar, à custa de imensos sacrifícios humanos."
    ),
    # q40 - Gab D
    (
        "EM13CHS503",
        "A resistência clandestina ao nazismo na própria Alemanha, embora limitada pelo terror de Estado, manifestou-se em grupos corajosos como:",
        [
            "As companhias de teatro oficiais financiadas pelo Ministério da Propaganda de Joseph Goebbels em Berlim.",
            "Os batalhões paramilitares das seções de assalto comandados pelo coronel Ernst Röhm nas ruas de Munique.",
            "As comissões de juristas e magistrados que aprovaram as leis discriminatórias de Nuremberg em 1935.",
            "A Rosa Branca (Weiße Rose), formada por jovens universitários como Sophie Scholl que distribuíam panfletos contra o regime.",
            "A liga dos banqueiros alemães que concedeu créditos ilimitados para a construção de blindados de guerra panzer."
        ],
        "D",
        "O grupo Rosa Branca, liderado pelos irmãos Scholl em Munique, denunciou os crimes nazistas e o extermínio de judeus antes de ser executado."
    ),
]

# 20 Difíceis (q41-q60)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS501",
        "Ao dissecar o funcionamento do campo de concentração totalitário, Hannah Arendt conclui que sua finalidade última transcendia o massacre físico, constituindo:",
        [
            "Uma agência de acolhimento humanitário emergencial destinada a proteger refugiados civis desabrigados pelos bombardeios aéreos.",
            "Um centro experimental de capacitação profissional em marcenaria e carpintaria para jovens conscritos voluntários da infantaria.",
            "Uma tentativa arrojada de recuperar a soberania comunal medieval destruída pelo mercantilismo dos séculos modernos.",
            "Um modelo corretivo voltado a reintegrar criminosos comuns na sociedade produtiva mediante acompanhamento médico de saúde mental.",
            "Um laboratório de desumanização absoluta, projetado para destruir a personalidade moral e a dignidade humana antes da morte."
        ],
        "E",
        "- **Etapa 1:** Analisar a reflexão de Arendt sobre o campo totalitário em 'As Origens do Totalitarismo'.\n- **Etapa 2:** Identificar as fases de desumanização: eliminação dos direitos cívicos, aniquilação da consciência moral e destruição da identidade individual.\n- **Etapa 3:** Concluir que os campos eram o núcleo do sistema onde a tese totalitária de que 'tudo é possível' foi levada às últimas consequências."
    ),
    # q42 - Gab A
    (
        "EM13CHS603",
        "A tese de Emilio Gentile sobre a natureza do fascismo italiano conceitua o regime como uma 'religião política', caracterizada por:",
        [
            "A sacralização do Estado e do líder por meio de ritos coletivos, mitos de regeneração nacional e liturgia cívica militarizada.",
            "A subordinação irrestrita de todas as instituições civis aos dogmas do catolicismo tradicional definidos pelo papa de Roma.",
            "A recusa sistemática de qualquer propaganda visual em praça pública para incentivar a reflexão silenciosa e intimista.",
            "O retorno às práticas pagãs dos imperadores egípcios com adoração pública ao sol nas praias da bacia do mar Adriático.",
            "A transformação do parlamento em um conselho de bispos e sacerdotes responsáveis por redigir todas as leis tributárias nacionais."
        ],
        "A",
        "- **Etapa 1:** Compreender a formulação de Gentile sobre a sacralização da política pelo fascismo.\n- **Etapa 2:** Analisar os símbolos, cânticos, desfiles de uniformes negros e o juramento de fidelidade cega ao Duce.\n- **Etapa 3:** Reconhecer que o fascismo operava como fé secular coercitiva, demandando devoção existencial completa do cidadão ao Estado."
    ),
    # q43 - Gab B
    (
        "EM13CHS102",
        "A correlação entre o crash da Bolsa de Nova York (1929) e a ascensão do nazismo na Alemanha comprova a interdependência econômica global porque:",
        [
            "O governo norte-americano utilizou a crise para doar bilhões de dólares em armamentos pesados aos comunistas da Baviera.",
            "A retirada abrupta dos capitais norte-americanos que financiavam a República de Weimar colapsou o sistema financeiro e gerou seis milhões de desempregados.",
            "Os investidores de Wall Street compraram todas as empresas agrícolas da Prússia para abastecer os supermercados da Califórnia.",
            "A quebra bancária fez com que a Alemanha invadisse imediatamente as jazidas de carvão da Grã-Bretanha para pagar suas dívidas.",
            "A moeda norte-americana perdeu totalmente a validade no comércio internacional, sendo substituída pelo rublo soviético."
        ],
        "B",
        "- **Etapa 1:** Analisar o Plano Dawes de 1924, que atrelou a estabilização econômica de Weimar aos empréstimos de bancos dos EUA.\n- **Etapa 2:** Observar a reação em cadeia de 1929: os bancos norte-americanos repatriaram capitais, paralisando a economia alemã.\n- **Etapa 3:** Concluir que a catástrofe social resultante liquidou a sustentação eleitoral dos partidos democráticos moderados."
    ),
    # q44 - Gab C
    (
        "EM13CHS602",
        "Ao examinar a dinâmica interna do Terceiro Reich, o debate historiográfico entre funcionalistas e intencionalistas discute se o Holocausto decorreu de:",
        [
            "Uma decisão pacífica aprovada pelo parlamento francês em troca da anulação das reparações de guerra na bacia do rio Reno.",
            "Uma epidemia de gripe russa que dizimou os quartéis de oficiais do exército que guardavam os fortes de fronteira.",
            "Um plano prévio deliberado de Hitler desde os anos 1920 (intencionalismo) ou de uma radicalização cumulativa burocrática durante a guerra (funcionalismo).",
            "Uma conspiração de empresas cervejeiras de Munique para forçar a compra de equipamentos de refrigeração suecos.",
            "Um tratado secreto de ajuda militar mútua assinado entre os líderes das sinagogas de Varsóvia e a marinha de guerra japonesa."
        ],
        "C",
        "- **Etapa 1:** Distinguir as duas grandes matrizes historiográficas que explicam a tomada de decisões no regime nazista.\n- **Etapa 2:** Contrastar o foco no determinismo das ideias de Hitler (intencionalistas) com a análise da dinâmica caótica da burocracia do Reich (funcionalistas).\n- **Etapa 3:** Compreender como a síntese contemporânea reconhece a centralidade da obsessão hitlerista combinada com a radicalização das agências estatais."
    ),
    # q45 - Gab D
    (
        "EM13CHS603",
        "A transformação do Estado soviético sob Stalin em uma ditadura burocrática caracterizou-se pela consolidação da 'Nomenklatura', definida como:",
        [
            "Um grupo de artistas de vanguarda que recebia autorização especial para pintar telas cubistas em oficinas de Leningrado.",
            "Uma irmandade de monges da Igreja Ortodoxa que fiscalizava a construção de barragens fluviais na bacia do Volga.",
            "Um comitê de embaixadores diplomáticos da França e da Inglaterra que assessorava os ministros do comércio exterior.",
            "Uma casta de burocratas e funcionários fiéis ao partido que monopolizava os cargos de direção, privilégios materiais e poder decisório.",
            "Uma cooperativa de sapateiros e alfaiates que definia democraticamente os preços de todas as roupas vendidas na URSS."
        ],
        "D",
        "- **Etapa 1:** Analisar a burocratização do Estado soviético após o encerramento da Guerra Civil e a morte de Lenin.\n- **Etapa 2:** Identificar a emergência da Nomenklatura: elite de funcionários nomeados com base na lealdade incondicional ao secretariado de Stalin.\n- **Etapa 3:** Concluir que a classe trabalhadora foi expropriada do poder político real, substituída pelo controle autoritário do aparelho burocrático."
    ),
    # q46 - Gab E
    (
        "EM13CHS501",
        "Ao analisar a eficácia da propaganda de Joseph Goebbels no nazismo, a teoria da comunicação destaca como princípio fundamental:",
        [
            "A apresentação exaustiva de relatórios estatísticos e demonstrações matemáticas complexas para convencer a elite acadêmica.",
            "A publicação simultânea de teses contraditórias para permitir que os cidadãos exercessem o livre arbítrio em debates públicos.",
            "O incentivo à leitura de tratados filosóficos em língua hebraica e árabe em todas as emissoras de rádio estatais.",
            "A realização de concursos de poesia pacifista em praças públicas municipais com distribuição de medalhas de ouro.",
            "A simplificação extrema da mensagem em slogans repetitivos, a personificação do inimigo único e o apelo constante à emoção irracional."
        ],
        "E",
        "- **Etapa 1:** Analisar os princípios clássicos da propaganda goebbelsiana (simplificação, orquestração, contágio e unanimidade).\n- **Etapa 2:** Perceber a instrumentalização do cinema, rádio (Volksempfänger) e grandes comícios de massa em Nuremberg.\n- **Etapa 3:** Concluir que a propaganda anulava o debate racional, canalizando medos e preconceitos para a legitimação do regime e a perseguição de bodes expiatórios."
    ),
    # q47 - Gab A
    (
        "EM13CHS602",
        "A assinatura do Pacto Tripartite em setembro de 1940 consolidou a aliança militar do Eixo Roma-Berlim-Tóquio, expressando objetivos geopolíticos de:",
        [
            "Dividir o mundo em zonas de dominação imperialista violenta, contestando a hegemonia das potências liberais ocidentais e da URSS.",
            "Implantar o sufrágio universal secreto e a liberdade de comércio de trigo em todos os países da bacia do Pacífico.",
            "Destruir a indústria manufatureira europeia para converter os continentes em reservas exclusivamente pastoris e agrícolas.",
            "Financiar a reconstrução pacífica das cidades da França que sofreram perdas territoriais durante a guerra dos cem anos.",
            "Entregar o comando das esquadras marítimas do Mediterrâneo à supervisão de uma comissão nomeada pela Cruz Vermelha."
        ],
        "A",
        "- **Etapa 1:** Contextualizar a aliança entre a Alemanha nazista, a Itália fascista e o Império militarista japonês.\n- **Etapa 2:** Identificar os projetos expansionistas convergentes: hegemonia europeia alemã, império mediterrâneo italiano e 'Esfera de Coprosperidade' nipônica na Ásia.\n- **Etapa 3:** Reconhecer a oposição aberta à ordem internacional baseada na Liga das Nações e na soberania dos povos."
    ),
    # q48 - Gab B
    (
        "EM13CHS503",
        "O conceito de 'politeia carismática' ou domínio carismático em Max Weber, quando aplicado à liderança de Adolf Hitler e Benito Mussolini, esclarece que:",
        [
            "O governante era escolhido por sorteio de dados entre os professores de história das universidades provinciais mais antigas.",
            "A autoridade apoiava-se na crença popular em poderes extraordinários e na missão salvadora do líder, transcendendo as leis escritas.",
            "O poder repousava exclusivamente na herança sanguínea transmitida pelos monarcas absolutistas da dinastia dos Bourbon.",
            "A legitimidade dependia da aprovação de projetos orçamentários pelos tribunais de contas formados por juristas independentes.",
            "A autoridade do chefe supremo era condicionada ao cumprimento de ordens morais emanadas de conselhos eclesiásticos do Vaticano."
        ],
        "B",
        "- **Etapa 1:** Compreender a tipologia weberiana da dominação legítima (tradicional, racional-legal e carismática).\n- **Etapa 2:** Analisar como Hitler e Mussolini mobilizavam a imagem de salvadores da pátria dotados de virtudes quase místicas.\n- **Etapa 3:** Concluir que a autoridade carismática desmantelava as instituições racionais-legais, subordinando o Estado à vontade arbitrária do líder."
    ),
    # q49 - Gab C
    (
        "EM13CHS603",
        "A política de apaziguamento adotada pela Grã-Bretanha e França perante as agressões territoriais de Hitler nos anos 1930 sustentava-se no receio de:",
        [
            "Perder mercados consumidores na América Latina para frotas comerciais pertencentes ao governo imperial brasileiro.",
            "Provocar a renúncia voluntária do papa e o consequente fechamento das basílicas e catedrais góticas da Europa.",
            "Repetir os horrores devastadores da Primeira Guerra Mundial e na esperança errônea de que Hitler servisse de escudo contra a URSS.",
            "Provocar uma greve de fome coletiva dos trabalhadores rurais que cultivavam vinhedos na bacia do rio Tâmisa.",
            "Ver a frota marítima dos Estados Unidos ocupar as colônias francesas situadas no norte do continente africano."
        ],
        "C",
        "- **Etapa 1:** Analisar o trauma demográfico e econômico da guerra de 1914–1918 sobre as sociedades britânica e francesa.\n- **Etapa 2:** Observar a condescendência perante as violações de Versalhes (remilitarização da Renânia, anexação da Áustria e dos Sudetos no Acordo de Munique de 1938).\n- **Etapa 3:** Concluir que a ilusão de conter Hitler e usá-lo como barreira ao comunismo soviético apenas fortaleceu o poder militar nazista para a guerra."
    ),
    # q50 - Gab D
    (
        "EM13CHS501",
        "A reflexão ética decorrente do Holocausto e dos crimes totalitários conduziu à refundação do Direito Internacional moderno, culminando na:",
        [
            "Criação da Santa Aliança para combater movimentos de independência em colônias situadas nas Américas.",
            "Extinção de todas as forças armadas regulares e na dissolução das cortes soberanas de todos os países do mundo.",
            "Aprovação do Tratado de Tordesilhas para demarcar zonas de influência militar entre os Estados Unidos e a Alemanha.",
            "Promulgação da Declaração Universal dos Direitos Humanos em 1948 e na tipificação jurídica do crime de genocídio.",
            "Entrega da administração de todos os portos marítimos mundiais à fiscalização exclusiva de companhias de navegação inglesas."
        ],
        "D",
        "- **Etapa 1:** Analisar o impacto da revelação dos campos de extermínio e dos Julgamentos de Nuremberg (1945–1946).\n- **Etapa 2:** Identificar a superação da soberania estatal absoluta que permitia aos governos massacrarem seus próprios cidadãos.\n- **Etapa 3:** Reconhecer a criação do conceito de 'crimes contra a humanidade' e a consagração dos Direitos Humanos universais pela ONU em 1948."
    ),
    # q51 - Gab E
    (
        "EM13CHS602",
        "O corporativismo fascista na Itália pretendia superar tanto o liberalismo capitalista quanto o marxismo revolucionário, mas na prática resultou em:",
        [
            "A divisão paritária de todos os lucros fabris entre operários mecânicos e cooperativas camponesas livres.",
            "A nacionalização das fazendas e das indústrias automotivas que passaram a ser geridas por sindicatos anarquistas.",
            "O aumento descontrolado dos salários operários com a consequente falência dos grandes conglomerados siderúrgicos.",
            "A extinção do exército nacional regular em favor de guardas operárias recrutadas nos bairros industriais de Turim.",
            "A dominação completa do grande empresariado e latifundiários, com o arrocho salarial e o aniquilamento dos sindicatos livres."
        ],
        "E",
        "- **Etapa 1:** Analisar o discurso ideológico corporativista da 'terceira via' conciliadora de classes.\n- **Etapa 2:** Contrastar a propaganda com a prática econômica: repressão feroz às greves, proibição do Partido Comunista e controle patronal das decisões.\n- **Etapa 3:** Concluir que o corporativismo serviu para disciplinar a força de trabalho e assegurar a acumulação e o lucro dos capitais monopolistas italianos."
    ),
    # q52 - Gab A
    (
        "EM13CHS501",
        "Ao examinar a psicologia das massas no fascismo, autores contemporâneos destacam que o regime canalizava frustrações sociais por meio de:",
        [
            "Rituais de ódio contra bodes expiatórios claramente identificados, criando uma falsa sensação de comunhão e força heroica.",
            "Cursos obrigatórios de matemática e geometria destinados a alfabetizar trabalhadores agrícolas da Calábria.",
            "Debates filosóficos abertos em teatros onde o público votava livremente se concordava ou não com os discursos do líder.",
            "Festivais pacifistas de música sacra que reuniam soldados italianos e operários franceses nas fronteiras alpinas.",
            "Incentivo à meditação silenciosa e à recusa individual de usar uniformes e distintivos partidários em vias públicas."
        ],
        "A",
        "- **Etapa 1:** Compreender os mecanismos psicossociais de adesão ao totalitarismo analisados por teóricos sociais.\n- **Etapa 2:** Analisar como o espetáculo fascista substituía a angústia da crise e do isolamento por um sentimento de pertencimento a uma comunidade invencível.\n- **Etapa 3:** Identificar que a desumanização de bodes expiatórios (judeus, comunistas, minorias) funcionava como válvula de escape para tensões sociais reprimidas."
    ),
    # q53 - Gab B
    (
        "EM13CHS603",
        "A comparação entre o totalitarismo nazista e o stalinismo evidencia que, no plano da fundamentação ideológica última, os dois regimes diferiam porque:",
        [
            "O nazismo pretendia implantar a igualdade econômica universal sem classes sociais, enquanto o stalinismo defendia o direito divino dos reis.",
            "O nazismo legitimava-se no racismo biológico ariano e no darwinismo social, enquanto o stalinismo justificava-se no marxismo-leninismo distorcido pela burocracia.",
            "O stalinismo adotou o livre mercado e a privatização de fazendas, enquanto o nazismo coletivizou todas as pequenas oficinas mecânicas do país.",
            "O nazismo extinguiu totalmente o exército regular, enquanto o stalinismo governou sem tribunais e sem censura à imprensa diária.",
            "Ambos os regimes rejeitavam a propaganda estatal e consideravam desnecessário o culto à personalidade de seus chefes supremos."
        ],
        "B",
        "- **Etapa 1:** Comparar as matrizes ideológicas centrais dos dois regimes totalitários do século XX.\n- **Etapa 2:** Identificar a divergência axial: o mito biológico e racial da supremacia ariana (nazismo) versus a narrativa de luta de classes e defesa do Estado socialista (stalinismo).\n- **Etapa 3:** Constatar que, embora utilizassem métodos de terror e controle idênticos, seus horizontes filosóficos de legitimação eram antagônicos."
    ),
    # q54 - Gab C
    (
        "EM13CHS102",
        "A instabilidade crônica da República de Weimar (1919–1933) decorreu, entre outros fatores estruturais, de:",
        [
            "Uma cláusula do tratado de paz que obrigava todos os senadores a professarem o catolicismo ortodoxo grego de Bizâncio.",
            "A invasão constante de navios pesqueiros do mar do Norte que bloqueavam o abastecimento de batatas nas comarcas do sul.",
            "Uma constituição avançada que convivia com uma burocracia, judiciário e Forças Armadas hostis à democracia e apegados ao autoritarismo.",
            "A ausência completa de partidos políticos no parlamento alemão, sendo o presidente escolhido por aclamação militar anual.",
            "A recusa dos cidadãos de Berlim em utilizar eletricidade e água encanada em razão de crenças milenares na natureza selvagem."
        ],
        "C",
        "- **Etapa 1:** Analisar a arquitetura institucional da República de Weimar após a queda do Império de Guilherme II em 1918.\n- **Etapa 2:** Observar a contradição: uma constituição democrática de vanguarda operando sobre estruturas estatais (juízes, oficiais, professores) profundamente conservadoras.\n- **Etapa 3:** Concluir que a República permaneceu uma 'democracia sem democratas', facilitando sua demolição por forças totalitárias de direita."
    ),
    # q55 - Gab D
    (
        "EM13CHS503",
        "No campo da manipulação da memória histórica, o stalinismo destacou-se pela utilização sistemática de recursos como:",
        [
            "A distribuição de fotografias originais sem retoques para todos os lares camponeses da Ucrânia e da Bielorrússia.",
            "A contratação de historiadores estrangeiros independentes para escrever a história dos congressos operários de Moscou.",
            "A preservação intacta de todos os memoriais e estátuas de generais czaristas derrubados durante a guerra civil.",
            "O apagamento documental e a falsificação de fotografias históricas para remover imagens de líderes expurgados e fuzilados.",
            "A proibição perpétua de que jornais e livros didáticos fizessem qualquer menção elogiosa à biografia de Vladimir Lenin."
        ],
        "D",
        "- **Etapa 1:** Analisar o controle totalitário da história pelo aparato de propaganda e censura stalinista.\n- **Etapa 2:** Identificar o clássico expediente de adulteração iconográfica: Trotsky, Kamenev e outros líderes foram literalmente apagados de fotos históricas ao lado de Lenin.\n- **Etapa 3:** Reconhecer que o controle do passado era instrumento indispensável para a manutenção do dogma da infalibilidade do poder presente."
    ),
    # q56 - Gab E
    (
        "EM13CHS603",
        "A Noite das Facas Longas (junho de 1934) expressou a decisão estratégica de Hitler de subordinar o radicalismo plebeu do movimento nazista para garantir:",
        [
            "A união pacífica com os partidos social-democratas da França em prol de um tratado de desarmamento geral na Europa.",
            "O fechamento imediato de todas as fábricas siderúrgicas da família Krupp para priorizar a fabricação de brinquedos educativos.",
            "A libertação irrestrita de todos os prisioneiros políticos que se encontravam detidos no campo de concentração de Dachau.",
            "A transferência do comando das Forças Armadas alemãs para generais mercenários contratados na Confederação Suíça.",
            "A aliança e o juramento de fidelidade do Exército regular tradicional (Reichswehr) e a confiança dos grandes industriais e financistas."
        ],
        "E",
        "- **Etapa 1:** Analisar as tensões internas no partido nazista: a liderança das SA (Ernst Röhm) defendia uma 'segunda revolução' anticapitalista e a absorção do exército.\n- **Etapa 2:** Observar a reação das elites tradicionais (generais prussianos e grandes magnatas industriais), que exigiam a liquidação das SA para apoiar Hitler.\n- **Etapa 3:** Concluir que o expurgo sangrento consolidou o pacto de ferro entre Hitler, o alto comando militar tradicional e o grande capital germânico."
    ),
    # q57 - Gab A
    (
        "EM13CHS501",
        "A distinção teórica entre 'terror' sob regimes despóticos clássicos e o 'terror totalitário' em Hannah Arendt reside no fato de que o segundo:",
        [
            "Não atinge apenas opositores reais, mas persegue populações inocentes previamente classificadas como 'inimigos objetivos' pela ideologia.",
            "Rejeita a prisão e a violência física, operando unicamente através de multas pecuniárias aplicadas aos proprietários de terras.",
            "É fiscalizado diariamente por uma comissão internacional de juristas eleita pelo Conselho da Sociedade das Nações de Genebra.",
            "Restringe-se estritamente aos indivíduos que tenham praticado roubos e homicídios comprovados diante de juízes de paz eleitos.",
            "Desaparece imediatamente assim que o governo conquista a maioria dos assentos nas duas câmaras do parlamento representativo."
        ],
        "A",
        "- **Etapa 1:** Analisar a definição arendtiana de 'inimigo objetivo' em regimes totalitários.\n- **Etapa 2:** Observar que no despotismo comum o tirano pune quem cometeu um ato hostil; no totalitarismo, a pessoa é eliminada pelo que ela 'é' (judeu, kulak, burguês).\n- **Etapa 3:** Concluir que a paranoia do terror totalitário independe de qualquer culpa individual fática, tornando todo cidadão um alvo potencial permanente."
    ),
    # q58 - Gab B
    (
        "EM13CHS603",
        "A reação tardia e hesitante das potências ocidentais diante da escalada militarista e expansionista do Eixo nos anos 1930 revelou:",
        [
            "A concordância unânime de todos os governos democráticos europeus com os princípios do racismo biológico ariano.",
            "A fragilidade política da Liga das Nações, desprovida de força armada própria e enfraquecida pelo isolacionismo dos Estados Unidos.",
            "O desinteresse completo da opinião pública internacional pelos acontecimentos bélicos travados no interior da Europa.",
            "A assinatura de pactos de amizade perpétua entre os chefes dos sindicatos de marinheiros britânicos e a cúpula da Gestapo.",
            "A imposição pelo Banco Central da Suíça de que nenhuma moeda internacional financiasse despesas militares de infantaria."
        ],
        "B",
        "- **Etapa 1:** Analisar o fracasso institucional da Liga das Nações frente às invasões da Manchúria pelo Japão (1931) e da Etiópia pela Itália (1935).\n- **Etapa 2:** Perceber a paralisia do sistema de segurança coletiva: a ausência dos EUA e o desarmamento moral das potências liberais impediram sanções eficazes.\n- **Etapa 3:** Constatar que a inoperância do organismo incentivou Hitler e Mussolini a acelerarem suas conquistas territoriais rumo à catástrofe da Segunda Guerra."
    ),
    # q59 - Gab C
    (
        "EM13CHS501",
        "Ao examinar o papel dos funcionários burocráticos no Holocausto sob a ótica da sociologia moderna, constata-se que a máquina do extermínio funcionou através de:",
        [
            "Apenas meia dúzia de fanáticos sádicos que desobedeciam às ordens ministeriais escritas pelos juízes de paz da capital.",
            "Comandantes mercenários voluntários que desconheciam o funcionamento de transportes ferroviários e rotas marítimas continentais.",
            "Uma vasta divisão do trabalho burocrático e técnico, na qual cada servidor cumpria sua tarefa específica alienando-se do resultado final criminoso.",
            "Oficiais aposentados que foram obrigados por ameaças de fuzilamento sumário a assinar papéis que não sabiam ler nem interpretar.",
            "Marinheiros estrangeiros contratados em portos neutros que acreditavam estar transportando cargas de fertilizantes agrícolas para a Polônia."
        ],
        "C",
        "- **Etapa 1:** Analisar a análise sociológica de Zygmunt Bauman em 'Modernidade e Holocausto' e as formulações de Hannah Arendt.\n- **Etapa 2:** Observar a fragmentação técnica: o programador das ferrovias, o datilógrafo, o químico e o guarda viam-se apenas como engrenagens eficientes.\n- **Etapa 3:** Concluir que a racionalidade instrumental moderna, despida de freios morais e universais, viabilizou a logística da morte em escala industrial."
    ),
    # q60 - Gab D
    (
        "EM13CHS603",
        "Em síntese, a ascensão dos totalitarismos no século XX demonstrou a vulnerabilidade das sociedades modernas perante regimes que mobilizam:",
        [
            "Tradições monárquicas feudais para extinguir o comércio internacional e restaurar o pastoreio comunal camponês nas florestas.",
            "A tecnologia moderna e o poder comunicacional de massa em nome de mitos biologizantes ou narrativas utópicas fechadas que aniquilam a dignidade humana.",
            "Apenas exércitos mercenários compostos por soldados desarmados sem a concordância de qualquer setor das classes sociais do país.",
            "Tratados diplomáticos assinados na Liga das Nações com o objetivo exclusivo de expandir escolas primárias confessionais no Oriente Médio.",
            "A concordância pacífica de juízes e promotores que defendiam o fim das polícias militares e a anistia universal imediata de todos os crimes."
        ],
        "D",
        "- **Etapa 1:** Sintetizar os traços universais do fenômeno totalitário no século XX.\n- **Etapa 2:** Analisar a combinação letal entre racionalidade técnica, meios de comunicação de massa, desespero econômico e fanatismo ideológico.\n- **Etapa 3:** Concluir que a memória desses regimes é essencial para a vigilância cívica permanente na defesa do Estado Democrático de Direito e dos Direitos Humanos."
    ),
]

def validar_e_gerar():
    todas = basicas + intermediarias + dificeis
    print(f"Total de questões: {len(todas)}")
    assert len(todas) == 60, f"Esperado 60 questões, obtido {len(todas)}"
    
    gabs = [q[3] for q in todas]
    contagem = Counter(gabs)
    print(f"Contagem de gabaritos: {contagem}")
    assert contagem == {'E': 12, 'A': 12, 'B': 12, 'C': 12, 'D': 12}, f"Distribuição incorreta: {contagem}"
    
    max_streak = 1
    curr = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            curr += 1
            if curr > max_streak:
                max_streak = curr
        else:
            curr = 1
    print(f"Maior repetição consecutiva: {max_streak}")
    assert max_streak <= 3, f"Streak excessivo: {max_streak}"
    
    # Palavras proibidas
    pedantes = [
        r"\bprerrogativa\w*\b", r"\bintrínsec[oa]s?\b", r"\bprescind\w*\b",
        r"\bsubjacente\w*\b", r"\befêmer[oa]s?\b", r"\bsupracitad[oa]s?\b",
        r"\bdestarte\b", r"\bprecípu[oa]s?\b", r"\bconsubstancia\w*\b",
        r"\bdepreende-se\b", r"\bassertiva\b", r"\bmormente\b",
        r"\bno\s+tocante\s+a\b", r"\bdirimir\b", r"\benseja\w*\b",
        r"\bauferir\b", r"\bhegemônic\w*\b", r"\bmitigar\b",
        r"\bfomentar\b", r"\bepistemológic\w*\b"
    ]
    
    for idx, q in enumerate(todas, 1):
        texto_q = q[1] + " " + " ".join(q[2]) + " " + q[4]
        for p in pedantes:
            m = re.search(p, texto_q, re.IGNORECASE)
            if m:
                print(f"ERRO: Palavra pedante detectada na Questão {idx}: '{m.group(0)}'")
                sys.exit(1)
        if "$" in texto_q or "R$" in texto_q:
            print(f"ERRO: Cifrão detectado na Questão {idx}!")
            sys.exit(1)

    # Montar Markdown
    linhas = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "O Período Entreguerras e o Desmoronamento da Ordem Liberal Europeia: As Sequelas da Primeira Guerra Mundial e a Grande Depressão de 1929; O Conceito Filosófico e Histórico de Totalitarismo (Hannah Arendt); O Fascismo Italiano de Mussolini: Estado Corporativo, Culto ao Líder e Repressão aos Opositores; O Nazismo Alemão de Hitler: O Terceiro Reich, O Terror da Gestapo e SS, Propaganda de Massas (Goebbels), Espaço Vital (Lebensraum) e Antissemitismo Sistêmico; O Stalinismo Soviético: Ditadura Burocrática, Coletivização Forçada e Expurgos Políticos."',
        'ebook_fonte: "em-his-c08-crise-democracias-ascensao-totalitarismos.md"',
        'habilidades: "EM13CHS102, EM13CHS501, EM13CHS503, EM13CHS602, EM13CHS603"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — A Crise das Democracias Liberais e a Ascensão dos Totalitarismos",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    letras = ["a", "b", "c", "d", "e"]
    
    for i in range(20):
        hab, enunc, alts, gab, resol = basicas[i]
        q_num = i + 1
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução:** {resol}")
        linhas.append("")

    linhas.append("## Nível Intermediário (Questões 21-40)")
    linhas.append("")
    for i in range(20):
        hab, enunc, alts, gab, resol = intermediarias[i]
        q_num = i + 21
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução:** {resol}")
        linhas.append("")

    linhas.append("## Nível Difícil (Questões 41-60)")
    linhas.append("")
    for i in range(20):
        hab, enunc, alts, gab, resol = dificeis[i]
        q_num = i + 41
        linhas.append(f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->")
        linhas.append(f"### Questão {q_num}")
        linhas.append(enunc)
        linhas.append("")
        for j, alt in enumerate(alts):
            linhas.append(f"{letras[j]}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab}")
        linhas.append(f"**Resolução Detalhada:**")
        linhas.append(resol)
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("- ARENDT, Hannah. **As Origens do Totalitarismo**. Tradução de Roberto Raposo. São Paulo: Companhia das Letras, 2012.")
    linhas.append("- ARENDT, Hannah. **Eichmann em Jerusalém: um relato sobre a banalidade do mal**. São Paulo: Companhia das Letras, 1999.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- FITZPATRICK, Sheila. **O Stalinismo Cotidiano: a vida comum em tempos extraordinários - a Rússia soviética nos anos 1930**. Rio de Janeiro: Record, 2017.")
    linhas.append("- GENTILE, Emilio. **Fascismo: história e interpretação**. Rio de Janeiro: Record, 2019.")
    linhas.append("- HOBSBAWM, Eric. **A Era dos Extremos: o breve século XX (1914–1991)**. São Paulo: Companhia das Letras, 1995.")
    linhas.append("- KERSHAW, Ian. **Hitler**. Tradução de Pedro Maia Soares. São Paulo: Companhia das Letras, 2010.")
    linhas.append("- ORWELL, George. **1984**. São Paulo: Companhia das Letras, 2009.")
    linhas.append("")

    conteudo_md = "\n".join(linhas)
    
    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"Rascunho gravado em: {arquivo_temporario}")
    
    # Executar o validador oficial
    print("Executando validador oficial...")
    cmd = [sys.executable, os.path.join(dir_base, "validador_educamob.py"), arquivo_temporario, caminho_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
        
    if res.returncode == 0:
        print("Sucesso absoluto! Capítulo 08 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

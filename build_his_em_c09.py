# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 09
Objeto: Estado, Populismo e Direitos: A Era Vargas e a Experiência Democrática (1930–1964)
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-09-estado-populismo-trabalhismo-vargas-democracia-1945-1964/ebooks/em-his-c09-estado-populismo-trabalhismo-vargas-democracia-1945-1964-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-09-estado-populismo-trabalhismo-vargas-democracia-1945-1964\ebooks\em-his-c09-estado-populismo-trabalhismo-vargas-democracia-1945-1964-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c09.md")

slug_objeto = "estado-populismo-e-direitos-era-vargas-e-democracia"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS603",
        "Qual foi a principal reivindicação que motivou a eclosão da Revolução Constitucionalista de 1932 no Estado de São Paulo?",
        [
            "A restauração imediata do regime escravocrata nas lavouras de cana-de-açúcar do interior paulista.",
            "A expulsão de todos os imigrantes italianos e japoneses que trabalhavam nas fábricas têxteis da capital.",
            "A adesão do Brasil ao Tratado de Versalhes e o envio de tropas armadas para combater rebeliões na Europa.",
            "O fechamento definitivo do porto de Santos para impedir a exportação de sacas de café para o mercado externo.",
            "A reconstitucionalização do país e o fim da intervenção autoritária do Governo Provisório de Getúlio Vargas."
        ],
        "E",
        "As elites paulistas rebelaram-se em 1932 exigindo uma nova constituição democrática e a autonomia política de São Paulo."
    ),
    # q02 - Gab A
    (
        "EM13CHS601",
        "Qual liderança feminista e cientista destacou-se na conquista do voto feminino no Código Eleitoral de 1932 no Brasil?",
        [
            "Bertha Lutz, fundadora da Federação Brasileira pelo Progresso Feminino e pioneira na luta sufragista.",
            "Princesa Isabel, regente imperial responsável por assinar a abolição da escravidão em maio de 1888.",
            "Anita Garibaldi, combatente revolucionária que lutou na Guerra dos Farrapos ao lado de estancieiros gaúchos.",
            "Maria Quitéria, soldada voluntária que combateu as tropas leais a Portugal na guerra de independência na Bahia.",
            "Chiquinha Gonzaga, musicista que compôs a primeira marcha carnavalesca e fundou sociedades de autores teatrais."
        ],
        "A",
        "Bertha Lutz foi a principal articuladora do movimento sufragista brasileiro, assegurando o voto feminino no Código Eleitoral de 1932."
    ),
    # q03 - Gab B
    (
        "EM13CHS603",
        "A Ação Integralista Brasileira (AIB), fundada em 1932 sob a liderança de Plínio Salgado, caracterizou-se ideologicamente por:",
        [
            "Defender o anarquismo operário, a abolição do Estado e a autogestão direta de galpões fabris e oficinas mecânicas.",
            "Inspirar-se no fascismo italiano, adotando o nacionalismo radical, o corporativismo, o lema 'Deus, Pátria e Família' e o uniforme verde.",
            "Preconizar a subordinação irrestrita da economia brasileira aos interesses bancários dos investidores de Wall Street.",
            "Propor a reforma agrária comunista radical com a entrega coletiva de fazendas a sindicatos camponeses do interior.",
            "Lutar pela restauração da monarquia parlamentarista com a coroação de nobres da dinastia de Bragança na corte."
        ],
        "B",
        "O integralismo representou a vertente fascista no Brasil, organizando milícias paramilitares que saudavam o chefe com o grito 'Anauê'."
    ),
    # q04 - Gab C
    (
        "EM13CHS603",
        "A Aliança Nacional Libertadora (ANL), criada em 1935 com Luís Carlos Prestes como presidente de honra, propunha como lema:",
        [
            "'Ordem, Progresso e Castigo', defendendo o fechamento imediato de todos os sindicatos fabris do Rio de Janeiro.",
            "'Todo Poder aos Monarcas', exigindo a devolução de terras confiscadas a nobres imperiais no século passado.",
            "'Pão, Terra e Liberdade', reunindo forças de esquerda, socialistas e tenentes democratas em uma frente antifascista.",
            "'Deus, Pátria e Família', defendendo o Estado corporativo autoritário e a repressão a manifestações operárias.",
            "'Comércio Livre sem Impostos', exigindo a entrega de portos marítimos a companhias de navegação da Grã-Bretanha."
        ],
        "C",
        "A ANL constituiu uma frente popular antifascista que combatia o latifúndio, o imperialismo e a opressão social no Brasil."
    ),
    # q05 - Gab D
    (
        "EM13CHS603",
        "Qual documento forjado serviu de justificativa para o golpe de Getúlio Vargas que implantou a ditadura do Estado Novo em 1937?",
        [
            "A Carta-Testamento, na qual o presidente denunciava pressões da oposição udenista antes de seu trágico suicídio.",
            "O Manifesto dos Coronéis, assinado por oficiais do exército contrários ao reajuste do salário mínimo nacional.",
            "O Tratado de Petrópolis, que formalizou a compra do território do Acre junto ao governo constitucional da Bolívia.",
            "O Plano Cohen, uma narrativa forjada que descrevia um falso plano de insurreição comunista e assassinatos em massa.",
            "O Acordo de Taubaté, que determinava a compra de excedentes cafeeiros estocados nos galpões portuários de Santos."
        ],
        "D",
        "O Plano Cohen, redigido pelo capitão integralista Olímpio Mourão Filho, foi divulgado pelo governo para espalhar pânico e legitimar o golpe."
    ),
    # q06 - Gab E
    (
        "EM13CHS602",
        "Qual órgão estatal criado em 1939 foi encarregado de exercer a censura e promover a propaganda cívica na ditadura do Estado Novo?",
        [
            "A Superintendência da Moeda e do Crédito (SUMOC), encarregada de controlar a emissão bancária de papel-moeda.",
            "O Conselho Nacional do Petróleo (CNP), responsável por perfurar os primeiros poços produtores de óleo na Bahia.",
            "A Comissão de Verificação de Poderes da Câmara, encarregada de validar diplomas de senadores governistas.",
            "O Banco Nacional de Desenvolvimento Econômico (BNDE), voltado a financiar projetos de infraestrutura básica.",
            "O Departamento de Imprensa e Propaganda (DIP), que controlava os jornais, o rádio e exaltava Vargas como 'Pai dos Pobres'."
        ],
        "E",
        "O DIP fiscalizava todos os meios de comunicação, censurava críticas e veiculava o programa oficial 'Hora do Brasil' no rádio."
    ),
    # q07 - Gab A
    (
        "EM13CHS602",
        "Promulgada em 1º de maio de 1943, a Consolidação das Leis do Trabalho (CLT) unificou a legislação laboral brasileira garantindo:",
        [
            "Direitos como salário mínimo, férias remuneradas, jornada de oito horas e indenização em caso de demissão imotivada.",
            "A autonomia absoluta dos sindicatos de fábrica para realizarem greves sem necessidade de comunicação prévia ao Ministério.",
            "A partilha obrigatória de cinquenta por cento dos lucros líquidos de todas as indústrias com as comissões de operários.",
            "A extinção do trabalho assalariado no campo e a imediata doação de sesmarias a todos os trabalhadores rurais.",
            "A proibição perpétua do emprego de mulheres em estabelecimentos comerciais e em escritórios da administração pública."
        ],
        "A",
        "A CLT sistematizou direitos conquistados pelos trabalhadores ao longo da década de 1930, vinculando-os à carteira de trabalho assinada."
    ),
    # q08 - Gab B
    (
        "EM13CHS102",
        "A criação da Companhia Siderúrgica Nacional (CSN) em Volta Redonda na década de 1940 foi viabilizada politicamente graças a:",
        [
            "Uma doação voluntária de recursos financeiros arrecadados entre imigrantes italianos que trabalhavam na lavoura.",
            "Uma negociação pragmática com os Estados Unidos, que forneceram crédito e tecnologia em troca do apoio brasileiro na guerra.",
            "Um empréstimo compulsório cobrado de todos os proprietários de fazendas cafeeiras do interior paulista.",
            "A venda de ilhas oceânicas do litoral nordestino para frotas mercantes da marinha de guerra da Alemanha nazista.",
            "Um superávit orçamentário decorrente do monopólio estatal da borracha silvestre exportada pelo porto de Manaus."
        ],
        "B",
        "Vargas barganhou estrategicamente entre as potências do Eixo e os Aliados, obtendo dos EUA o financiamento para erguer a siderúrgica de Volta Redonda."
    ),
    # q09 - Gab C
    (
        "EM13CHS603",
        "O movimento cívico popular conhecido como 'Queremismo', surgido na fase final do Estado Novo em 1945, tinha como lema:",
        [
            "'Queremos a Monarquia Já', defendendo a coroação imediata de descendentes da corte imperial de Dom Pedro II.",
            "'Queremos a Guerra Total', exigindo o envio de divisões de infantaria para ocupar permanentemente o território da Áustria.",
            "'Queremos Getúlio', reivindicando a permanência de Vargas no poder e a convocação de uma assembleia constituinte com ele no governo.",
            "'Queremos o Livre Mercado', pedindo a liquidação imediata da Petrobras e a entrega das refinarias a empresas estrangeiras.",
            "'Queremos a Censura Perpétua', propondo que todos os jornais da capital fossem fechados pelo Ministério da Justiça."
        ],
        "C",
        "O Queremismo mobilizou massas trabalhadoras que temiam a perda de seus direitos sociais com a derrubada de Vargas pela oposição udenista."
    ),
    # q10 - Gab D
    (
        "EM13CHS603",
        "Qual partido político fundado em 1945 destacou-se pela oposição ferrenha ao getulismo e pela defesa do liberalismo econômico?",
        [
            "O Partido Trabalhista Brasileiro (PTB), fundado para aglutinar as lideranças sindicais e a classe trabalhadora urbana.",
            "O Partido Social Democrático (PSD), controlado pelas oligarquias estaduais tradicionais e pela burocracia do interior.",
            "O Partido Comunista do Brasil (PCB), que defendia a transição revolucionária proletária sob a liderança de Luís Carlos Prestes.",
            "A União Democrática Nacional (UDN), liderada por Carlos Lacerda e defensora da atração irrestrita de capitais estrangeiros.",
            "O Partido Republicano Paulista (PRP), agremiação que liderou a aliança do café com leite durante a Primeira República."
        ],
        "D",
        "A UDN reuniu setores das classes médias, empresários e intelectuais liberais anti-Vargas, associando o trabalhismo à demagogia populista."
    ),
    # q11 - Gab E
    (
        "EM13CHS603",
        "Durante o governo do general Eurico Gaspar Dutra (1946–1951), a política externa brasileira alinhou-se aos Estados Unidos por meio de:",
        [
            "A assinatura de um tratado militar que transformou a cidade do Rio de Janeiro na sede permanente da marinha norte-americana.",
            "A recusa sistemática em assinar a carta fundadora da Organização das Nações Unidas na conferência de São Francisco.",
            "O apoio armado a guerrilhas comunistas que combatiam governos monárquicos em ilhas situadas no oceano Índico.",
            "A compra de todas as indústrias químicas estatais alemãs para transferi-las aos seringais da bacia do rio Madeira.",
            "A cassação do registro legal do Partido Comunista do Brasil (PCB) e o rompimento diplomático com a União Soviética."
        ],
        "E",
        "No contexto da Guerra Fria, Dutra reprimiu a esquerda interna, fechou o PCB e colocou o país na órbita anticomunista de Washington."
    ),
    # q12 - Gab A
    (
        "EM13CHS102",
        "Qual campanha de mobilização cívica popular culminou na promulgação da Lei nº 2.004 de 1953, que criou a empresa estatal Petrobras?",
        [
            "'O Petróleo é Nosso', mobilizando estudantes, militares nacionalistas e sindicatos na defesa do monopólio estatal.",
            "'Queremos Getúlio', exigindo a prorrogação do mandato presidencial de Vargas sem a realização de eleições no Catete.",
            "'Legalidade Já', organizada no Rio Grande do Sul para garantir a posse de João Goulart na presidência da República.",
            "'Marcha da Família com Deus', realizada pelas elites conservadoras para derrubar as reformas de base em São Paulo.",
            "'Anauê pela Pátria', conduzida por camisas-verdes integralistas para confiscar as jazidas de carvão mineral de Santa Catarina."
        ],
        "A",
        "A campanha 'O Petróleo é Nosso' uniu amplos setores patrióticos contra a entrega do subsolo brasileiro a conglomerados petrolíferos internacionais."
    ),
    # q13 - Gab B
    (
        "EM13CHS603",
        "Qual episódio violento ocorrido no Rio de Janeiro em agosto de 1954 acelerou a crise política que culminou no suicídio de Getúlio Vargas?",
        [
            "O bombardeio aéreo dos galpões industriais do bairro da Mooca ordenado por brigadeiros da Aeronáutica.",
            "O Atentado da Rua Tonelero contra o jornalista Carlos Lacerda, que resultou na morte do major da Aeronáutica Rubens Vaz.",
            "A invasão armada do Palácio do Catete por soldados voluntários comandados pela guarda civil de Belo Horizonte.",
            "O assassinato do ministro do Trabalho João Goulart nas escadarias da sede do Supremo Tribunal de Justiça.",
            "A prisão arbitrária do Marechal Deodoro da Fonseca por ordem judicial expedida pelo Congresso Nacional."
        ],
        "B",
        "O atentado da Rua Tonelero envolveu a guarda pessoal de Vargas (Gregório Fortunato), fornecendo à oposição o pretexto para exigir sua renúncia."
    ),
    # q14 - Gab C
    (
        "EM13CHS603",
        "A frase final da célebre Carta-Testamento deixada por Getúlio Vargas em 24 de agosto de 1954 continha a seguinte declaração:",
        [
            "'Nada mais parecido com um saquarema do que um luzia no poder, pois todos defendem a ordem imperial.'",
            "'Somos da América e queremos ser americanos, rompendo com o anacronismo monárquico europeu.'",
            "'Sereno, dou o primeiro passo no caminho da eternidade. Saio da vida para entrar na História.'",
            "'Era a um tempo o sangue de uma rocha e o gemido de uma estátua, calando as paixões da terra.'",
            "'A massa popular assistiu àquele espetáculo atônita, bestializada, supondo ser apenas um desfile militar.'"
        ],
        "C",
        "A frase histórica de Vargas converteu sua morte trágica em arma política, desarticulando o golpe da UDN e adiando a tomada militar do poder."
    ),
    # q15 - Gab D
    (
        "EM13CHS102",
        "O Plano de Metas implementado durante o governo do presidente Juscelino Kubitschek (1956–1961) resumia-se no slogan desenvolvimentista:",
        [
            "'Nenhuma gota de petróleo estrangeiro em solo nacional', priorizando o fechamento de refinarias particulares.",
            "'Pão, Terra e Liberdade', exigindo a reforma agrária imediata e a estatização de todas as estradas de ferro.",
            "'Ordem e Disciplina Militar nas Fábricas', proibindo a entrada de capitais estrangeiros em empresas de energia elétrica.",
            "'50 anos de progresso em 5 anos de governo', focando investimentos pesados em energia, transportes e indústria automotiva.",
            "'Deus, Pátria e Trabalho Rural', incentivando a migração voluntária de operários urbanos para fazendas de café."
        ],
        "D",
        "O lema de JK sintetizou a aceleração industrial e a construção de Brasília, modernizando o país por meio do nacional-desenvolvimentismo."
    ),
    # q16 - Gab E
    (
        "EM13CHS603",
        "Qual manobra política surpreendente foi adotada pelo presidente Jânio Quadros em agosto de 1961, após apenas sete meses de mandato?",
        [
            "Decretou a dissolução do Congresso Nacional e proclamou uma monarquia absolutista em praça pública no Rio de Janeiro.",
            "Transferiu o governo federal para a cidade de Salvador e confiscou os depósitos de todos os bancos estrangeiros.",
            "Assinou a declaração de guerra imediata contra a República Popular da China para agradar a bancada udenista de deputados.",
            "Renunciou voluntariamente à cidadania brasileira e mudou-se para a Europa a bordo de um navio pesqueiro inglês.",
            "Apresentou sua renúncia ao cargo alegando a ação de 'forças ocultas', esperando retornar nos braços do povo com plenos poderes."
        ],
        "E",
        "Jânio calculou erradamente que o Congresso não aceitaria sua renúncia em razão do medo dos militares ao vice esquerdista João Goulart."
    ),
    # q17 - Gab A
    (
        "EM13CHS603",
        "A Campanha da Legalidade, deflagrada no Rio Grande do Sul pelo governador Leonel Brizola em 1961, tinha como objetivo:",
        [
            "Garantir a posse constitucional de João Goulart na presidência da República diante do veto ilegal de ministros militares.",
            "Exigir a invasão militar imediata da capital federal por tropas de choque da polícia gaúcha para fechar o Congresso.",
            "Apoiar o retorno de Jânio Quadros ao Palácio do Planalto com a concessão de poderes absolutistas extraordinários.",
            "Impor o regime comunista na bacia platina com a distribuição forçada de rebanhos de gado a lavradores pobres.",
            "Proibir o tráfego de trens de passageiros entre Porto Alegre e as províncias pecuaristas do norte argentino."
        ],
        "A",
        "Brizola mobilizou a Brigada Militar e montou a 'Cadeia da Legalidade' no rádio para fazer cumprir a Constituição e empossar Jango."
    ),
    # q18 - Gab B
    (
        "EM13CHS603",
        "Para contornar o veto militar e viabilizar a posse de João Goulart em 1961, o Congresso Nacional aprovou uma emenda que adotou:",
        [
            "A ditadura militar provisória colegiada chefiada pelos três comandantes das Forças Armadas nacionais.",
            "O sistema parlamentarista de governo, reduzindo os poderes presidenciais e criando o cargo de Primeiro-Ministro.",
            "A extinção do Poder Executivo federal, transferindo a chefia do Estado para os governadores de São Paulo e Minas Gerais.",
            "A realização de sorteio matemático entre os ministros do Supremo Tribunal para escolher o novo presidente da República.",
            "A prorrogação do mandato de deputados federais por tempo indeterminado até a normalização financeira dos bancos."
        ],
        "B",
        "O parlamentarismo foi a solução conciliatória que permitiu a posse de Jango com poderes limitados, tendo Tancredo Neves como primeiro-ministro."
    ),
    # q19 - Gab C
    (
        "EM13CHS602",
        "Como João Goulart recuperou os plenos poderes da presidência da República no início do ano de 1963?",
        [
            "Através de um golpe armado no qual tanques de guerra do Exército cercaram o prédio do Congresso Nacional em Brasília.",
            "Por meio de um decreto-lei assinado por embaixadores diplomáticos da Organização dos Estados Americanos de Washington.",
            "Pela realização de um plebiscito popular nacional em janeiro de 1963, no qual a esmagadora maioria votou pelo presidencialismo.",
            "Mediante a renúncia voluntária do Primeiro-Ministro Tancredo Neves em transmissão oficial de rádio e televisão.",
            "Pela aprovação de um tratado militar secreto com a marinha mercante do Japão que financiou a campanha governista."
        ],
        "C",
        "A população brasileira compareceu em massa às urnas e rejeitou o parlamentarismo com mais de 80% dos votos, devolvendo os poderes a Jango."
    ),
    # q20 - Gab D
    (
        "EM13CHS602",
        "Qual conjunto de propostas estruturais encaminhado por João Goulart ao Congresso visava modernizar o país e desconcentrar rendas?",
        [
            "O Plano SALTE, voltado exclusivamente para a compra de vacinas contra a gripe e medicamentos em farmácias públicas.",
            "O Programa de Metas, centrado na construção de rodovias asfaltadas e usinas hidrelétricas com capitais norte-americanos.",
            "A Política das Salvações, que utilizava tropas federais para derrubar governadores que cobravam impostos sobre gado.",
            "As Reformas de Base, que incluíam reforma agrária, educacional, tributária, bancária e ampliação do voto aos analfabetos.",
            "O Plano Cohen, destinado a confiscar as pequenas oficinas mecânicas do interior para transformá-las em silos estatais."
        ],
        "D",
        "As Reformas de Base foram a bandeira de Jango para enfrentar as desigualdades históricas, provocando forte resistência das elites conservadoras."
    ),
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS501",
        "O cientista político Wanderley Guilherme dos Santos formulou o conceito de 'cidadania regulada' para explicar que no Brasil pós-1930:",
        [
            "O voto secreto foi estendido de forma imediata a todos os cidadãos analfabetos e soldados rasos das Forças Armadas.",
            "Todos os habitantes tinham direitos garantidos pelo simples fato de residirem em solo nacional sem qualquer exigência profissional.",
            "As decisões judiciais dependiam da aprovação de conselhos comunitários de operários sem vínculo formal com cartórios públicos.",
            "O Estado aboliu o controle sobre sindicatos e permitiu a criação livre de dezenas de associações trabalhistas por fábrica.",
            "A cidadania foi condicionada à inserção formal no mercado de trabalho regulamentado, reconhecida pela carteira assinada."
        ],
        "E",
        "O autor demonstra que a cidadania não era universal, mas um privilégio ocupacional regulado pelo Estado para quem tivesse profissão reconhecida."
    ),
    # q22 - Gab A
    (
        "EM13CHS603",
        "Na interpretação clássica do sociólogo Francisco Weffort em 'O Populismo na Política Brasileira', o fenômeno populista emergiu de:",
        [
            "Uma situação de vazio de poder e crise de hegemonia na qual nenhuma classe social conseguia governar o país isoladamente.",
            "Uma revolução camponesa armada comandada por líderes sindicais anarquistas que destruíram todas as indústrias de São Paulo.",
            "Um complô secreto de generais prussianos contratados pelo Ministério da Guerra para treinar cadetes no sertão nordestino.",
            "A vitória eleitoral incontestada de monarquistas católicos que exigiam a restauração imediata do regime da Constituição de 1824.",
            "A ausência completa de indústrias e cidades, sendo a política decidida unicamente por coronéis donos de terras no interior."
        ],
        "A",
        "Weffort explica que o populismo foi o produto do Estado de compromisso entre as velhas oligarquias agrárias, a burguesia e as massas urbanas."
    ),
    # q23 - Gab B
    (
        "EM13CHS602",
        "A tese historiográfica de Angela de Castro Gomes em 'A Invenção do Trabalhismo' contesta a visão de que os trabalhadores eram passivos ao argumentar que:",
        [
            "Os operários recusavam terminantemente todas as leis trabalhistas do governo Vargas, preferindo acordos informais com capatazes.",
            "O trabalhismo operou como um pacto de troca mútua entre Estado e classe trabalhadora, no qual direitos reais foram legitimados e cobrados.",
            "As leis sociais foram impostas sem qualquer benefício material aos trabalhadores para enriquecer banqueiros internacionais de Londres.",
            "Os sindicatos operários eram agremiações controladas exclusivamente por padres jesuítas contrários ao pagamento de salários monetários.",
            "A classe trabalhadora urbana exigia o retorno imediato da escravidão nas fazendas cafeeiras para reduzir o desemprego na capital."
        ],
        "B",
        "A autora demonstra que o trabalhismo getulista não foi mera manipulação cínica, mas uma construção pactuada de cidadania e dignidade obreira."
    ),
    # q24 - Gab C
    (
        "EM13CHS401",
        "A política cultural do Estado Novo em relação à música popular, especialmente o samba, procurou deliberadamente:",
        [
            "Banir o uso de instrumentos musicais tradicionais como pandeiros e tamborins para impor o violino europeu nas praças.",
            "Obrigar todos os compositores carnavalescos a cantarem marchas militares traduzidas diretamente do idioma oficial alemão.",
            "Reprimir a apologia da malandragem e da boemia, incentivando letras que exaltassem a dignidade do trabalho e do operário disciplinado.",
            "Proibir apresentações de cantores populares em emissoras de rádio para forçar a população a frequentar óperas na capital.",
            "Entregar a administração das escolas de samba cariocas a generais veteranos da Guerra da Tríplice Aliança no Prata."
        ],
        "C",
        "O DIP censurou sambas que celebravam o 'malandro' vadio e premiou canções patrióticas que exaltavam o trabalho e a fábrica como virtudes cívicas."
    ),
    # q25 - Gab D
    (
        "EM13CHS603",
        "A crise política que culminou no suicídio de Getúlio Vargas em agosto de 1954 esteve diretamente ligada à oposição da UDN ao:",
        [
            "Decreto presidencial que autorizou o confisco de todas as frotas de bondes elétricos particulares da cidade de Santos.",
            "Projeto de construção de uma base militar naval soviética nas margens da Baía de Guanabara aprovado pelo Senado.",
            "Tratado de paz que devolvia as províncias do sul do território nacional para o controle do governo constitucional da Argentina.",
            "Reajuste de cem por cento do salário mínimo concedido por João Goulart e ao projeto nacionalista de controle da economia.",
            "Envio obrigatório de milhares de trabalhadores fabris para a extração forçada de borracha silvestre nas matas do Acre."
        ],
        "D",
        "O aumento salarial decretado por Vargas e a defesa do monopólio estatal do petróleo acirraram a conspiração golpista civil-militar liderada pela UDN."
    ),
    # q26 - Gab E
    (
        "EM13CHS102",
        "O 'modelo do tripé' adotado no nacional-desenvolvimentismo do governo Juscelino Kubitschek (Plano de Metas) estruturou-se na articulação entre:",
        [
            "As cooperativas indígenas da Amazônia, as ordens eclesiásticas católicas e os pequenos artesãos autônomos do sertão nordestino.",
            "Os bancos estatais da França, a marinha de guerra mercante da Holanda e os latifúndios de cana-de-açúcar de Pernambuco.",
            "Os sindicatos anarquistas de tecelões, as guildas de carpinteiros navais e as empresas mineradoras estatais da Alemanha.",
            "As companhias de aviação civil dos Estados Unidos, os pecuaristas do Rio Grande do Sul e as alfândegas portuárias do Pará.",
            "O capital estatal (infraestrutura e energia), o capital estrangeiro (indústria automobilística) e o capital privado nacional (bens de consumo)."
        ],
        "E",
        "O arranjo do tripé econômico de JK garantiu a rápida modernização industrial brasileira, combinando investimentos públicos e multinacionais."
    ),
    # q27 - Gab A
    (
        "EM13CHS602",
        "A construção de Brasília durante o governo JK (1956–1961) cumpriu objetivos geopolíticos e econômicos centrais, tais como:",
        [
            "Interiorizar o povoamento e o desenvolvimento econômico, integrando as regiões do Centro-Oeste e Norte à malha rodoviária.",
            "Proteger o gabinete ministerial contra ataques de submarinos de guerra que navegavam nas águas do oceano Atlântico.",
            "Afastar o parlamento federal das comarcas de gado do interior paulista para favorecer as indústrias pesadas do Paraná.",
            "Transferir a administração das alfândegas fiscais para vilas sertanejas que não cobravam tributos sobre mercadorias.",
            "Cumprir um tratado assinado com a corte britânica que exigia a transferência da capital para áreas desprovidas de operários."
        ],
        "A",
        "Brasília integrou o território nacional através de grandes rodovias radiais, afastando o centro decisório da pressão operária e popular do Rio."
    ),
    # q28 - Gab B
    (
        "EM13CHS603",
        "A política externa adotada por Jânio Quadros em 1961 ficou conhecida como Política Externa Independente (PEI) por ter:",
        [
            "Determinado a saída do Brasil da Organização das Nações Unidas e a expulsão imediata de todos os embaixadores europeus.",
            "Buscado relações diplomáticas e comerciais autônomas com países do bloco socialista e do Terceiro Mundo, condecorando Che Guevara.",
            "Assinado acordos de subordinação militar irrestrita às decisões emitidas pelos comandantes das bases do exército norte-americano.",
            "Proibido a entrada de navios cargueiros estrangeiros nos portos brasileiros para forçar o transporte terrestre por mulas.",
            "Declarado apoio militar aos impérios coloniais europeus que combatiam guerras de libertação no continente africano."
        ],
        "B",
        "A PEI rompeu com o alinhamento automático a Washington na Guerra Fria, aproximando o país de nações não alinhadas e gerando fúria na UDN."
    ),
    # q29 - Gab C
    (
        "EM13CHS602",
        "O Estatuto do Trabalhador Rural, promulgado durante o governo de João Goulart em março de 1963, constituiu um marco histórico ao:",
        [
            "Determinar o fuzilamento sumário de todos os estancieiros que mantivessem rebanhos de cavalos sem autorização governamental.",
            "Proibir o cultivo de feijão e milho em propriedades rurais para favorecer as importações de alimentos do mercado europeu.",
            "Estender pela primeira vez aos trabalhadores do campo direitos laborais como salário mínimo, férias e repouso remunerado.",
            "Obrigar todos os camponeses a prestarem serviço militar obrigatório nas fronteiras com a Bolívia e a Venezuela.",
            "Subordinar as cooperativas agrícolas aos proprietários de usinas açucareiras filiados à União Democrática Nacional."
        ],
        "C",
        "Pela primeira vez na história brasileira, a legislação trabalhista rompeu os portões dos latifúndios, concedendo cidadania aos camponeses."
    ),
    # q30 - Gab D
    (
        "EM13CHS603",
        "O Comício da Central do Brasil, realizado no Rio de Janeiro em 13 de março de 1964, reuniu centenas de milhares de pessoas para apoiar:",
        [
            "O retorno imediato de Dom Pedro II ao trono imperial e a restituição do Poder Moderador na administração nacional.",
            "A declaração de guerra imediata contra os Estados Unidos em razão do cancelamento de empréstimos concedidos a ferrovias.",
            "A privatização completa da Petrobras e da Companhia Siderúrgica Nacional com a venda de ações na bolsa de Londres.",
            "A assinatura de decretos presidenciais de João Goulart desapropriando terras às margens de rodovias e estatizando refinarias privadas.",
            "A cassação definitiva dos mandatos de todos os deputados trabalhistas eleitos pelas bancadas dos Estados do Norte e Sul."
        ],
        "D",
        "No comício da Central, Jango assinou decretos que materializavam o início das Reformas de Base, provocando a reação definitiva das forças conservadoras."
    ),
    # q31 - Gab E
    (
        "EM13CHS603",
        "A Marcha da Família com Deus pela Liberdade, realizada em São Paulo em 19 de março de 1964, expressou a reação conservadora organizada por:",
        [
            "Sindicatos de marinheiros negros e soldados conscritos que exigiam a destituição de generais das Forças Armadas.",
            "Ligas Camponesas do Nordeste e operários fabris do ABC paulista que reivindicavam a reforma agrária imediata.",
            "Tribos indígenas confederadas que pretendiam reaver terras ancestrais ocupadas por cafeicultores no vale do Paraíba.",
            "Professores universitários e artistas de vanguarda que protestavam contra a censura oficial imposta aos jornais diários.",
            "Classes médias, Igreja Católica conservadora, empresários e setores militares, denunciando o perigo de um suposto golpe comunista de Jango."
        ],
        "E",
        "A Marcha ofereceu a legitimação civil de massas que as Forças Armadas precisavam para deflagrar o golpe civil-militar dias depois."
    ),
    # q32 - Gab A
    (
        "EM13CHS601",
        "A chamada 'Carta aos Trabalhadores do Brasil', pronunciada por Vargas em 1º de maio de 1951, continha como diretriz principal:",
        [
            "O convite para que a classe operária se organizasse em sindicatos para defender suas conquistas e apoiar o governo nacionalista.",
            "A ordem expressa de que todos os operários entregassem suas economias aos bancos privados ingleses para conter a inflação.",
            "A proibição definitiva da realização de comícios e celebrações públicas em estádios de futebol durante os finais de semana.",
            "A exigência de que os trabalhadores industriais pagassem impostos extraordinários sobre salários para financiar fazendeiros de café.",
            "A ameaça de demissão sumária de qualquer trabalhador que comprasse produtos fabricados por empresas estatais brasileiras."
        ],
        "A",
        "Em seu discurso de retorno, Vargas incentivou a mobilização sindical para pressionar o Congresso contra as forças conservadoras da UDN."
    ),
    # q33 - Gab B
    (
        "EM13CHS603",
        "O 'Manifesto dos Coronéis', divulgado em fevereiro de 1954 por dezenas de oficiais do Exército, manifestava indignação militar contra:",
        [
            "A decisão do governo federal de dissolver os quartéis de artilharia e transferir armamentos pesados para a Guarda Nacional.",
            "A proposta ministerial de dobrar o salário mínimo nacional, o que aproximaria o soldo de tenentes e sargentos da remuneração de operários.",
            "A assinatura de tratados internacionais que obrigavam o Brasil a enviar regimentos infantis para combater na península da Coreia.",
            "O encerramento do monopólio estatal da borracha silvestre mantido pela Superintendência de Abastecimento da Amazônia.",
            "A recusa do presidente da República em assinar a exoneração do chefe da polícia secreta do Ministério da Justiça."
        ],
        "B",
        "Os oficiais do Exército protestavam contra a equiparação salarial com trabalhadores fabris desprovidos de instrução militar, forçando a demissão de Jango."
    ),
    # q34 - Gab C
    (
        "EM13CHS102",
        "A contradição econômica do governo Juscelino Kubitschek decorreu do fato de que o intenso crescimento industrial foi acompanhado por:",
        [
            "A queda total da produção agrícola de café e o consequente enriquecimento generalizado de meeiros nordestinos.",
            "O congelamento absoluto das tarifas de transporte público e a ausência completa de empréstimos concedidos por bancos externos.",
            "A forte emissão monetária, o endividamento externo acelerado e a inflação crônica que arrochou o custo de vida dos assalariados.",
            "A distribuição de lotes de terras urbanas gratuitas para todos os operários migrantes que trabalharam na construção de Brasília.",
            "O superávit primário permanente nas contas do governo com redução da dívida externa para níveis próximos de zero."
        ],
        "C",
        "A política desenvolvimentista de JK financiou obras monumentais com endividamento e emissão de moeda, gerando a crise inflacionária dos anos 1960."
    ),
    # q35 - Gab D
    (
        "EM13CHS602",
        "As Ligas Camponesas, lideradas pelo advogado Francisco Julião no Nordeste durante os anos 1950 e 1960, tinham como bandeira central:",
        [
            "O retorno à monarquia parlamentarista com a entrega do comando das usinas de cana aos bispos da diocese de Olinda.",
            "A proibição do uso de enxadas e foices em propriedades rurais para priorizar tratores importados dos Estados Unidos.",
            "A expulsão imediata de todos os médicos que vacinavam crianças contra o tétano e a varíola nas feiras sertanejas.",
            "A reforma agrária radical sob o lema 'na lei ou na marra', organizando meeiros e posseiros contra os abusos dos latifundiários.",
            "O fechamento das estradas fluviais no rio São Francisco para impedir a chegada de carregamentos de charque platino."
        ],
        "D",
        "As Ligas Camponesas mobilizaram os trabalhadores rurais marginalizados, tornando a reforma agrária o ponto central do debate político pré-1964."
    ),
    # q36 - Gab E
    (
        "EM13CHS603",
        "A conspiração civil-militar que desaguou no golpe de 1964 contou com a ativa participação de órgãos conspiratórios e de classe, entre os quais:",
        [
            "O Ministério da Educação e Cultura e a Associação Brasileira de Escritores Românticos da Academia de Letras.",
            "A Federação dos Operários Sapateiros e o Sindicato dos Trabalhadores Ferroviários da Estrada de Ferro Central do Brasil.",
            "A Sociedade dos Amigos do Índio e os conselhos deliberativos comunitários das reservas florestais da Amazônia.",
            "As companhias de navegação fluvial da Bacia do Prata e a diretoria de patrimônio do Teatro Municipal do Rio de Janeiro.",
            "O Instituto Brasileiro de Ação Democrática (IBAD) e o Instituto de Pesquisas e Estudos Sociais (IPES), financiados por empresários e pelos EUA."
        ],
        "E",
        "O IPES e o IBAD orquestraram a guerra psicológica, financiaram campanhas udenistas e mobilizaram a imprensa para desestabilizar o governo Jango."
    ),
    # q37 - Gab A
    (
        "EM13CHS606",
        "A repressão à Intentona Comunista de novembro de 1935 serviu para que o governo Vargas impusesse um endurecimento autoritário marcado por:",
        [
            "A decretação do estado de sítio permanente, a criação do Tribunal de Segurança Nacional e a prisão massiva de opositores políticos.",
            "A entrega da chefia do Estado-Maior do Exército aos generais da marinha mercante da Inglaterra e dos Estados Unidos.",
            "A dissolução imediata de todas as fábricas automobilísticas paulistas para transformá-las em granjas de cultivo de feijão.",
            "A permissão para que os membros da Ação Integralista Brasileira formassem tribunais militares em comarcas sertanejas.",
            "A obrigação de que todos os cidadãos brasileiros aprendessem a falar o idioma russo em escolas da rede pública estadual."
        ],
        "A",
        "A frustrada insurreição armada comunista abriu caminho para a caça sistemática aos dissidentes de esquerda e pavimentou o golpe do Estado Novo."
    ),
    # q38 - Gab B
    (
        "EM13CHS603",
        "A atitude do jornalista e deputado Carlos Lacerda em relação à estabilidade democrática nos anos 1950 manifestou-se na célebre frase sobre JK:",
        [
            "'A constituição é sagrada e devemos aceitar o resultado das urnas mesmo quando saímos derrotados pelo voto do povo.'",
            "'Não pode ser candidato; se for, não pode ser eleito; se eleito, não pode tomar posse; se tomar posse, não pode governar.'",
            "'A conciliação entre classes sociais é o único caminho civilizado para garantir o progresso das nações modernas.'",
            "'O imperador governa com sabedoria neutralizando as paixões estéreis dos partidos em favor da comunhão cívica.'",
            "'Todo o poder aos conselhos populares de fábrica eleitos democraticamente pelos operários dos galpões de São Paulo.'"
        ],
        "B",
        "A declaração de Lacerda simbolizava o golpismo sistemático da UDN, que rejeitava a soberania das urnas sempre que os candidatos getulistas venciam."
    ),
    # q39 - Gab C
    (
        "EM13CHS102",
        "O impacto da criação do Banco Nacional de Desenvolvimento Econômico (BNDE) em 1952 consistiu em dotar o Estado brasileiro de:",
        [
            "Uma casa da moeda privada administrada por comerciantes de tecidos ingleses para imprimir moedas de prata.",
            "Uma agência fiscal encarregada de confiscar os patrimônios dos pequenos comerciantes que vendiam trigo em feiras livres.",
            "Um instrumento financeiro público estratégico de longo prazo voltado ao investimento em infraestrutura, portos, energia e ferrovias.",
            "Um comitê de juristas encarregado de julgar processos criminais envolvendo fazendeiros cafeeiros do interior fluminense.",
            "Um fundo de aposentadorias que pagava pensões em dólares norte-americanos para imigrantes que trabalhavam na lavoura."
        ],
        "C",
        "Criado no segundo governo Vargas, o BNDE tornou-se a espinha dorsal financeira do planejamento industrial e da infraestrutura do país."
    ),
    # q40 - Gab D
    (
        "EM13CHS603",
        "A deposição de João Goulart entre 31 de março e 1º de abril de 1964 caracterizou-se como um golpe civil-militar porque:",
        [
            "Foi planejado exclusivamente por camponeses comunistas do interior do Ceará que pretendiam implantar a reforma agrária armada.",
            "Contou unicamente com a ação isolada de dois generais rebeldes que foram imediatamente presos pela corte marcial da Marinha.",
            "Aconteceu sem o apoio de nenhum jornal diário, emissora de televisão, governador de Estado ou magistrado da corte suprema.",
            "Articulou a cúpula das Forças Armadas com o apoio decisivo de governadores civis, grandes empresários, imprensa e o governo dos EUA.",
            "Determinou o encerramento do Exército nacional regular e a imediata entrega da defesa das fronteiras à Guarda Nacional."
        ],
        "D",
        "A historiografia adota o termo 'civil-militar' para evidenciar a conivência de governadores (Lacerda, Magalhães Pinto, Adhemar), mídia e empresariado."
    ),
]

# 20 Difíceis (q41-q60)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS501",
        "Ao examinar a dinâmica estrutural do trabalhismo varguista, Wanderley Guilherme dos Santos conclui que o modelo de cidadania regulada gerou um paradoxo ao:",
        [
            "Abolir a autoridade da polícia militar e instituir a fiscalização de fábricas por conselhos comunitários anarquistas de operários.",
            "Conceder todos os direitos trabalhistas aos pequenos posseiros rurais, deixando os trabalhadores urbanos sem qualquer proteção legal.",
            "Proibir a realização de greves nas indústrias farmacêuticas, mantendo a greve livre e incentivada nas refinarias estatais de petróleo.",
            "Permitir que apenas trabalhadores estrangeiros alforriados tivessem direito ao recebimento de salários mínimos pagos em moeda nacional.",
            "Incluir a classe operária urbana na rede de direitos sociais ao mesmo tempo em que a tutelava corporativamente, excluindo as massas rurais."
        ],
        "E",
        "- **Etapa 1:** Analisar a arquitetura da cidadania regulada: direitos atrelados à filiação a sindicatos oficiais reconhecidos pelo Ministério do Trabalho.\n- **Etapa 2:** Identificar a contrapartida: repressão à autonomia operária, imposto sindical compulsório e proibição da greve como crime contra a ordem pública.\n- **Etapa 3:** Concluir que o modelo produziu uma cidadania estratificada, que protegia o operariado industrial formal, mas mantinha o trabalhador do campo na servidão."
    ),
    # q42 - Gab A
    (
        "EM13CHS603",
        "A interpretação de Francisco Weffort sobre o populismo no Brasil (1945–1964) destaca que a fragilidade do sistema democrático derivava de sua natureza de:",
        [
            "Estado de compromisso, no qual o equilíbrio entre classes antagônicas dependia da figura arbitral do líder carismático e da cooptação estatal.",
            "Ditadura monárquica disfarçada onde os herdeiros de Dom Pedro II controlavam o Ministério da Guerra através do Conselho de Estado.",
            "Regime revolucionário camponês que aboliu a propriedade privada de todas as indústrias automobilísticas e fazendas cafeeiras.",
            "Governo parlamentarista estrito no qual a Câmara dos Deputados mantinha o controle absoluto sobre o orçamento e as frotas de guerra.",
            "Anarquia partidária mantida pelo desinteresse absoluto das classes médias urbanas em participar de qualquer eleição municipal."
        ],
        "A",
        "- **Etapa 1:** Compreender a teoria de Weffort sobre o Estado de compromisso no entreguerras e na redemocratização.\n- **Etapa 2:** Analisar as contradições: burguesia industrial frágil sem hegemonia própria, massas urbanas mobilizadas sem partidos autônomos e latifúndio tradicional em defesa de privilégios.\n- **Etapa 3:** Reconhecer que, quando a crise econômica polarizou as classes na década de 1960, o mecanismo populista de conciliação desmoronou."
    ),
    # q43 - Gab B
    (
        "EM13CHS102",
        "Ao comparar o projeto nacional-desenvolvimentista de Vargas com o de Juscelino Kubitschek, a historiografia econômica aponta como distinção crucial:",
        [
            "Vargas promoveu a privatização acelerada de todas as minas de minério, enquanto JK nacionalizou até as pequenas cooperativas de sapateiros.",
            "Vargas priorizou o investimento estatal estratégico na indústria de base e energia, enquanto JK abriu as portas amplamente ao capital estrangeiro multinacional.",
            "Vargas proibiu a entrada de fábricas de caminhões no território nacional, enquanto JK manteve a produção de bens de ferro dependente da Inglaterra.",
            "Vargas financiou suas obras unicamente com impostos sobre o café, enquanto JK construiu Brasília com doações enviadas pelo governo da União Soviética.",
            "Ambos os presidentes adotaram exatamente as mesmas políticas fiscais sem qualquer diferença quanto ao papel reservado às empresas multinacionais."
        ],
        "B",
        "- **Etapa 1:** Analisar o modelo varguista de nacionalismo soberano: CSN, Vale, Petrobras e BNDE como alicerces de soberania produtiva estatal.\n- **Etapa 2:** Analisar a proposta cosmopolita de JK: o Plano de Metas usou a infraestrutura pública para atrair montadoras estrangeiras (Volkswagen, Ford, GM).\n- **Etapa 3:** Concluir que a industrialização de JK subordinou a economia nacional a centros de decisão transnacionais, aprofundando o endividamento."
    ),
    # q44 - Gab C
    (
        "EM13CHS603",
        "O suicídio de Getúlio Vargas em 24 de agosto de 1954 produziu um efeito político imediato que desarticulou a estratégia dos conspiradores civis e militares porque:",
        [
            "Permitiu que generais da Aeronáutica dissolvessem o Supremo Tribunal Federal e governassem o país sem ministros civis por dez anos.",
            "Determinou a vitória imediata da candidatura do Brigadeiro Eduardo Gomes nas eleições presidenciais convocadas na mesma semana.",
            "Transformou a culpa da crise em comoção popular de massas, provocando o empastelamento de jornais golpistas e adiando o golpe militar por uma década.",
            "Provocou a renúncia irrevogável de todos os governadores udenistas de províncias agrícolas para evitar julgamentos de guerra em Haia.",
            "Levou o governo dos Estados Unidos a romper relações comerciais e recusar a compra de café exportado pelos armazéns do porto de Santos."
        ],
        "C",
        "- **Etapa 1:** Avaliar o cenário do cerco a Vargas no Palácio do Catete após o atentado da Rua Tonelero e o ultimato militar.\n- **Etapa 2:** Observar a reação popular à Carta-Testamento: multidões foram às ruas, atacaram a sede de jornais de oposição (O Globo, Tribuna da Imprensa) e a embaixada norte-americana.\n- **Etapa 3:** Constatar que o sacrifício pessoal de Vargas desarmou o golpe da UDN e permitiu a posse e governabilidade de Juscelino Kubitschek em 1955."
    ),
    # q45 - Gab D
    (
        "EM13CHS602",
        "As Reformas de Base apresentadas por João Goulart (1961–1964) provocaram pânico nas classes dominantes tradicionais porque atacavam:",
        [
            "A existência de partidos conservadores no Congresso Nacional e exigiam a obrigatoriedade do ensino da língua francesa nas escolas.",
            "A circulação de jornais impressos diários em feiras sertanejas e impunham o uso de uniformes de linho para advogados e juízes de paz.",
            "Os tratados de fronteiras territoriais com os países platinos e determinavam a divisão de gado com as tribos indígenas do Centro-Oeste.",
            "Os pilares estruturais da desigualdade brasileira: o monopólio da terra (reforma agrária), a remessa de lucros ao exterior e a exclusão dos analfabetos.",
            "O funcionamento das universidades federais para transformá-las em centros agrícolas comunitários de subsistência familiar."
        ],
        "D",
        "- **Etapa 1:** Analisar o conteúdo concreto das Reformas de Base: desapropriação de terras improdutivas com títulos públicos, reforma bancária e tributária progressiva.\n- **Etapa 2:** Perceber a ameaça de ruptura: a extensão do voto aos analfabetos alteraria radicalmente a correlação de forças eleitorais dominada pelas oligarquias rurais.\n- **Etapa 3:** Concluir que as reformas colocavam em xeque privilégios seculares, unindo o empresariado, a classe média conservadora e as Forças Armadas no golpe."
    ),
    # q46 - Gab E
    (
        "EM13CHS603",
        "A polarização entre AIB e ANL em 1935, que culminou no episódio da 'Batalha da Praça da Sé' em São Paulo, espelhava no Brasil a conjuntura internacional de:",
        [
            "Paz diplomática universal consolidada por acordos de desarmamento naval assinados na Sociedade das Nações em Genebra.",
            "Ascensão de movimentos pacifistas de estudantes universitários que exigiam o fechamento de todas as academias militares do Ocidente.",
            "Aliança incondicional entre monarquias absolutistas e governos socialistas operários para combater a expansão do comércio marítimo.",
            "Desarmamento geral de tropas regulares em benefício exclusivo de marinhas de guerra mercantes administradas por bancos da Inglaterra.",
            "Enfrentamento radical entre o avanço do fascismo europeu e a organização de frentes populares democráticas e revolucionárias de esquerda."
        ],
        "E",
        "- **Etapa 1:** Contextualizar os anos 1930 no cenário global: a ascensão de Hitler e Mussolini e a diretriz da Internacional Comunista de formar Frentes Populares.\n- **Etapa 2:** Analisar a tradução local: camisas-verdes integralistas (AIB) enfrentando antifascistas, anarquistas e comunistas (ANL) nas ruas das capitais brasileiras.\n- **Etapa 3:** Reconhecer que a Praça da Sé (outubro de 1934) foi a expressão máxima dessa guerra ideológica prévia ao fechamento autoritário de 1937."
    ),
    # q47 - Gab A
    (
        "EM13CHS601",
        "Ao examinar a criação da Justiça do Trabalho em 1941 por Getúlio Vargas, constata-se que o Estado brasileiro buscou institucionalmente:",
        [
            "Transferir o conflito de classes das ruas e das greves para a esfera judicial, onde juízes togados decidiam a solução das lides operárias.",
            "Estimular a paralisação contínua das atividades fabris para pressionar os industriais a reduzirem os lucros de suas empresas siderúrgicas.",
            "Obrigar todos os trabalhadores assalariados a cursarem faculdades de direito para que pudessem redigir suas próprias petições sem advogados.",
            "Entregar a administração dos tribunais regionais trabalhistas aos líderes dos comitês clandestinos do Partido Comunista do Brasil.",
            "Abolir a cobrança de tributos municipais para que os operários utilizassem seus salários na compra de títulos da dívida pública inglesa."
        ],
        "A",
        "- **Etapa 1:** Compreender a concepção corporativista de harmonia social e pacificação do conflito capital-trabalho adotada pelo Estado Novo.\n- **Etapa 2:** Analisar a atuação da Justiça do Trabalho como árbitro compulsório dos dissídios coletivos e individuais sob controle estatal.\n- **Etapa 3:** Concluir que a institucionalização dos direitos desarmava a capacidade de mobilização autônoma da classe trabalhadora, consolidando a tutela do Executivo."
    ),
    # q48 - Gab B
    (
        "EM13CHS603",
        "A renúncia de Jânio Quadros em 25 de agosto de 1961 representou um erro de cálculo político monumental porque o presidente supunha que:",
        [
            "O povo brasileiro ocuparia os quartéis de artilharia da capital exigindo a coroação imediata de ministros do Partido Republicano Paulista.",
            "As Forças Armadas e a classe política impediriam sua saída por pavor da posse de João Goulart, concedendo-lhe poderes ditatoriais excepcionais.",
            "Os investidores bancários de Nova York cancelariam todos os empréstimos concedidos à construção de rodovias asfaltadas em Goiás.",
            "O papa de Roma interviria diplomaticamente na federação para transferir o palácio presidencial para a cidade de Belém do Pará.",
            "Os governadores de todos os Estados do Norte concordariam em declarar a independência provincial e fechar suas alfândegas marítimas."
        ],
        "B",
        "- **Etapa 1:** Analisar a estratégia política bonapartista de Jânio Quadros: isolado no Congresso, buscou dar um autogolpe pelo chantagismo da renúncia.\n- **Etapa 2:** Identificar a reação do Congresso Nacional: o presidente da Câmara aceitou a renúncia com frieza burocrática em poucos minutos.\n- **Etapa 3:** Constatar que o plano de retorno triunfal nos braços do povo fracassou completamente, abrindo a mais grave crise institucional da República populista."
    ),
    # q49 - Gab C
    (
        "EM13CHS102",
        "O processo de interiorização promovido pela construção de Brasília durante o governo de Juscelino Kubitschek refletiu uma concepção geopolítica voltada a:",
        [
            "Entregar a exploração exclusiva dos cerrados e florestas do Planalto Central a companhias mineradoras privadas do Canadá.",
            "Abolir o sistema de transporte ferroviário e marítimo nacional em favor da navegação exclusiva por canais fluviais artificiais na Amazônia.",
            "Superar o modelo econômico litorâneo histórico herdado do período colonial, integrando o interior ao mercado consumidor e produtivo nacional.",
            "Subordinar as assembleias legislativas estaduais às deliberações de uma comissão de engenheiros militares norte-americanos.",
            "Permitir que apenas trabalhadores estrangeiros diplomados pudessem residir nas áreas urbanas projetadas por arquitetos clássicos."
        ],
        "C",
        "- **Etapa 1:** Analisar a historicidade da interiorização da capital (prevista desde a Constituição de 1891 e o relatório Cruls).\n- **Etapa 2:** Observar a lógica do Plano de Metas de JK: integrar o Brasil Central por meio de grandes eixos rodoviários (Belém-Brasília, Brasília-Acre).\n- **Etapa 3:** Reconhecer que Brasília funcionou como catalisador de um novo padrão de ocupação territorial e expansão da fronteira agrícola moderna."
    ),
    # q50 - Gab D
    (
        "EM13CHS603",
        "A Operação Brother Sam, articulada pelo governo dos Estados Unidos em março de 1964, comprova a ingerência norte-americana no golpe militar brasileiro ao envolver:",
        [
            "O bombardeio nuclear imediato das cidades litorâneas brasileiras caso o presidente João Goulart assinasse a lei de reforma agrária.",
            "A concessão de bilhões de dólares em créditos a fundo perdido para que as Ligas Camponesas comprassem tratores mecanizados na Califórnia.",
            "O envio de voluntários médicos e enfermeiros para construir hospitais infantis em comunidades ribeirinhas do rio Amazonas.",
            "A mobilização de uma frota naval de guerra com porta-aviões, navios-tanque e munições para apoiar as forças golpistas caso houvesse resistência armada.",
            "A expulsão diplomática imediata de todos os embaixadores brasileiros que serviam em delegações da América do Sul e da Europa Ocidental."
        ],
        "D",
        "- **Etapa 1:** Analisar os documentos desclassificados da diplomacia e do Conselho de Segurança Nacional norte-americano dos governos Kennedy e Johnson.\n- **Etapa 2:** Identificar a articulação entre o embaixador Lincoln Gordon, o adido militar Vernon Walters e os generais conspiradores brasileiros.\n- **Etapa 3:** Concluir que os EUA prepararam apoio logístico e bélico aeronaval direto para garantir a deposição de Jango e impedir qualquer resistência legalista."
    ),
    # q51 - Gab E
    (
        "EM13CHS602",
        "A repressão ao movimento operário e sindical no governo do general Eurico Gaspar Dutra (1946–1951) demonstrou os limites da redemocratização ao recorrer a:",
        [
            "Um plebiscito anual no qual a população dos bairros industriais votava democraticamente pelo fechamento de sindicatos rebelados.",
            "Doações governamentais de títulos de ações bancárias privadas para acalmar as lideranças das greves gerais ferroviárias.",
            "A entrega da gestão das ferrovias estatais a delegados nomeados pelos diretórios municipais do Partido Comunista do Brasil.",
            "Cursos obrigatórios de moral cívica ministrados por professores de universidades da Suíça em galpões fabris da capital.",
            "Intervenções policiais diretas em centenas de sindicatos, cassação de mandatos de parlamentares comunistas e proibição do direito de greve."
        ],
        "E",
        "- **Etapa 1:** Analisar o cenário de abertura política de 1945 e a efervescência grevista operária do pós-guerra na capital e em São Paulo.\n- **Etapa 2:** Observar a reação do governo Dutra: aplicação do Decreto-Lei 9.070, que restringiu duramente o direito de greve e justificou intervenções em massa nos sindicatos.\n- **Etapa 3:** Concluir que a democracia de 1946 nasceu sob a sombra da Guerra Fria e da herança autoritária varguista, alijando a esquerda do jogo cívico formal."
    ),
    # q52 - Gab A
    (
        "EM13CHS501",
        "A tese de Maria Celina D'Araujo em 'O Estado Novo' evidencia que a estabilidade da ditadura de 1937–1945 sustentou-se na simbiose entre:",
        [
            "A alta burocracia civil, a liderança militar das Forças Armadas e a concessão de direitos laborais que cooptavam a classe operária.",
            "Os partidos de oposição liberais que comandavam secretarias estaduais de educação com total independência programática da presidência.",
            "Os embaixadores diplomáticos da União Soviética que financiavam as campanhas eleitorais municipais de juízes de paz sertanejos.",
            "As companhias de teatro de vanguarda que zombavam das medidas governamentais em espetáculos financiados pelo Banco do Brasil.",
            "As associações de artesãos autônomos que recusavam a carteira de trabalho para viver do pastoreio coletivo nas montanhas de Minas."
        ],
        "A",
        "- **Etapa 1:** Analisar as bases de sustentação do Estado Novo dessecadas pela historiadora Maria Celina D'Araujo.\n- **Etapa 2:** Identificar a articulação: centralização decisória no DASP (Departamento Administrativo do Serviço Público), controle militar das polícias e paternalismo trabalhista.\n- **Etapa 3:** Reconhecer que o regime combinava coerção dura contra dissidentes com mecanismos modernos de cooptação e propaganda cívica de massas."
    ),
    # q53 - Gab B
    (
        "EM13CHS603",
        "A reação da oficialidade militar contra o governo de João Goulart em março de 1964 foi intensificada pelo episódio da Revolta dos Marinheiros no Rio de Janeiro, interpretado como:",
        [
            "Uma demonstração admirável de patriotismo cívico elogiada pelos generais de infantaria do Ministério da Guerra.",
            "Uma quebra intolerável da hierarquia e disciplina militar, agravada pela recusa de Jango em punir rigorosamente os rebelados.",
            "Uma manobra diplomática orquestrada pelo parlamento da Grã-Bretanha para tomar posse das ilhas fluviais do rio da Prata.",
            "Um exercício de treinamento rotineiro de combate a incêndios florestais nas encostas do maciço da Tijuca.",
            "Um complô secreto de oficiais do exército para entregar o comando da frota marítima a bispos da Igreja Católica."
        ],
        "B",
        "- **Etapa 1:** Compreender a dinâmica do levante da Associação dos Marinheiros e Fuzileiros Navais liderada pelo Cabo Anselmo em março de 1964.\n- **Etapa 2:** Analisar a anistia concedida por Jango aos amotinados sob pressão dos movimentos sindicais e da esquerda.\n- **Etapa 3:** Concluir que a ofensa à disciplina e à autoridade hierárquica foi o pretexto definitivo que uniu os generais legalistas à conspiração golpista."
    ),
    # q54 - Gab C
    (
        "EM13CHS102",
        "A política de substituição de importações consolidada no período varguista e na experiência democrática oitocentos/novecentista promoveu:",
        [
            "A dependência absoluta do país em relação à compra de alimentos básicos colhidos em propriedades rurais da Nova Zelândia.",
            "A paralisação definitiva de todas as ferrovias e portos nacionais em virtude de proibições fiscais impostas pela Liga das Nações.",
            "A produção interna de bens manufaturados que antes eram comprados no exterior, impulsionada por crises mundiais e estímulo estatal.",
            "A destruição de todas as indústrias têxteis e de calçados do Sudeste para priorizar a exportação de minérios brutos para a Ásia.",
            "A entrega da arrecadação das alfândegas aduaneiras a companhias privadas francesas durante todo o período democrático."
        ],
        "C",
        "- **Etapa 1:** Analisar o modelo de industrialização por substituição de importações (ISI) formulado pela CEPAL.\n- **Etapa 2:** Observar o papel dos choques externos (Crise de 1929 e Segunda Guerra Mundial), que barraram as importações e forçaram a produção local.\n- **Etapa 3:** Identificar o papel central do Estado na montagem da infraestrutura pesada (siderurgia, energia, petróleo) indispensável ao parque industrial."
    ),
    # q55 - Gab D
    (
        "EM13CHS606",
        "A Constituição de 1934 expressou um momento de transição singular na história política brasileira por conciliar pela primeira vez:",
        [
            "A monarquia absolutista hereditária com o voto direto secreto facultativo de escravizados africanos libertos.",
            "A ditadura militar permanente dos tenentes com a extinção total do Poder Judiciário em todos os municípios do país.",
            "A proibição do ensino público escolar com a doação compulsória de dízimos alfandegários para a corte monárquica de Lisboa.",
            "O liberalismo político e garantias individuais com a introdução dos direitos sociais trabalhistas e a representação classista profissional.",
            "A subordinação integral do Exército brasileiro aos mandatos emitidos pela marinha de guerra mercante da Alemanha nazista."
        ],
        "D",
        "- **Etapa 1:** Analisar o texto da Constituição promulgada em julho de 1934 inspirada na República de Weimar alemã.\n- **Etapa 2:** Identificar a síntese inovadora: manutenção da federação e liberdades civis combinadas com a ordem econômica e social e deputados eleitos por sindicatos.\n- **Etapa 3:** Reconhecer que a Carta de 1934 inaugurou o constitucionalismo social no Brasil, servindo de matriz para o direito do trabalho posterior."
    ),
    # q56 - Gab E
    (
        "EM13CHS603",
        "O papel do Instituto de Pesquisas e Estudos Sociais (IPES) nos anos que antecederam o golpe de 1964 consistiu em articular a oposição através de:",
        [
            "Campanhas beneficentes de doação de cobertores e sopas quentes para os operários fabris desempregados nos bairros do Recife.",
            "Apresentações de peças de teatro cômico escritas por estudantes comunistas que ridicularizavam os generais do Ministério da Guerra.",
            "Projetos de reflorestamento ambiental nas margens do rio Paraíba do Sul custeados por agricultores autônomos de mandioca.",
            "Cursos profissionalizantes de mecânica de automóveis oferecidos aos soldados conscritos do exército na fronteira platina.",
            "Financiamento de campanhas eleitorais udenistas, produção de filmes de propaganda anticomunista e cooptação de militares e da imprensa."
        ],
        "E",
        "- **Etapa 1:** Analisar a atuação do IPES como cérebro político e ideológico do empresariado golpista paulista e carioca.\n- **Etapa 2:** Observar a produção maciça de livretos, filmes doutrinários ('O que é o comunismo') e artigos encomendados em jornais para disseminar o terror psicológico.\n- **Etapa 3:** Concluir que o IPES estruturou a doutrina tecnocrática e modernizadora-conservadora que orientaria as reformas do regime militar a partir de abril de 1964."
    ),
    # q57 - Gab A
    (
        "EM13CHS602",
        "A introdução do salário mínimo no Brasil por Getúlio Vargas pelo Decreto-Lei nº 2.162 em 1º de maio de 1940 buscou cumprir a função social de:",
        [
            "Assegurar a reprodução biológica e social da força de trabalho urbana, garantindo alimentação, habitação e vestuário mínimos.",
            "Eliminar o uso de moeda papel no território nacional e obrigar o pagamento de trabalhadores com vales-refeição estatais.",
            "Tabelar os preços de todos os alimentos vendidos nas feiras municipais para impedir que pequenos agricultores obtivessem lucro.",
            "Confiscar metade da renda dos operários fabris para financiar a construção de navios couraçados para a marinha de guerra.",
            "Forçar os trabalhadores das indústrias a se transferirem voluntariamente para os cafezais do Vale do Paraíba fluminense."
        ],
        "A",
        "- **Etapa 1:** Compreender a fundamentação do salário mínimo na Era Vargas: cálculo das necessidades vitais básicas de uma família trabalhadora.\n- **Etapa 2:** Analisar o impacto econômico: estabilização do mercado consumidor interno e padronização do custo da força de trabalho para a indústria.\n- **Etapa 3:** Concluir que a medida consolidou o carisma de Vargas como protetor do trabalhador, reforçando a lealdade de classe ao projeto getulista."
    ),
    # q58 - Gab B
    (
        "EM13CHS603",
        "A tentativa de assassinato de Carlos Lacerda em agosto de 1954 resultou no chamado escândalo da 'República do Galeão', caracterizado por:",
        [
            "Um tribunal civil aberto no qual jurados populares sorteados nos bairros cariocas votavam a inocência do presidente Vargas.",
            "Um inquérito policial-militar conduzido pela Aeronáutica que operava à margem da Justiça comum, torturando suspeitos e pressionando o Catete.",
            "Uma comissão internacional de direitos humanos enviada pela Liga das Nações de Genebra para auditar as delegacias municipais.",
            "A prisão perpétua de todos os generais do Exército brasileiro que se recusavam a frequentar celebrações na base naval de Santos.",
            "A renúncia voluntária do ministro da Fazenda e a consequente queima de todos os arquivos de dívidas externas em praça pública."
        ],
        "B",
        "- **Etapa 1:** Analisar a instalação do IPM da Aeronáutica na base aérea do Galeão após o atentado da Rua Tonelero.\n- **Etapa 2:** Identificar o abuso de poder: oficiais da FAB usurparam atribuições judiciais, prenderam civis sem mandado e transformaram o inquérito em instrumento de propaganda golpista.\n- **Etapa 3:** Constatar que a exposição pública da 'lama sob o palácio' isolou politicamente Vargas, conduzindo-o ao ato extremo do suicídio."
    ),
    # q59 - Gab C
    (
        "EM13CHS102",
        "Ao avaliar o balanço histórico da Era Vargas e do período populista democrático (1930–1964), a sociologia contemporânea destaca como legado fundamental:",
        [
            "O retorno pacífico da economia brasileira aos moldes do extrativismo vegetal colonial sem indústrias e sem ferrovias de carga.",
            "A extinção definitiva de todas as disparidades de renda entre as famílias do sertão nordestino e os operários do Centro-Sul.",
            "A transição de uma sociedade agrária oligárquica para uma nação urbano-industrial moderna dotada de direitos sociais e contradições de classe.",
            "A subordinação irrestrita de todas as instituições políticas brasileiras aos mandamentos religiosos de ordens monásticas católicas.",
            "A entrega da soberania das jazidas minerais nacionais à fiscalização exclusiva de embaixadores diplomáticos estrangeiros."
        ],
        "C",
        "- **Etapa 1:** Sintetizar as profundas transformações estruturais do Brasil entre 1930 e 1964.\n- **Etapa 2:** Observar a complexificação social: emergência do operariado, das classes médias, da grande indústria de base e do mercado consumidor integrado.\n- **Etapa 3:** Reconhecer que, embora os direitos tenham sido tutelados pelo Estado e o campesinato tenha permanecido marginalizado, construiu-se a base da cidadania moderna."
    ),
    # q60 - Gab D
    (
        "EM13CHS603",
        "Em síntese, o desmoronamento da democracia brasileira em 1964 evidenciou a incapacidade das instituições vigentes de conciliar:",
        [
            "As ordens diplomáticas emitidas pelo Vaticano e a pretensão de fazendeiros gaúchos em adotar o luteranismo tradicional como religião nacional.",
            "A proibição do uso de papel-moeda pelos bancos estatais e a exigência de operários fabris para receber salários em barras de ferro brutas.",
            "A recusa unânime de todos os agricultores do país em colher café para abastecer os mercados de bebidas matinais da Europa Ocidental.",
            "A mobilização popular por transformações estruturais (Reformas de Base) com a resistência inflexível das elites proprietárias e aliadas internacionais.",
            "A declaração de independência internacional de todos os municípios da Bacia Amazônica sob supervisão de companhias pesqueiras japonesas."
        ],
        "D",
        "- **Etapa 1:** Sintetizar os fatores axiais do colapso da República de 1946.\n- **Etapa 2:** Analisar o esgotamento do pacto populista conciliador perante a radicalização da luta social: o povo exigia aprofundamento das reformas, e as elites recorriam ao autoritarismo para bloqueá-las.\n- **Etapa 3:** Concluir que o golpe de 1964 encerrou brutalmente a mais longa experiência democrática vivida pelo país até então, inaugurando vinte e um anos de ditadura militar."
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
        'objeto_de_conhecimento: "A Reconfiguração do Estado Brasileiro no Século XX: A Revolução de 1930 e o Fim da Primeira República; A Constituição de 1934 (Voto Secreto e Conquista do Voto Feminino por Luta de Bertha Lutz e Movimento Sufragista); A Ditadura do Estado Novo (1937-1945): Propaganda Oficial (DIP), Centralização Autoritária e Trabalhismo Concessionário; O Período Democrático/Populista (1945-1964): Disputa entre Nacional-Desenvolvimentismo (Vargas e Jango) e Liberalismo Entreguista (UDN de Carlos Lacerda); O Governo JK, A Crise Institucional de 1961 e as Reformas de Base de João Goulart."',
        'ebook_fonte: "em-his-c09-estado-populismo-trabalhismo-vargas-democracia-1945-1964.md"',
        'habilidades: "EM13CHS102, EM13CHS401, EM13CHS602, EM13CHS603, EM13CHS606"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — Estado, Populismo e Direitos: A Era Vargas e a Experiência Democrática (1930–1964)",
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
    linhas.append("- AARÃO REIS FILHO, Daniel. **Ditadura e Democracia no Brasil: do golpe de 1964 à Constituição de 1988**. Rio de Janeiro: Zahar, 2014.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CARVALHO, José Murilo de. **Cidadania no Brasil: o longo caminho**. 3. ed. Rio de Janeiro: Civilização Brasileira, 2001.")
    linhas.append("- D'ARAUJO, Maria Celina. **O Estado Novo**. Rio de Janeiro: Jorge Zahar, 2000.")
    linhas.append("- FAUSTO, Boris. **A Revolução de 1930: história e historiografia**. 16. ed. São Paulo: Companhia das Letras, 2006.")
    linhas.append("- GOMES, Angela de Castro. **A Invenção do Trabalhismo**. 3. ed. Rio de Janeiro: Editora FGV, 2005.")
    linhas.append("- SANTOS, Wanderley Guilherme dos. **Cidadania e Justiça: a política social na ordem brasileira**. Rio de Janeiro: Campus, 1979.")
    linhas.append("- SKIDMORE, Thomas. **Brasil: de Getúlio a Castelo (1930–1964)**. 14. ed. Rio de Janeiro: Paz e Terra, 2003.")
    linhas.append("- WEFFORT, Francisco. **O Populismo na Política Brasileira**. 5. ed. Rio de Janeiro: Paz e Terra, 1978.")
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
        print("Sucesso absoluto! Capítulo 09 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

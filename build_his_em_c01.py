# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 01
Objeto: A Construção da Esfera Pública na Antiguidade Clássica: Grécia Antiga e Roma Republicana
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-01-invencao-politica-cidadania-grecia-roma/ebooks/em-his-c01-invencao-politica-cidadania-grecia-roma-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-01-invencao-politica-cidadania-grecia-roma\ebooks\em-his-c01-invencao-politica-cidadania-grecia-roma-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c01.md")

slug_objeto = "a-construcao-da-esfera-publica-na-antiguidade-classica"

# 20 Básicas (q01-q20)
# Gabaritos: A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E
basicas = [
    # q01 - Gab A
    (
        "EM13CHS101",
        "Qual transformação espacial e política marcou a passagem do mundo micênico para a pólis grega arcaica?",
        [
            "O deslocamento das decisões políticas do palácio fechado para a praça pública (ágora).",
            "A unificação de todas as cidades gregas sob o comando centralizado de um imperador divino.",
            "A extinção definitiva das propriedades agrícolas privadas em favor de feudos comunitários.",
            "O confinamento dos debates governamentais em santuários oraculares distantes do núcleo urbano.",
            "A criação de um parlamento representativo eleito por sufrágio universal masculino e feminino."
        ],
        "A",
        "A emergência da pólis transferiu as decisões da esfera palaciana para o espaço público e aberto da ágora."
    ),
    # q02 - Gab B
    (
        "EM13CHS104",
        "Como a adoção militar da falange hoplítica influenciou a vida cívica nas cidades-Estados gregas?",
        [
            "Reforçou o controle exclusivo dos nobres condutores de carruagens sobre os rumos da guerra.",
            "Estimulou a solidariedade igualitária entre soldados que passaram a exigir participação política.",
            "Eliminou a necessidade de armas de metal ao priorizar apenas tropas de arqueiros mercenários.",
            "Transferiu o comando das batalhas para generais estrangeiros contratados pelas elites agrárias.",
            "Impediu que pequenos proprietários de terra participassem da defesa de seu território local."
        ],
        "B",
        "A formação cerrada da falange hoplítica exigia coesão coletiva, ampliando a pressão por direitos políticos."
    ),
    # q03 - Gab C
    (
        "EM13CHS603",
        "Qual reforma institucional foi introduzida pelo legislador Sólon em Atenas no ano de 594 a.C.?",
        [
            "A divisão da população em dez tribos territoriais e a criação do conselho da Bulé.",
            "A instituição do pagamento diário para quem participasse das sessões da assembleia popular.",
            "A abolição da escravidão por dívidas entre atenienses e a adoção do critério de renda censitário.",
            "A expulsão imediata de todos os estrangeiros residentes que praticavam o comércio na cidade.",
            "A proclamação da igualdade jurídica irrestrita entre homens livres, mulheres e pessoas escravizadas."
        ],
        "C",
        "Sólon promulgou a seisákhtheia, cancelando dívidas agrícolas e proibindo o cativeiro de atenienses devedores."
    ),
    # q04 - Gab D
    (
        "EM13CHS603",
        "Qual foi o principal objetivo das reformas promovidas por Clístenes em 508 a.C. em Atenas?",
        [
            "Restaurar os antigos privilégios jurídicos monopolizados pelas famílias eupátridas da nobreza.",
            "Subordinar a administração de Atenas ao conselho dos anciãos espartanos da Gerúsia.",
            "Criar um corpo permanente de soldados mercenários para patrulhar as assembleias cívicas.",
            "Desmantelar o poder clientelista das linhagens tradicionais reorganizando a Ática em demos territoriais.",
            "Instituir a monarquia hereditária com base no direito divino dos descendentes de heróis fundadores."
        ],
        "D",
        "Clístenes dividiu os cidadãos em dez novas tribos artificiais baseadas no território, quebrando laços de clã."
    ),
    # q05 - Gab E
    (
        "EM13CHS501",
        "Como funcionava a instituição ateniense do ostracismo criada no período das reformas democráticas?",
        [
            "Executava em praça pública os generais derrotados em campanhas navais fora da Ática.",
            "Confiscava todo o patrimônio familiar dos comerciantes estrangeiros que enriqueciam rápido.",
            "Prendia sem julgamento qualquer orador que apresentasse propostas contrárias aos arcontes.",
            "Sortear cidadãos pobres para assumirem o comando da cavalaria durante conflitos externos.",
            "Banir temporariamente por dez anos cidadãos suspeitos de ameaçar a ordem institucional da pólis."
        ],
        "E",
        "O ostracismo afastava da cidade cidadãos com poder excessivo para prevenir a tirania, sem perda de bens."
    ),
    # q06 - Gab A
    (
        "EM13CHS603",
        "Na democracia direta de Atenas, o que significava o conceito político de isonomia?",
        [
            "A garantia de que todos os cidadãos eram considerados iguais perante as leis escritas da cidade.",
            "O direito de os governantes acumularem mandatos vitalícios caso fossem aprovados pelo oráculo.",
            "A distribuição perfeitamente idêntica de terras cultiváveis entre todos os moradores da região.",
            "A obrigatoriedade de que todos os cidadãos tivessem a mesma renda anual em medidas agrícolas.",
            "A permissão para que estrangeiros residentes votassem nas decisões sobre tratados de paz."
        ],
        "A",
        "Isonomia expressa o princípio jurídico de que todos os cidadãos partilham da mesma condição perante a lei."
    ),
    # q07 - Gab B
    (
        "EM13CHS603",
        "O conceito de isegoria representava um pilar democrático ateniense por estabelecer:",
        [
            "O rodízio anual obrigatório na posse de todas as oficinas artesanais localizadas no porto.",
            "O direito igual de qualquer cidadão tomar a palavra e discursar abertamente na assembleia popular.",
            "O veto automático dos sacerdotes sobre propostas orçamentárias votadas pelos remadores pobres.",
            "A escolha exclusiva dos magistrados mais importantes com base no parentesco com antigos reis.",
            "O dever de os cidadãos permanecerem em silêncio durante as pregações religiosas públicas."
        ],
        "B",
        "Isegoria é a igualdade no direito à palavra pública na Eclésia, permitindo a qualquer cidadão propor leis."
    ),
    # q08 - Gab C
    (
        "EM13CHS603",
        "Por qual razão o sorteio era considerado pelos atenienses o mecanismo mais democrático de escolha?",
        [
            "Porque garantia que somente nobres donos de carruagens assumissem postos governamentais.",
            "Porque impedia que homens livres da classe dos thetas frequentassem os tribunais da cidade.",
            "Porque evitava que a riqueza e o prestígio pessoal comprassem votos em disputas eleitorais.",
            "Porque eliminava a necessidade de prestação de contas dos magistrados ao término de seu mandato.",
            "Porque transferia a decisão governamental para os sacerdotes do templo de Apolo em Delfos."
        ],
        "C",
        "O sorteio assegurava a isocracia, impedindo a formação de oligarquias e dando chances iguais a todos."
    ),
    # q09 - Gab D
    (
        "EM13CHS501",
        "Qual era o papel desempenhado pela mistoforia instituída na liderança de Péricles em Atenas?",
        [
            "Cobrar impostos progressivos sobre remadores pobres para financiar os festivais de teatro.",
            "Proibir o comércio de trigo com outras cidades durante os períodos de festividades religiosas.",
            "Substituir todos os exércitos populares por tropas profissionais vindas do Império Persa.",
            "Remunerar financeiramente os cidadãos pelo exercício de cargos cívicos e ida às assembleias.",
            "Obrigar mulheres e metecos a comparecerem aos tribunais para votar sentenças criminais."
        ],
        "D",
        "A mistoforia pagava diárias aos cidadãos pobres, permitindo que deixassem o trabalho para fazer política."
    ),
    # q10 - Gab E
    (
        "EM13CHS501",
        "Como a sociedade ateniense tratava juridicamente as mulheres no período clássico?",
        [
            "Concedia direito de voto na assembleia desde que possuíssem propriedades no porto do Pireu.",
            "Permitia que fossem sorteadas para o Conselho dos Quinhentos mediante autorização dos juízes.",
            "Garantia acesso irrestrito aos cargos da magistratura e aos comandos militares de campanha.",
            "Autorizava a liderança feminina nas sessões da corte do Areópago em debates sobre finanças.",
            "Excluía as mulheres dos direitos políticos, mantendo-as sob tutela masculina permanente."
        ],
        "E",
        "As mulheres eram legalmente tuteladas pelo kýrios masculino e não participavam da cidadania política."
    ),
    # q11 - Gab A
    (
        "EM13CHS501",
        "Quem eram os metecos na cidade-Estado de Atenas durante o século V a.C.?",
        [
            "Estrangeiros livres residentes, essenciais no comércio e artesanato, mas sem direitos políticos.",
            "Cidadãos atenienses empobrecidos que perdiam a liberdade após o não pagamento de tributos.",
            "Guerreiros espartanos capturados em combate e forçados a remar nas trirremes atenienses.",
            "Juízes vitalícios nomeados pelo oráculo para fiscalizar os julgamentos da corte popular.",
            "Grandes latifundiários que monopolizavam as terras da Ática e presidiam a assembleia."
        ],
        "A",
        "Metecos eram residentes estrangeiros livres, pagavam tributos e serviam o exército, mas sem cidadania."
    ),
    # q12 - Gab B
    (
        "EM13CHS104",
        "Como a historiografia explica a relação entre o modo de produção escravista e a democracia ateniense?",
        [
            "A escravidão era pouco relevante e quase inexistente na economia urbana da Ática clássica.",
            "O trabalho compulsório gerava o tempo livre necessário para os cidadãos fazerem política.",
            "As pessoas escravizadas tinham direito a voto nas sessões da Eclésia sobre obras públicas.",
            "Apenas prisioneiros de guerra de origem romana eram submetidos ao trabalho compulsório em Atenas.",
            "A expansão democrática levou à abolição progressiva de todo tipo de cativeiro na Grécia antiga."
        ],
        "B",
        "A escravidão liberava o tempo livre (skholé) dos cidadãos para participarem das assembleias e tribunais."
    ),
    # q13 - Gab C
    (
        "EM13CHS101",
        "Qual era a principal característica da estrutura social da pólis de Esparta?",
        [
            "A ampla mobilidade social que permitia a escravos tornarem-se governantes por mérito escolar.",
            "A divisão equitativa de todos os direitos cívicos entre homens nativos e artesãos forasteiros.",
            "A dominação de uma minoria militarizada (esparciatas) sobre hilotas servos e periecos livres.",
            "A completa inexistência de distinções de nascimento ou propriedade na escolha dos líderes.",
            "A centralização de todo o poder governamental em um único rei eleito anualmente pelo povo."
        ],
        "C",
        "Esparta era rigidamente estratificada: esparciatas (guerreiros), periecos (livres sem cidadania) e hilotas (servos)."
    ),
    # q14 - Gab D
    (
        "EM13CHS104",
        "Diferentemente dos escravizados em Atenas, os hilotas na sociedade espartana caracterizavam-se por:",
        [
            "Serem propriedades mercantis vendidas individualmente em praças comerciais do Mediterrâneo.",
            "Desfrutarem de assento permanente na Gerúsia com poder de veto sobre declarações de guerra.",
            "Receberem pagamento em moedas de ouro para administrarem os portos comerciais da Lacônia.",
            "Pertencerem ao Estado espartano e viverem vinculados às terras agrícolas comunitárias que cultivavam.",
            "Poderem votar livremente na assembleia da Ápela caso completassem o treinamento militar."
        ],
        "D",
        "Os hilotas eram servos do Estado vinculados à terra, e não escravos-mercadoria individuais negociados no mercado."
    ),
    # q15 - Gab E
    (
        "EM13CHS603",
        "Qual instituição representava o núcleo do poder oligárquico na organização política de Esparta?",
        [
            "O tribunal popular da Helieia, formado por sorteio universal entre todos os trabalhadores rurais.",
            "A Eclésia, aberta ao debate oral irrestrito de todos os adultos residentes na cidade.",
            "A assembleia naval do Pireu, comandada por marinheiros e remadores das classes populares.",
            "O colégio de pretores eleitos por sufrágio direto para fiscalizar os comandantes do exército.",
            "A Gerúsia, conselho formado por 28 anciãos de famílias aristocráticas e pelos dois reis."
        ],
        "E",
        "A Gerúsia concentrava o poder legislativo e judiciário superior, filtrando propostas antes da Ápela."
    ),
    # q16 - Gab A
    (
        "EM13CHS101",
        "Qual grupo social controlava com exclusividade o Senado e as magistraturas no início da República Romana?",
        [
            "Os patrícios, grandes proprietários de terras que alegavam descender dos fundadores da cidade.",
            "Os plebeus urbanos, formados por artesãos e comerciantes que lideravam a frota mercantil.",
            "Os libertos estrangeiros, que administravam os tesouros públicos acumulados nas guerras vizinhas.",
            "Os soldados clientes, que recebiam salários fixos em cereais pagos pelo imperador vitalício.",
            "Os sacerdotes etruscos, que detinham o direito exclusivo de aprovar tratados internacionais."
        ],
        "A",
        "A República Romana inicial era uma oligarquia patrícia fundamentada na grande propriedade rural e na linhagem."
    ),
    # q17 - Gab B
    (
        "EM13CHS603",
        "Qual instrumento de pressão política foi utilizado pela plebe romana na célebre secessão de 494 a.C.?",
        [
            "O assassinato planejado dos senadores patrícios durante celebrações em honra a Júpiter.",
            "A recusa em prestar serviço militar e a retirada em armas para fora das muralhas da cidade.",
            "A destruição dos aquedutos públicos para impedir o abastecimento das casas da aristocracia.",
            "A queima de arquivos judiciais para apagar os registros da propriedade privada em Roma.",
            "O bloqueio do comércio marítimo de escravizados no mar Tirreno por navios mercenários."
        ],
        "B",
        "A secessão no Monte Sagrado funcionou como greve militar, forçando os patrícios a negociarem direitos."
    ),
    # q18 - Gab C
    (
        "EM13CHS603",
        "Qual foi o principal ganho político obtido pelos plebeus com a criação do Tribunato da Plebe?",
        [
            "A autorização imediata para comandar legiões romanas em campanhas contra Cartago.",
            "A abolição total da cobrança de impostos sobre produtos agrícolas trazidos da Campânia.",
            "A eleição de magistrados com inviolabilidade física e poder de vetar medidas lesivas à plebe.",
            "A destituição do Senado romano e sua substituição por uma assembleia popular diária.",
            "A partilha obrigatória de todas as terras públicas entre os trabalhadores escravizados."
        ],
        "C",
        "Os tribunos da plebe eram sacrossantos e exerciam a intercessio (veto) para proteger os plebeus de abusos."
    ),
    # q19 - Gab D
    (
        "EM13CHS603",
        "Por que a publicação da Lei das Doze Tábuas (450 a.C.) foi um marco decisivo no Direito Romano?",
        [
            "Concedeu a liberdade civil imediata a todos os prisioneiros de guerra mantidos na península.",
            "Instituiu a eleição de mulheres para os cargos de juízas nos tribunais da capital romana.",
            "Eliminou para sempre a cobrança de juros em empréstimos de dinheiro e grãos na República.",
            "Fixou as normas jurídicas por escrito, evitando interpretações arbitrárias dos sacerdotes patrícios.",
            "Proibiu a propriedade privada de latifúndios em todo o território conquistado pelo exército."
        ],
        "D",
        "A lei escrita impediu que os patrícios manipulassem normas consuetudinárias secretas a favor de sua classe."
    ),
    # q20 - Gab E
    (
        "EM13CHS603",
        "Com a promulgação da Lei Hortênsia em 287 a.C., de que maneira as deliberações da plebe passaram a vigorar em Roma?",
        [
            "Restaurou a monarquia tirânica com poderes absolutos concentrados em um ditador perpétuo.",
            "Proibiu o casamento entre patrícios e plebeus para preservar a pureza das antigas linhagens.",
            "Subordinou as decisões judiciais aos oráculos religiosos administrados pelos colégios sacerdotais.",
            "Cancelou os direitos civis conquistados pelos soldados camponeses ao longo de dois séculos.",
            "Determinou que os plebiscitos aprovados pela assembleia popular teriam força de lei para todos."
        ],
        "E",
        "A Lei Hortênsia equiparou os plebiscitos às leis gerais, vinculando toda a sociedade romana às suas decisões."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: B, C, D, E, A, C, D, E, A, B, D, E, A, B, C, E, A, B, C, D
intermediarias = [
    # q21 - Gab B
    (
        "EM13CHS101",
        "Ao comparar a democracia ateniense com a política contemporânea, qual diferença estrutural se destaca?",
        [
            "Em Atenas as leis eram propostas apenas por sacerdotes, enquanto hoje emanam de juízes de carreira.",
            "Atenas adotava a democracia direta com presença física, enquanto hoje predomina o modelo representativo.",
            "O sistema antigo garantia sufrágio universal irrestrito, ao passo que as democracias atuais barram o voto feminino.",
            "As magistraturas atenienses duravam décadas, ao contrário da brevidade dos mandatos executivos atuais.",
            "Na Grécia clássica inexistiam tribunais populares, delegando os julgamentos à polícia urbana municipal."
        ],
        "B",
        "Em Atenas o cidadão deliberava e votava pessoalmente na assembleia, sem intermediários parlamentares representativos."
    ),
    # q22 - Gab C
    (
        "EM13CHS104",
        "Qual paradoxo fundamentava a cidadania ateniense no século V a.C. segundo historiadores como Moses Finley?",
        [
            "A expansão militar externa era financiada com doações voluntárias das famílias camponesas mais humildes.",
            "A proibição do comércio marítimo estimulava o enriquecimento de artesãos que não pagavam taxas portuárias.",
            "A liberdade e o tempo livre da minoria de cidadãos eram viabilizados pela exploração de escravizados e excluídos.",
            "A escolha de generais por eleição convivia com o sorteio de reis absolutistas para liderar a religião local.",
            "O isolamento cultural da Ática impedia qualquer contato com mercadorias e ideias vindas do Oriente Próximo."
        ],
        "C",
        "O florescimento cívico ateniense assentava-se na exclusão material de mulheres, estrangeiros e escravizados."
    ),
    # q23 - Gab D
    (
        "EM13CHS501",
        "Como a situação jurídica e patrimonial das mulheres em Esparta diferia da condição vivida em Atenas?",
        [
            "As atenienses votavam na Eclésia, enquanto as espartanas eram proibidas de frequentar reuniões familiares.",
            "As espartanas podiam exercer o cargo de arconte, enquanto as atenienses não podiam sair de casa desacompanhadas.",
            "As mulheres de Atenas administravam os tribunais cíveis, enquanto as espartanas eram todas escravizadas pelo Estado.",
            "As espartanas tinham direito a herdar e administrar terras e negócios, usufruindo de maior autonomia patrimonial.",
            "Em ambas as cidades a legislação assegurava idêntica igualdade política e participação nas guerras externas."
        ],
        "D",
        "Em Esparta as mulheres gerenciavam o kleros e possuíam patrimônio pessoal, ao contrário do confinamento ao oikos ateniense."
    ),
    # q24 - Gab E
    (
        "EM13CHS603",
        "Como se definia a regra política da isocracia no funcionamento das instituições de Atenas?",
        [
            "No direito exclusivo dos guerreiros da cavalaria de elaborar o orçamento anual das construções navais.",
            "Na concessão de mandatos perpétuos para legisladores que apresentassem oratórias elogiadas pelos filósofos.",
            "Na exigência de testes acadêmicos teóricos para qualquer camponês que pretendesse sentar na assembleia.",
            "Na autorização para que juízes de tribunais populares mantivessem seus cargos em sigilo perante os parentes.",
            "No acesso igualitário ao exercício do governo, materializado no preenchimento de cargos por meio do sorteio."
        ],
        "E",
        "Isocracia é a igualdade no acesso aos postos governamentais, garantida pelo sorteio e pela rotação de mandatos."
    ),
    # q25 - Gab A
    (
        "EM13CHS101",
        "Por que o modelo de governo de Esparta é classificado pelos historiadores como uma oligarquia rígida?",
        [
            "Porque o poder de decisão e o controle militar pertenciam exclusivamente à reduzida classe dos esparciatas.",
            "Porque os reis governavam sem prestar qualquer tipo de satisfação ou obediência aos magistrados do conselho.",
            "Porque a maioria trabalhadora dos hilotas podia destituir os generais em votações realizadas nas praças.",
            "Porque as decisões sobre alianças externas eram delegadas aos comerciantes forasteiros da classe dos periecos.",
            "Porque os sacerdotes do templo de Delfos tinham o poder de anular todas as sentenças criminais aplicadas."
        ],
        "A",
        "Menos de dez por cento da população (os homoioi) detinha o monopólio das terras e das decisões políticas em Esparta."
    ),
    # q26 - Gab C
    (
        "EM13CHS603",
        "Qual impacto a Lei Canuleia (445 a.C.) provocou nas relações sociais e políticas da República Romana?",
        [
            "Extinguiu os tribunais do júri e atribuiu aos generais o poder de confiscar rebanhos camponeses.",
            "Proibiu o culto a divindades estrangeiras nas propriedades rurais pertencentes a senadores veteranos.",
            "Permitiu o casamento legítimo entre patrícios e plebeus, favorecendo a integração das elites econômicas.",
            "Restringiu o comércio de grãos aos mercadores nascidos dentro dos limites do Monte Palatino.",
            "Instituiu o sorteio cívico para a escolha dos dois cônsules encarregados do comando militar anual."
        ],
        "C",
        "A permissão de casamentos mistos abriu caminho para a fusão da antiga aristocracia com setores plebeus prósperos."
    ),
    # q27 - Gab D
    (
        "EM13CHS603",
        "Como as Leis Licínias-Sêxtias (367 a.C.) alteraram o equilíbrio de poder no comando executivo de Roma?",
        [
            "Substituíram os cônsules anuais por um comitê permanente formado apenas por três imperadores hereditários.",
            "Determinaram que todas as terras conquistadas seriam entregues de graça a trabalhadores estrangeiros.",
            "Retiraram dos plebeus o direito de apelar aos tribunos em julgamentos de crimes capitais no fórum.",
            "Garantiram que ao menos um dos dois cônsules anuais fosse obrigatoriamente eleito entre os plebeus.",
            "Proibiram a realização de desfiles triunfais para comandantes militares que derrotassem povos vizinhos."
        ],
        "D",
        "As leis reservaram um dos consulados aos plebeus e limitaram a ocupação abusiva das terras públicas (ager publicus)."
    ),
    # q28 - Gab E
    (
        "EM13CHS104",
        "Qual consequência socioeconômica resultou da aprovação da Lei Poetélia Papíria em 326 a.C. em Roma?",
        [
            "O retorno imediato do regime de servidão feudal nas plantações de vinhas do centro da Itália.",
            "A proibição do uso de armas de ferro pelos camponeses convocados para lutar nas legiões romanas.",
            "A decretação do fim da propriedade fundiária privada e o fechamento do porto comercial de Óstia.",
            "A devolução das províncias conquistadas na Gália para suas antigas tribos rebeladas contra o Senado.",
            "A extinção do nexum (escravidão por dívidas) para cidadãos, ampliando a busca por cativos externos."
        ],
        "E",
        "Ao proibir a escravidão por dívidas de cidadãos, Roma passou a suprir mão de obra compulsória via conquistas bélicas."
    ),
    # q29 - Gab A
    (
        "EM13CHS101",
        "Quais princípios orientavam o exercício das magistraturas republicanas romanas para evitar a tirania?",
        [
            "Colegialidade e anuidade, assegurando mandatos temporários e fiscalização mútua entre ocupantes.",
            "Vitaliciedade e hereditariedade, garantindo estabilidade familiar na transmissão dos comandos militares.",
            "Decisão uninominal absoluta, impedindo qualquer veto recíproco nas sentenças pronunciadas no Fórum.",
            "Sigilo judicial perpétuo, impedindo que cidadãos comuns conhecessem o teor das deliberações de finanças.",
            "Subordinação obrigatória aos reis etruscos, que mantinham a última palavra sobre leis administrativas."
        ],
        "A",
        "A colegialidade (pelo menos dois titulares com veto recíproco) e a anuidade limitavam abusos autoritários de poder."
    ),
    # q30 - Gab B
    (
        "EM13CHS104",
        "Como a grande expansão territorial de Roma no Mediterrâneo desestabilizou a república camponesa tradicional?",
        [
            "Provocou a escassez absoluta de escravizados, obrigando os senadores a trabalharem na lavoura.",
            "Concentrou terras nas mãos da nobreza e arruinou pequenos soldados camponeses endividados.",
            "Extinguiu o Senado republicano e transferiu o governo para embaixadores enviados por cidades helênicas.",
            "Eliminou as desigualdades patrimoniais entre cidadãos ao dividir as riquezas de Cartago por sorteio.",
            "Reduziu a área de cultivo de grãos na Sicília em razão de proibições impostas pelos tribunos da plebe."
        ],
        "B",
        "O afluxo de escravizados e riquezas gerou latifúndios aristocráticos, marginalizando os pequenos agricultores livres."
    ),
    # q31 - Gab D
    (
        "EM13CHS501",
        "Qual foi o núcleo das propostas defendidas pelos irmãos Tibério e Caio Graco entre 133 e 121 a.C.?",
        [
            "A imediata abolição de todas as legiões militares e a entrega das fronteiras a povos germânicos.",
            "A expulsão em massa dos comerciantes plebeus para colônias isoladas nas montanhas do norte.",
            "O retorno da monarquia etrusca para controlar a inflação dos alimentos nas províncias ultramarinas.",
            "A reforma agrária com limites à ocupação de terras públicas e distribuição de lotes a camponeses pobres.",
            "A revogação da Lei das Doze Tábuas para restaurar o monopólio judicial dos colégios sacerdotais patrícios."
        ],
        "D",
        "Os Graco tentaram recompor a classe camponesa por meio de partilha de terras públicas, enfrentando a fúria senatorial."
    ),
    # q32 - Gab E
    (
        "EM13CHS603",
        "Como a profissionalização do exército romano promovida pelo general Mário (107 a.C.) afetou a República?",
        [
            "Fortaleceu a autoridade pacífica do Senado sobre todas as decisões de guerra e diplomacia cívica.",
            "Eliminou as rivalidades partidárias ao proibir soldados de receberem lotes de terra após as campanhas.",
            "Impediu que plebeus sem propriedades entrassem nas tropas de infantaria da península Itálica.",
            "Subordinou as tropas aos preceitos religiosos estabelecidos pelas sacerdotisas da deusa Vesta.",
            "Vinculou a lealdade dos soldados aos seus generais individuais, enfraquecendo as instituições públicas."
        ],
        "E",
        "Soldados sem terras viam no general seu provedor de soldo e despojos, transformando legiões em forças políticas pessoais."
    ),
    # q33 - Gab A
    (
        "EM13CHS101",
        "Em Atenas, qual era a função cívica da corte judicial popular conhecida como Helieia?",
        [
            "Julgar litígios civis e crimes com jurados cidadãos sorteados anualmente entre as classes sociais.",
            "Fiscalizar os orçamentos navais das províncias persas aliadas contra os espartanos do Peloponeso.",
            "Definir a condenação à morte de sacerdotes que não realizassem sacrifícios em festas públicas.",
            "Supervisionar o comércio de escravizados africanos capturados nos portos do mar Vermelho.",
            "Nomear os generais da cavalaria com base em laudos genealógicos emitidos pelo Areópago."
        ],
        "A",
        "A Helieia era o grande tribunal popular democrático, formado por milhares de cidadãos sorteados anualmente."
    ),
    # q34 - Gab B
    (
        "EM13CHS104",
        "Por qual motivo os governantes atenienses cobravam o metoíkion dos estrangeiros residentes?",
        [
            "Para indenizar famílias nobres que cediam seus palácios rurais durante períodos de invasão bélica.",
            "Como taxa de residência que marcava a distinção jurídica entre cidadãos plenos e não cidadãos.",
            "Para financiar viagens de intercâmbio de filósofos sofistas aos santuários do Egito faraônico.",
            "Como garantia de que os filhos dos artesãos imigrantes receberiam terras agrícolas na Ática.",
            "Para pagar resgates de piratas que sequestravam embaixadores espartanos nas ilhas do Egeu."
        ],
        "B",
        "O metoíkion era um imposto regular sobre a moradia de estrangeiros, reafirmando sua condição de excluídos cívicos."
    ),
    # q35 - Gab C
    (
        "EM13CHS603",
        "O que acontecia durante o ritual espartano da krypteia praticado anualmente contra os hilotas?",
        [
            "Eram distribuídas sementes gratuitas para estimular o cultivo de cereais no vale da Messênia.",
            "Realizavam-se casamentos comunitários celebrados pelos dois reis para integrar os povos vizinhos.",
            "Jovens esparciatas eram enviados para emboscar e assassinar hilotas para manter o terror psicológico.",
            "Convocavam-se os servos mais velhos para comporem uma bancada especial no conselho dos Éforos.",
            "Suspendia-se o treinamento militar para que os guerreiros trabalhassem nas oficinas de cerâmica."
        ],
        "C",
        "A krypteia era uma expedição de controle terrorista para eliminar hilotas influentes e intimidar rebeliões."
    ),
    # q36 - Gab E
    (
        "EM13CHS101",
        "Qual magistratura republicana romana era responsável pela realização do recenseamento dos bens dos cidadãos?",
        [
            "O edilato urbano, que cuidava apenas da pavimentação de ruas e esgotos do fórum comercial.",
            "A pretoria urbana, dedicada com exclusividade ao comando de tropas auxiliares nas fronteiras.",
            "A questura consular, que fiscalizava a alimentação dos animais de tração usados nos transportes.",
            "O tribunato militar, encarregado de julgar deserções em combate durante as campanhas na Sicília.",
            "A censura, cujos magistrados avaliavam a fortuna dos cidadãos e fiscalizavam os costumes públicos."
        ],
        "E",
        "Os censores registravam os patrimônios para classificação militar e cívica e zelavam pela moralidade pública."
    ),
    # q37 - Gab A
    (
        "EM13CHS603",
        "Como o sistema de votação nos comícios centuriatos na República Romana favorecia a aristocracia?",
        [
            "As centúrias dos mais ricos votavam primeiro e em número suficiente para atingir a maioria.",
            "Todos os votos eram contabilizados individualmente em uma única urna sem separação patrimonial.",
            "Apenas trabalhadores que não possuíam terras tinham autorização legal para indicar os cônsules.",
            "O voto era secreto e aberto somente aos libertos estrangeiros que moravam na capital imperial.",
            "Os plebeus escolhiam pessoalmente os generais sem consultar as decisões tomadas pelo Senado."
        ],
        "A",
        "A votação era por centúrias; as classes com maior patrimônio formavam mais centúrias e votavam no início."
    ),
    # q38 - Gab B
    (
        "EM13CHS101",
        "Em Atenas, a Bulé (Conselho dos Quinhentos) desempenhava uma função administrativa crucial por:",
        [
            "Comandar os ataques navais nos mares e nomear os tesoureiros das colônias asiáticas.",
            "Preparar previamente a pauta de assuntos que seriam debatidos e votados pela assembleia popular.",
            "Julgar em última instância disputas sobre limites de propriedades privadas entre eupátridas.",
            "Negociar tratados comerciais secretos sem fornecer relatórios orçamentários à população.",
            "Escolher por linhagem familiar perpétua os sacerdotes responsáveis pelos templos da Acrópole."
        ],
        "B",
        "A Bulé elaborava os projetos de decreto (probouleuma) que orientavam a deliberação dos cidadãos na Eclésia."
    ),
    # q39 - Gab C
    (
        "EM13CHS501",
        "Qual impacto a Lei de Cidadania de Péricles (451 a.C.) gerou para a sociedade ateniense?",
        [
            "Ampliou a cidadania para todos os imigrantes que residissem na Ática há mais de cinco anos.",
            "Permitiu que pessoas escravizadas comprassem sua emancipação com desconto fixado em lei escrita.",
            "Restringiu a condição de cidadão àqueles que fossem filhos legítimos de pai e mãe atenienses.",
            "Garantiu direitos políticos às mulheres que administrassem propriedades agrícolas de olival.",
            "Eliminou a exigência de serviço militar para os jovens que desejassem atuar no comércio portuário."
        ],
        "C",
        "A lei tornou a cidadania mais exclusiva e fechada, exigindo filiação ateniense por parte de pai e de mãe."
    ),
    # q40 - Gab D
    (
        "EM13CHS104",
        "A transição da República para o Império Romano culminou historicamente com qual processo político central?",
        [
            "O restabelecimento do controle comunal da terra sob inspiração direta dos filósofos atenienses.",
            "A vitória eleitoral dos irmãos Graco que restaurou a igualdade jurídica plena em toda a Itália.",
            "A expulsão das legiões militares para fora das províncias por decisão unânime dos plebiscitos.",
            "A concentração da autoridade militar e jurídica na figura do imperador sob Otávio Augusto em 27 a.C.",
            "A dissolução do Senado romano e sua substituição permanente pela corte sacerdotal dos etruscos."
        ],
        "D",
        "A crise das guerras civis e o poderio dos comandantes militares levaram à centralização imperial sob o Principado."
    )
]

# 20 Difíceis (q41-q60)
# Gabaritos: C, A, E, B, D, C, A, E, B, D, C, A, E, B, D, C, A, E, B, D
dificeis = [
    # q41 - Gab C
    (
        "EM13CHS101",
        "Considere o trecho da Oração Fúnebre de Péricles: 'Nossa constituição se chama democracia porque a administração serve aos interesses da maioria e não de uma minoria.' A crítica historiográfica contemporânea avalia essa declaração demonstrando que:",
        [
            "O discurso comprovava o pleno alcance de uma igualdade social e econômica em que a miséria foi banida da Ática.",
            "A fala refletia o sufrágio universal moderno, garantindo voto e representação parlamentar a homens e mulheres.",
            "O termo 'maioria' ocultava a exclusão da ampla massa de mulheres, estrangeiros e escravizados do estatuto cívico.",
            "A democracia ateniense aboliu a escravidão por dívidas e o trabalho forçado em minas e oficinas urbanas.",
            "O texto revelava a subserviência ideológica de Atenas em relação às instituições aristocráticas de Esparta."
        ],
        "C",
        "- **Etapa 1:** Identificar no enunciado que o discurso de Péricles celebra a democracia como governo da maioria.\n- **Etapa 2:** Confrontar o discurso retórico com os dados demográficos e jurídicos da pólis (mulheres, metecos e escravizados formavam mais de 80% da população e não votavam).\n- **Etapa 3:** Concluir que a 'maioria' limitava-se aos cidadãos homens livres, confirmando o caráter excludente do regime."
    ),
    # q42 - Gab A
    (
        "EM13CHS104",
        "Ao analisar a economia das cidades-Estados gregas, Jean-Pierre Vernant afirma que o nascimento da pólis vinculou-se à publicação escrita das leis no espaço aberto. Essa inovação representou uma ruptura com o mundo micênico porque:",
        [
            "Retirou o monopólio jurídico do segredo palaciano e transformou as normas em patrimônio visível de todos.",
            "Extinguiu os tribunais comunitários e subordinou as famílias camponesas a monarcas sagrados orientais.",
            "Impediu que os cidadãos empobrecidos tomassem conhecimento dos julgamentos realizados pelos arcontes.",
            "Restringiu o conhecimento da escrita às corporações sacerdotais que controlavam os celeiros do porto.",
            "Estabeleceu a primazia absoluta da tradição oral sobre qualquer documento gravado em pedra ou metal."
        ],
        "A",
        "- **Etapa 1:** Compreender a transição do poder palaciano micênico (wanax e escribas) para a pólis arcaica.\n- **Etapa 2:** Analisar o impacto da escrita fonética pública: as leis expostas na ágora passaram a ser debatidas coletivamente (es méson).\n- **Etapa 3:** Identificar que a publicidade legal desmantelou o arbítrio das linhagens nobiliárquicas fechadas."
    ),
    # q43 - Gab E
    (
        "EM13CHS603",
        "A historiadora Maria Beatriz Florenzano aponta que o sorteio ateniense e a eleição moderna operam com lógicas inversas. Para os gregos, o método eleitoral apresentava uma natureza aristocrática evidente porque:",
        [
            "Incentivava o comparecimento obrigatório de soldados analfabetos às decisões tomadas nos tribunais cíveis.",
            "Obrigava os eleitores a pagarem taxas em moedas de prata antes de depositarem suas cédulas nas urnas.",
            "Impedia que generais experientes fossem reconduzidos ao comando das esquadras de guerra marítima.",
            "Permitia que governantes de cidades estrangeiras financiassem campanhas de candidatos ao arcontado.",
            "Favorecia cidadãos que dispunham de riqueza, oratória requintada e prestígio social para atrair votos."
        ],
        "E",
        "- **Etapa 1:** Recordar a distinção antiga entre eleição (aristocrática) e sorteio (democrático).\n- **Etapa 2:** Avaliar que os cidadãos mais ricos tinham recursos para contratar mestres de retórica e exibir notoriedade militar.\n- **Etapa 3:** Concluir que o sorteio neutralizava tais vantagens sociais, garantindo rodízio e igualdade de chances."
    ),
    # q44 - Gab B
    (
        "EM13CHS104",
        "Em Roma, a Secessão da Plebe no Monte Sagrado em 494 a.C. inaugurou a criação do Tribunato da Plebe. Do ponto de vista da teoria política, o poder atribuído a esses novos magistrados caracterizava-se por:",
        [
            "Exercer o comando supremo dos exércitos romanos durante guerras travadas fora do continente europeu.",
            "Ter natureza defensiva e negativa, fundada no direito de veto para paralisar atos consulares abusivos.",
            "Permitir a execução sumária de qualquer senador patrício sem direito a apresentação de defesa legal.",
            "Concentrar a administração de todas as terras agrícolas públicas e distribuí-las a imigrantes livres.",
            "Conceder imunidade penal vitalícia apenas aos grandes comerciantes que financiassem as obras de templos."
        ],
        "B",
        "- **Etapa 1:** Analisar a origem do Tribunato da Plebe no contexto da luta de ordens entre patrícios e plebeus.\n- **Etapa 2:** Verificar a atuação dos tribunos (sacrossantidade e poder de intercessio/veto).\n- **Etapa 3:** Concluir que sua função primordial era vetar medidas lesivas da nobreza patrícia, protegendo a plebe."
    ),
    # q45 - Gab D
    (
        "EM13CHS603",
        "A passagem das lutas sociais da República Romana para a codificação da Lei das Doze Tábuas (450 a.C.) revela um processo histórico caracterizado por:",
        [
            "Abolir de maneira irrevogável a desigualdade patrimonial e outorgar cidadania a todos os escravizados.",
            "Eliminar todas as penalidades físicas do Direito Romano, substituindo-as por multas em ouro e gado.",
            "Subordinar a expansão militar de Roma à consulta prévia de governantes plebeus das cidades latinas.",
            "Garantir a fixação pública de normas processuais contra o arbítrio patrício, mantendo limites sociais.",
            "Determinar o fim imediato das magistraturas do consulado e a entrega do poder aos pontífices sagrados."
        ],
        "D",
        "- **Etapa 1:** Examinar a pressão da plebe por leis escritas conhecidas por toda a coletividade cívica.\n- **Etapa 2:** Notar que a Lei das Doze Tábuas expôs regras claras no Fórum, mas manteve a escravidão por dívidas e proibiu o casamento misto.\n- **Etapa 3:** Concluir que o avanço foi processual e institucional, sem extinguir as clivagens de classe."
    ),
    # q46 - Gab C
    (
        "EM13CHS101",
        "A historiografia de Norberto Luiz Guarinello destaca que a cidadania romana apresentou uma dinâmica de expansão territorial singular se comparada ao modelo grego da pólis. Essa singularidade romana manifestou-se na:",
        [
            "Recusa radical em conceder qualquer direito legal a povos derrotados, escravizando todas as províncias.",
            "Substituição de generais italianos por governantes eleitos nas tribos nativas das montanhas da Península.",
            "Capacidade jurídica de incorporar elites de comunidades aliadas e conquistadas ao corpo de cidadãos do Estado.",
            "Obrigatoriedade de que todos os habitantes do império adotassem o culto exclusivo aos ancestrais patrícios.",
            "Extinção das diferenças tributárias entre os moradores do centro de Roma e os camponeses da Gália profunda."
        ],
        "C",
        "- **Etapa 1:** Comparar o modelo grego de cidadania (fechado, fundado no parentesco local) com o modelo romano.\n- **Etapa 2:** Observar a estratégia romana de assimilar e conceder direitos graduais (latinos e romanos) a aliados e elites provinciais.\n- **Etapa 3:** Identificar a cidadania jurídica expansiva como instrumento eficaz de sustentação imperial."
    ),
    # q47 - Gab A
    (
        "EM13CHS501",
        "O ostracismo ateniense e a sacrossantidade dos tribunos romanos representaram inovações institucionais da Antiguidade. Ambos os mecanismos partilhavam o objetivo político de:",
        [
            "Proteger o equilíbrio das instituições republicanas ou democráticas contra ameaças de tirania e opressão.",
            "Eliminar o debate argumentativo aberto e transferir os julgamentos criminais para conselhos militares.",
            "Assegurar a liderança vitalícia de generais vitoriosos que conquistassem cidades mercantis concorrentes.",
            "Garantir a divisão idêntica de todas as propriedades agrícolas entre trabalhadores livres e escravizados.",
            "Restaurar as tradições monárquicas ancestrais para solucionar crises provocadas por secas e más colheitas."
        ],
        "A",
        "- **Etapa 1:** Analisar o propósito do ostracismo (afastar preventivamente líderes com poder desmedido em Atenas).\n- **Etapa 2:** Analisar a sacrossantidade do tribuno (inviolabilidade física para resistir à coação patrícia em Roma).\n- **Etapa 3:** Concluir que ambas visavam defender a ordem cívica contra usurpações autoritárias."
    ),
    # q48 - Gab E
    (
        "EM13CHS104",
        "A Guerra do Peloponeso (431-404 a.C.) expressou a confrontação entre dois modelos de organização social no mundo grego. Do ponto de vista sociopolítico, a rivalidade entre Atenas e Esparta revelava:",
        [
            "O conflito entre duas cidades igualmente dedicadas ao comércio naval que disputavam o monopólio da seda egípcia.",
            "A tentativa de Esparta de exportar a democracia direta para cidades dominadas pela marinha persa no Oriente.",
            "A recusa mútua em utilizar tropas de infantaria hoplítica em favor do uso exclusivo de arqueiros montados.",
            "A disputa religiosa em torno de qual oráculo deveria ter primazia na interpretação das vontades divinas.",
            "A oposição entre uma democracia marítima comercial e aberta e uma oligarquia agrária militarizada e fechada."
        ],
        "E",
        "- **Etapa 1:** Identificar a base econômica e social de Atenas (talassocracia comercial, aberta, democracia direta).\n- **Etapa 2:** Identificar a base de Esparta (economia agrária, imobilismo social, controle estrito dos hilotas, oligarquia militar).\n- **Etapa 3:** Concluir que a guerra envolveu choques de modelos de organização política e social antagônicos."
    ),
    # q49 - Gab B
    (
        "EM13CHS104",
        "Segundo o historiador Moses Finley, a liberdade dos cidadãos na Grécia antiga era inseparável da servidão alheia. Nas oficinas atenienses, o trabalho dos escravizados permitia que os pequenos artesãos livres pudessem:",
        [
            "Financiar a construção de templos particulares sem prestar contas aos magistrados do tesouro naval.",
            "Dedicar tempo regular à presença nas reuniões da Eclésia e nos julgamentos da Helieia na colina pública.",
            "Vender suas ferramentas agrícolas para mercadores persas sem pagar taxas portuárias no Pireu.",
            "Adquirir títulos de nobreza militar transmitidos de forma hereditária para os filhos primogênitos.",
            "Votar contra decisões tomadas pelo conselho da Bulé sem necessidade de justificar seu posicionamento."
        ],
        "B",
        "- **Etapa 1:** Retomar a tese de Finley sobre o trabalho escravo como condição material da cidadania ateniense.\n- **Etapa 2:** Notar que a posse de cativos livrava o cidadão do labor contínuo, gerando skholé (ócio criativo/cívico).\n- **Etapa 3:** Associar esse tempo liberado à participação assídua nos órgãos governamentais e tribunais."
    ),
    # q50 - Gab D
    (
        "EM13CHS603",
        "A Lei Hortênsia (287 a.C.) encerrou o longo ciclo da Luta de Ordens na República Romana. A principal transformação estrutural decorrente da equiparação dos plebiscitos às leis consulares foi:",
        [
            "A dissolução do Senado e a entrega do tesouro público a uma comissão formada por escravos libertos.",
            "A proibição definitiva da participação de cidadãos enriquecidos em quaisquer disputas por cargos públicos.",
            "A criação de um sistema de votação que dava peso idêntico aos votos de soldados e camponeses sem terra.",
            "O reconhecimento da legitimidade legislativa das assembleias populares, consolidando a nova elite nobre.",
            "A anulação de todas as dívidas financeiras pendentes entre comandantes das legiões e comerciantes patrícios."
        ],
        "D",
        "- **Etapa 1:** Avaliar o conteúdo normativo da Lex Hortensia (os plebiscita passam a obrigar patrícios e plebeus).\n- **Etapa 2:** Perceber que a vitória institucional da plebe resultou na formação de uma nobilitas mista patrício-plebeia.\n- **Etapa 3:** Concluir que as decisões da assembleia popular ganharam força plena de lei na ordem republicana."
    ),
    # q51 - Gab C
    (
        "EM13CHS101",
        "O historiador Pedro Paulo Funari enfatiza que o termo grego 'tirano' sofreu distorção semântica ao longo dos séculos. No contexto das reformas políticas arcaicas, governantes como Pisístrato atuaram historicamente para:",
        [
            "Restaurar as formas primitivas de comunitarismo tribal sem a presença de moedas de metal e mercados.",
            "Massacrar as populações camponesas para devolver as terras da Ática aos antigos reis sacerdotes micênicos.",
            "Enfraquecer o monopólio da nobreza agrária tradicional por meio de obras públicas e apoio aos camponeses.",
            "Impor o modelo militar de Esparta em todas as cidades aliadas que pertenciam à confederação do Egeu.",
            "Eliminar a navegação comercial no Mediterrâneo para evitar a influência de culturas estrangeiras do Oriente."
        ],
        "C",
        "- **Etapa 1:** Desconstruir a acepção moral pejorativa moderna do termo tirano na Antiguidade.\n- **Etapa 2:** Analisar a prática dos tiranos gregos (obras urbanas, incentivo ao artesanato, contenção da nobreza tradicional).\n- **Etapa 3:** Reconhecer que, ao combater os privilégios eupátridas, os tiranos facilitaram a posterior transição democrática."
    ),
    # q52 - Gab A
    (
        "EM13CHS104",
        "A crise final da República Romana no século I a.C. derivou de contradições insolúveis entre suas instituições e a expansão imperial. Entre essas contradições, destacou-se:",
        [
            "A manutenção de órgãos de governo desenhados para uma cidade-Estado gerenciando um vasto império militar.",
            "A recusa sistemática das legiões militares em obedecer a ordens dadas por generais vitoriosos em campanha.",
            "A inexistência de desigualdades sociais entre camponeses e patrícios que impediu conflitos partidários armados.",
            "A proibição do ingresso de escravizados prisioneiros no território da península, paralisando os latifúndios.",
            "O retorno voluntário dos povos conquistados da Gália e Hispania para suas regiões sem pagar impostos a Roma."
        ],
        "A",
        "- **Etapa 1:** Identificar o descompasso entre a estrutura política (magistraturas anuais e Senado de uma cidade-Estado) e o gigantismo do império conquistado.\n- **Etapa 2:** Observar a concentração de terras, a ruína camponesa e a militarização da vida cívica comandada por generais rivais.\n- **Etapa 3:** Concluir que a arquitetura republicana tradicional tornou-se incapaz de conter as disputas imperiais."
    ),
    # q53 - Gab E
    (
        "EM13CHS603",
        "Em Atenas, as reformas de Sólon e Clístenes demonstraram que a cidadania não foi uma dádiva natural, mas uma construção histórica decorrente de pressões sociais. A principal inovação de Clístenes sobre a base de Sólon foi:",
        [
            "Substituir a assembleia de cidadãos por um conselho vitalício composto exclusivamente por sacerdotes.",
            "Restaurar o critério de linhagem de sangue nobre para a escolha de todos os generais do exército de terra.",
            "Determinar que apenas proprietários com grandes rebanhos de cavalos pudessem falar nas reuniões públicas.",
            "Dividir a sociedade em castas fechadas e hereditárias sem qualquer possibilidade de contato matrimonial.",
            "Superar a divisão censitária da riqueza ao reorganizar a participação cívica pelo critério territorial dos demos."
        ],
        "E",
        "- **Etapa 1:** Contrastar a reforma de Sólon (baseada na renda agrícola censitária) com a de Clístenes.\n- **Etapa 2:** Identificar a criação dos demos territoriais em dez tribos misturando cidade, litoral e interior.\n- **Etapa 3:** Reconhecer que Clístenes desarticulou o poder clientelista fundado na riqueza e no parentesco nobre."
    ),
    # q54 - Gab B
    (
        "EM13CHS101",
        "Ao examinar a escravidão antiga, o historiador Géza Alföldy ressalta que o modo de produção escravista romano no período republicano tardio caracterizava-se por:",
        [
            "Tratar os cativos como servos comunitários que não podiam sofrer punições físicas por determinação do Senado.",
            "Converter os escravizados em mercadorias submetidas à exploração intensiva nos latifúndios e minas provinciais.",
            "Permitir que prisioneiros de guerra fossem eleitos cônsules antes de conquistarem suas cartas de alforria no fórum.",
            "Limitar a presença de pessoas cativas às funções de ensino e filosofia nas residências da nobreza urbana.",
            "Garantir a divisão dos lucros das colheitas de trigo entre os proprietários patrícios e os trabalhadores servis."
        ],
        "B",
        "- **Etapa 1:** Analisar a transformação da economia romana após as guerras de conquista mediterrânicas.\n- **Etapa 2:** Constatar que o afluxo de cativos consolidou a escravidão-mercadoria em larga escala nos latifúndios (villae).\n- **Etapa 3:** Identificar a subordinação total do trabalhador escravizado como propriedade jurídica comercializável."
    ),
    # q55 - Gab D
    (
        "EM13CHS603",
        "A magistratura romana extraordinária da Ditadura diferia frontalmente do conceito contemporâneo de ditadura porque:",
        [
            "Era exercida por um grupo colegiado de dez generais eleitos por sufrágio universal com mandatos perpétuos.",
            "Não possuía qualquer poder de comando militar, atuando apenas na organização dos jogos de gladiadores no circo.",
            "Subordinava-se diretamente às orientações dos reis etruscos que viviam exilados fora das fronteiras latinas.",
            "Constituía um cargo legal e temporário (máximo de seis meses) acionado somente em emergências extremas da cidade.",
            "Proibia o uso de armas dentro dos limites urbanos e dependia da aprovação diária da assembleia dos plebeus."
        ],
        "D",
        "- **Etapa 1:** Diferenciar a ditadura romana constitucional da tirania arbitrária ou do autoritarismo moderno.\n- **Etapa 2:** Verificar as balizas republicanas: mandato máximo de seis meses, indicado pelo cônsul por convocação do Senado.\n- **Etapa 3:** Concluir que era uma magistratura excepcional prevista em lei para superar crises militares agudas."
    ),
    # q56 - Gab C
    (
        "EM13CHS501",
        "A exclusão sistemática das mulheres da cidadania política em Atenas era justificada no plano ideológico pela oposição entre:",
        [
            "O culto sagrado das deusas matriarcais nos santuários e a condenação filosófica dos rituais fúnebres familiares.",
            "O serviço militar obrigatório nas frotas marítimas e a dedicação feminina exclusiva à oratória parlamentar.",
            "A esfera doméstica e privada do oikos (feminina) e a esfera pública e racional da pólis na ágora (masculina).",
            "A posse individual de terras no litoral e a proibição legal do trabalho de lavoura para mulheres camponesas.",
            "A liberdade de comércio concedida às sacerdotisas e o confisco estatal dos dotes de casamentos nobres."
        ],
        "C",
        "- **Etapa 1:** Analisar a cisão de espaços na pólis grega clássica segundo a historiografia de gênero.\n- **Etapa 2:** Identificar a associação da mulher ao oikos (espaço doméstico e reprodutivo tutelado pelo kýrios) e do homem à ágora (espaço político da razão deliberativa).\n- **Etapa 3:** Concluir que essa divisão legitimava a exclusão feminina da cidadania pública."
    ),
    # q57 - Gab A
    (
        "EM13CHS101",
        "Ao refletir sobre a transição da Monarquia para a República em Roma (509 a.C.), a historiografia demonstra que o movimento liderado pelos patrícios pretendeu:",
        [
            "Eliminar a autoridade monárquica para concentrar o governo nas mãos da aristocracia proprietária de terras.",
            "Instaurar um regime de plena igualdade jurídica e econômica sob a liderança dos artesãos plebeus empobrecidos.",
            "Entregar o controle dos tribunais e das finanças aos chefes militares dos povos samnitas recém-conquistados.",
            "Abolir a propriedade fundiária privada e transformar todas as fazendas em reservas cultivadas pelo Estado.",
            "Criar uma confederação democrática nos moldes das reformas territoriais de Clístenes na Grécia continental."
        ],
        "A",
        "- **Etapa 1:** Analisar a derrubada de Tarquínio, o Soberbo, pelos clãs patrícios liderados por Brutus.\n- **Etapa 2:** Perceber que a proclamação da República não significou democratização, mas consolidação do poder oligárquico patrício.\n- **Etapa 3:** Concluir que o controle do Senado e das magistraturas permaneceu fechado à nobreza agrária."
    ),
    # q58 - Gab E
    (
        "EM13CHS104",
        "A introdução da mistoforia por Péricles foi duramente atacada por pensadores aristocráticos e filósofos como Platão. O argumento central dos críticos dessa medida afirmava que a remuneração cívica:",
        [
            "Diminuía os recursos das tropas de cavalaria e entregava os portos militares ao controle de soldados persas.",
            "Estimulava os camponeses a abandonarem o cultivo do trigo e transformarem Atenas em uma colônia importadora.",
            "Impedia que os generais mais capacitados assumissem o comando das esquadras durante as guerras do Peloponeso.",
            "Exigia a cobrança de tributos confiscatórios sobre os festivais teatrais dedicados ao deus Dioniso no teatro.",
            "Corrompia os costumes ao atrair cidadãos humildes pelo interesse monetário, degradando a virtude do debate.",
            "Facilitava a aprovação de leis favoráveis aos estrangeiros metecos nos tribunais cíveis populares da cidade."
        ][:5],
        "E",
        "- **Etapa 1:** Examinar a reação conservadora contra a democracia radical do século de Péricles.\n- **Etapa 2:** Analisar as críticas de Platão no diálogo Górgias sobre a mistoforia (tornar os cidadãos ociosos e mercenários).\n- **Etapa 3:** Concluir que os opositores consideravam o pagamento um incentivo monetário impróprio que vulgarizava a política."
    ),
    # q59 - Gab B
    (
        "EM13CHS603",
        "A atuação dos tribunos da plebe Tibério e Caio Graco evidenciou que a crise da República Romana estava indissociavelmente ligada à questão da terra. Ao tentarem limitar os latifúndios, os irmãos Graco visavam:",
        [
            "Transformar Roma em uma teocracia pacífica inspirada nos reinos sacerdotais do Antigo Oriente Próximo.",
            "Recuperar a base camponesa livre de pequenos proprietários que fornecia recrutas para as legiões de soldados.",
            "Entregar as províncias asiáticas para governadores plebeus que abolissem os impostos sobre azeitonas.",
            "Substituir o Senado por uma corte permanente de jurados composta exclusivamente por escravizados alforriados.",
            "Proibir os cidadãos romanos de possuírem moedas de prata e ouro em transações no mercado da capital."
        ],
        "B",
        "- **Etapa 1:** Analisar a proposta da lex Sempronia agraria de Tibério Graco e sua relação com a infantaria romana.\n- **Etapa 2:** Lembrar que para servir nas legiões tradicionais era exigida uma qualificação patrimonial mínima de terra.\n- **Etapa 3:** Concluir que a reforma agrária objetivava reconstituir o contingente camponês de recrutas cívicos."
    ),
    # q60 - Gab D
    (
        "EM13CHS101",
        "Ao comparar os modelos institucionais da Antiguidade com a concepção moderna de cidadania consagrada na Declaração Universal dos Direitos Humanos (1948), a diferença crucial reside no fato de que a cidadania contemporânea:",
        [
            "Restringe os direitos civis e políticos àqueles que comprovam linhagem genealógica com os heróis fundadores.",
            "Subordina o direito de voto à posse comprovada de terras agrícolas e de títulos de cavalaria militar ativa.",
            "Permite a escravidão por dívidas de trabalhadores que não consigam honrar contratos bancários no prazo.",
            "Assenta-se no princípio universalista e inalienável da dignidade humana, vedando a exclusão legal por raça, sexo ou condição.",
            "Exige que todos os eleitores participem obrigatoriamente das sessões diárias do parlamento nacional em praça aberta."
        ],
        "D",
        "- **Etapa 1:** Contrastar a cidadania antiga (privilégio fechado e excludente de uma minoria livre de homens nativos) com a moderna.\n- **Etapa 2:** Analisar o conceito moderno de direitos humanos universais, invioláveis e inerentes a toda pessoa humana.\n- **Etapa 3:** Concluir que a modernidade rejeita a exclusão jurídica por nascimento, classe ou gênero na titularidade de direitos."
    )
]

def montar_documento():
    cabecalho = f"""---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Construção da Esfera Pública na Antiguidade Clássica: A Transição da Autocracia para a Pólis em Atenas (Sólon, Clístenes e Péricles); A Invenção da Democracia Direta, Isonomia, Isegoria e Isocracia; Os Limites Estruturais da Cidadania Ateniense (Exclusão Sistemática de Mulheres, Metecos e Escravizados); O Modelo Oligárquico Espartano; A República Romana: Conflito de Classes entre Patrícios e Plebeus, Instituições Republicanas (Senado, Magistraturas, Tribunos da Plebe) e a Lenta Conquista de Direitos Civis e Políticos."
ebook_fonte: "em-his-c01-invencao-politica-cidadania-grecia-roma.md"
habilidades: "EM13CHS101, EM13CHS104, EM13CHS501, EM13CHS603, H1, H6, H11, H21"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios — A Invenção da Política e da Cidadania: Grécia Antiga e Roma Republicana

## Nível Básico (Questões 1-20)
"""
    corpo = [cabecalho]
    
    # 1 a 20
    for idx, (hab, enun, alts, gab, res) in enumerate(basicas, 1):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução:** {res}\n"
        corpo.append(bloco)
        
    corpo.append("## Nível Intermediário (Questões 21-40)\n")
    
    # 21 a 40
    for idx, (hab, enun, alts, gab, res) in enumerate(intermediarias, 21):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução:** {res}\n"
        corpo.append(bloco)
        
    corpo.append("## Nível Difícil (Questões 41-60)\n")
    
    # 41 a 60
    for idx, (hab, enun, alts, gab, res) in enumerate(dificeis, 41):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução Detalhada:**\n{res}\n"
        corpo.append(bloco)
        
    corpo.append("""## Referências

- ALFÖLDY, Géza. *A História Social de Roma*. Tradução de Maria do Carmo Cary. Lisboa: Editorial Presença, 1989.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.
- FINLEY, Moses I. *Democracia Antiga e Moderna*. Tradução de Waldéa Barcellos e Sandra Bedran. Rio de Janeiro: Graal, 1988.
- FLORENZANO, Maria Beatriz Borba. *O Mundo Antigo: Economia e Sociedade*. 15. ed. São Paulo: Brasiliense, 1998.
- FUNARI, Pedro Paulo. *Grécia e Roma*. 6. ed. São Paulo: Contexto, 2016.
- GUARINELLO, Norberto Luiz. *História Antiga*. São Paulo: Contexto, 2013.
- VERNANT, Jean-Pierre. *As Origens do Pensamento Grego*. Tradução de Ísis Borges B. da Fonseca. 12. ed. Rio de Janeiro: Difel, 2002.
""")
    
    return "\n".join(corpo)

def testar_e_validar():
    conteudo = montar_documento()
    
    # Validações internas do builder antes de chamar o validador oficial
    assert "R$" not in conteudo, "Símbolo R$ encontrado!"
    
    gabs = re.findall(r'\*\*Gabarito:\*\*\s*([A-E])', conteudo)
    print(f"Total de gabaritos encontrados: {len(gabs)}")
    assert len(gabs) == 60, f"Esperado 60, obtido {len(gabs)}"
    
    contagem = Counter(gabs)
    print(f"Contagem de gabaritos: {contagem}")
    for letra in ['A', 'B', 'C', 'D', 'E']:
        assert 8 <= contagem[letra] <= 16, f"Desbalanceamento na letra {letra}: {contagem[letra]}"
        
    streak = 1
    max_streak = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 1
    print(f"Maior repetição consecutiva: {max_streak}")
    assert max_streak <= 3, f"Streak excedeu 3: {max_streak}"
    
    # Grava rascunho temporário
    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho gravado em: {arquivo_temporario}")
    
    # Executa validador_educamob.py
    cmd = ["python", os.path.join(dir_base, "validador_educamob.py"), arquivo_temporario, caminho_final]
    print(f"Executando validador oficial...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=dir_base)
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
        
    if res.returncode != 0:
        raise SystemExit(f"Erro na validação oficial: Exit Code {res.returncode}")
        
    print(f"Sucesso absoluto! Capítulo 01 validado e salvo com Exit Code 0.")

if __name__ == "__main__":
    testar_e_validar()

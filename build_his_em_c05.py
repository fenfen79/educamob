# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 05
Objeto: Modelos Republicanos nas Américas: Federalismo nos EUA e Caudilhismo na América Hispânica
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-05-modelos-republicanos-americas-eua-hispano-america/ebooks/em-his-c05-modelos-republicanos-americas-eua-hispano-america-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-05-modelos-republicanos-americas-eua-hispano-america\ebooks\em-his-c05-modelos-republicanos-americas-eua-hispano-america-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c05.md")

slug_objeto = "modelos-republicanos-nas-americas-eua-hispano-america"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS102",
        "O que caracterizava a política britânica de negligência salutar em relação às Treze Colônias até 1763?",
        [
            "O envio de tropas permanentes para fechar todas as tipografias e escolas coloniais na Nova Inglaterra.",
            "A obrigatoriedade de que os colonos pagassem impostos em ouro diretamente ao arcebispo de Londres.",
            "O confisco de pequenas propriedades rurais para transformá-las em feudos pertencentes à Coroa inglesa.",
            "A proibição do cultivo do tabaco e do algodão em todas as províncias situadas no sul do território.",
            "Uma relativa autonomia administrativa e fiscal que permitiu aos colonos desenvolverem o autogoverno local."
        ],
        "E",
        "A negligência salutar permitiu que as assembleias coloniais exercessem autogoverno sem forte interferência de Londres."
    ),
    # q02 - Gab A
    (
        "EM13CHS603",
        "Qual foi o lema central adotado pelos colonos norte-americanos contra as leis fiscais impostas pela Grã-Bretanha?",
        [
            "'Nenhuma tributação sem representação', contestando impostos criados sem a participação dos colonos.",
            "'Todo poder aos parlamentos comunais', exigindo a dissolução das frotas de navegação mercantil.",
            "'Liberdade irrestrita para o comércio de armas', pedindo a anexação imediata das províncias canadenses.",
            "'Paz perpétua com a coroa espanhola', propondo a restauração do catolicismo em Boston e Filadélfia.",
            "'Abaixo a propriedade privada da terra', reivindicando a divisão dos latifúndios com os indígenas."
        ],
        "A",
        "Os colonos alegavam que, por não possuírem assento no Parlamento britânico, não podiam ser tributados legitimamente."
    ),
    # q03 - Gab B
    (
        "EM13CHS605",
        "Em qual matriz filosófica iluminista Thomas Jefferson se baseou para redigir a Declaração de Independência de 1776?",
        [
            "Na teoria do direito divino de Bossuet, que afirmava a inviolabilidade sagrada de reis e monarcas absolutistas.",
            "No contratualismo liberal de John Locke, que defendia os direitos naturais inalienáveis à vida, liberdade e felicidade.",
            "Na defesa do poder soberano absoluto e indivisível exposta por Thomas Hobbes em seu tratado Leviatã.",
            "No socialismo comunitário de Graco Babeuf, que pregava a abolição da moeda e das manufaturas privadas.",
            "Nas teses teocráticas agostinianas sobre a Cidade Terrena como um castigo indispensável após o pecado."
        ],
        "B",
        "Jefferson articulou as teses lockeanas de direitos naturais inalienáveis e do direito à rebelião contra a tirania."
    ),
    # q04 - Gab C
    (
        "EM13CHS603",
        "Qual princípio estrutural da Constituição dos Estados Unidos de 1787 garantiu autonomia aos Estados-membros?",
        [
            "O centralismo unitário que subordinou todas as leis locais a um conselho militar nomeado em Washington.",
            "A criação de um tribunal oracular vitalício composto exclusivamente por bispos da Igreja Anglicana.",
            "O pacto federalista, dividindo competências soberanas entre o governo central da União e os Estados federados.",
            "A entrega da administração das alfândegas às corporações de navegadores da cidade de Nova York.",
            "A proibição de que os governos provinciais mantivessem forças policiais ou tribunais civis próprios."
        ],
        "C",
        "O federalismo assegurou aos Estados autonomia legislativa e judicial, transferindo à União matérias como defesa e moeda."
    ),
    # q05 - Gab D
    (
        "EM13CHS603",
        "Como funciona a mecânica institucional dos freios e contrapesos (checks and balances) no modelo norte-americano?",
        [
            "O presidente da república nomeia os deputados e senadores sem necessidade de realização de eleições públicas.",
            "A corte de justiça militar pode revogar contratos privados assinados por comerciantes sem autorização judicial.",
            "Os cidadãos devem comparecer diariamente à praça pública para votar leis orçamentárias por aclamação.",
            "Nenhum dos três poderes exerce controle absoluto, fiscalizando-se mutuamente segundo a Constituição.",
            "O parlamento britânico mantém o poder de veto sobre todas as decisões promulgadas pela Suprema Corte."
        ],
        "D",
        "O sistema de freios e contrapesos equilibra o Executivo, Legislativo e Judiciário, impedindo abusos tirânicos de poder."
    ),
    # q06 - Gab E
    (
        "EM13CHS102",
        "O que estabeleceu o infame Compromisso dos Três Quintos aprovado na Convenção Constitucional da Filadélfia de 1787?",
        [
            "A libertação imediata de três quintos de todos os escravizados que trabalhassem em lavouras do norte do país.",
            "A doação obrigatória de três quintos das terras públicas aos chefes indígenas das nações do meio-oeste.",
            "A cobrança de tarifas aduaneiras equivalentes a três quintos do preço do algodão exportado para a Europa.",
            "A divisão das receitas de impostos entre a marinha mercante e as universidades públicas de medicina.",
            "A contagem de cada escravizado como três quintos de pessoa livre para ampliar a representação sulista no Congresso.",
            "A obrigatoriedade de que três quintos dos senadores federais fossem eleitos por comunidades católicas."
        ][:5],
        "E",
        "O compromisso concedeu peso eleitoral desproporcional aos proprietários escravistas do Sul na Câmara e no Colégio Eleitoral."
    ),
    # q07 - Gab A
    (
        "EM13CHS102",
        "Qual traço singular distinguiu a Revolução Haitiana (1791-1804) de todos os demais processos emancipatórios das Américas?",
        [
            "Foi o único movimento vitorioso de independência liderado e conquistado diretamente por escravizados negros.",
            "Foi uma rebelião pacífica conduzida por diplomatas brancos que compraram a colônia de Napoleão Bonaparte.",
            "Foi organizada por generais mercenários ingleses que pretendiam restabelecer o domínio feudal católico na ilha.",
            "Foi uma negociação comercial em que a França cedeu as plantações de cana em troca de caravelas artilhadas.",
            "Foi uma revolta camponesa que manteve o cativeiro de africanos para abastecer a marinha francesa no Caribe."
        ],
        "A",
        "A Revolução Haitiana foi uma insurreição negra antiescravista e anticolonial que destruiu os senhores brancos e o cativeiro."
    ),
    # q08 - Gab B
    (
        "EM13CHS501",
        "O que significava o conceito de 'medo do Haitianismo' difundido entre as elites proprietárias das Américas no século XIX?",
        [
            "O receio de que navios comerciais franceses monopolizassem o transporte de café no mar do Caribe.",
            "O pavor de que rebeliões violentas de escravizados destruíssem o cativeiro e a ordem senhorial em outros países.",
            "A preocupação de que missionários católicos abandonassem o ensino religioso nas fazendas coloniais do Sul.",
            "O temor de que os generais haitianos comprassem todas as terras agrícolas localizadas nos Andes centrais.",
            "A desconfiança de que o governo dos Estados Unidos declarasse apoio militar imediato aos povos originários."
        ],
        "B",
        "O 'haitianismo' expressava o temor das elites escravistas de que revoltas negras destruíssem o sistema senhorial nas Américas."
    ),
    # q09 - Gab C
    (
        "EM13CHS102",
        "Na América Espanhola colonial, qual clivagem básica opunha os chapetones (ou peninsulares) aos criollos?",
        [
            "Os chapetones eram escravizados africanos libertos, enquanto os criollos eram grandes industriais de tecidos.",
            "Os criollos eram nativos indígenas sem terras, enquanto os chapetones lideravam cooperativas artesanais.",
            "Os chapetones eram espanhóis natos com monopólio burocrático; os criollos eram a elite agrária branca americana.",
            "Os chapetones defendiam o socialismo utópico, enquanto os criollos eram sacerdotes da inquisição católica.",
            "Os criollos moravam nas cidades litorâneas do Caribe, enquanto os chapetones viviam isolados nos picos nevados."
        ],
        "C",
        "Ambos integravam a elite branca, mas os peninsulares detinham os altos cargos do Estado, gerando revolta nos criollos proprietários."
    ),
    # q10 - Gab D
    (
        "EM13CHS102",
        "Qual evento geopolítico na Europa funcionou como estopim para a formação das Juntas Governativas nas colônias espanholas em 1808?",
        [
            "A unificação pacífica de todas as monarquias europeias sob o comando do imperador da Prússia em Berlim.",
            "A destruição da frota naval de guerra da Inglaterra na Batalha de Trafalgar contra navios holandeses.",
            "A revolução operária na cidade de Manchester que proclamou o fechamento dos bancos mercantis ingleses.",
            "A invasão da Espanha pelas tropas de Napoleão Bonaparte e a deposição do rei legítimo Fernando VII.",
            "A renúncia voluntária do papa de Roma em favor de um conselho de bispos eleitos na cidade de Sevilha."
        ],
        "D",
        "A prisão de Fernando VII por Napoleão gerou vácuo de poder metropolitano, levando os Cabildos a formarem Juntas autônomas."
    ),
    # q11 - Gab E
    (
        "EM13CHS603",
        "Qual ideal de integração continental foi defendido por Simón Bolívar em documentos como a Carta da Jamaica e no Congresso do Panamá?",
        [
            "A divisão da América do Sul em pequenos principados feudais independentes governados por duques espanhóis.",
            "A submissão voluntária de todos os países andinos à tutela constitucional e militar do Império Britânico.",
            "A entrega da soberania das bacias hidrográficas a companhias de navegação geridas por banqueiros dos Estados Unidos.",
            "A criação de um império absolutista católico unificado com capital sediada nas ilhas do arquipélago das Antilhas.",
            "O Pan-Americanismo, buscando a união e confederação das repúblicas hispano-americanas contra ameaças imperiais.",
            "A formação de uma federação operária que abolisse o uso da moeda e as propriedades agrícolas privadas."
        ][:5],
        "E",
        "Bolívar propôs a aliança e confederação política das nações irmãs hispano-americanas para defender a soberania regional."
    ),
    # q12 - Gab A
    (
        "EM13CHS102",
        "Por qual estratégia militar o general José de San Martín assegurou a independência do Chile e avançou sobre o Peru?",
        [
            "Atravessou a Cordilheira dos Andes com o Exército dos Andes e organizou uma expedição naval sobre Lima.",
            "Contratou tropas mercenárias francesas que desembarcaram nas praias de Buenos Aires para queimar arquivos.",
            "Fez uma aliança militar secreta com a corte de Madri para receber armas de artilharia em troca de prata.",
            "Bloqueou as passagens fluviais do rio Amazonas com galés de guerra comandadas por marinheiros norte-americanos.",
            "Promoveu o alistamento forçado de camponeses da Patagônia para cavarem canais de regadio no deserto de Atacama."
        ],
        "A",
        "San Martín cruzou os Andes a partir de Mendoza, libertou o Chile ao lado de O'Higgins e alcançou o coração realista no Peru."
    ),
    # q13 - Gab B
    (
        "EM13CHS603",
        "Por que o projeto bolivariano de união continental (Pan-Americanismo) fracassou após o Congresso do Panamá (1826)?",
        [
            "Porque os governos europeus enviaram frotas militares conjuntas que reconquistaram todas as capitais andinas.",
            "Pelos fortes particularismos regionais das oligarquias locais e pela hostilidade da Grã-Bretanha e dos EUA à união.",
            "Porque a população indígena sublevou-se e restabeleceu as antigas dinastias sacerdotais incas e maias.",
            "Porque todos os presidentes sul-americanos concordaram em dissolver suas fronteiras para adotar a moeda britânica.",
            "Porque a geografia dos Andes permitia transportes terrestres ultravelozes que tornavam desnecessárias as leis comuns."
        ],
        "B",
        "As elites criollas locais preferiram comerciar isoladamente com grandes potências econômicas, rejeitando a liderança de um poder central."
    ),
    # q14 - Gab C
    (
        "EM13CHS204",
        "Como a geografia da América Espanhola contribuiu para a fragmentação territorial dos antigos vice-reinos após 1825?",
        [
            "A inexistência de montanhas facilitou a invasão militar de tropas enviadas por reinos absolutistas do norte da África.",
            "A presença de uma imensa rede contínua de canais fluviais navegáveis estimulou a formação de uma república única.",
            "As barreiras geográficas acentuadas (como a Cordilheira dos Andes e florestas) isolaram as economias regionais entre si.",
            "A proximidade geográfica com as cidades industriais da Escócia acelerou a criação de ferrovias transcontinentais.",
            "O relevo litorâneo plano impediu a instalação de portos comerciais, paralisando as exportações de metais preciosos."
        ],
        "C",
        "Os Andes, os desertos e as bacias hidrográficas desconexas dificultaram a integração física, alimentando o isolamento de cada região."
    ),
    # q15 - Gab D
    (
        "EM13CHS602",
        "Qual era a base socioeconômica de poder dos chefes políticos conhecidos como caudilhos na América Latina do século XIX?",
        [
            "O comando exclusivo de sindicatos industriais organizados em fábricas têxteis das grandes cidades portuárias.",
            "A liderança espiritual sobre paróquias rurais que recebiam subsídios financeiros concedidos pela Santa Sé de Roma.",
            "A propriedade de frotas comerciais ultramarinas que realizavam o tráfico de escravizados no mar Vermelho.",
            "A grande propriedade de terra (hacienda ou estância) e o controle armado de peões dependentes e tropas leais.",
            "A presidência vitalícia de companhias de eletricidade financiadas por banqueiros da bolsa de valores de Londres."
        ],
        "D",
        "O caudilho fundamentava sua autoridade na grande propriedade fundiária rural e em laços de lealdade armada e clientelista com seus peões."
    ),
    # q16 - Gab E
    (
        "EM13CHS602",
        "Como a liderança carismática e personalista do caudilho impactava as instituições republicanas recém-criadas?",
        [
            "Fortalecia a impessoalidade dos tribunais judiciais e garantia eleições limpas sem contestação partidária.",
            "Estimulava os cidadãos a obedecerem rigorosamente aos artigos da Constituição escrita sem desvios de poder.",
            "Obrigava todos os comandantes armados a prestarem contas financeiras a jurados sorteados entre os camponeses.",
            "Proibia o uso de armas de fogo em campanhas eleitorais para incentivar o debate filosófico nas praças públicas.",
            "Subordinava as leis e a Constituição à autoridade pessoal e armada do chefe militar, gerando instabilidade.",
            "Eliminava as práticas de compadrio e clientelismo ao instituir o concurso público de mérito em todas as vilas."
        ][:5],
        "E",
        "O caudilhismo enfraquecia o Estado Constitucional, substituindo a lei abstrata pelas vontades e arbitrariedades do chefe armado."
    ),
    # q17 - Gab A
    (
        "EM13CHS102",
        "Qual grupo social permaneceu majoritariamente marginalizado da cidadania após as independências da América Espanhola?",
        [
            "As populações indígenas, negras escravizadas e mestiças trabalhadoras, enquanto a elite criolla manteve seus privilégios.",
            "Os proprietários de grandes fazendas rurais, que tiveram todas as suas terras desapropriadas por decretos populares.",
            "Os oficiais militares da cavalaria andina, que foram banidos para colônias penais instaladas no polo sul.",
            "Os comerciantes ingleses que importavam produtos manufaturados, impedidos de desembarcar mercadorias nos portos.",
            "Os membros do clero católico, que foram forçados a abandonar suas batinas e trabalhar nas minas de prata."
        ],
        "A",
        "A emancipação hispano-americana foi uma revolução política liderada pelos criollos, que mantiveram a estrutura de exclusão social e racial."
    ),
    # q18 - Gab B
    (
        "EM13CHS603",
        "Em O Federalista nº 51, qual argumento teórico James Madison apresenta para justificar a separação e controle entre os poderes?",
        [
            "Afirma que os homens são seres celestiais e angelicais que nunca cometeriam abusos ou arbitrariedades públicas.",
            "Sustenta que a ambição humana deve frear a ambição, criando contrapesos institucionais para que o poder controle a si mesmo.",
            "Defende que as decisões orçamentárias do governo central devem ser entregues a embaixadores de cortes europeias.",
            "Propõe que o chefe do executivo exerça autoridade vitalícia sem prestar esclarecimentos a juízes ou senadores.",
            "Alega que as leis constitucionais são desnecessárias em sociedades que professem a fé cristã protestante."
        ],
        "B",
        "Madison constata a falibilidade humana e afirma que a engenharia institucional deve usar a contenção mútua para evitar a tirania."
    ),
    # q19 - Gab C
    (
        "EM13CHS501",
        "Como a Constituição Imperial do Haiti de 1805 subverteu a ideologia racial colonial em seu artigo 14?",
        [
            "Determinou que apenas cidadãos nascidos na França europeia poderiam exercer o direito de voto nas assembleias.",
            "Proibiu o casamento civil entre homens e mulheres e confiscou os bens de famílias que tivessem mais de três filhos.",
            "Designou todos os cidadãos haitianos como 'negros', ressignificando a palavra como símbolo de liberdade anticolonial.",
            "Restringiu o acesso às escolas primárias a jovens que comprovassem descendência direta de nobres espanhóis.",
            "Declarou a restauração dos dízimos eclesiásticos pagos aos conventos beneditinos da cidade de Porto Príncipe."
        ],
        "C",
        "O Haiti transformou a marca racial de opressão em identidade universal republicana, fundando a igualdade civil radical."
    ),
    # q20 - Gab D
    (
        "EM13CHS602",
        "Qual era a principal divergência ideológica e militar que conflagrou guerras civis na Argentina do século XIX?",
        [
            "A disputa entre pescadores de baleias e mineiros de carvão pelo controle das jazidas minerais da Patagônia.",
            "O conflito entre partidários da restauração da dinastia inca e generais defensores da anexação ao império do Brasil.",
            "O embate entre médicos sanitaristas e engenheiros ferroviários sobre o traçado das avenidas da capital.",
            "A oposição entre os Unitários de Buenos Aires (centralistas livres-cambistas) e os Federalistas do interior (caudilhos protecionistas).",
            "A luta entre monges beneditinos e missionários protestantes pela posse das fazendas de gado na fronteira norte."
        ],
        "D",
        "A luta de facções opôs a burguesia portuária unitarista de Buenos Aires e os caudilhos federalistas das províncias interiores."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E
intermediarias = [
    # q21 - Gab A
    (
        "EM13CHS102",
        "Ao contrastar o processo de independência dos Estados Unidos com o da América Espanhola, qual diferença territorial se destaca?",
        [
            "As Treze Colônias mantiveram a unidade em uma federação expansiva, enquanto a América Espanhola se fragmentou em várias repúblicas.",
            "Os Estados Unidos adotaram a monarquia absolutista hereditária, enquanto os países andinos mantiveram democracias diretas.",
            "A América Espanhola unificou-se sob a autoridade imperial de Bolívar, enquanto a América do Norte dividiu-se em trinta países.",
            "Ambas as regiões foram incorporadas como províncias ultramarinas sob o controle alfandegário do parlamento britânico.",
            "Os colonos norte-americanos dividiram suas fazendas com indígenas, enquanto os líderes hispânicos escravizaram os criollos."
        ],
        "A",
        "Os EUA construíram uma união federativa continental sólida; o império espanhol fraturou-se em dezenas de repúblicas soberanas."
    ),
    # q22 - Gab B
    (
        "EM13CHS605",
        "Qual contradição histórica entre teoria e prática marcou a independência dos Estados Unidos segundo a historiografia contemporânea?",
        [
            "Proclamou a igualdade salarial para operários, mas proibiu a exportação de produtos agrícolas para o continente europeu.",
            "Afirmou que todos os homens nascem iguais e livres, mas preservou a escravidão negra e a expropriação violenta de indígenas.",
            "Defendeu o livre comércio marítimo, mas confiscou todas as embarcações pertencentes a marinheiros nascidos no país.",
            "Apoiou a emancipação política da Irlanda, mas entregou suas províncias do norte ao controle de embaixadores franceses.",
            "Instituiu o sufrágio universal para mulheres e crianças, mas barrou o voto de generais veteranos do exército continental."
        ],
        "B",
        "O discurso jusnaturalista da Declaração de 1776 conviveu com o cativeiro de africanos no Sul e a guerra contra nações indígenas."
    ),
    # q23 - Gab C
    (
        "EM13CHS501",
        "Por qual motivo os Estados Unidos e as potências europeias isolaram diplomaticamente o Haiti após sua independência em 1804?",
        [
            "Porque os generais haitianos se recusaram a usar armas de fogo nas batalhas e preferiram combater com lanças de madeira.",
            "Porque o governo haitiano decidiu fechar seus portos e queimar todas as lavouras de café e cana-de-açúcar da ilha.",
            "Porque temiam que o exemplo vitorioso de uma república negra antiescravista inspirasse rebeliões em suas próprias colônias e fazendas.",
            "Porque a constituição haitiana determinou a expulsão voluntária de todos os médicos e engenheiros diplomados na Europa.",
            "Porque a marinha militar da ilha foi vendida para imperadores asiáticos que planejavam invadir a América do Sul."
        ],
        "C",
        "O boicote internacional ao Haiti resultou do temor senhorial branco diante de um Estado soberano nascido da insurreição de cativos."
    ),
    # q24 - Gab D
    (
        "EM13CHS603",
        "Como a Carta da Jamaica (1815) de Simón Bolívar justificou a necessidade de governos republicanos fortes na América Latina?",
        [
            "Afirmou que a população sul-americana já praticava o autogoverno há séculos e não precisava de qualquer autoridade central.",
            "Defendeu a coroação de nobres espanhóis em todas as províncias para agradar aos comerciantes de lã da Grã-Bretanha.",
            "Propôs que o poder executivo fosse dissolvido e substituído por assembleias comunitárias geridas por sacerdotes jesuítas.",
            "Argumentou que séculos de servidão colonial espanhola deixaram os povos sem experiência cívica, exigindo executivos firmes para evitar o caos.",
            "Alegou que os recursos financeiros da mineração deviam ser transferidos integralmente para os bancos da América do Norte."
        ],
        "D",
        "Bolívar alertou que a imaturidade cívica deixada pela opressão colonial requeria lideranças executivas capazes de conter a anarquia."
    ),
    # q25 - Gab E
    (
        "EM13CHS602",
        "Qual elemento estrutural alimentou o surgimento do caudilhismo na América Hispânica pós-independência?",
        [
            "A existência de um tribunal de contas público que impedia gastos governamentais com a compra de canhões de guerra.",
            "A alfabetização universal e o pleno emprego nas fábricas têxteis das cidades andinas e dos vales costeiros.",
            "A proibição do uso de carruagens por fazendeiros ricos que habitassem as propriedades rurais do interior.",
            "O término de todas as disputas partidárias após a assinatura de tratados comerciais perpétuos com a França.",
            "A fragilidade financeira dos novos Estados, a militarização pós-guerras e o controle fundiário dos chefes locais sobre peões armados.",
            "A escolha unânime dos presidentes da república por meio de eleições limpas fiscalizadas por diplomatas estrangeiros."
        ][:5],
        "E",
        "A ausência de instituições nacionais impessoais abriu espaço para o poder privado e carismático dos proprietários rurais armados."
    ),
    # q26 - Gab A
    (
        "EM13CHS102",
        "Por que as Reformas Bourbônicas implementadas pela Coroa espanhola no século XVIII irritaram profundamente a elite criolla?",
        [
            "Porque aumentaram os impostos metropolitanos, criaram novos monopólios e afastaram os criollos dos altos cargos administrativos.",
            "Porque determinaram a libertação imediata de todos os povos indígenas e a entrega das minas de prata a operários.",
            "Porque obrigaram as câmaras municipais dos Cabildos a realizarem reuniões públicas apenas em dialetos indígenas locais.",
            "Porque proibiram a exportação de cacau e couro para o mercado consumidor europeu sob pena de prisão militar.",
            "Porque exigiram a demolição das fortalezas marítimas construídas para defesa contra piratas no mar do Caribe."
        ],
        "A",
        "A política fiscal e burocrática dos Bourbons tentou recentralizar o império, ferindo os privilégios econômicos e a autonomia dos criollos."
    ),
    # q27 - Gab B
    (
        "EM13CHS605",
        "No contexto da Independência dos Estados Unidos, em que consistiram as Leis Intoleráveis decretadas por Londres em 1774?",
        [
            "Na concessão de cidadania política irrestrita e direito de voto a todas as mulheres e camponeses pobres de Boston.",
            "Em medidas punitivas severas, como o fechamento do porto de Boston e a ocupação militar britânica em Massachusetts.",
            "Na obrigação de que todos os jornais da Nova Inglaterra fossem impressos exclusivamente com tipos móveis de chumbo francês.",
            "No confisco de todas as lavouras de trigo para financiar a construção de castelos reais nas margens do rio Hudson.",
            "Na extinção das tarifas aduaneiras sobre o comércio marítimo de chá transportado por barcos coloniais privados."
        ],
        "B",
        "As Leis Coercitivas (Intoleráveis) foram uma retaliação contra a Festa do Chá de Boston, unificando as colônias na resistência armada."
    ),
    # q28 - Gab C
    (
        "EM13CHS501",
        "Como a Revolução Haitiana desafiou as teorias liberais burguesas da época sobre a universalidade dos direitos humanos?",
        [
            "Ao provar que a escravidão era a base indispensável para a manutenção do comércio de mercadorias no Atlântico.",
            "Ao defender que apenas os generais que possuíssem propriedades rurais deveriam ter o direito à liberdade física.",
            "Ao estender a liberdade e a igualdade aos negros escravizados, superando a barreira racial erguida pelas revoluções branca e burguesa.",
            "Ao restabelecer os privilégios de nascimento para as famílias aristocráticas que habitavam os palácios parisienses.",
            "Ao proibir a alfabetização de crianças pobres para garantir a preservação de tradições religiosas trazidas da África."
        ],
        "C",
        "O Haiti levou a promessa iluminista de liberdade à sua conclusão lógica radical, abolindo o cativeiro de africanos pela luta armada."
    ),
    # q29 - Gab D
    (
        "EM13CHS204",
        "Qual papel a Grã-Bretanha desempenhou nas lutas de independência da América Espanhola no século XIX?",
        [
            "Enviou grandes exércitos terrestres para restabelecer o domínio absolutista colonial da dinastia dos Bourbons.",
            "Assinou tratados secretos com a Espanha para proibir que navios mercantes atracassem em portos do oceano Pacífico.",
            "Proibiu seus banqueiros de emprestarem dinheiro ou venderem armamentos para generais patriotas como Bolívar e San Martín.",
            "Apoiou politicamente e comercialmente a ruptura das colônias para conquistar novos mercados consumidores para suas indústrias.",
            "Exigiu que todos os novos países adotassem a religião anglicana oficial como pré-requisito para o comércio marítimo."
        ],
        "D",
        "A Inglaterra industrial desejava o fim do exclusivo colonial espanhol para comercializar diretamente com os novos mercados latino-americanos."
    ),
    # q30 - Gab E
    (
        "EM13CHS602",
        "De que maneira as relações de clientelismo garantiam a sustentação do poder de caudilhos como Juan Manuel de Rosas na Argentina?",
        [
            "Por meio de concursos públicos rigorosos onde os cidadãos mais inteligentes eram nomeados para os tribunais cíveis.",
            "Através de plebiscitos semanais onde os eleitores votavam secretamente pelo fim das forças de infantaria provinciais.",
            "Pela distribuição de passagens marítimas gratuitas para que os peões rurais emigrassem para a Europa Ocidental.",
            "Pelo fechamento de todas as fazendas de gado para transformar os campos em reservas ecológicas comunitárias.",
            "Pela troca de proteção, favores e empregos com grandes proprietários em troca de lealdade armada e votos de trabalhadores dependentes.",
            "Pela concessão de pensões estatais a marinheiros britânicos que defendessem as docas comerciais de Buenos Aires."
        ][:5],
        "E",
        "O clientelismo articulava favores materiais, lealdade armada e paternalismo, vinculando a população camponesa aos desígnios do caudilho."
    ),
    # q31 - Gab A
    (
        "EM13CHS102",
        "Qual distinção marcou a liderança dos padres Miguel Hidalgo e José María Morelos no início da independência do México (1810-1815)?",
        [
            "Mobilizaram camponeses indígenas e mestiços defendendo a abolição da escravidão e a restituição de terras comunitárias.",
            "Conduziram tropas mercenárias francesas que exigiam a restauração dos privilégios tributários de duques e condes.",
            "Assinaram acordos de cooperação financeira com banqueiros de Londres para implantar o capitalismo industrial no campo.",
            "Proibiram o uso de armas de fogo em batalhas rurais e exigiram a submissão total dos rebeldes aos vice-reis espanhóis.",
            "Subordinaram as paróquias rurais às decisões tomadas por generais da marinha mercante da península Ibérica."
        ],
        "A",
        "A fase popular mexicana associou a luta anticolonial a pautas sociais radicais (terras e abolição), assustando a elite criolla conservadora."
    ),
    # q32 - Gab B
    (
        "EM13CHS605",
        "Em O Federalista nº 10, como James Madison abordou o problema das 'facções' políticas na construção da república?",
        [
            "Propôs a pena de morte para qualquer cidadão que manifestasse discordância pública em relação aos decretos do presidente.",
            "Sustentou que uma república extensa e federativa dilui e equilibra as facções, impedindo que uma maioria oprima as minorias.",
            "Defendeu que todos os partidos políticos deveriam ser dissolvidos e substituídos por um comitê militar permanente.",
            "Afirmou que as facções deveriam ser controladas mediante a censura total da imprensa e o fechamento das universidades.",
            "Alegou que a melhor solução seria restaurar a monarquia absolutista hereditária para garantir a harmonia social."
        ],
        "B",
        "Madison demonstrou que a grande extensão territorial e a diversidade de interesses na União impedem a tirania de facções majoritárias."
    ),
    # q33 - Gab C
    (
        "EM13CHS501",
        "Qual destino as terras comunais dos povos indígenas sofreram nas novas repúblicas hispano-americanas do século XIX?",
        [
            "Foram ampliadas e protegidas por decretos constitucionais que proibiram a presença de fazendeiros brancos em suas aldeias.",
            "Passaram a ser administradas por sindicatos operários que dividiam todos os lucros das colheitas em moedas de ouro.",
            "Foram frequentemente desapropriadas por leis liberais que incentivaram a propriedade individual e o avanço dos latifúndios.",
            "Tornaram-se santuários ecológicos intocáveis sob a supervisão de missionários católicos jesuítas desarmados.",
            "Foram doadas voluntariamente aos governantes dos Estados Unidos em troca de ferramentas agrícolas de ferro."
        ],
        "C",
        "Sob o pretexto da modernização liberal e da propriedade privada individual, os novos Estados expropriaram terras comunais indígenas."
    ),
    # q34 - Gab D
    (
        "EM13CHS102",
        "O que significou a Conferência de Guaiaquil realizada em 1822 entre Simón Bolívar e José de San Martín?",
        [
            "A assinatura de um tratado militar que unificou as tropas sul-americanas para invadir a ilha britânica da Jamaica.",
            "A proclamação da abolição imediata da escravidão em todas as fazendas de cana da América Latina e do Caribe.",
            "A decisão conjunta de coroar um imperador da dinastia Bourbon como governante vitalício de toda a cordilheira dos Andes.",
            "O encontro decisivo em que San Martín cedeu a liderança da campanha final de libertação do Peru às forças de Bolívar.",
            "A criação de um banco central interamericano sediado na cidade de Bogotá com moeda única de prata."
        ],
        "D",
        "San Martín retirou-se da vida pública após o encontro secreto, deixando a consolidação da independência andina a cargo de Bolívar."
    ),
    # q35 - Gab E
    (
        "EM13CHS603",
        "Por qual motivo os Artigos da Confederação foram substituídos pela Constituição de 1787 nos Estados Unidos?",
        [
            "Porque os governos estaduais haviam abolido todas as suas leis e exigiam a coroação imediata de George Washington como rei.",
            "Porque o parlamento inglês aprovou decretos que anulavam a independência e impunham novos impostos às colônias.",
            "Porque a marinha militar norte-americana havia sido derrotada por navios mercantes da Companhia Francesa das Índias.",
            "Porque os cidadãos dos treze estados decidiram abandonar as cidades e viver em acampamentos comunitários no oeste.",
            "Porque a Confederação inicial gerou um governo central excessivamente fraco, incapaz de cobrar tributos e manter a estabilidade.",
            "Porque as colônias do Sul haviam proclamado a independência separada e assinado tratados com o governo do Haiti."
        ][:5],
        "E",
        "A fraqueza dos Artigos da Confederação (sem poder tributário ou exército federal) forçou a criação de um Estado federal mais forte e coeso."
    ),
    # q36 - Gab A
    (
        "EM13CHS102",
        "A Batalha de Ayacucho (1824), travada nos Andes peruanos sob o comando do general Antonio José de Sucre, representou:",
        [
            "A vitória militar definitiva das forças patriotas que selou o fim do domínio colonial espanhol na América do Sul.",
            "A derrota das tropas bolivarianas e a restauração do vice-reino do Peru sob a autoridade da monarquia de Madri.",
            "A anexação de todo o território andino ao império monárquico do Brasil governado por D. Pedro I.",
            "O início de uma guerra de invasão conduzida por tropas enviadas pela coroa britânica para ocupar as minas de prata.",
            "A dissolução voluntária dos exércitos libertadores em favor da criação de milícias comunais comunitárias."
        ],
        "A",
        "Ayacucho encerrou a resistência realista espanhola no continente, garantindo a emancipação política das nações andinas."
    ),
    # q37 - Gab B
    (
        "EM13CHS602",
        "Qual característica diferenciava as elites urbanas de Buenos Aires dos caudilhos das províncias do interior argentino?",
        [
            "As elites portuárias defendiam o feudalismo medieval, enquanto os caudilhos rurais apoiavam o socialismo de Karl Marx.",
            "A elite portenha apoiava o livre-comércio e o controle centralizado das rendas aduaneiras; os caudilhos defendiam protecionismo e autonomia.",
            "Os comerciantes portenhos queriam a união territorial com o Paraguai, enquanto os caudilhos desejavam a anexação ao Chile.",
            "Ambos concordavam que o direito de voto deveria ser estendido imediatamente a todos os peões e povos originários da Patagônia.",
            "Os caudilhos moravam em palácios de pedra na capital, enquanto os negociantes urbanos viviam em tendas de couro nos campos."
        ],
        "B",
        "O choque econômico e político entre a alfândega de Buenos Aires e as províncias rurais estancieiras marcou as guerras civis argentinas."
    ),
    # q38 - Gab C
    (
        "EM13CHS501",
        "Como a Revolução Haitiana influenciou as decisões políticas dos deputados escravistas na assembleia constituinte brasileira de 1823?",
        [
            "Incentivou a aprovação da abolição imediata do tráfico transatlântico de africanos escravizados para o porto do Rio de Janeiro.",
            "Fez com que os grandes fazendeiros de café do Vale do Paraíba decidissem doar suas propriedades agrícolas a trabalhadores livres.",
            "Reforçou o medo de rebeliões negras e unificou as elites em torno de uma monarquia centralizada defensora do escravismo.",
            "Levou o imperador D. Pedro I a assinar um tratado militar de assistência mútua com o governo revolucionário do Haiti.",
            "Provocou a fuga em massa de toda a família real portuguesa de volta para as cidades do norte de Portugal."
        ],
        "C",
        "O pavor do haitianismo consolidou a opção das elites brasileiras pela Monarquia e pela manutenção do cativeiro negro para evitar o caos social."
    ),
    # q39 - Gab D
    (
        "EM13CHS102",
        "Qual contradição marcou a liderança de criollos ilustrados que defendiam as ideias de liberdade da Revolução Francesa?",
        [
            "Eles exigiam a restauração dos tribunais da Inquisição católica em todas as fazendas de criação de gado.",
            "Rejeitavam o uso de moedas de prata nas transações comerciais para incentivar a circulação de barras de cobre.",
            "Proibiam que os navios mercantes britânicos atracassem nas docas dos portos das capitais andinas libertadas.",
            "Defendiam a igualdade civil contra a Espanha, mas temiam a mobilização das maiorias indígenas e negras exploradas.",
            "Recusavam a posse de terras e propunham a entrega das colheitas de cereais aos missionários dominicanos."
        ],
        "D",
        "Os criollos utilizaram o discurso liberal para derrubar os chapetones metropolitanos, mas mantiveram as hierarquias coloniais de raça e classe."
    ),
    # q40 - Gab E
    (
        "EM13CHS603",
        "Ao examinar os modelos republicanos das Américas no século XIX, conclui-se que a estabilidade constitucional norte-americana dependeu de:",
        [
            "Um modelo comunista onde todas as fábricas têxteis foram estatizadas e geridas por cooperativas operárias.",
            "Uma monarquia absolutista oculta chefiada por generais que governavam sem prestar contas ao parlamento federal.",
            "Adoção imediata de reformas agrárias que dividiram todos os latifúndios de algodão com trabalhadores libertos.",
            "Subordinação das leis civis da federação aos pareceres teológicos lavrados pelos sacerdotes do templo de Delfos.",
            "Um compromisso oligárquico que preservou o escravismo no Sul e a autonomia dos Estados sob o manto federalista.",
            "A expulsão de todos os colonos brancos das províncias da Nova Inglaterra por ordem de juízes de tribunais locais."
        ][:5],
        "E",
        "A coesão da União em 1787 foi conquistada ao preço do pacto com os escravistas sulistas, adiando o conflito que explodiria na Guerra Civil."
    )
]

# 20 Difíceis (q41-q60)
# Gabaritos: B, E, D, A, C, B, E, D, A, C, B, E, D, A, C, B, E, D, A, C
dificeis = [
    # q41 - Gab B
    (
        "EM13CHS102",
        "Ao analisar a Carta da Jamaica (1815), o historiador John Lynch destaca que Simón Bolívar captou com exatidão o dilema estrutural dos criollos. Esse dilema manifestava-se no fato de que essa elite:",
        [
            "Era formada por operários assalariados que pretendiam implantar o comunismo agrário em todos os vice-reinos.",
            "Disputava o poder com os peninsulares metropolitanos, mas temia a rebelião das maiorias indígenas e negras submetidas.",
            "Pretendia transformar as províncias andinas em colônias tributárias subordinadas à monarquia britânica.",
            "Defendia a dissolução de todos os exércitos militares em favor de julgamentos orais realizados por anciãos tribais.",
            "Desejava entregar o comando de todas as minas de prata para missionários jesuítas expulsos no século anterior."
        ],
        "B",
        "- **Etapa 1:** Analisar o fragmento de Bolívar sobre os criollos como 'uma espécie média entre os legítimos proprietários e os usurpadores espanhóis'.\n- **Etapa 2:** Notar a posição intermediária: combatiam a metrópole branca europeia, mas dependiam da exploração de indígenas, mestiços e escravizados.\n- **Etapa 3:** Concluir que a revolução criolla foi anticolonial na forma política, mas conservadora na preservação da hierarquia social interna."
    ),
    # q42 - Gab E
    (
        "EM13CHS605",
        "Em Os Jacobinos Negros, C. L. R. James argumenta que a Revolução Haitiana desmascarou os limites da modernidade burguesa. Essa desconstrução decorreu do fato de que:",
        [
            "O Haiti restabeleceu os títulos de nobreza franceses e entregou as plantações de açúcar aos generais de Napoleão.",
            "A insurreição dos cativos foi apoiada financeiramente pelos próprios senhores escravistas que residiam em Paris.",
            "Os líderes negros se recusaram a usar armas de fogo nas batalhas e preferiram negociar cartas de alforria em cartórios.",
            "O novo governo aboliu a soberania nacional e transformou a ilha em um protetorado militar dos Estados Unidos.",
            "A emancipação haitiana foi a única a abolir simultaneamente o colonialismo e o modo de produção escravista pela ação dos oprimidos."
        ],
        "E",
        "- **Etapa 1:** Compreender a tese fundamental de C. L. R. James sobre a Revolução de São Domingos/Haiti.\n- **Etapa 2:** Contrastar com as revoluções norte-americana e hispano-americanas que mantiveram ou adiaram o fim da escravidão.\n- **Etapa 3:** Reconhecer na vitória haitiana a radicalização máxima dos ideais iluministas de liberdade e igualdade concreta."
    ),
    # q43 - Gab D
    (
        "EM13CHS603",
        "A leitura do Artigo I da Constituição dos Estados Unidos revela o Compromisso dos Três Quintos. Do ponto de vista da engenharia política da república nascente, esse mecanismo visou:",
        [
            "Garantir a divisão idêntica do tesouro público federal com as famílias de camponeses livres do meio-oeste.",
            "Conceder cidadania política e direito de voto nas assembleias estaduais a sessenta por cento dos libertos negros.",
            "Proibir o avanço territorial de colonos brancos sobre as terras comunais habitadas por nações indígenas aliadas.",
            "Aumentar artificialmente o peso eleitoral dos Estados escravistas do Sul no Congresso e no Colégio Eleitoral.",
            "Obrigar os grandes proprietários de plantações a pagarem salários justos a todos os trabalhadores assalariados."
        ],
        "D",
        "- **Etapa 1:** Analisar a redação jurídica e o impacto demográfico do Compromisso dos Três Quintos na Constituição de 1787.\n- **Etapa 2:** Perceber que pessoas escravizadas tinham zero direitos, mas eram computadas como 3/5 para cálculo de cadeiras parlamentares.\n- **Etapa 3:** Concluir que a cláusula institucionalizou o predomínio político da oligarquia escravocrata sulista na jovem república federal."
    ),
    # q44 - Gab A
    (
        "EM13CHS602",
        "Ao examinar a dinâmica do caudilhismo na América Latina, a historiadora Maria Ligia Prado salienta que o fenômeno não expressava uma anomalia irracional, mas sim:",
        [
            "Uma resposta política concreta ao vácuo institucional, sustentada no mandonismo agrário e no clientelismo armado de chefes locais.",
            "A conspiração de marinheiros mercantes ingleses que planejavam transformar os portos andinos em bases navais coloniais.",
            "O renascimento do império teocrático do Antigo Egito nas bacias fluviais dos rios Paraná e da Prata.",
            "A aplicação rigorosa e pacífica dos princípios constitucionais liberais ensinados nas faculdades de Direito de Paris.",
            "Um movimento pacifista liderado por camponeses que exigiam a queima de armas e a abolição de regimentos militares."
        ],
        "A",
        "- **Etapa 1:** Investigar a interpretação historiográfica sobre as causas estruturais do caudilhismo pós-independência.\n- **Etapa 2:** Considerar a falência fiscal do Estado central, a militarização das guerras civis e a força das haciendas rurais.\n- **Etapa 3:** Identificar o caudilhismo como uma forma de dominação tradicional-carismática adaptada à realidade agrária latino-americana."
    ),
    # q45 - Gab C
    (
        "EM13CHS204",
        "A fragmentação do antigo império colonial espanhol em quase duas dezenas de repúblicas soberanas vinculou-se a fatores econômicos centrífugos, caracterizados por:",
        [
            "A formação precoce de um mercado interno fabril integrado que dispensava o comércio marítimo com potências europeias.",
            "A recusa dos governantes andinos em permitirem a entrada de navios mercantes ingleses em suas capitais costeiras.",
            "A vocação exportadora de enclaves regionais dispersos que negociavam diretamente com a Grã-Bretanha sem articulação mútua.",
            "A divisão equitativa das receitas alfandegárias de Buenos Aires com todos os lavradores e peões do interior argentino.",
            "O abandono da mineração e da agricultura comercial em favor da pesca de subsistência nas lagoas dos Andes."
        ],
        "C",
        "- **Etapa 1:** Analisar a inserção das colônias hispano-americanas na Divisão Internacional do Trabalho pós-revolução industrial.\n- **Etapa 2:** Notar a ausência de complementaridade econômica entre vice-reinos, voltados isoladamente para a exportação de matérias-primas à Inglaterra.\n- **Etapa 3:** Concluir que a força centrífuga dos interesses agroexportadores locais despedaçou o ideal unionista de Bolívar."
    ),
    # q46 - Gab B
    (
        "EM13CHS603",
        "No ensaio O Federalista nº 51, James Madison expõe que a ambição deve conter a ambição. Na prática da Constituição dos EUA de 1787, essa fórmula traduziu-se em:",
        [
            "Permitir que generais do exército dissolvam o Congresso e a Suprema Corte sempre que julgarem conveniente à nação.",
            "Estruturar freios e contrapesos entre os três poderes e dividir atribuições soberanas entre a União e os Estados federados.",
            "Proibir a realização de eleições presidenciais e entregar o comando do Estado a um comitê permanente de juízes vitalícios.",
            "Subordinar as leis promulgadas pelo legislativo federal às decisões lavradas por assembleias de chefes indígenas no oeste.",
            "Obrigar todos os senadores a prestarem contas financeiras a jurados sorteados exclusivamente entre ex-escravizados."
        ],
        "B",
        "- **Etapa 1:** Compreender a mecânica teórica madisoniana do controle constitucional do poder.\n- **Etapa 2:** Analisar os dois eixos de limitação: vertical (federação União vs. Estados) e horizontal (Executivo vs. Legislativo vs. Judiciário).\n- **Etapa 3:** Reconhecer que a rivalidade entre órgãos autônomos impede a centralização tirânica de competências em um único corpo."
    ),
    # q47 - Gab E
    (
        "EM13CHS501",
        "A comparação entre a Constituição dos Estados Unidos (1787) e a Constituição Imperial do Haiti (1805) permite concluir que:",
        [
            "A constituição norte-americana aboliu a escravidão de imediato, enquanto a carta haitiana manteve os privilégios dos colonos brancos.",
            "Ambas as constituições proibiram que cidadãos comuns portassem armas de fogo e participassem de assembleias deliberativas.",
            "A carta dos Estados Unidos determinou a divisão de latifúndios rurais com as nações indígenas que habitavam as pradarias.",
            "O texto constitucional do Haiti restabeleceu os dízimos feudais obrigatórios e entregou as alfândegas a mercadores de Londres.",
            "A carta norte-americana consagrou o constitucionalismo liberal convivendo com o cativeiro negro, enquanto o Haiti realizou a igualdade racial plena.",
            "As duas nações adotaram o sistema parlamentar monárquico sob a tutela direta da dinastia dos Bourbons de Versalhes."
        ][:5],
        "E",
        "- **Etapa 1:** Comparar os pilares normativos e a realidade social dos dois textos constitucionais pioneiros das Américas.\n- **Etapa 2:** Observar a conciliação norte-americana entre liberalismo proprietário e escravidão via Compromisso dos Três Quintos.\n- **Etapa 3:** Observar a ruptura radical haitiana: abolição irrestrita da escravidão, expulsão de senhores brancos e cidadania negra universal."
    ),
    # q48 - Gab D
    (
        "EM13CHS602",
        "O fenômeno do caudilhismo na América Hispânica do século XIX frequentemente combinava discursos paternalistas e práticas despóticas. Essa combinação explicava-se porque:",
        [
            "Os caudilhos eram generais pacifistas que se recusavam a usar armas de fogo para reprimir revoltas nas províncias.",
            "A população urbana rejeitava o consumo de alimentos cultivados nas fazendas e preferia importar grãos da Inglaterra.",
            "As leis constitucionais escritas proibiam a existência de tribunais criminais e de prisões em toda a América do Sul.",
            "O chefe rural oferecia proteção material e mediação aos seus peões dependentes, exigindo em troca submissão militar e eleitoral cega.",
            "Todos os caudilhos haviam sido alunos dos filósofos iluministas de Paris e pretendiam implantar a república democrática perfeita."
        ],
        "D",
        "- **Etapa 1:** Analisar a relação psicossocial e econômica entre o caudilho estancieiro e seus trabalhadores rurais (peões, gaúchos).\n- **Etapa 2:** Perceber a natureza paternalista: o patrão provê sustento, terra e proteção imediata em um mundo violento sem Estado de bem-estar.\n- **Etapa 3:** Concluir que essa rede clientelista sustentava a lealdade armada incondicional necessária às disputas de poder faccionais."
    ),
    # q49 - Gab A
    (
        "EM13CHS102",
        "Ao examinar a eclosão das independências hispano-americanas, a historiografia salienta que a teoria da 'retroversão da soberania' foi mobilizada pelos Cabildos em 1808 para justificar:",
        [
            "A legitimidade de formar Juntas autônomas, pois na ausência do rei legítimo aprisionado o poder retornava aos povos.",
            "A entrega definitiva de todas as capitanias coloniais ao comando de generais da marinha mercante dos Estados Unidos.",
            "A conversão imediata de todos os cidadãos das colônias à religião luterana sob pena de confisco de fazendas.",
            "O cancelamento de todas as dívidas comerciais pendentes com negociantes de algodão sediados na cidade de Sevilha.",
            "A proibição do uso da língua espanhola em documentos oficiais e o retorno aos dialetos falados por nobres incas."
        ],
        "A",
        "- **Etapa 1:** Compreender a doutrina jurídica hispânica medieval da *translatio imperii* e da retroversão da soberania aos povos.\n- **Etapa 2:** Analisar a crise napoleônica: o rei Fernando VII abdicou sob coação em Bayonne em favor de José Bonaparte.\n- **Etapa 3:** Identificar na teoria da vacância do trono a brecha jurídica perfeita que legitimou a criação de governos locais autônomos nas colônias."
    ),
    # q50 - Gab C
    (
        "EM13CHS603",
        "A contradição entre federalismo descentralizado e unitarismo centralizador na América do Sul do século XIX expressava um conflito entre:",
        [
            "Mineiros de ouro que exigiam a abolição da moeda e marinheiros que defendiam o retorno às caravelas de madeira.",
            "Sacerdotes jesuítas que queriam fechar as universidades e nobres que pretendiam entregar as terras aos reis da França.",
            "Interesses de oligarquias do interior por autonomia provincial contra a pretensão dominadora de elites comerciais portuárias da capital.",
            "Generais que defendiam o desarmamento geral e camponeses que exigiam a guerra perpétua contra as nações europeias.",
            "Companhias de navegação da Holanda e embaixadores diplomáticos que representavam a coroa absolutista da Prússia."
        ],
        "C",
        "- **Etapa 1:** Analisar as guerras civis argentinas, colombianas e venezuelanas do pós-independência.\n- **Etapa 2:** Identificar os blocos antagônicos: unitaristas/centralistas (controle da alfândega e das finanças pelo porto da capital) versus federalistas (autonomia fiscal e militar das províncias rurais).\n- **Etapa 3:** Concluir que o modelo territorial de Estado era o campo de batalha de interesses de classe divergentes."
    ),
    # q51 - Gab B
    (
        "EM13CHS501",
        "Apesar de ter recebido apoio financeiro e militar decisivo do presidente haitiano Alexandre Pétion em 1816, Bolívar enfrentou enorme dificuldade em abolir a escravidão nas regiões libertadas da América do Sul porque:",
        [
            "Os africanos escravizados preferiam manter o cativeiro rural para não pagarem taxas alfandegárias ao governo republicano.",
            "A oligarquia criolla proprietária de terras e minas resistiu ferozmente à perda de sua principal mão de obra compulsória.",
            "A marinha francesa bloqueou os portos de Cartagena e Caracas e proibiu a assinatura de leis de emancipação de cativos.",
            "Os generais do Exército dos Andes exigiram que os escravizados fossem vendidos para fazendeiros da ilha de Cuba.",
            "A Igreja Católica ameaçou excomungar qualquer autoridade política que libertasse trabalhadores de ascendência africana."
        ],
        "B",
        "- **Etapa 1:** Relembrar o pacto histórico entre Simón Bolívar e o líder haitiano Pétion (ajuda com barcos e armas em troca da abolição).\n- **Etapa 2:** Analisar a resistência da classe proprietária criolla venezuelana e colombiana, cujas fazendas dependiam do trabalho escravo.\n- **Etapa 3:** Reconhecer que o poder socioeconômico das oligarquias forçou Bolívar a adiar a abolição plena, restringindo-a a leis graduais de ventre livre."
    ),
    # q52 - Gab E
    (
        "EM13CHS102",
        "Ao avaliar a participação popular nas guerras de independência da América Espanhola, a historiografia contemporânea constata que:",
        [
            "As populações indígenas e mestiças recusaram-se a participar de batalhas e permaneceram isoladas em florestas tropicais.",
            "Todos os trabalhadores rurais lutaram espontaneamente e de forma unânime a favor dos generais criollos proprietários.",
            "Os africanos escravizados foram dispensados do serviço militar e receberam terras gratuitas no litoral do mar do Caribe.",
            "A população humilde foi proibida de pegar em armas para evitar que aprendesse táticas de combate com oficiais do exército.",
            "Indígenas, mestiços e negros lutaram em ambos os lados do conflito (patriotas e realistas), atraídos por promessas de liberdade ou terras.",
            "As corporações artesanais urbanas financiaram sozinhas a compra de todos os cavalos e canhões utilizados nas campanhas andinas."
        ][:5],
        "E",
        "- **Etapa 1:** Superar a visão mítica e homogênea de que todo o 'povo' se uniu entusiasticamente aos líderes criollos libertadores.\n- **Etapa 2:** Analisar a realidade complexa: muitos indígenas e cativos lutaram nas forças realistas espanholas por temerem o poder imediato de seus patrões fazendeiros criollos.\n- **Etapa 3:** Concluir que as classes subalternas foram mobilizadas como tropa de choque por ambos os lados sob promessas contraditórias."
    ),
    # q53 - Gab D
    (
        "EM13CHS605",
        "A Carta de Direitos (Bill of Rights) anexada à Constituição dos Estados Unidos em 1791 expressou uma exigência dos setores antifederalistas que visava:",
        [
            "Restaurar os laços políticos e coloniais com a Coroa britânica para receber subsídios fiscais anuais em ouro.",
            "Determinar que o presidente da república exercesse mandatos perpétuos com autoridade para fechar jornais.",
            "Abolir a separação entre os três poderes e unificar a administração nas mãos de governadores militares estaduais.",
            "Proteger os direitos e liberdades individuais dos cidadãos contra possíveis abusos tirânicos do novo governo federal central.",
            "Proibir o funcionamento de tribunais cíveis independentes em cidades que tivessem menos de dez mil habitantes."
        ],
        "D",
        "- **Etapa 1:** Analisar o embate entre Federalistas (Hamilton/Madison) e Antifederalistas (Jefferson/Patrick Henry) na ratificação da Constituição.\n- **Etapa 2:** Notar o temor antifederalista de que o governo central forte em Washington recriasse o despotismo britânico.\n- **Etapa 3:** Identificar na Bill of Rights (emendas de 1 a 10) a barreira jurídica inegociável de garantia das liberdades individuais civis."
    ),
    # q54 - Gab A
    (
        "EM13CHS204",
        "A Doutrina Monroe, proclamada pelo presidente dos Estados Unidos James Monroe em 1823 ('A América para os americanos'), teve como objetivo imediato:",
        [
            "Rejeitar qualquer tentativa das potências absolutistas europeias da Santa Aliança de recolonizar as repúblicas hispano-americanas.",
            "Determinar a divisão territorial do continente sul-americano entre as companhias de navegação da França e da Espanha.",
            "Doar recursos orçamentários do tesouro norte-americano para financiar a construção de hospitais públicos no México.",
            "Exigir que todas as novas nações da América Latina adotassem o catolicismo romano como religião de Estado obrigatória.",
            "Proibir os comerciantes da Nova Inglaterra de comprarem produtos agrícolas cultivados em fazendas da América do Sul."
        ],
        "A",
        "- **Etapa 1:** Situar o contexto internacional de 1823: ameaça de intervenção da Santa Aliança para restaurar o domínio espanhol na América.\n- **Etapa 2:** Analisar a declaração de Monroe: os EUA considerariam qualquer ingerência europeia uma ameaça hostil à sua própria segurança.\n- **Etapa 3:** Reconhecer o duplo sentido da doutrina: frear a recolonização europeia e, a longo prazo, reservar a América Latina à esfera de influência norte-americana."
    ),
    # q55 - Gab C
    (
        "EM13CHS602",
        "Ao analisar a figura do caudilho argentino Juan Manuel de Rosas, a historiografia destaca o uso sistemático da 'Mazorca'. Esse grupo paramilitar atuava para:",
        [
            "Distribuir sementes de milho e trigo para famílias de camponeses pobres instaladas nas províncias do norte.",
            "Organizar debates literários nos teatros de Buenos Aires sobre a filosofia iluminista de Jean-Jacques Rousseau.",
            "Intimidar, perseguir e assassinar opositores liberais e unitários, assegurando o terror político e a disciplina social.",
            "Construir ferrovias públicas para integrar o comércio de carne salgada com as cidades do interior do país.",
            "Fiscalizar os livros contábeis de bancos internacionais que realizassem empréstimos em moedas de ouro."
        ],
        "C",
        "- **Etapa 1:** Investigar os métodos de governo de Juan Manuel de Rosas durante a Confederação Argentina (1829-1852).\n- **Etapa 2:** Identificar o papel da Sociedade Popular Restauradora e de seu braço armado (a Mazorca).\n- **Etapa 3:** Concluir que a coerção física violenta e o controle ideológico rigoroso eram ferramentas típicas do caudilhismo autoritário."
    ),
    # q56 - Gab B
    (
        "EM13CHS102",
        "A criação da Grã-Colômbia em 1819 por Simón Bolívar reuniu os territórios das atuais Venezuela, Colômbia, Equador e Panamá. Sua posterior dissolução em 1830 comprovou que:",
        [
            "As frotas de guerra da Espanha haviam reconquistado as cidades do litoral e restabelecido os tributos coloniais.",
            "As rivalidades das oligarquias regionais e a extensão geográfica tornavam inviável a manutenção de um Estado centralizado único.",
            "Os povos indígenas haviam assumido o controle dos tribunais e proibido o comércio de mercadorias com a Europa.",
            "A marinha britânica havia imposto um bloqueio naval que impedia a comunicação marítima entre os portos andinos.",
            "Os presidentes dos estados federados haviam decidido voluntariamente entregar suas terras aos governantes do México."
        ],
        "B",
        "- **Etapa 1:** Analisar a experiência da República da Grã-Colômbia sob a presidência de Simón Bolívar.\n- **Etapa 2:** Notar as forças centrífugas: desconfiança mútua entre elites de Caracas, Bogotá e Quito, atrito entre centralistas e federalistas.\n- **Etapa 3:** Concluir que a fragmentação da Grã-Colômbia em 1830 selou em definitivo o fracasso do sonho integracionista bolivariano."
    ),
    # q57 - Gab E
    (
        "EM13CHS605",
        "Em seu clássico estudo Da Democracia na América (1835), Alexis de Tocqueville identificou que o segredo da estabilidade da república nos Estados Unidos assentava-se na:",
        [
            "Manutenção de um exército permanente gigantesco comandado por generais de ascendência nobre europeia.",
            "Censura estatal estrita sobre jornais e proibição da criação de associações civis em bairros operários.",
            "Subordinação das leis do Congresso às sentenças proferidas pelos sacerdotes da Igreja Católica tradicional.",
            "Ausência total de desigualdades econômicas entre fazendeiros do Sul e trabalhadores das manufaturas do Norte.",
            "Vitalidade dos costumes cívicos, ampla descentralização municipal e proliferação voluntária de associações civis livres.",
            "Cobrança obrigatória de tributos em barras de ouro para impedir o endividamento de bancos provinciais."
        ][:5],
        "E",
        "- **Etapa 1:** Relembrar as análises seminais de Alexis de Tocqueville sobre a sociedade norte-americana na década de 1830.\n- **Etapa 2:** Perceber que a democracia funcionava não apenas pelas leis escritas da Filadélfia, mas pela prática cotidiana do associativismo comunal.\n- **Etapa 3:** Concluir que a descentralização do poder e o envolvimento direto dos cidadãos em assembleias locais serviam de escola prática da liberdade."
    ),
    # q58 - Gab D
    (
        "EM13CHS501",
        "Ao examinar a política de 'remoção indígena' nos Estados Unidos (como a Trilha das Lágrimas sob a presidência de Andrew Jackson na década de 1830), conclui-se que:",
        [
            "O governo federal concedeu cidadania política e direito de voto a todos os chefes indígenas que soubessem ler em inglês.",
            "As nações indígenas foram integradas pacificamente às cidades industriais da Nova Inglaterra com salários de operários.",
            "A Suprema Corte dos Estados Unidos ordenou o desarmamento de todos os colonos brancos que avançassem para o oeste.",
            "A expansão da república liberal de homens brancos sustentou-se na expropriação violenta, deslocamento forçado e morte de nações originárias.",
            "Os estados do Sul doaram metade de suas terras cultivadas com algodão para preservar as florestas das tribos nativas."
        ],
        "D",
        "- **Etapa 1:** Analisar o avanço da fronteira para o Oeste e a Lei de Remoção Indígena (*Indian Removal Act*, 1830).\n- **Etapa 2:** Lembrar a marcha forçada dos Cherokee e outros povos rumo ao oeste do rio Mississippi (Trilha das Lágrimas).\n- **Etapa 3:** Reconhecer que a cidadania republicana norte-americana foi forjada sobre a negação da soberania e dos direitos humanos dos povos originários."
    ),
    # q59 - Gab A
    (
        "EM13CHS102",
        "A comparação entre os rumos pós-coloniais da América Portuguesa (Brasil) e da América Espanhola evidencia que a grande divergência política consistiu em:",
        [
            "O Brasil preservou a unidade territorial sob uma monarquia imperial escravista, enquanto a América Espanhola fragmentou-se em repúblicas.",
            "O Brasil adotou imediatamente o comunismo agrário, ao passo que os países andinos mantiveram o absolutismo feudal de direito divino.",
            "A América Espanhola criou uma federação única continental, enquanto o Brasil se dividiu em dezesseis pequenos países isolados.",
            "O governo brasileiro aboliu a escravidão em 1822, enquanto as repúblicas vizinhas mantiveram o cativeiro de negros até o século XX.",
            "As duas regiões foram recolonizadas pela Espanha e por Portugal com a ajuda militar de tropas enviadas pela Santa Aliança."
        ],
        "A",
        "- **Etapa 1:** Confrontar os dois caminhos históricos da descolonização na América do Sul no início do século XIX.\n- **Etapa 2:** Observar a conservação da dinastia de Bragança e da integridade territorial no Brasil versus a pulverização republicana hispano-americana.\n- **Etapa 3:** Concluir que a manutenção da corte no Rio e a centralização monárquica evitaram a fragmentação e o caudilhismo no caso brasileiro."
    ),
    # q60 - Gab C
    (
        "EM13CHS603",
        "Ao fazer o balanço histórico da invenção da república no continente americano, pode-se concluir que os novos regimes constitucionais caracterizaram-se por:",
        [
            "Instaurar de imediato a plena igualdade socioeconômica e extinguir qualquer forma de discriminação étnico-racial.",
            "Copiar sem alterações os modelos governamentais das teocracias sacerdotais que dominavam o Antigo Oriente Próximo.",
            "Inaugurar o constitucionalismo moderno e a soberania popular representativa, porém limitados por hierarquias de classe e exclusão racial.",
            "Subordinar a administração de suas cidades aos decretos editados pelos imperadores que governavam o continente asiático.",
            "Proibir o comércio marítimo com o continente europeu para preservar a pureza de suas instituições democráticas nativas."
        ],
        "C",
        "- **Etapa 1:** Sintetizar os legados contraditórios da Era Revolucionária e das independências nas Américas.\n- **Etapa 2:** Reconhecer o avanço histórico: repúblicas constitucionais escritas, separação de poderes e princípio republicano impessoal.\n- **Etapa 3:** Assinalar os limites concretos: persistência de estruturas coloniais, escravidão, exclusão indígena/feminina e dominação oligárquica."
    )
]

def montar_documento():
    cabecalho = f"""---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Invenção da República no Continente Americano: A Independência das Treze Colônias Britânicas (Fim da Negligência Salutar, Leis Intoleráveis, Declaração de Independência de 1776 de Thomas Jefferson) e a Constituição dos Estados Unidos de 1787: Princípios Federalistas (O Federalista), Divisão de Poderes, Equilíbrio Institucional (Checks and Balances), Emendas da Bill of Rights e a Profunda Contradição Histórica da Manutenção da Escravidão Negra (Compromisso dos Três Quintos) e Expropriação Indígena; O Contraste Radical com a Revolução Haitiana (1791-1804, Toussaint Louverture e o medo do 'Haitianismo' nas elites americanas); As Independências na América Espanhola: Crise da Monarquia Bourbônica (Invasão Napoleônica de 1808), Cabildos, Conflito entre Chapetones e a Liderança dos Criollos, As Ideias de Simón Bolívar (Carta da Jamaica, Congresso do Panamá e o fracasso do Pan-Americanismo) e José de San Martín; A Fragmentação Territorial dos Vice-Reinos e o Fenômeno do Caudilhismo: Mandonismo Local, Lideranças Carismáticas Rurais Armadas, Clientelismo, Exclusão Indígena/Mestiça e Fragilidade Institucional."
ebook_fonte: "em-his-c05-modelos-republicanos-americas-eua-hispano-america.md"
habilidades: "EM13CHS102, EM13CHS204, EM13CHS602, EM13CHS603, H6, H11, H12, H21"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios — Modelos Republicanos nas Américas: Federalismo nos EUA e Caudilhismo na América Hispânica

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

- BETHELL, Leslie (Org.). *História da América Latina: Da Independência a 1870*. São Paulo: Edusp; Brasília: Fundação Alexandre de Gusmão, 2001. v. 3.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.
- HAMILTON, Alexander; MADISON, James; JAY, John. *O Federalista*. Tradução de Viriato Soromenho-Marques e João C. S. Duarte. Belo Horizonte: Editora Líder, 2003.
- JAMES, C. L. R. *Os Jacobinos Negros: Toussaint L'Ouverture e a Revolução de São Domingos*. Tradução de Afonso Teixeira Filho. São Paulo: Boitempo, 2010.
- KARNAL, Leandro et al. *História dos Estados Unidos: Das Origens ao Século XXI*. São Paulo: Contexto, 2007.
- LYNCH, John. *As Revoluções Hispano-Americanas: 1808-1826*. Tradução de Luís Carlos Borges. Lisboa: Editorial Estampa, 1991.
- PRADO, Maria Ligia Coelho. *A Formação das Nações Latino-Americanas*. 2. ed. São Paulo: Atual; Campinas: Editora da Unicamp, 1986.
""")
    
    return "\n".join(corpo)

def testar_e_validar():
    conteudo = montar_documento()
    
    # 1. Checagem R$
    assert "R$" not in conteudo, "Símbolo R$ encontrado!"
    
    # 2. Gabaritos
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
    
    # 3. Pedantismo / Concursês
    padroes_pedantes_universais = [
        r"\bsupracitad[oa]s?\b", r"\boutrossim\b", r"\bdestarte\b", r"\bprecípu[oa]s?\b",
        r"\bconsubstancia\w*\b", r"\bdepreende-se\b", r"\binfere-se\s+que\s+a\s+assertiva\b",
        r"\bassertiva\b", r"\bmormente\b", r"\bno\s+tocante\s+a\b", r"\batinente\w*\b",
        r"\bconcernente\w*\b", r"\bdirimir\b", r"\benseja\w*\b", r"\bauferir\b",
        r"\bprescind\w*\b", r"\bimprescind\w*\b", r"\binexor\w*\b", r"\bidiossincra\w*\b",
        r"\banátema\b", r"\bprerrogativa\w*\b", r"\bcorrobor\w*\b", r"\bintrínsec[oa]s?\b",
        r"\bextrínsec[oa]s?\b", r"\bdicotomi\w*\b", r"\bsubjacente\w*\b", r"\befêmer[oa]s?\b",
        r"\bmitigar\b", r"\bfomentar\b", r"\bhegemônic\w*\b", r"\bepistemológic\w*\b",
        r"\bontológic\w*\b", r"\baxiológic\w*\b", r"\bteleológic\w*\b", r"\bhermenêutic\w*\b",
        r"\bpropedêutic\w*\b", r"\bvernáculo\b", r"\bqui-la\b", r"\bfi-lo\b", r"\bfizerdes\b",
        r"\baqueloutro\w*\b"
    ]
    corpo_lower = conteudo.lower()
    for pat in padroes_pedantes_universais:
        m_ped = re.search(pat, corpo_lower)
        if m_ped:
            raise SystemExit(f"ERRO: Palavra pedante detectada: '{m_ped.group(0)}'")
            
    # 4. Grava rascunho temporário
    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho gravado em: {arquivo_temporario}")
    
    # 5. Executa validador_educamob.py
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
        
    print(f"Sucesso absoluto! Capítulo 05 validado e salvo com Exit Code 0.")

if __name__ == "__main__":
    testar_e_validar()

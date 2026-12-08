# -*- coding: utf-8 -*-
"""
Script de construção e validação da lista de exercícios:
Capítulo 13 - O Trabalho Compulsório no Mundo Clássico: O Modo de Produção Escravista Greco-Romano
História - Ensino Médio - Volume Único - Eixo II: Trabalho, Modos de Produção e Relações de Classe
60 Questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Gabaritos: 12 A, 12 B, 12 C, 12 D, 12 E (Streak max 1)
Destino: content/medio/volume-unico/historia/eixo-2-trabalho-producao/cap-13-trabalho-compulsorio-mundo-classico-escravismo/ebooks/em-his-c13-trabalho-compulsorio-mundo-classico-escravismo-exercicios.md
"""

import os
import sys
import subprocess
from collections import Counter

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-13-trabalho-compulsorio-mundo-classico-escravismo\ebooks\em-his-c13-trabalho-compulsorio-mundo-classico-escravismo-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c13.md")

slug_objeto = "trabalho-compulsorio-mundo-classico-escravismo-greco-romano"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS104",
        "Na cultura cívica e política da Grécia Antiga, em especial na cidade de Atenas, a concepção predominante sobre o trabalho manual caracterizava-se pela:",
        [
            "Exaltação das atividades fabris como a mais nobre vocação cívica dos cidadãos que participavam da assembleia popular.",
            "Obrigatoriedade de que todos os filósofos e legisladores atenienses exercessem funções de carpintaria e marcenaria pública.",
            "Proibição do comércio marítimo com portos vizinhos para assegurar que apenas mercadorias agrícolas circulassem na pólis.",
            "Determinação de que magistrados públicos fossem escolhidos exclusivamente entre mestres de fundição e trabalhadores da terra.",
            "Desvalorização do trabalho braçal, considerado inferior e embrutecedor em oposição ao tempo livre dedicado à reflexão e à política."
        ],
        "E",
        "Os cidadãos gregos consideravam o trabalho braçal como atividade vil que roubava o tempo necessário ao exercício da cidadania e da reflexão filosófica."
    ),
    # q02 - Gab A
    (
        "EM13CHS401",
        "Na obra 'A Política', o filósofo grego Aristóteles elaborou uma justificação teórica para a escravidão antiga ao sustentar que:",
        [
            "Alguns seres humanos são escravos por natureza, desprovidos de capacidade plena de deliberação racional e vocacionados à obediência.",
            "A escravidão era uma invenção ilegal imposta por invasores persas contra a vontade expressa dos deuses do Olimpo grego.",
            "Todos os homens nascem dotados de direitos naturais inalienáveis à igualdade civil e à posse coletiva das propriedades de terra.",
            "A mão de obra cativa deveria ser abolida em toda a Hélade para estimular a invenção de máquinas automáticas de tecelagem a vapor.",
            "O cativeiro só poderia ser aceito em tempos de guerra declarada entre cidades que disputassem santuários religiosos sagrados."
        ],
        "A",
        "Aristóteles formulou a teoria do escravo por natureza, defendendo que a hierarquia de mando e submissão espelhava a ordem natural do cosmos."
    ),
    # q03 - Gab B
    (
        "EM13CHS104",
        "Ao descrever os recursos necessários à produção agrícola nos grandes latifúndios romanos, o escritor Varrão classificou os escravizados como:",
        [
            "Companheiros fraternos dotados de soberania moral e espiritual idêntica à dos generais da guarda pretoriana.",
            "'Instrumentum vocale' (ferramentas dotadas de voz), situados entre os instrumentos mudos (arados) e os semivocais (bois e animais de carga).",
            "Trabalhadores assalariados contratados por meio de acordos sindicais celebrados anualmente perante magistrados municipais.",
            "Sacerdotes consagrados aos templos campestres de Júpiter encarregados de profetizar a chegada das estações chuvosas.",
            "Soldados reservistas da marinha romana que cultivavam lavouras para pagar impostos devidos ao senado da república."
        ],
        "B",
        "A famosa definição de Varrão reduzia o ser humano escravizado a uma categoria puramente instrumental de equipamento produtivo falante."
    ),
    # q04 - Gab C
    (
        "EM13CHS402",
        "Durante o período republicano romano, em especial a partir do século II a.C., a principal fonte de abastecimento de mão de obra escrava decorreu:",
        [
            "De contratos voluntários assinados por imigrantes germânicos interessados em aprender técnicas de cultivo de trigo e vinhedos.",
            "Da compra regular de prisioneiros em feiras comerciais organizadas no litoral da América do Norte por mercadores fenícios.",
            "Das guerras contínuas de conquista e expansão militar pelo Mediterrâneo, que transformaram povos derrotados em cativos em massa.",
            "Da adoção generalizada da escravização voluntária como punição judicial para cidadãos que recusassem cumprir o serviço militar.",
            "De doações diplomáticas concedidas por imperadores da dinastia Han da China aos cônsules e senadores de Roma."
        ],
        "C",
        "O expansionismo militar romano (Guerras Púnicas, conquistas da Macedônia e Ásia Menor) gerou um fluxo gigantesco de milhões de prisioneiros de guerra."
    ),
    # q05 - Gab D
    (
        "EM13CHS401",
        "As reformas promovidas pelo legislador Sólon em Atenas, no ano de 594 a.C., marcaram a história social da pólis grega ao estabelecerem:",
        [
            "A obrigação de que todos os cidadãos atenienses fossem reduzidos à condição de escravos caso não quitassem tributos municipais.",
            "A concessão de terras públicas gratuitas a prisioneiros de guerra trazidos da região do mar Negro e da costa líbia.",
            "O fechamento dos tribunais populares para impedir que camponeses pobres apresentassem queixas formais contra proprietários de terra.",
            "A abolição da escravidão por dívidas entre cidadãos atenienses (a *seisachtheia*), libertando os homens livres do risco de cativeiro interno.",
            "A transferência do comando do exército da cidade para generais contratados em colônias fenícias do oeste mediterrânico."
        ],
        "D",
        "Ao proibir a hipoteca do próprio corpo por dívidas, Sólon protegeu o campesinato ateniense e delimitou a escravidão a populações não cidadãs."
    ),
    # q06 - Gab E
    (
        "EM13CHS401",
        "Em Roma, a superação da escravidão por dívidas (*nexum*) deu-se no contexto das lutas da plebe com a promulgação da:",
        [
            "Lei Canuleia, que proibiu o casamento civil entre patrícios e plebeus para preservar a linhagem pura das famílias aristocráticas.",
            "Lei das Doze Tábuas, que determinou que devedores inadimplentes fossem executados em praça pública pelos cônsules militares.",
            "Lei Frumentária, que autorizou o confisco de propriedades camponesas para financiar o fornecimento gratuito de carne de porco.",
            "Lei Hortênsia, que retirou a eficácia das decisões tomadas pelos plebiscitos da plebe perante o senado romano.",
            "Lei Poetélia Papíria (326 a.C.), que estabeleceu que os bens materiais do devedor, e não seu corpo pessoal, responderiam pelo pagamento de dívidas."
        ],
        "E",
        "A Lei Poetélia Papíria libertou os plebeus romanos da servidão corporal por dívidas, consolidando a escravidão externa como base da mão de obra."
    ),
    # q07 - Gab A
    (
        "EM13CHS104",
        "A exploração da mão de obra escrava nas minas antigas (como as minas de prata de Láurion na Grécia e as jazidas hispânicas romanas) destacou-se por:",
        [
            "Condições de trabalho extremamente brutais e insalubres em galerias subterrâneas asfixiantes, com altíssima mortalidade dos cativos.",
            "A concessão de férias anuais remuneradas e pagamento de soldos em moedas de ouro certificadas pelos magistrados da cidade.",
            "A exigência de que os trabalhadores das minas fossem cidadãos nobres que tivessem exercido mandatos de senadores na capital.",
            "O uso exclusivo de ferramentas construídas em bronze com proibição do emprego de picaretas de ferro em leitos rochosos.",
            "A distribuição igualitária de todo o minério extraído entre os mineiros cativos e as famílias dos comerciantes atenienses."
        ],
        "A",
        "As minas antigas eram verdadeiros infernos subterrâneos onde os escravizados trabalhavam acorrentados e com expectativa de vida baixíssima."
    ),
    # q08 - Gab B
    (
        "EM13CHS402",
        "A 'villa' escravista romana consolidou-se durante o final da República e o Alto Império como um modelo de produção agropecuária centrado na:",
        [
            "Agricultura comunitária familiar sem fins comerciais gerida por conselhos de lavradores aldeões livres e proprietários de pequenas glebas.",
            "Grande propriedade rural voltada à produção especializada de mercadorias (vinho, azeite e cereais) sustentada pelo trabalho escravo massivo.",
            "Criação exclusiva de cavalos de corrida para competições festivas realizadas no Circus Maximus sob supervisão dos tribunos.",
            "Fabricação de ferramentas náuticas e cabos de linho em pequenas oficinas urbanas instaladas nos bairros comerciais de Roma.",
            "Doação permanente de grãos aos generais aposentados com a proibição da venda de alimentos em mercados provinciais."
        ],
        "B",
        "A villa era o coração do latifúndio escravista romano, gerando excedentes comerciais para os mercados urbanos sob supervisão de capatazes."
    ),
    # q09 - Gab C
    (
        "EM13CHS104",
        "Ao contrário dos campos e minas, no ambiente urbano de Roma e Atenas muitos escravizados exerceram atividades especializadas e complexas, atuando como:",
        [
            "Senadores vitalícios com poder de veto irrevogável sobre declarações de guerra e tratados de paz com dinastias persas.",
            "Comandantes de legiões armadas encarregados de fiscalizar o recolhimento de tributos imperiais nas províncias da Gália.",
            "Artesãos qualificados, administradores comerciais, pedagogos, copistas, escribas e médicos de prestígio no cotidiano das elites.",
            "Grandes sacerdotes pontífices autorizados a interpretar o voo das aves sagradas nos rituais oficiais da corte imperial.",
            "Magistrados supremos de tribunais superiores encarregados de destituir cônsules em caso de violação de costumes ancestrais."
        ],
        "C",
        "Nas cidades, cativos educados (muitas vezes de origem grega) trabalhavam como médicos, contadores, professores e administradores domésticos."
    ),
    # q10 - Gab D
    (
        "EM13CHS503",
        "Na sociedade romana antiga, os gladiadores constituíam uma categoria singular de escravizados que:",
        [
            "Ocupavam assentos permanentes nos tribunais de justiça da capital para lavrar certidões de partilha de bens territoriais.",
            "Eram proibidos de portar qualquer tipo de arma cortante ou escudo metálico durante suas apresentações nos anfiteatros públicos.",
            "Assumiam a gestão financeira das reservas monetárias do tesouro público imperial nos períodos de escassez de trigo.",
            "Eram treinados em escolas especializadas para lutar até a morte em arenas públicas, servindo como espetáculo de massa e propaganda de poder.",
            "Recebiam automaticamente a cidadania romana plena e títulos de nobreza patrícia no primeiro dia de treinamento na escola militar."
        ],
        "D",
        "Os gladiadores eram escravizados comprados para morrer no circo, proporcionando à plebe urbana o entretenimento da política do pão e circo."
    ),
    # q11 - Gab E
    (
        "EM13CHS402",
        "A grande revolta de escravizados liderada por Espártaco entre 73 e 71 a.C. teve início quando um grupo de gladiadores rebelou-se:",
        [
            "Na biblioteca pública de Alexandria contra o recolhimento de impostos alfandegários sobre papiros egípcios de navegação.",
            "Em uma mina de carvão mineral situada nas montanhas dos Alpes suíços sob o comando de operários têxteis assalariados.",
            "No palácio imperial de Roma após a morte repentina de um ditador vitalício nomeado pelos sacerdotes do templo de Vesta.",
            "Em navios mercantes gregos ancorados no porto de Pireu durante a celebração dos jogos olímpicos sagrados de verão.",
            "Na escola de gladiadores de Lêntulo Batiato, na cidade de Cápua, reunindo milhares de cativos fugitivos que desafiaram as legiões de Roma."
        ],
        "E",
        "Espártaco liderou a fuga inicial de cerca de 70 gladiadores em Cápua, que logo agregou mais de 70 mil escravizados rurais em marcha pelo sul da Itália."
    ),
    # q12 - Gab A
    (
        "EM13CHS402",
        "A repressão final à Revolta de Espártaco, executada com ferocidade implacável pelas legiões comandadas por Marco Licínio Crasso em 71 a.C., culminou na:",
        [
            "Crucificação de aproximadamente seis mil escravizados rebeldes sobreviventes ao longo de toda a Via Ápia, entre Cápua e Roma.",
            "Libertação pacífica de todos os gladiadores do império e a entrega de fazendas férteis na bacia do rio Danúbio para plantio livre.",
            "Assinatura de um tratado diplomático que concedia aos escravizados a criação de uma república independente na ilha da Sicília.",
            "Nomeação de Espártaco como cônsul honorário da cidade de Nápoles para pacificar as províncias meridionais da península.",
            "Transferência compulsória de todos os senadores de Roma para mosteiros fortificados instalados no norte da África."
        ],
        "A",
        "A crucificação em massa na Via Ápia serviu como cruel demonstração de terror de Estado romano para dissuadir qualquer futura insurreição servil."
    ),
    # q13 - Gab B
    (
        "EM13CHS401",
        "No direito romano, o ato solene de concessão de liberdade ao escravizado por parte de seu senhor era denominado:",
        [
            "Patronato público, concedendo automaticamente títulos de general da guarda ao cativo que participasse de cerimônias de triunfo.",
            "*Manumissio* (manumissão ou alforria), transformando o escravizado em liberto, o qual mantinha deveres de reverência e serviços perante o ex-senhor.",
            "Colonato perpétuo, que obrigava o trabalhador a transferir-se imediatamente para províncias mineradoras do Reno.",
            "Casamento civil por usucapião, que permitia ao escravizado adquirir a herança de famílias patrícias sem pagar impostos.",
            "Iniciação nos mistérios de Elêusis, que garantia ao libertado o perdão judicial absoluto por todos os delitos criminais cometidos."
        ],
        "B",
        "A *manumissio* concedia liberdade e cidadania romana parcial ao liberto, que continuava vinculado a seu antigo proprietário por laços de clientela."
    ),
    # q14 - Gab C
    (
        "EM13CHS104",
        "Nas análises do historiador Moses Finley em 'A Economia Antiga', a sociedade greco-romana é definida como uma 'sociedade escravista genuína' porque:",
        [
            "A escravidão era praticada apenas em cerimônias religiosas esporádicas nos templos dedicados à deusa Atena na Acrópole.",
            "O número de escravizados era insignificante em comparação à multidão de operários industriais assalariados das capitais.",
            "A força de trabalho cativa era estrutural e essencial para a produção de excedentes agrícolas e a reprodução material das elites dominantes.",
            "Os cativos tinham o direito de votar em assembleias populares e vetar a cobrança de tributos sobre mercadorias artesanais.",
            "A economia da época desconhecia o uso de moedas correntes e sustentava-se exclusivamente no comércio de troca de grãos."
        ],
        "C",
        "Finley demonstra que em Atenas e Roma a escravidão não era um detalhe secundário, mas o alicerce econômico que gerava o excedente das elites civis."
    ),
    # q15 - Gab D
    (
        "EM13CHS402",
        "A partir do século II d.C., com a estabilização das fronteiras romanas (a chamada *Pax Romana* implementada pelos imperadores), o sistema escravista enfrentou:",
        [
            "Um aumento descomunal na oferta de cativos trazidos por campanhas militares permanentes ao redor das ilhas britânicas.",
            "A decisão do senado imperial de proibir o uso de cavalos em lavouras de trigo para baratear a produção de azeite e vinagre.",
            "A eliminação voluntária de todos os tributos aduaneiros que incidiam sobre a importação de mercadorias no porto de Óstia.",
            "A retração acentuada na oferta de prisioneiros de guerra, encarecendo o preço dos escravizados e forçando novas formas de exploração do trabalho.",
            "A transferência da capital de Roma para comarcas agrícolas da bacia amazônica por determinação de oráculos religiosos pagãos."
        ],
        "D",
        "Sem novas conquistas territoriais, o fluxo de cativos minguou, elevando seus preços e desarticulando a rentabilidade dos latifúndios tradicionais."
    ),
    # q16 - Gab E
    (
        "EM13CHS401",
        "Diante da crise da escravidão clássica no Baixo Império Romano (séculos III a V d.C.), os grandes proprietários de terras passaram a adotar amplamente o:",
        [
            "Comércio internacional de trabalhadores industriais contratados por meio de agências bancárias instaladas no norte da Europa.",
            "Serviço militar obrigatório para mulheres idosas com remuneração em títulos de crédito resgatáveis nos templos da deusa Vesta.",
            "Modelo de cooperativas comunitárias autogestionárias em que todos os camponeses participavam da divisão igualitária dos lucros agrícolas.",
            "Trabalho assalariado moderno regulamentado por acordos coletivos e convenções trabalhistas chanceladas por sindicatos de classe.",
            "Colonato, sistema no qual camponeses livres e ex-escravizados recebiam parcelas de terra e ficavam juridicamente presos à gleba que cultivavam."
        ],
        "E",
        "O colonato vinculou o colono à terra por laços jurídicos perpétuos e hereditários, constituindo o elo de transição direto para a servidão feudal."
    ),
    # q17 - Gab A
    (
        "EM13CHS401",
        "No âmbito do Direito Romano, a condição social e jurídica do escravizado definia-o formalmente como uma 'res' (coisa patrimonial), o que implicava que:",
        [
            "O senhor detinha o poder de comprar, vender, doar, alugar ou punir corporalmente o cativo, que não possuía personalidade jurídica própria.",
            "O escravo tinha autorização para processar judicialmente seu proprietário perante a assembleia das centúrias por danos morais.",
            "A propriedade do cativo era compartilhada obrigatoriamente com a congregação dos sacerdotes do templo de Júpiter Capitolino.",
            "O casamento celebrado entre dois indivíduos cativos gozava de plena validade jurídica perante os magistrados da comarca urbana.",
            "O trabalhador escravizado podia herdar títulos nobiliárquicos de cavaleiro caso prestasse juramento de fidelidade ao cônsul civil."
        ],
        "A",
        "O escravo no direito romano era objeto de direito, não sujeito: era uma mercadoria passível de venda, penhora, herança e castigo pelo dominus."
    ),
    # q18 - Gab B
    (
        "EM13CHS402",
        "As Guerras Servis que abalaram a ilha da Sicília no século II a.C. (como a revolta liderada por Euno entre 135 e 132 a.C.) tiveram como causa primária:",
        [
            "O cancelamento de contratos de seguro marítimo para frotas de navegação que transportavam vinho italiano para a Grécia.",
            "A concentração desmedida de milhares de escravizados em grandes fazendas sicilianas submetidos a condições degradantes de fome e tortura.",
            "A exigência das autoridades romanas de que os escravizados sicilianos falassem latim clássico em templos de cultos domésticos.",
            "A proibição do consumo de pão de trigo pelos trabalhadores rurais durante os meses de colheita nas bacias fluviais do interior.",
            "O fechamento das oficinas de escultura em mármore por ordem direta dos sacerdotes encarregados das cerimônias dos jogos fúnebres."
        ],
        "B",
        "A Sicília tornou-se um barril de pólvora devido à extrema crueldade dos senhores de terras que deixavam cativos descalços e famintos nos campos."
    ),
    # q19 - Gab C
    (
        "EM13CHS104",
        "Ao comparar a escravidão por dívidas com a escravidão decorrente de guerras de conquista no Mediterrâneo antigo, constata-se que a primeira:",
        [
            "Era praticada exclusivamente contra cidadãos de reinos germânicos que visitavam os portos de comércio aduaneiro do mar Tirreno.",
            "Garantia ao endividado o recebimento de uma pensão anual em dinheiro paga pelos cofres do tesouro público da cidade de Roma.",
            "Atingia cidadãos da própria pólis que perdiam a liberdade temporária ou definitiva em benefício de credores patrícios ou nobres compatriotas.",
            "Exigia que o devedor insolvente passasse a residir permanentemente em embarcações de guerra de defesa de canais marítimos.",
            "Proibia o credor de exigir a prestação de trabalhos agrícolas em lavouras de uva, oliveira ou cereais da planície litorânea."
        ],
        "C",
        "A escravidão por dívidas ocorria internamente entre membros da mesma comunidade política, gerando perigosas fissuras cívicas que quase destruíram Atenas e Roma."
    ),
    # q20 - Gab D
    (
        "EM13CHS401",
        "A fixação hereditária dos colonos à terra por meio de decretos dos imperadores Diocleciano e Constantino (século IV d.C.) visava fundamentalmente:",
        [
            "Estimular a migração espontânea de milhões de artesãos urbanos para as cidades fabris do litoral norte-africano.",
            "Assegurar a realização de eleições anuais diretas para conselheiros municipais de pequenas aldeias das fronteiras renanas.",
            "Permitir que os trabalhadores do campo negociassem livremente o preço de venda de suas colheitas em bolsas internacionais de cereais.",
            "Garantir a arrecadação estável de impostos agrários e a produção contínua de alimentos para sustentar o exército e o aparato burocrático imperial.",
            "Abolir a autoridade judiciária dos grandes latifundiários e transferir a guarda das propriedades rurais para bispos cristãos."
        ],
        "D",
        "Prender o colono e seus filhos à terra garantia ao Estado decadente que os campos continuassem cultivados e gerando tributos indispensáveis."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS401",
        "A contradição histórica mais marcante do modelo político de Atenas no século V a.C. (o apogeu da democracia ateniense) residia no fato de que:",
        [
            "A participação nas votações populares era aberta a todos os habitantes, incluindo mulheres, estrangeiros e escravizados.",
            "A assembleia dos cidadãos (a Eclésia) era proibida de tomar decisões sobre guerra, paz e administração dos recursos públicos.",
            "Os cidadãos mais abastados eram obrigados a doar todas as suas ferramentas de ferro para a guarda de fronteira da Liga de Delos.",
            "As decisões políticas dependiam da homologação prévia emitida pelo rei absolutista de Esparta por meio de emissários diplomáticos.",
            "A democracia direta e o exercício pleno da cidadania para uma minoria de homens livres sustentavam-se na exclusão e na exploração do trabalho escravo."
        ],
        "E",
        "A liberdade democrática ateniense era um privilégio reservado a homens adultos livres, tornado possível porque escravizados garantiam a produção diária."
    ),
    # q22 - Gab A
    (
        "EM13CHS402",
        "O influxo massivo de centenas de milhares de escravizados em Roma após as vitórias nas Guerras Púnicas gerou um grave impacto social sobre a plebe ao:",
        [
            "Arruinar o campesinato livre tradicional, que não podia competir com o custo ínfimo do latifúndio escravista, provocando o êxodo rural para Roma.",
            "Permitir que todos os camponeses comprassem fazendas de oliveiras em praças comerciais da Sicília com empréstimos bancários estatais.",
            "Determinar o alistamento voluntário de todos os patrícios no trabalho manual diário de colheita de videiras nas encostas dos Apeninos.",
            "Extinguir a produção de cereais e vinho na península itálica para importar todos os alimentos de entrepostos fluviais do rio Níger.",
            "Obrigar os senadores a abandonarem seus mandatos legislativos para assumir a gestão direta de oficinas de tecelagem de linho."
        ],
        "A",
        "Os camponeses plebeus, obrigados a lutar nas legiões, voltavam e encontravam suas terras engolidas por latifúndios operados por escravos capturados."
    ),
    # q23 - Gab B
    (
        "EM13CHS401",
        "As tentativas de reforma agrária lideradas pelos tribunos da plebe Tibério e Caio Graco (133–121 a.C.) buscavam responder à crise romana através da:",
        [
            "Proibição do uso de armas de ferro pelas legiões em campanhas militares realizadas fora do território da península itálica.",
            "Limitação da extensão das terras públicas ocupadas pela aristocracia patrícia e distribuição de pequenos lotes aos plebeus empobrecidos.",
            "Subordinação dos generais de exército à autoridade religiosa de profetas sagrados consagrados nos santuários de Olímpia.",
            "Transformação compulsória de todos os artesãos urbanos de Roma em escravizados perpétuos a serviço da guarda municipal.",
            "Criação de um imposto sobre a renda cobrado exclusivamente de famílias plebeias que residissem em bairros comerciais do litoral."
        ],
        "B",
        "Os irmãos Graco tentaram recriar o campesinato livre por meio da partilha do ager publicus, mas foram brutalmente assassinados pela oligarquia senatorial."
    ),
    # q24 - Gab C
    (
        "EM13CHS104",
        "Na sociologia comparativa de Max Weber sobre as economias antigas, o modo de produção escravista greco-romano caracterizava-se por limites estruturais porque:",
        [
            "A mão de obra cativa recebia remuneração superior à dos engenheiros fabris de companhias de eletricidade da modernidade ocidental.",
            "Os escravizados tinham o direito de adquirir ações nominativas de bancos de investimento instalados na capital da república.",
            "A dependência do trabalho compulsório desincentivava inovações tecnológicas e mantinha a produtividade do trabalho presa a patamares extensivos.",
            "A legislação romana exigia que todos os instrumentos de lavoura fossem fabricados exclusivamente com ossos e dentes de animais marinhos.",
            "Os proprietários de escravos eram proibidos de comercializar o excedente de suas colheitas fora dos limites municipais de sua cidade."
        ],
        "C",
        "Weber demonstrou que a facilidade de explorar trabalho cativo barato inibiu a mecanização e o desenvolvimento tecnológico no mundo greco-romano."
    ),
    # q25 - Gab D
    (
        "EM13CHS402",
        "Além das grandes insurreições armadas como as revoltas sicilianas e a de Espártaco, a resistência escrava no cotidiano do mundo antigo manifestava-se através de:",
        [
            "Petições cívicas apresentadas por advogados defensores perante comissões permanentes do tribunal das centúrias em Roma.",
            "Greves gerais por tempo indeterminado convocadas por confederações sindicais de operários do setor de mineração subterrânea.",
            "Candidaturas eleitorais de escravizados para os cargos de pretores e tribunos com apoio formal dos sacerdotes do templo de Diana.",
            "Fugas individuais e coletivas, quebra intencional de ferramentas de trabalho, simulação de enfermidades e suicídio como recusa ao cativeiro.",
            "Recusa em pagar tributos alfandegários devidos à administração portuária municipal em comarcas marítimas do Adriático."
        ],
        "D",
        "A resistência diária invisível (micro-resistência) era a mais frequente forma de contestação: corpo mole, sabotagem, quebra de arados e fugas constantes."
    ),
    # q26 - Gab E
    (
        "EM13CHS104",
        "Na reflexão de Hannah Arendt em 'A Condição Humana', a escravidão no mundo clássico cumpria a função filosófica e social de:",
        [
            "Garantir a salvação espiritual dos cativos através de votos de castidade e clausura perpétua em santuários de divindades marinhas.",
            "Permitir que os imperadores romanos acumulassem montanhas de joias e tecidos preciosos nos cofres dos templos da deusa Minerva.",
            "Proibir o avanço da alfabetização e da leitura de tragédias e comédias cívicas entre as classes proprietárias de oficinas urbanas.",
            "Incentivar o comércio internacional de escravizados para enriquecer as guildas de marinheiros do mar Báltico e do mar do Norte.",
            "Liberar os homens livres das amarras da necessidade biológica e do esforço vital diário (*labor*), permitindo-lhes agir livremente na esfera pública (*ação*)."
        ],
        "E",
        "Para Arendt, os gregos submeteram os escravizados ao reino da necessidade animal para que os homens livres pudessem viver na esfera política da liberdade."
    ),
    # q27 - Gab A
    (
        "EM13CHS401",
        "Durante o Império Romano, em especial a partir da dinastia dos imperadores Júlio-Cláudios (como sob Tibério e Cláudio), o papel dos libertos destacou-se ao:",
        [
            "Assumirem postos de altíssima confiança na administração do palácio imperial, gerenciando a burocracia de finanças, correspondência e arquivos estatais.",
            "Liderarem rebeliões armadas camponesas para transferir a capital imperial para as margens do rio Tâmisa nas ilhas britânicas.",
            "Exigirem que todos os senadores de linhagem patrícia fossem banidos do território peninsular e enviados para mosteiros de clausura.",
            "Proibirem a cunhagem de moedas de prata e ouro no território do império para instituir o comércio fundamentado exclusivamente no sal marinho.",
            "Comandarem as frotas de navios de guerra de patrulha do Mediterrâneo ocidental como cônsules vitalícios nomeados pelo senado."
        ],
        "A",
        "Os imperadores confiavam a libertos particulares (como Palas e Narciso) a gestão da burocracia do império, contornando a aristocracia senatorial rival."
    ),
    # q28 - Gab B
    (
        "EM13CHS401",
        "Apesar da expressiva ascensão patrimonial que alguns libertos conseguiram acumular em Roma (como retratado na literatura clássica na figura do rico Trimalquião), eles:",
        [
            "Podiam ocupar de imediato o cargo de imperador ou cônsul supremo da república sem necessidade de aprovação senatorial.",
            "Carregavam um estigma social indelével de sua antiga condição servil, permanecendo impedidos de ingressar na ordem senatorial romana.",
            "Eram obrigados a viver descalços e portar correntes de ferro em suas pernas durante solenidades públicas municipais.",
            "Perdiam todo o seu patrimônio financeiro em favor da corte imperial caso não deixassem herdeiros masculinos de sangue patrício.",
            "Tinham suas propriedades rurais confiscadas compulsoriamente a cada cinco anos para custear festividades de gladiadores na capital."
        ],
        "B",
        "O enriquecimento material não apagava a mancha social do cativeiro: os libertos eram alvo do escárnio das elites aristocráticas conservadoras."
    ),
    # q29 - Gab C
    (
        "EM13CHS402",
        "A ilha de Delos, no mar Egeu, converteu-se no século II a.C. em um dos mais emblemáticos centros da economia escravista antiga porque:",
        [
            "Abrigava a maior oficina metalúrgica de fundição de armas de cerco e catapultas pesadas para os exércitos imperiais do Oriente.",
            "Servia como santuário sagrado onde qualquer escravizado em fuga recebia a liberdade imediata outorgada pelos sacerdotes do templo de Apolo.",
            "Funcionava como o maior porto franco e empório do comércio transmediterrânico de cativos, transacionando milhares de seres humanos por dia.",
            "Era a sede central do conselho internacional de filósofos estóicos que redigiam manifestos contrários ao trabalho compulsório em minas.",
            "Proibia o ingresso de embarcações comerciais romanas para favorecer o comércio exclusivo de comerciantes fenícios e cartagineses."
        ],
        "C",
        "Após 166 a.C., Roma transformou Delos em porto livre de impostos, transformando a ilha sagrada em um mega-mercado de tráfico de escravizados no Egeu."
    ),
    # q30 - Gab D
    (
        "EM13CHS402",
        "A historiografia moderna sobre a Revolta de Espártaco (como demonstrado por historiadores como Moses Finley e Paul Veyne) esclarece que o movimento:",
        [
            "Possuía um projeto revolucionário articulado voltado a abolir de vez a instituição da escravidão em todas as províncias do mundo romano.",
            "Defendia a imediata entrega do poder executivo a conselhos de fábrica organizados pelos operários das corporações marítimas de Nápoles.",
            "Objetivava substituir a religião pagã tradicional do panteão olímpico pelo culto a divindades solares provenientes da Ásia Central.",
            "Não visava abolir a escravidão como sistema social, buscando primordialmente a liberdade dos próprios rebeldes e o retorno às suas terras de origem.",
            "Pretendia transformar os gladiadores em senadores patrícios para administrar o recolhimento de impostos na província da Macedônia."
        ],
        "D",
        "Espártaco não era um abolicionista moderno: os rebeldes lutavam por sua própria libertação e sobrevivência, buscando atravessar os Alpes rumo à Trácia e Gália."
    ),
    # q31 - Gab E
    (
        "EM13CHS402",
        "O avanço das invasões e migrações dos povos germânicos a partir do século III d.C. desferiu um golpe terminal no modo de produção escravista romano ao:",
        [
            "Obrigar todos os senadores de Roma a matricularem seus filhos em academias militares de cavalaria situadas às margens do rio Vístula.",
            "Garantir a liberdade civil e política de todos os prisioneiros das minas hispânicas por meio de decretos lavrados por sacerdotes godos.",
            "Estimular a industrialização pesada das metrópoles litorâneas através da importação de teares hidráulicos de ferro fundido.",
            "Determinar o encerramento do comércio agrícola nas aldeias da bacia do Ródano em virtude de tratados de navegação com a Escandinávia.",
            "Desestruturar as rotas comerciais marítimas, isolar as grandes propriedades rurais e acelerar a ruralização e a dependência do colonato."
        ],
        "E",
        "Com as invasões e a quebra das comunicações imperiais, a economia urbana e mercantil ruiu, impondo uma autarquia agrária baseada em colonos presos à terra."
    ),
    # q32 - Gab A
    (
        "EM13CHS104",
        "O historiador e helenista Jean-Pierre Vernant, ao estudar o pensamento grego clássico sobre o trabalho, aponta que o artesão livre era visto com reservas porque:",
        [
            "Sua atividade dependia do dinheiro e da demanda de clientes para subsistir, o que o privava da autossuficiência e da autonomia plena do cidadão.",
            "Os artesãos recusavam-se terminantemente a combater como soldados hoplitas nas fileiras da infantaria cívica das cidades gregas.",
            "As oficinas mecânicas e cerâmicas eram proibidas de funcionar no perímetro urbano de Atenas por determinação dos sacerdotes do templo de Zeus.",
            "A confecção de objetos manuais exigia o domínio de fórmulas matemáticas complexas que os filósofos da Academia consideravam heréticas.",
            "A renda auferida com a venda de tecidos e sapatos superava em dez vezes os rendimentos dos grandes proprietários de terras da Ática."
        ],
        "A",
        "Para Vernant, o artesão dependia da necessidade material de outrem, não desfrutando da autarquia (*autárkeia*) moral considerada indispensável ao cidadão livre."
    ),
    # q33 - Gab B
    (
        "EM13CHS401",
        "A legislação imperial tardia de Diocleciano e Constantino reforçou a subordinação dos colonos à terra ao determinar que:",
        [
            "Os filhos dos colonos tinham o direito de migrar livremente para as cidades e concorrer a cargos de magistrados nos tribunais civis.",
            "O colono que abandonasse a propriedade fosse capturado e devolvido à terra como escravo fugitivo, consolidando o vínculo perpétuo da linhagem à gleba.",
            "A produção de alimentos das vilas fosse entregue exclusivamente a caravanas mercantes de nações sediadas na costa oriental da África.",
            "Os grandes proprietários de terras fossem proibidos de cobrar tributos ou rendas em espécie sobre a safra de cereais colhida pelos colonos.",
            "Todos os colonos recebessem do imperador títulos imobiliários de propriedade privada das glebas que cultivavam nas províncias da Gália."
        ],
        "B",
        "A legislação amarrou o colono à terra: fugir da propriedade tornou-se crime, equiparando juridicamente o colono a uma quase-propriedade do solo."
    ),
    # q34 - Gab C
    (
        "EM13CHS401",
        "A prática da alforria por testamento (*manumissio testamentaria*) em Roma funcionava como um eficaz dispositivo de dominação senhorial porque:",
        [
            "Obrigava o herdeiro legítimo do falecido a viver como escravo na propriedade de famílias plebeias por três anos consecutivos.",
            "Proibia que os libertos testamentários continuassem exercendo ofícios artesanais ou comerciais nas capitais das províncias ocidentais.",
            "Estimulava a obediência e a docilidade dos cativos ao longo da vida com a promessa da liberdade concedida apenas após a morte do senhor.",
            "Exigia que todos os escravizados alforriados por testamento participassem compulsoriamente de sacrifícios humanos nos templos da deusa Diana.",
            "Cancelava as dívidas fiscais dos grandes latifundiários perante o senado romano no valor equivalente ao número de alforrias declaradas."
        ],
        "C",
        "A promessa de alforria no testamento funcionava como um poderoso mecanismo de controle preventivo, incentivando a lealdade e a submissão vitalícia do cativo."
    ),
    # q35 - Gab D
    (
        "EM13CHS104",
        "A exploração das ricas minas de prata de Láurion pelo Estado ateniense no início do século V a.C. desempenhou papel militar ao viabilizar:",
        [
            "A compra de cem mil cavalos de guerra de tribos citas para combater as legiões de cavaleiros da dinastia macedônica.",
            "A construção da monumental muralha de pedra que isolou a cidade de Atenas de qualquer contato com o porto comercial de Pireu.",
            "A contratação de mercenários fenícios armados com canhões de pólvora para expulsar os soldados espartanos da planície da Ática.",
            "O financiamento da construção da grande frota de duzentos trirremes proposta por Temístocles, decisiva para derrotar a invasão persa em Salamina.",
            "A doação de escudos e capacetes de ouro maciço para todos os escravizados que aceitassem trabalhar nas minas subterrâneas."
        ],
        "D",
        "A riqueza de prata extraída por milhares de escravizados em Láurion financiou a armada naval ateniense que derrotou os persas na célebre Batalha de Salamina (480 a.C.)."
    ),
    # q36 - Gab E
    (
        "EM13CHS401",
        "Ao confrontar a escravidão moderna no Atlântico (séculos XVI a XIX) com a escravidão antiga greco-romana, destaca-se como diferença fundamental o fato de que na Antiguidade:",
        [
            "Apenas pessoas de pele negra capturadas no sul da África podiam ser juridicamente reduzidas à condição de escravos nos tribunais civis.",
            "Os cativos eram protegidos por leis sindicais internacionais que proibiam qualquer tipo de castigo físico nas dependências das oficinas urbanas.",
            "O trabalho escravo era restrito a tarefas militares navais, sendo proibido seu emprego em campos de trigo e pomares de oliveira da península.",
            "A condição servil era transitória e todos os prisioneiros de guerra recebiam automaticamente a libertação após três meses de cativeiro.",
            "A escravidão não possuía base racial ou fenotípica, atingindo gregos, romanos, asiáticos, gauleses, germânicos e ibéricos indistintamente."
        ],
        "E",
        "A escravidão clássica derivava da guerra, dívida ou pirataria, sem justificativa racial fenotípica: qualquer povo derrotado podia virar escravo de outro."
    ),
    # q37 - Gab A
    (
        "EM13CHS402",
        "Nos manuais agrícolas da Roma antiga (como em Catão e Columela), a figura do 'vilicus' (feitor ou capataz da propriedade rural) revelava que:",
        [
            "Os próprios senhores confiavam a gestão diária dos campos e a disciplina dos demais trabalhadores a um escravo de confiança promovido à supervisão.",
            "Os capatazes eram necessariamente magistrados togados indicados por votação secreta nas assembleias de centúrias da capital.",
            "A administração das fazendas dependia da presença física e diária do proprietário patrício nas lides manuais da lavoura.",
            "Os feitores eram proibidos de punir os escravos faltosos, devendo encaminhar qualquer desobediência a tribunais de júri de Roma.",
            "O feitor recebia ordens transmitidas exclusivamente por correspondências telegráficas emitidas pelos generais da guarda imperial."
        ],
        "A",
        "O vilicus era um cativo elevado à função de administrador da villa, encarregado de vigiar, distribuir tarefas e castigar seus semelhantes para o dominus."
    ),
    # q38 - Gab B
    (
        "EM13CHS401",
        "As reflexões do filósofo estóico Sêneca sobre os escravizados em suas 'Cartas a Lucílio' (como na célebre frase 'lembra-te de que aquele a quem chamas de teu escravo nasceu da mesma semente que tu') expressavam:",
        [
            "Um projeto político radical de abolição imediata da escravidão em todas as províncias do império romano com punição aos senhores.",
            "Uma exortação moral humanitária que recomendava o tratamento benevolente aos cativos, sem contestar a legalidade ou a estrutura social da escravidão.",
            "A defesa da revolta armada dos escravizados contra os generais do exército romano como imperativo de libertação espiritual universal.",
            "A proposta de transferir todas as propriedades latifundiárias dos senadores para sindicatos de pastores e oleiros da Gália cisalpina.",
            "O repúdio à convivência com escravizados domésticos nas residências aristocráticas por considerá-los seres espiritualmente amaldiçoados."
        ],
        "B",
        "O estoicismo pregava a fraternidade universal e o tratamento brando aos escravizados no plano ético, mas legitimava a ordem hierárquica e a posse civil."
    ),
    # q39 - Gab C
    (
        "EM13CHS104",
        "A profunda crise econômica e política do século III d.C. no Império Romano provocou a desagregação das redes mercantis mediterrânicas porque:",
        [
            "A moeda romana de prata (o denário) valorizou-se de modo extraordinário, inviabilizando as transações nos mercados provinciais.",
            "As assembleias plebeias aprovaram leis que proibiram a navegação comercial em todos os mares interiores do continente europeu.",
            "A hiperinflação, a escassez de mão de obra escrava barata e a instabilidade militar levaram ao encarecimento do transporte e à ruralização autárquica.",
            "As legiões do imperador transferiram todas as oficinas de tecelagem e olaria para o território da antiga república de Esparta.",
            "Os camponeses livres recusaram-se a consumir alimentos que não fossem produzidos nas planícies fluviais da Mesopotâmia."
        ],
        "C",
        "A crise do século III corroeu o mercado unificado romano: sem escravos baratos e com a moeda desvalorizada, a economia regrediu para ilhas agrárias locais."
    ),
    # q40 - Gab D
    (
        "EM13CHS104",
        "Na análise histórica de Perry Anderson em 'Passagens da Antiguidade ao Feudalismo', a originalidade estrutural da civilização greco-romana residiu em:",
        [
            "Ter fundado o primeiro sistema fabril moderno baseado na contratação assalariada livre de engenheiros e técnicos de mineração.",
            "Ter extinguido o comércio exterior de mercadorias para viver exclusivamente de oferendas religiosas depositadas nos templos cívicos.",
            "Ter transferido a governança das cidades-Estado para corporações artesanais de sapateiros, padeiros e condutores de carruagens.",
            "Ter sido a primeira civilização da história em que a escravidão deixou de ser um recurso marginal para tornar-se o modo de produção dominante.",
            "Ter abolido a propriedade privada da terra para instituir comunas agrárias sem distinções de classe nas encostas florestadas da Grécia."
        ],
        "D",
        "Anderson demonstra que, ao contrário dos impérios orientais (onde o trabalho escravo era secundário), na Grécia e em Roma a escravidão foi o motor do sistema social."
    )
]

# 20 Difíceis (q41-q60) - Resoluções em 3 etapas obrigatórias
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS402",
        "Ao investigar a crise e a desintegração da República Romana no século I a.C., historiadores apontam uma contradição estrutural entre:",
        [
            "A adesão do senado patrício ao cristianismo primitivo e a proibição da exportação de grãos de trigo para os portos da Sicília.",
            "A recusa dos plebeus urbanos em receberem distribuições gratuitas de alimentos e o fechamento dos espetáculos no Circus Maximus.",
            "O crescimento do comércio de seda vinda da Ásia e a proibição imperial do uso de moedas metálicas nas feiras de Nápoles.",
            "A aliança militar de Roma com tribos nômades da Germânia e a extinção compulsória de todas as legiões de infantaria pesada.",
            "O sucesso das guerras de expansão externa, que inundaram a Itália de escravizados baratos, e a concomitante ruína do campesinato livre que compunha a base do exército."
        ],
        "E",
        "- **Etapa 1:** Compreender que as legiões da República dependiam do recrutamento de cidadãos camponeses livres proprietários de terra (*adsidui*).\n- **Etapa 2:** Analisar o efeito do expansionismo: as guerras vitoriosas geraram latifúndios operados por cativos, despossuindo os camponeses e quebrando a base militar tradicional.\n- **Etapa 3:** Concluir que essa contradição forçou a profissionalização do exército por Mário (107 a.C.), abrindo caminho para caudilhos militares e a queda da República."
    ),
    # q42 - Gab A
    (
        "EM13CHS104",
        "Na interpretação de Moses Finley sobre o bloqueio tecnológico no mundo antigo, a ampla disponibilidade de mão de obra escrava atuou como obstáculo ao desenvolvimento ao:",
        [
            "Tornar desnecessário o investimento de capitais no aperfeiçoamento de máquinas e forças produtivas mecânicas, dado o custo insignificante da coação física.",
            "Proibir os cidadãos atenienses e romanos de aprenderem noções de geometria e astronomia em academias filosóficas das capitais.",
            "Impor o confisco governamental compulsório de todas as patentes de invenções técnicas criadas por artesãos livres das cidades.",
            "Obrigar as corporações mercantis a destruírem suas ferramentas de ferro para não desagradar às divindades dos vulcões e do fogo sagrado.",
            "Determinar que todas as colheitas de grãos e azeite fossem transportadas manualmente sem o auxílio de animais ou carros de tração."
        ],
        "A",
        "- **Etapa 1:** Analisar a lógica de investimento no capitalismo moderno: a escassez ou custo do trabalho livre estimula a busca por máquinas e inovação técnica.\n- **Etapa 2:** Observar a lógica do escravismo antigo: a abundância de mão de obra servil coata tornava o escravo um investimento reprodutivo fácil e barato.\n- **Etapa 3:** Reconhecer que o desprezo pelo trabalho manual somado ao baixo custo da força de trabalho impediu o salto tecnológico na Antiguidade Clássica."
    ),
    # q43 - Gab B
    (
        "EM13CHS401",
        "O debate historiográfico e sociológico sobre a transição do escravismo clássico para a servidão feudal, articulado por autores como Perry Anderson e Max Weber, destaca que:",
        [
            "A passagem foi uma ruptura instantânea ocorrida no ano de 476 d.C. quando invasores bárbaros decretaram a libertação irrestrita de todos os cativos.",
            "A transição constituiu um processo secular de ruralização, no qual a escassez de cativos e a crise fiscal forçaram a fixação de colonos e ex-escravos à terra.",
            "O feudalismo representou o retorno exato aos métodos de produção comunistas primitivos que vigoravam nas ilhas do mar Egeu no período micênico.",
            "Os grandes proprietários de terras da Itália abdicaram voluntariamente de suas propriedades para viver como pescadores nos rios do norte.",
            "A Igreja Católica primitiva exigiu a abolição imediata da posse privada da terra como condição obrigatória para batismo nas comunidades paroquiais."
        ],
        "B",
        "- **Etapa 1:** Compreender que o colapso do modo de produção escravista não ocorreu de uma hora para outra com a queda de Rômulo Augústulo em 476 d.C.\n- **Etapa 2:** Analisar a longa transição: a falta de escravos bélicos forçou os senhores a fixarem cativos e camponeses livres na terra (*coloni* e *servi casati*).\n- **Etapa 3:** Concluir que a fusão da grande propriedade romana tardia (villa) com as relações comunitárias germânicas gestou a servidão feudal medieval."
    ),
    # q44 - Gab C
    (
        "EM13CHS401",
        "Ao examinar a fundamentação da escravidão no Livro I de 'A Política' de Aristóteles, evidencia-se a estratégia ideológica do filósofo ao argumentar que:",
        [
            "O cativeiro é uma criação artificial humana nefasta que deve ser punida com a morte sumária de qualquer proprietário de terras.",
            "A posse de escravos é legítima unicamente se autorizada por consultas a oráculos sagrados nas celebrações religiosas da primavera grega.",
            "A relação de domínio do senhor sobre o escravo decorre da própria ordem natural (*physis*), assim como a alma governa o corpo e a razão comanda as paixões.",
            "Os homens livres devem abdicar de suas posses materiais e entregar-se ao trabalho manual de pastoreio para alcançar a sabedoria divina.",
            "A escravização de prisioneiros de guerra viola as leis sagradas de hospitalidade compartilhadas por todas as nações do Mediterrâneo."
        ],
        "C",
        "- **Etapa 1:** Analisar o método aristotélico: o filósofo busca demonstrar que as instituições da pólis estão fundadas na natureza (*physis*) e não em convenções humanas (*nomos*).\n- **Etapa 2:** Observar a analogia orgânica: a alma comanda o corpo, a inteligência domina o instinto e, portanto, quem possui razão superior deve comandar quem só possui vigor corporal.\n- **Etapa 3:** Identificar que Aristóteles forneceu a mais duradoura legitimação filosófica da desigualdade social, apresentando a dominação como benéfica para o próprio dominado."
    ),
    # q45 - Gab D
    (
        "EM13CHS402",
        "A transformação do exército romano republicano a partir das reformas de Mário (107 a.C.), com a abolição do critério censitário e o recrutamento de proletários, associou-se à crise do escravismo porque:",
        [
            "Os generais passaram a exigir que todos os soldados prestassem juramento de lealdade cívica unicamente aos tribunos da plebe das comarcas meridionais.",
            "Os escravizados das minas foram autorizados a comprar armas de ferro para formar legiões de elite de proteção dos templos de Júpiter.",
            "O senado decretou a dissolução de todos os latifúndios de patrícios para entregar terras cultivadas para os generais derrotados da cavalaria.",
            "A despossessão do campesinato pelos latifúndios escravistas gerou uma massa de desvalidos que buscou no exército profissional soldo, pilhagem e promessa de terra.",
            "As companhias de comércio marítimo assumiram o financiamento dos armamentos de guerra com a cobrança de juros compostos garantidos pelo imperador."
        ],
        "D",
        "- **Etapa 1:** Observar como a expansão do latifúndio escravista esvaziou a classe de camponeses livres que formava a base do antigo exército cidadão.\n- **Etapa 2:** Analisar a reforma de Mário: abriu as legiões aos *proletarii* despossuídos, garantindo soldo estatal e prometendo lote de terra após o serviço militar.\n- **Etapa 3:** Concluir que os legionários transferiram sua lealdade da República para seus generais (Sula, Pompeu, César), precipitando as guerras civis que destruíram a República."
    ),
    # q46 - Gab E
    (
        "EM13CHS104",
        "Na análise de Hannah Arendt em 'A Condição Humana', a rigorosa separação grega entre a 'esfera privada' (o *oikos*) e a 'esfera pública' (a *pólis*) fundamentava-se na ideia de que:",
        [
            "O lar era o único espaço sagrado da liberdade moral, enquanto a assembleia política consistia em mera obrigação burocrática desagradável.",
            "A política devia preocupar-se primordialmente com a gestão dos preços dos cereais e a fiscalização de armazéns de trigo nos portos marítimos.",
            "Os filósofos deviam ser impedidos de ingressar na praça pública para não contaminar a juventude com debates sobre leis da natureza.",
            "A escravidão era praticada na praça pública diante de todos os cidadãos, enquanto a intimidade familiar era livre de qualquer violência de mando.",
            "O domínio doméstico era o reino da necessidade biológica e da coação física (onde o escravo produzia a sobrevivência), permitindo que a praça pública fosse o reino da liberdade entre iguais."
        ],
        "E",
        "- **Etapa 1:** Compreender a definição arendtiana do *oikos* (espaço privado): governado pela necessidade vital de reprodução biológica, onde a força e o comando do pater familias imperam.\n- **Etapa 2:** Analisar a *pólis* (espaço público): arena da liberdade e da ação desinteressada (*praxis*), onde cidadãos dialogam sem coerção corporal.\n- **Etapa 3:** Concluir que a escravidão era a condição indispensável para libertar o cidadão do labor do corpo, possibilitando a existência da esfera pública política."
    ),
    # q47 - Gab A
    (
        "EM13CHS402",
        "A dinâmica demográfica do escravismo antigo, em particular nos grandes latifúndios romanos de monocultura, revelava um 'déficit reprodutivo natural' crônico decorrente de:",
        [
            "Extrema disparidade de gênero (predomínio de cativos masculinos jovens), jornadas extenuantes de trabalho, desnutrição e violência física imposta pelos capatazes.",
            "Proibições religiosas estritas baixadas pelo colégio dos pontífices que vedavam o nascimento de crianças nas aldeias da península itálica.",
            "Obrigatoriedade de que todos os filhos de escravizados fossem imediatamente alforriados e matriculados em academias cívicas de gramática latina.",
            "Recusa generalizada das famílias patrícias em permitirem a presença de mulheres em suas propriedades agrícolas de azeite e vinhedos.",
            "Campanhas anuais de vacinação sanitária que esterilizavam compulsoriamente os trabalhadores das oficinas urbanas de Nápoles e Roma."
        ],
        "A",
        "- **Etapa 1:** Analisar a estrutura da força de trabalho nas villas romanas: os proprietários compravam prioritariamente homens jovens em idade produtiva máxima.\n- **Etapa 2:** Observar as condições de cativeiro nos latifúndios: celas coletivas (*ergastula*), pouquíssimas mulheres e baixíssima taxa de natalidade entre escravos rurais.\n- **Etapa 3:** Concluir que a manutenção do plantel escravo dependia permanentemente de compras externas contínuas alimentadas pela guerra e pelo comércio mediterrânico."
    ),
    # q48 - Gab B
    (
        "EM13CHS401",
        "Promulgado pelo imperador Caracala em 212 d.C., o 'Édito de Caracala' (*Constitutio Antoniniana*) estendeu a cidadania romana a todos os habitantes livres do Império, produzindo como efeito indireto:",
        [
            "A libertação imediata de todos os escravizados que trabalhassem em lavouras de trigo e oliveiras na província da Judeia.",
            "A homogeneização jurídica dos homens livres, tornando a oposição entre 'livres' e 'escravos' a distinção civil basilar da sociedade imperial tardia.",
            "A proibição do recrutamento de soldados provinciais para compor as legiões de fronteira no vale do rio Danúbio.",
            "O fechamento das escolas de gladiadores em todas as cidades da península itálica por decreto do senado municipal.",
            "A concessão de títulos de nobreza monárquica a governadores bárbaros que recusassem prestar obediência ao prefeito da capital."
        ],
        "B",
        "- **Etapa 1:** Estudar o teor da Constitutio Antoniniana: eliminou as distinções de cidadania entre romanos da metrópole e provinciais livres (peregrini).\n- **Etapa 2:** Analisar a motivação fiscal e militar: ampliou a base de contribuintes de impostos sobre herança e facilitou o alistamento legionário.\n- **Etapa 3:** Observar o desdobramento social: simplificou a estratificação jurídica do mundo romano, consolidando a barreira fundamental entre quem era livre e quem era escravo."
    ),
    # q49 - Gab C
    (
        "EM13CHS104",
        "Ao examinar a transição da villa escravista para o colonato no Baixo Império Romano, historiadores econômicos destacam que esse movimento acarretou:",
        [
            "Uma elevação formidável na produtividade das lavouras em virtude da introdução de adubos químicos e arados de tração mecânica.",
            "A imediata desativação de todas as propriedades agrícolas aristocráticas e a transferência dos habitantes para metrópoles industriais litorâneas.",
            "Uma retração acentuada da circulação monetária e a fragmentação da produção em unidades agrárias autossuficientes com baixa especialização comercial.",
            "A entrega da receita dos tributos provinciais a federações sindicais de condutores de carretas comerciais de Nápoles e Cápua.",
            "A proibição imperial do plantio de trigo e cevada nas regiões mediterrânicas para priorizar a criação extensiva de ovelhas e carneiros."
        ],
        "C",
        "- **Etapa 1:** Compreender que o latifúndio escravista clássico produzia para o mercado monetarizado urbano (vinho, azeite e trigo para exportação).\n- **Etapa 2:** Observar a mudança com o colonato: a crise das cidades e das rotas comerciais forçou os domínios rurais a produzirem para a própria subsistência.\n- **Etapa 3:** Concluir que essa retração da divisão do trabalho mercantil inaugurou a autarquia econômica senhorial característica da futura Idade Média."
    ),
    # q50 - Gab D
    (
        "EM13CHS503",
        "A apropriação simbólica e política da figura de Espártaco na modernidade ocidental (como no movimento revolucionário espartaquista de Rosa Luxemburgo e Karl Liebknecht em 1919) fundamenta-se na:",
        [
            "Defesa da restauração dos jogos de gladiadores em arenas públicas de capitais europeias como espetáculo de massa financiado pelo Estado.",
            "Exaltação da escravidão por dívidas como instrumento de regulação financeira de cooperativas de trabalhadores em feiras municipais.",
            "Reivindicação de Espártaco como imperador militar legítimo encarregado de restaurar o absolutismo aristocrático da dinastia júlio-claudiana.",
            "Transformação do gladiador rebelde em ícone universal da insurreição dos oprimidos contra a tirania e a exploração desumana da classe dominante.",
            "Proposta de reabertura de minas de prata com mão de obra forçada para financiar a emissão de cédulas bancárias de curso forçado."
        ],
        "D",
        "- **Etapa 1:** Analisar a memória histórica da Revolta de Espártaco: os relatos antigos de historiadores romanos (Plutarco, Apiano) viam-no com temor e respeito militar.\n- **Etapa 2:** Observar a releitura na era moderna: do Iluminismo (Voltaire) ao Marxismo (Marx chamou-o de 'o homem mais nobre da Antiguidade'), ele tornou-se símbolo da luta de classes.\n- **Etapa 3:** Concluir que a Liga Espartaquista em 1919 na Alemanha consagrou seu nome como bandeira universal da rebelião proletária contra a opressão imperialista."
    ),
    # q51 - Gab E
    (
        "EM13CHS401",
        "No direito arcaico e clássico de Roma, a instituição da 'patria potestas' conferia ao chefe da linhagem familiar (*pater familias*) autoridade suprema que se expressava no:",
        [
            "Dever cívico de submeter todas as despesas da casa à auditoria anual de assembleias populares de moradores de bairros periféricos.",
            "Direito de vetar sentenças proferidas pelo Supremo Colégio de Sacerdotes relativas à realização de jogos festivos de verão.",
            "Impedimento legal de comprar escravizados masculinos que tivessem prestado serviços militares em províncias de fronteira.",
            "Monopólio na cobrança de taxas aduaneiras sobre mercadorias artesanais desembarcadas nos portos do mar Tirreno.",
            "*Ius vitae necisque* (direito de vida e morte) sobre escravizados, filhos e dependentes, legitimando a coação física absoluta no âmbito doméstico."
        ],
        "E",
        "- **Etapa 1:** Compreender a estrutura jurídica da família patrícia romana: centrada na soberania absoluta do *pater familias*.\n- **Etapa 2:** Observar a amplitude da *patria potestas*: incluía o direito de dispor dos bens, castigar fisicamente e até aplicar a morte a escravizados e submissos.\n- **Etapa 3:** Identificar que essa autoridade doméstica funcionava como o suporte jurídico e moral da disciplina violenta necessária à manutenção do escravismo."
    ),
    # q52 - Gab A
    (
        "EM13CHS104",
        "A pena criminal romana conhecida como 'damnatio ad metalla' (condenação ao trabalho forçado nas minas), reservada a escravizados e plebeus de extratos baixos, equivalia na prática a:",
        [
            "Uma sentença de morte lenta e dolorosa, na qual o condenado trabalhava acorrentado sob constante violência física em condições subterrâneas letais.",
            "Um período de reabilitação profissional com aprendizado de técnicas de ourivesaria e escultura em mármore na cidade de Alexandria.",
            "A concessão de aposentadoria pública vitalícia custeada pelo erário imperial após noventa dias de trabalho em comarcas da Hispânia.",
            "A transformação do apenado em oficial da guarda naval romana com direito a navegar em embarcações de patrulha do canal da Sicília.",
            "O perdão judicial absoluto concedido pelos magistrados da capital aos réus acusados de deserção em campanhas de guerra na Germânia."
        ],
        "A",
        "- **Etapa 1:** Analisar o sistema penal romano, profundamente estratificado entre nobres (*honestiores*) e classes desfavorecidas (*humiliores*) e escravos.\n- **Etapa 2:** Observar a *damnatio ad metalla*: os prisioneiros eram marcados com ferro em brasa, acorrentados e forçados a escavar galerias escuras e sem ventilação.\n- **Etapa 3:** Concluir que essa punição alimentava o complexo mineiro com mão de obra descartável, constituindo a mais atroz expressão do terror estatal romano."
    ),
    # q53 - Gab B
    (
        "EM13CHS402",
        "A historiografia contemporânea sobre o mundo antigo ressalta a inexistência de uma 'consciência de classe' unificada entre os escravizados em Roma em virtude de:",
        [
            "Uma lei que proibia qualquer conversa em praças públicas entre indivíduos que exercessem ofícios de alfaiataria e marcenaria.",
            "Profundas divisões de origem étnica, linguística, diferenças abissais de status (entre escravos urbanos educados e escravos rurais das minas) e a esperança individual de alforria.",
            "A concessão regular de salários em ouro a todos os trabalhadores dos campos pelo Banco Central de compensações municipais da capital.",
            "A obrigatoriedade de que todos os escravizados fossem alfabetizados em grego arcaico e participassem de comitês parlamentares de bairro.",
            "A homogeneidade cultural de todos os cativos, que compartilhavam a mesma fé monoteísta trazida da Pérsia pelas legiões imperiais."
        ],
        "B",
        "- **Etapa 1:** Compreender a heterogeneidade da escravidão antiga: havia escravos gregos filósofos e médicos, escravos domésticos de luxo, e milhões de cativos rurais analfabetos.\n- **Etapa 2:** Observar a fragmentação: falavam dezenas de línguas distintas (celtas, sírios, trácios, germânicos) e competiam entre si pela benevolência senhorial.\n- **Etapa 3:** Concluir que essa imensa dispersão cultural e a perspectiva da alforria individual impediam a constituição de uma identidade coletiva de classe contestatória."
    ),
    # q54 - Gab C
    (
        "EM13CHS104",
        "A depreciação do trabalho mecânico e da inovação técnica na filosofia clássica grega (como em Platão e Aristóteles) refletia, segundo Jean-Pierre Vernant:",
        [
            "O repúdio religioso a qualquer artefato construído em madeira nativa por receio de ofensa aos deuses do Olimpo grego.",
            "A submissão do pensamento filosófico às exigências de generais mercenários que governavam as colônias marítimas da Magna Grécia.",
            "Uma sociedade em que a técnica pertencia ao universo servil da matéria e da coação corporal, enquanto a dignidade humana residia no pensamento puro e na palavra política.",
            "O desconhecimento de ferramentas de ferro e bronze pelos arquitetos que desenharam o Partenon e os santuários da Acrópole de Atenas.",
            "A exigência de que todos os artesãos atenienses dedicassem suas vidas exclusivamente ao pastoreio de ovelhas nas colinas do interior."
        ],
        "C",
        "- **Etapa 1:** Examinar a antropologia do pensamento grego clássico: a nobreza humana localizava-se no *logos* (linguagem, razão) e no convívio da assembleia cívica.\n- **Etapa 2:** Analisar a visão da matéria física: modificar o mundo com as mãos e suar no trabalho braçal era considerado submissão à natureza inferior e degradante.\n- **Etapa 3:** Concluir com Vernant que a estratificação escravista moldou a epistemologia antiga, glorificando a abstração contemplativa e rebaixando as artes mecânicas."
    ),
    # q55 - Gab D
    (
        "EM13CHS402",
        "Nos tratados agronômicos romanos de Catão (*De Agri Cultura*) e Columela (*De Re Rustica*), as orientações detalhadas sobre a manutenção da força de trabalho cativa revelam:",
        [
            "Uma preocupação puramente humanitária e religiosa voltada a garantir a elevação moral dos cativos através de sermões matinais de caridade.",
            "A proibição do uso de correntes, chicotes ou celas subterrâneas para assegurar que os trabalhadores atuassem com alegria e entusiasmo cívico.",
            "A concessão obrigatória de terrenos férteis individuais para que cada família escravizada comercializasse produtos em praças provinciais.",
            "Um cálculo rigorosamente utilitário e mercantil, que tratava o escravo como um ativo de capital sujeito a desgaste físico, racionamento de comida e depreciação.",
            "A exigência de que os proprietários rurais adotassem o modelo comunitário de partilha integral de lucros formulado pelos filósofos da Academia."
        ],
        "D",
        "- **Etapa 1:** Ler as recomendações de Catão: alimentar os escravos com a quantidade estritamente necessária para que não morram, e vender escravos velhos e doentes como arados estragados.\n- **Etapa 2:** Observar o cálculo de custo-benefício de Columela: calcular a ração, o vestuário e os castigos físicos de modo a maximizar a produtividade e o tempo útil de vida do cativo.\n- **Etapa 3:** Concluir que os tratados evidenciam uma fria racionalidade contábil na gestão do capital humano escravizado, despida de qualquer escrúpulo ético."
    ),
    # q56 - Gab E
    (
        "EM13CHS402",
        "A decisão geopolítica do imperador Augusto (27 a.C.–14 d.C.) de fixar as fronteiras do Império Romano nos rios Reno, Danúbio e Eufrates teve como consequência socioeconômica secular:",
        [
            "A expansão acelerada do comércio atlântico de escravizados com portos instalados na foz do rio da Prata.",
            "O retorno imediato da escravidão por dívidas entre cidadãos de Roma para compensar a falta de prisioneiros estrangeiros.",
            "O desaparecimento das grandes cidades imperiais e o abandono das estradas pavimentadas pelas legiões do exército.",
            "O fechamento das minas de prata de Láurion e a proibição da cunhagem de moedas de bronze nos entrepostos marítimos.",
            "A interrupção do afluxo contínuo de milhões de prisioneiros de guerra, desequilibrando o modo de produção escravista e preparando o terreno para o colonato."
        ],
        "E",
        "- **Etapa 1:** Compreender a estratégia augustana dos limites imperiais (*limes*): renunciou à conquista ilimitada após o desastre da Floresta de Teutoburgo (9 d.C.).\n- **Etapa 2:** Analisar o impacto econômico a médio e longo prazo: o suprimento de prisioneiros bélicos diminuiu drasticamente no Mediterrâneo pacificado.\n- **Etapa 3:** Concluir que o fim da expansão militar quebrou a fonte primária de abastecimento do escravismo romano, desencadeando a transição para formas servis compulsórias."
    ),
    # q57 - Gab A
    (
        "EM13CHS401",
        "Ao contrastar a condição jurídica e política dos escravizados alforriados em Atenas e em Roma, constata-se como singularidade marcante da ordem romana:",
        [
            "A concessão de cidadania romana (ainda que parcial) ao liberto e a cidadania plena a seus filhos nascidos livres, algo impensável para os metecos atenienses.",
            "A obrigatoriedade de que o liberto romano deixasse imediatamente a península itálica para viver como pescador em ilhas do mar Egeu.",
            "A proibição absoluta de que qualquer liberto acumulasse bens imóveis, dinheiro ou participasse de comércio nas cidades portuárias de Roma.",
            "A determinação de que o ex-senhor continuasse sustentando financeiramente o liberto e sua família sem exigir qualquer dever de respeito ou vassalagem.",
            "A exigência de que todos os libertos atenienses recebessem cadeiras no Conselho dos Quinhentos para redigir decretos de política naval."
        ],
        "A",
        "- **Etapa 1:** Analisar o modelo ateniense: o escravo alforriado tornava-se meteco (estrangeiro residente), sem direitos políticos, impedido de comprar terras e sujeito a impostos especiais.\n- **Etapa 2:** Analisar o modelo romano: a *manumissio* conferia ao liberto cidadania romana (com limitações cívicas), e seus filhos (*ingenui*) eram cidadãos plenos sem mancha jurídica.\n- **Etapa 3:** Concluir que essa capacidade romana de integração subordinada ampliou a base cívica e a resiliência demográfica do Estado imperial."
    ),
    # q58 - Gab B
    (
        "EM13CHS401",
        "A religiosidade doméstica romana, estruturada em torno do culto aos antepassados e às divindades do lar (Lares e Penates), desempenhou um papel na manutenção da escravidão ao:",
        [
            "Ensinar aos escravizados que todos os senhores patrícios deveriam ser crucificados durante as festividades das saturnais de inverno.",
            "Integrar ritualmente o escravizado no espaço doméstico sob a autoridade sagrada do *pater familias*, reforçando a obediência moral além da coação física.",
            "Proibir os senhores de utilizarem ferramentas de ferro em lavouras que tivessem recebido orações de sacerdotes de templos municipais.",
            "Determinar que todos os animais de carga fossem sacrificados anualmente para pedir chuva aos deuses que protegiam as bacias fluviais.",
            "Subordinar as decisões sobre compra e venda de cativos à aprovação prévia dos sacerdotes consagrados ao oráculo de Delfos na Grécia."
        ],
        "B",
        "- **Etapa 1:** Compreender o papel da religião doméstica em Roma: a casa (*domus*) era um templo sagrado protegido pelos deuses Lares e Penates.\n- **Etapa 2:** Observar o lugar do escravo: ele participava de rituais e festas (como as Saturnais), reconhecendo a tutela divina do chefe da família (*genius* do senhor).\n- **Etapa 3:** Identificar que essa integração cultual transformava a submissão física em um dever sagrado de reverência moral, prevenindo revoltas e legitimando o cativeiro."
    ),
    # q59 - Gab C
    (
        "EM13CHS401",
        "A conversão do Império Romano ao cristianismo no século IV d.C. (do Édito de Milão em 313 d.C. ao Édito de Tessalônica em 380 d.C.) impactou a escravidão na medida em que:",
        [
            "Resultou na abolição jurídica imediata de todo trabalho compulsório no império por exigência dogmática de bispos e concílios ecumênicos.",
            "Determinou que apenas cidadãos pagãos pudessem possuir escravizados nas províncias do norte da África e da península itálica.",
            "Não contestou a legitimidade social e jurídica da escravidão, pregando a fraternidade espiritual em Cristo e a obediência dos escravizados aos seus senhores terrenos.",
            "Obrigou os proprietários de terras a transferirem suas fortunas para os cofres do papado em Roma como penitência pela posse de seres humanos.",
            "Proibiu o batismo de indivíduos escravizados em paróquias urbanas para não contaminar os sacramentos sagrados da Eucaristia."
        ],
        "C",
        "- **Etapa 1:** Analisar a teologia cristã primitiva sobre a escravidão (Cartas de São Paulo, Santo Agostinho): todos são iguais em Cristo, mas a ordem social terrena deve ser respeitada.\n- **Etapa 2:** Observar a postura dos imperadores cristãos (Constantino e sucessores): a escravidão permaneceu plenamente legal, recomendando-se apenas evitar excessos e crueldade gratuita.\n- **Etapa 3:** Concluir que o cristianismo adaptou-se à estrutura socioeconômica vigente, transferindo a redenção da libertação jurídica material para a salvação espiritual do além."
    ),
    # q60 - Gab D
    (
        "EM13CHS104",
        "Em síntese historiográfica conclusiva, a singularidade do modo de produção escravista no mundo clássico greco-romano residiu no fato de que:",
        [
            "O trabalho escravo era praticado unicamente por corporações religiosas para custear a queima de incenso em templos de divindades do panteão olímpico.",
            "A produção agrária e urbana dependia de operários fabris assalariados protegidos por leis de previdência social e convenções coletivas.",
            "A riqueza das elites baseava-se no comércio de especiarias asiáticas sem qualquer vínculo com a posse da terra ou com a produção material de bens.",
            "A escravidão transcendeu a condição de instituto periférico para tornar-se a mola mestra da acumulação de excedentes, sustentando a civilização e a vida cívica de Atenas e Roma.",
            "Os escravizados assumiram a liderança do Senado romano e das cortes imperiais por meio de plebiscitos realizados anualmente na capital."
        ],
        "D",
        "- **Etapa 1:** Recapitular a comparação com outras civilizações antigas (Egito, Mesopotâmia, China): nelas predominava a servidão coletiva de aldeias camponesas ao Estado déspota.\n- **Etapa 2:** Observar a especificidade clássica: Atenas e Roma erigiram economias privadas de mercado ancoradas na propriedade jurídica individual do escravo-mercadoria (*res*).\n- **Etapa 3:** Concluir que a civilização clássica — sua democracia, sua filosofia, seu direito monumental e seu urbanismo — foi historicamente indissociável da exploração escravista estrutural."
    )
]

def validar_e_gerar():
    todas_questoes = basicas + intermediarias + dificeis
    assert len(todas_questoes) == 60, f"Total incorreto: {len(todas_questoes)}"
    print(f"Total de questões: {len(todas_questoes)}")

    # Conferir contagem de gabaritos
    gabs = [q[3] for q in todas_questoes]
    contagem = Counter(gabs)
    print("Contagem de gabaritos:", contagem)
    for letra in ["A", "B", "C", "D", "E"]:
        assert contagem[letra] == 12, f"Gabarito {letra} possui {contagem[letra]} ocorrências (deve ter exatamente 12)!"

    # Conferir repetições consecutivas
    max_rep = 1
    rep_atual = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            rep_atual += 1
            if rep_atual > max_rep:
                max_rep = rep_atual
        else:
            rep_atual = 1
    print(f"Maior repetição consecutiva: {max_rep}")
    assert max_rep <= 3, f"Repetição consecutiva excessiva: {max_rep}"

    # Validação prévia de palavras pedantes universais
    import re
    padroes_pedantes_universais = [
        r'\bsupracitad[oa]s?\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se\s+que\s+a\s+assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno\s+tocante\s+a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
        r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
        r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
        r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
        r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
        r'\bpropedêutic\w*\b', r'\bvernáculo\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b',
        r'\baqueloutro\w*\b'
    ]
    for idx, q in enumerate(todas_questoes, 1):
        texto_q = q[1] + " " + " ".join(q[2]) + " " + q[4]
        for pat in padroes_pedantes_universais:
            m = re.search(pat, texto_q.lower())
            if m:
                print(f"ERRO: Palavra pedante detectada na Questão {idx}: '{m.group(0)}'")
                sys.exit(1)

    # Montar o arquivo Markdown
    linhas = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "A Natureza do Trabalho na Antiguidade Clássica: A Desvalorização Social do Trabalho Manual em Oposição ao Ócio Filosófico e à Prática Política; O Modo de Produção Escravista: Como a Escravidão sustentava a Produção Agrícola e Urbana em Atenas e Roma; Formas de Obtenção de Escravizados (Guerras de Conquista, Dívidas e Comércio); A Exploração nas Minas, Campos e Serviços Urbanos; Formas de Resistência dos Escravizados na Roma Antiga: A Grande Revolta dos Gladiadores liderada por Espártaco (73-71 a.C.)."',
        'ebook_fonte: "em-his-c13-trabalho-compulsorio-mundo-classico-escravismo.md"',
        'habilidades: "EM13CHS104, EM13CHS401, EM13CHS402, EM13CHS503"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — O Trabalho Compulsório no Mundo Clássico: O Modo de Produção Escravista Greco-Romano",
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
    linhas.append("- ANDERSON, Perry. **Passagens da Antiguidade ao Feudalismo**. Tradução de Beatriz Sidou. 5. ed. São Paulo: Brasiliense, 2004.")
    linhas.append("- ARENDT, Hannah. **A Condição Humana**. Tradução de Roberto Raposo. 10. ed. Rio de Janeiro: Forense Universitária, 2007.")
    linhas.append("- ARISTÓTELES. **A Política**. Tradução de Mário da Gama Kury. Brasília: Editora UnB, 1997.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- FINLEY, Moses I. **A Economia Antiga**. Porto: Afrontamento, 1980.")
    linhas.append("- FINLEY, Moses I. **Escravidão Antiga e Ideologia Moderna**. Rio de Janeiro: Graal, 1988.")
    linhas.append("- VERNANT, Jean-Pierre. **Mito e Pensamento entre os Gregos: estudos de psicologia histórica**. Rio de Janeiro: Paz e Terra, 1990.")
    linhas.append("- VEYNE, Paul. **O Império Romano**. In: ARIÈS, Philippe; DUBY, Georges (Org.). *História da Vida Privada, 1: do Império Romano ao ano mil*. São Paulo: Companhia das Letras, 1990.")
    linhas.append("- WEBER, Max. **Economia e Sociedade: fundamentos da sociologia compreensiva**. Brasília: Editora UnB, 1999. 2 v.")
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
        print("Sucesso absoluto! Capítulo 13 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

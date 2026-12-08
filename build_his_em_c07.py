# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 07
Objeto: A República Oligárquica no Brasil: Coronelismo, Mandonismo Local e Voto de Cabresto
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-07-republica-oligarquica-coronelismo-mandonismo/ebooks/em-his-c07-republica-oligarquica-coronelismo-mandonismo-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-07-republica-oligarquica-coronelismo-mandonismo\ebooks\em-his-c07-republica-oligarquica-coronelismo-mandonismo-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c07.md")

slug_objeto = "a-republica-oligarquica-no-brasil-coronelismo-mandonismo-local"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS603",
        "Como ficou conhecido na historiografia o período inicial da República brasileira (1889–1894) governado por marechais?",
        [
            "República Nova, marcada pela criação de leis trabalhistas urbanas e voto feminino obrigatório.",
            "República Oligárquica, dominada inteiramente por governadores civis do interior nordestino.",
            "República Populista, caracterizada por grandes comícios de massas operárias no Rio de Janeiro.",
            "República Parlamentarista, na qual o Congresso Nacional indicava o chefe supremo de governo.",
            "República da Espada, caracterizada pelo protagonismo militar de Deodoro da Fonseca e Floriano Peixoto."
        ],
        "E",
        "O período de 1889 a 1894 é chamado de República da Espada em razão dos governos militares de Deodoro e Floriano Peixoto."
    ),
    # q02 - Gab A
    (
        "EM13CHS401",
        "Qual crise financeira marcou o início da República devido à emissão monetária sem lastro promovida por Rui Barbosa?",
        [
            "O Encilhamento, caracterizado por especulação na Bolsa de Valores e fechamento de empresas fantasmas.",
            "O Pânico de 1929, que provocou a queima de sacas de café estocadas nos armazéns paulistas.",
            "A Crise da Borracha, decorrente da concorrência dos seringais plantados por ingleses na Ásia.",
            "O Choque do Petróleo, causado pela alta repentina dos combustíveis importados do Oriente Médio.",
            "A Moratória da Dívida, decretada por governadores após a falência do Banco do Brasil monárquico."
        ],
        "A",
        "O Encilhamento resultou da política emissora de Rui Barbosa para estimular a indústria, gerando inflação e bolha acionária."
    ),
    # q03 - Gab B
    (
        "EM13CHS602",
        "Qual transformação eleitoral fundamental foi estabelecida pela primeira Constituição Republicana promulgada em 1891?",
        [
            "A adoção do voto secreto obrigatório para todos os trabalhadores urbanos e rurais maiores de dezesseis anos.",
            "O fim do critério censitário de renda, mas com manutenção do voto aberto e exclusão expressa de analfabetos e mulheres.",
            "A permissão para que soldados rasos e religiosos de ordens monásticas disputassem cadeiras no Senado Federal.",
            "A criação do Tribunal Superior Eleitoral para fiscalizar apurações de votos em todas as cidades do interior.",
            "A concessão automática do direito de voto a estrangeiros que desembarcassem nos portos de Santos e Salvador."
        ],
        "B",
        "A Constituição de 1891 extinguiu a exigência de renda da época imperial, porém manteve o voto aberto e barrou analfabetos e mulheres."
    ),
    # q04 - Gab C
    (
        "EM13CHS603",
        "O modelo federalista adotado na Carta de 1891 conferiu ampla autonomia aos Estados federados, permitindo-lhes:",
        [
            "Emitir passaportes próprios e declarar guerra externa contra países vizinhos sem autorização da capital.",
            "Extinguir a moeda nacional e adotar a libra esterlina britânica como padrão de pagamentos obrigatório.",
            "Contrair empréstimos financeiros no exterior e cobrar impostos exclusivos sobre a exportação de seus produtos.",
            "Manter marinhas de guerra particulares para proteger frotas pesqueiras nas águas do oceano Atlântico.",
            "Abolir tribunais de justiça locais e submeter todas as sentenças criminais aos generais do Exército."
        ],
        "C",
        "O federalismo oligárquico de 1891 deu aos Estados o direito de taxar exportações e negociar créditos externos de forma autônoma."
    ),
    # q05 - Gab D
    (
        "EM13CHS602",
        "Como funcionava a chamada Política dos Governadores concebida pelo presidente Campos Sales a partir de 1898?",
        [
            "O governo federal convocava plebiscitos anuais em praça pública para aprovar as medidas tributárias nacionais.",
            "O presidente da república nomeava generais do exército para governar todos os municípios que apresentassem greves.",
            "Os governadores provinciais dividiam suas receitas aduaneiras com comunidades indígenas do centro do país.",
            "O presidente apoiava os grupos dominantes dos Estados em troca do envio de bancadas de deputados submissas à União.",
            "As forças policiais municipais eram dissolvidas para que os comitês sindicais operários fizessem a segurança local."
        ],
        "D",
        "A Política dos Governadores consolidou um pacto de apoio mútuo: o presidente blindava os governadores e estes garantiam apoio no Congresso."
    ),
    # q06 - Gab E
    (
        "EM13CHS603",
        "A expressão aliança do 'café com leite' referia-se à alternância e ao predomínio político das oligarquias de quais Estados?",
        [
            "Rio Grande do Sul e Bahia, que controlavam as ferrovias de transporte de carne bovina para a Europa.",
            "Pernambuco e Ceará, produtores de cana e algodão que dominavam as decisões ministeriais da Fazenda.",
            "Pará e Amazonas, impulsionados pela extração do látex e pela compra de vapores fluviais de passageiros.",
            "Rio de Janeiro e Santa Catarina, polos têxteis e siderúrgicos que disputavam a liderança do comércio marítimo.",
            "São Paulo (polo cafeeiro mais rico) e Minas Gerais (maior colégio eleitoral e grande produtor de laticínios)."
        ],
        "E",
        "A aliança reunia os cafeicultores paulistas (PRP) e a elite agrária mineira (PRM), os dois Estados mais influentes da federação."
    ),
    # q07 - Gab A
    (
        "EM13CHS606",
        "O que significava o mecanismo parlamentar da 'degola' praticado pela Comissão de Verificação de Poderes da Câmara?",
        [
            "A anulação fraudulenta da diplomação de deputados oposicionistas eleitos, impedindo-os de assumir mandatos.",
            "A execução por fuzilamento militar de senadores que votassem contra os projetos orçamentários do Executivo.",
            "O confisco de bens materiais e fazendas de parlamentares que atrasassem o pagamento de tributos federais.",
            "A cassação de mandatos de prefeitos que autorizassem manifestações públicas de colonos italianos no interior.",
            "A proibição perpétua de que juristas e advogados concorressem a cargos políticos na capital da República."
        ],
        "A",
        "A Comissão Verificadora de Poderes funcionava como tribunal político, eliminando ('degolando') os candidatos eleitos da oposição."
    ),
    # q08 - Gab B
    (
        "EM13CHS602",
        "A prática do 'voto de cabresto' no meio rural da Primeira República apoiava-se fundamentalmente na:",
        [
            "Consciência ideológica de camponeses livres organizados em partidos socialistas revolucionários clandestinos.",
            "Dependência econômica e pessoal dos lavradores pobres em relação ao fazendeiro local detentor da terra.",
            "Decisão autônoma das famílias rurais tomada após leitura detalhada dos programas partidários na imprensa.",
            "Supervisão direta de fiscais enviados pela Liga das Nações para auditar as seções eleitorais sertanejas.",
            "Exigência de que cada eleitor doasse uma cabeça de gado vacum para a paróquia antes de depositar sua cédula."
        ],
        "B",
        "O voto de cabresto resultava da coerção e do clientelismo do coronel sobre trabalhadores despossuídos que viviam sob sua dependência."
    ),
    # q09 - Gab C
    (
        "EM13CHS606",
        "Qual era a principal causa para a facilidade com que as fraudes eleitorais ocorriam durante a República Velha?",
        [
            "O uso de urnas eletrônicas experimentais que eram sabotadas por operadores de telégrafo na capital federal.",
            "A obrigatoriedade de que todos os votos fossem remetidos em navios mercantes para contagem na cidade de Lisboa.",
            "A publicidade do voto aberto (não secreto), permitindo que capangas e chefes locais vigiassem a cédula do eleitor.",
            "A participação de observadores militares alemães encarregados de anular votos contrários às empresas cervejeiras.",
            "A contagem dos sufrágios feita por sorteio entre os alunos mais jovens das escolas paroquiais do município."
        ],
        "C",
        "Como o voto não era secreto, os chefes políticos e jagunços sabiam em quem o eleitor votava, permitindo perseguições e falsificações."
    ),
    # q10 - Gab D
    (
        "EM13CHS401",
        "Qual movimento sociorreligioso liderado por Antônio Conselheiro no sertão da Bahia foi destruído pelo Exército em 1897?",
        [
            "A Guerra do Contestado, travada na serra entre colonos madeireiros e monges curandeiros de Santa Catarina.",
            "A Revolta dos Malês, organizada por cativos muçulmanos letrados no centro histórico de Salvador.",
            "A Balaiada, conduzida por artesãos fabricantes de balaios e vaqueiros empobrecidos no interior maranhense.",
            "A Guerra de Canudos, que reuniu milhares de sertanejos no arraial de Belo Monte contra a miséria e a violência.",
            "O Levante da Vacina, que paralisou as ruas do Rio de Janeiro contra a campanha sanitária federal."
        ],
        "D",
        "Canudos foi um polo de resistência comunitária sertaneja massacrado por quatro expedições militares do governo republicano."
    ),
    # q11 - Gab E
    (
        "EM13CHS401",
        "A Guerra do Contestado (1912–1916), na fronteira entre Santa Catarina e Paraná, teve entre seus estopins fundamentais:",
        [
            "A invasão de tropas regulares da Argentina que tentavam anexar os portos do litoral sul do território brasileiro.",
            "A revolta de barões do café que pretendiam transferir as mudas de mudas de cafezais para áreas de clima temperado.",
            "A exigência de que todos os posseiros da região adotassem o catolicismo ortodoxo grego pregado por monges eslavos.",
            "A cobrança de dízimos alfandegários sobre a passagem de rebanhos de cavalos destinados às tropas do Uruguai.",
            "A desapropriação de terras de posseiros rurais para a ferrovia da Brazil Railway Company e a exploração de madeira."
        ],
        "E",
        "A concessão de faixas de terra para companhias estrangeiras expulsou milhares de camponeses locais, provocando a revolta messiânica."
    ),
    # q12 - Gab A
    (
        "EM13CHS603",
        "Em novembro de 1904, a população do Rio de Janeiro rebelou-se na Revolta da Vacina, impulsionada por:",
        [
            "A obrigatoriedade da imunização contra a varíola e as demolições autoritárias de cortiços na reforma Pereira Passos.",
            "A decretação do toque de recolher obrigatório para fechar todas as fábricas têxteis da zona portuária carioca.",
            "A proibição do consumo de alimentos importados para favorecer comerciantes da feira central de gado de Minas Gerais.",
            "A expulsão forçada de imigrantes italianos acusados de espalhar ideias socialistas entre os marinheiros de guerra.",
            "A introdução de tarifas sobre o transporte de bondes elétricos decidida por bancos credores da dívida inglesa."
        ],
        "A",
        "A Revolta da Vacina combinou indignação popular contra a truculência policial da vacinação com o despejo causado pelo 'bota-abaixo'."
    ),
    # q13 - Gab B
    (
        "EM13CHS602",
        "Qual reivindicação central motivou a Revolta da Chibata, deflagrada por marinheiros no Rio de Janeiro em novembro de 1910?",
        [
            "O confisco dos navios de guerra para entrega imediata aos líderes sindicais operários do Partido Comunista.",
            "O fim dos castigos corporais de açoite aplicados a marinheiros negros e a melhoria de alimentação e soldos.",
            "A concessão de títulos de nobreza militar honoríficos aos marinheiros que completassem dez anos de serviços embarcados.",
            "A proibição de que oficiais de alta patente utilizassem uniformes de gala em celebrações religiosas católicas.",
            "A obrigatoriedade de que todos os comandantes de navio fossem escolhidos por aclamação dos soldados conscritos."
        ],
        "B",
        "Liderada por João Cândido, a Revolta da Chibata exigiu a extinção dos castigos físicos cruéis herdados dos tempos da escravidão."
    ),
    # q14 - Gab C
    (
        "EM13CHS603",
        "O movimento do Tenentismo, surgido na década de 1920 entre jovens oficiais do Exército, tinha como bandeiras prioritárias:",
        [
            "A defesa da monarquia hereditária e o retorno imediato da dinastia de Bragança ao comando supremo da nação.",
            "A aliança com os barões paulistas do café para impedir a industrialização e assegurar o comércio exclusivo com a Europa.",
            "O voto secreto, a reforma do ensino público, a moralização da política e o combate às fraudes oligárquicas.",
            "A privatização de portos e ferrovias estatais para entregar o controle financeiro a grupos bancários norte-americanos.",
            "A dissolução do Exército regular em benefício das milícias de jagunços organizadas por coronéis do sertão baiano."
        ],
        "C",
        "Os tenentes contestavam o controle oligárquico da República Velha, exigindo voto secreto, instrução pública e centralização patriótica."
    ),
    # q15 - Gab D
    (
        "EM13CHS603",
        "Qual episódio marcou a primeira insurreição armada do movimento tenentista no Rio de Janeiro em julho de 1922?",
        [
            "A Revolta da Armada, quando navios bombardearam fortalezas para exigir a saída do presidente Floriano Peixoto.",
            "A Revolução Praieira, quando deputados radicais proclamaram a República Federativa em Recife.",
            "A Noite da Agonia, quando tropas imperiais cercaram e dissolveram a Assembleia Constituinte de 1823.",
            "A Revolta dos 18 do Forte de Copacabana, em que militares marcharam pela praia contra tropas legalistas.",
            "A Coluna Prestes, percorrendo milhares de quilômetros pelo interior do país pregando a revolução camponesa."
        ],
        "D",
        "O levante de 1922 no Forte de Copacabana culminou com a marcha heróica de oficiais na avenida Atlântica em protesto contra a ordem vigente."
    ),
    # q16 - Gab E
    (
        "EM13CHS606",
        "O que foi a Coluna Prestes (1925–1927), movimento armado que percorreu mais de vinte e cinco mil quilômetros no interior brasileiro?",
        [
            "Um regimento de mercenários estrangeiros contratados pela oligarquia paulista para assassinar fazendeiros mineiros rivais.",
            "Uma tropa de choque do Ministério da Guerra voltada a reprimir as greves anarquistas nos galpões operários de São Paulo.",
            "Uma caravana de missionários salesianos que pretendia construir capelas e escolas técnicas em vilas seringueiras do Acre.",
            "Uma expedição científica chefiada por geólogos alemães para mapear depósitos minerais de ferro no Quadrilátero Ferrífero.",
            "Uma marcha militar guerrilheira que combateu forças legalistas, denunciando as mazelas e a opressão da República Velha."
        ],
        "E",
        "Liderada por Luís Carlos Prestes e Miguel Costa, a marcha percorreu o interior buscando conscientizar as populações contra as oligarquias."
    ),
    # q17 - Gab A
    (
        "EM13CHS401",
        "Qual evento cultural realizado na cidade de São Paulo em fevereiro de 1922 propôs a ruptura estética com o tradicionalismo acadêmico?",
        [
            "A Semana de Arte Moderna, que reuniu intelectuais e artistas no Teatro Municipal em defesa da identidade nacional renovada.",
            "A Convenção Republicana de Itu, fundadora do Partido Republicano Paulista contrário à monarquia escravista.",
            "O Primeiro Congresso Eucarístico Nacional, organizado pela Igreja Católica para conter a influência positivista.",
            "O Festival de Ópera do Rio de Janeiro, promovido pela corte imperial para homenagear compositores italianos clássicos.",
            "A Conferência da Paz de Versalhes, destinada a demarcar as fronteiras dos países derrotados na Grande Guerra Mundial."
        ],
        "A",
        "A Semana de Arte Moderna de 1922 contestou o parnasianismo e a cultura oligárquica, buscando uma arte genuinamente brasileira e experimental."
    ),
    # q18 - Gab B
    (
        "EM13CHS603",
        "Qual fator conjuntural quebrou o pacto político do café com leite nas eleições presidenciais brasileiras de 1930?",
        [
            "A decisão do governo de Minas Gerais de proclamar a secessão territorial e adotar a moeda argentina.",
            "A indicação de outro paulista (Júlio Prestes) pelo presidente paulista Washington Luís, contrariando o revezamento com Minas.",
            "A assinatura de tratado militar secreto entre oficiais da Marinha do Rio de Janeiro e generais legalistas do Uruguai.",
            "O confisco de todos os bens materiais dos cafeicultores paulistas pela bancada parlamentar gaúcha em Brasília.",
            "A vitória eleitoral incontestada de candidatos socialistas apoiados pelos sindicatos ferroviários de Santos."
        ],
        "B",
        "Washington Luís quebrou o acordo tradicional ao não indicar um candidato mineiro, levando Minas Gerais a se aliar ao Rio Grande do Sul."
    ),
    # q19 - Gab C
    (
        "EM13CHS603",
        "A Aliança Liberal, formada para disputar o pleito de 1930 contra a candidatura oficial de Júlio Prestes, reuniu as elites de quais Estados?",
        [
            "Bahia, Ceará e Rio Grande do Norte, chefiados por usineiros de açúcar do litoral nordestino.",
            "São Paulo, Santa Catarina e Amazonas, apoiados pela imprensa conservadora da capital federal.",
            "Minas Gerais, Rio Grande do Sul e Paraíba, lançando a chapa oposicionista encabeçada por Getúlio Vargas.",
            "Pará, Mato Grosso e Goiás, integrados por generais veteranos da Guerra da Tríplice Aliança no Prata.",
            "Paraná, Maranhão e Piauí, liderados por grandes exportadores de algodão herbáceo e carne bovina."
        ],
        "C",
        "A Aliança Liberal uniu as oligarquias dissidentes (RS, MG e PB), que lançaram Getúlio Vargas para presidente e João Pessoa para vice."
    ),
    # q20 - Gab D
    (
        "EM13CHS603",
        "Qual acontecimento trágico em julho de 1930 serviu de estopim emocional e político para a deflagração armada da Revolução de 1930?",
        [
            "O bombardeio aéreo dos galpões industriais do bairro do Brás realizado por aviões militares do Exército.",
            "A morte repentina do ex-presidente Rodrigues Alves em virtude do surto letal da gripe espanhola na capital.",
            "A invasão dos palácios governamentais de Belo Horizonte por soldados voluntários comandados pela polícia paulista.",
            "O assassinato de João Pessoa, governador da Paraíba e candidato a vice-presidente na chapa de Getúlio Vargas.",
            "A prisão arbitrária do Marechal Deodoro da Fonseca por ordem judicial expedida pelo Supremo Tribunal Federal."
        ],
        "D",
        "Embora ligado a disputas locais paraibanas, o assassinato de João Pessoa foi explorado pela Aliança Liberal como atentado político federal."
    ),
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS602",
        "Na obra clássica 'Coronelismo, Enxada e Voto', o jurista Victor Nunes Leal conceitua o coronelismo como:",
        [
            "Um modelo despótico arcaico mantido pela ausência completa de constituições escritas ou leis na República.",
            "Uma revolução permanente de trabalhadores rurais que utilizavam a violência de enxadas para tomar latifúndios.",
            "A dominação imperial continuada de comandantes da Guarda Nacional que exerciam justiça privada sem qualquer limite.",
            "Uma forma de anarquia agrária em que os bandos de cangaceiros governavam os municípios com aprovação popular.",
            "Um compromisso entre o poder privado decadente dos proprietários rurais e o poder público fortalecido do Estado."
        ],
        "E",
        "Victor Nunes Leal demonstra que o coronelismo não é apenas tirania privada, mas uma troca recíproca entre fazendeiros e governos estaduais."
    ),
    # q22 - Gab A
    (
        "EM13CHS601",
        "A distinção sociológica estabelecida por Maria Isaura Pereira de Queiroz entre 'coronelismo' e 'mandonismo' reside no fato de que:",
        [
            "O mandonismo é uma prática pessoal e histórica contínua de mando senhorial, enquanto o coronelismo é um sistema da Primeira República.",
            "O coronelismo existiu exclusivamente no período colonial açucareiro, enquanto o mandonismo nasceu com as fábricas paulistas.",
            "O mandonismo refere-se apenas ao poder de generais do exército, enquanto o coronelismo limitava-se aos padres do sertão nordestino.",
            "O coronelismo baseava-se em leis socialistas aprovadas no Congresso, enquanto o mandonismo era praticado por piratas fluviais.",
            "Ambos os termos são sinônimos perfeitos que designam o mesmo fenômeno político sem qualquer diferença cronológica ou analítica."
        ],
        "A",
        "A autora esclarece que o mandonismo atravessa os séculos como chefia pessoal, ao passo que o coronelismo dependeu da máquina federativa de 1891."
    ),
    # q23 - Gab B
    (
        "EM13CHS603",
        "Por qual mecanismo institucional o federalismo oligárquico da Constituição de 1891 desarmou a capacidade de intervenção do governo central?",
        [
            "Determinou que o presidente só poderia governar caso obtivesse aprovação unânime de todas as câmaras municipais.",
            "Restringiu a decretação de estado de sítio e a intervenção federal nos Estados a situações estritamente delimitadas.",
            "Proibiu o Exército federal de manter armamentos pesados, canhões ou regimentos de cavalaria aquartelados nas províncias.",
            "Obrigou a transferência do gabinete presidencial a cada seis meses para capitais de Estados diferentes por rodízio.",
            "Subordinou a polícia civil das capitais ao julgamento direto de juízes de paz eleitos pelas cooperativas camponesas."
        ],
        "B",
        "A Carta de 1891 limitou a intervenção da União nos Estados, consolidando o controle quase absoluto dos governadores sobre suas regiões."
    ),
    # q24 - Gab C
    (
        "EM13CHS606",
        "A 'fabricação das eleições' no nível municipal da Primeira República contava com a utilização corriqueira de expedientes como:",
        [
            "O comparecimento obrigatório de jurados estrangeiros indicados pelo parlamento britânico para abrir os lacres.",
            "A checagem de impressões digitais de todos os eleitores por meio de microscópios instalados nos cartórios de paz.",
            "A inclusão de nomes de cidadãos falecidos ou ausentes nas listas de votantes pelas mesas eleitorais controladas pelo coronel.",
            "A publicação diária das intenções de voto em jornais de grande circulação para garantir a transparência cívica.",
            "A exigência de que todos os votantes soubessem traduzir artigos da constituição para o latim clássico antes do sufrágio."
        ],
        "C",
        "A fraude municipal envolvia eleitores fantasmas ('votos do além'), troca de atas, adulteração de cédulas e intimidação armada de rivais."
    ),
    # q25 - Gab D
    (
        "EM13CHS401",
        "Em 'Os Sertões', Euclides da Cunha analisa o massacre de Canudos e formula uma contundente crítica ao classificar a campanha militar como:",
        [
            "Uma vitória gloriosa da democracia civilizada sobre tribos bárbaras leais a governantes despóticos da Europa oriental.",
            "Um exercício de treinamento rotineiro de jovens recrutas do exército que agiram estritamente dentro da legalidade cívica.",
            "Uma demonstração exemplar da superioridade racial dos generais do litoral sobre as populações mestiças do interior.",
            "Um crime de Estado executado pela civilização litorânea contra uma comunidade sertaneja abandonada e incompreendida.",
            "Um motim militar financiado por comerciantes ingleses para expulsar pecuaristas brasileiros das margens do sertão baiano."
        ],
        "D",
        "Euclides da Cunha denunciou a brutalidade irracional da República, que tratou como conspiração monarquista o desespero de sertanejos famintos."
    ),
    # q26 - Gab E
    (
        "EM13CHS603",
        "Durante a Revolta da Armada (1893–1894), a Marinha de Guerra rebelou-se contra Floriano Peixoto expressando ressentimentos decorrentes de:",
        [
            "A recusa do presidente em vender os navios encouraçados para a esquadra dos Estados Unidos durante o conflito.",
            "A imposição de salários menores para os almirantes de corte em benefício de marinheiros conscritos alforriados.",
            "A determinação governamental de transferir a sede da Armada para as margens do rio Amazonas na fronteira com o Peru.",
            "A exigência de que todos os marinheiros regulares se alistassem como soldados rasos de infantaria nos pampas gaúchos.",
            "O domínio do Exército sobre o novo regime republicano e o isolamento político da oficialidade naval aristocrática."
        ],
        "E",
        "A Armada, historicamente ligada à elite monárquica e ao elitismo aristocrático, rebelou-se contra o predomínio militar positivista do Exército."
    ),
    # q27 - Gab A
    (
        "EM13CHS603",
        "A Revolução Federalista no Rio Grande do Sul (1893–1895) caracterizou-se pelo sangrento confronto civil travado entre:",
        [
            "Os maragatos (federalistas liberais que queriam parlamentarismo) e os pica-paus ou chimangos (republicanos castilhistas autoritários).",
            "Os industriais de calçados alemães e os imigrantes italianos que trabalhavam nas vinícolas das encostas da serra.",
            "Os escravizados fugitivos que defendiam a abolição e os estancieiros criadores de gado leais ao imperador Dom Pedro II.",
            "Os oficiais generais da Marinha britânica e os comerciantes mascates que vendiam produtos têxteis em Porto Alegre.",
            "Os líderes religiosos luteranos e os sacerdotes jesuítas pelo controle de colégios públicos situados na fronteira platina."
        ],
        "A",
        "A disputa envolveu os maragatos de Silveira Martins contra os castilhistas de Júlio de Castilhos, apoiados pelo presidente Floriano Peixoto."
    ),
    # q28 - Gab B
    (
        "EM13CHS401",
        "O Convênio de Taubaté (1906) representou um marco na política econômica da Primeira República ao consagrar:",
        [
            "A proibição definitiva da plantação de cafezais em todo o território das províncias do norte do país.",
            "A política de valorização estatal do café mediante a compra e estocagem de excedentes com empréstimos externos.",
            "A criação de impostos pesados sobre a exportação de grãos para financiar a fundação de indústrias automotivas.",
            "A transferência das fazendas falidas de café para comunidades camponesas sob a supervisão do Banco do Brasil.",
            "O tabelamento obrigatório dos preços da farinha de mandioca e do arroz nos mercados municipais da capital."
        ],
        "B",
        "Pelo acordo de Taubaté, os governos de SP, MG e RJ compravam a produção excedente para manter os preços elevados no mercado mundial."
    ),
    # q29 - Gab C
    (
        "EM13CHS603",
        "A Campanha Civilista de 1910 constituiu um momento singular de disputa eleitoral na República Velha porque:",
        [
            "Reuniu operários fabris e líderes anarquistas na defesa da coletivização imediata dos transportes marítimos e portuários.",
            "Promoveu o fechamento temporário do Congresso Nacional para que os juízes do Supremo Tribunal escolhessem o presidente.",
            "Mobilizou a sociedade civil em torno da candidatura de Rui Barbosa contra o militarismo do Marechal Hermes da Fonseca.",
            "Defendeu a coroação de um imperador austríaco para restaurar a ordem e acabar com os motins de marinheiros no Rio.",
            "Exigiu que todos os Estados membros da federação adotassem constituições estaduais idênticas redigidas em Belo Horizonte."
        ],
        "C",
        "Rui Barbosa liderou a campanha civilista percorrendo o país em defesa das liberdades civis contra a candidatura militar de Hermes da Fonseca."
    ),
    # q30 - Gab D
    (
        "EM13CHS602",
        "Em 'Os Bestializados', o historiador José Murilo de Carvalho analisa o comportamento da população carioca na proclamação da República destacando:",
        [
            "A intensa mobilização revolucionária de operários e ex-escravizados que invadiram os quartéis em festa patriótica.",
            "O comparecimento voluntário de milhões de eleitores às urnas no mesmo dia do golpe para aprovar a mudança de regime.",
            "A recusa sistemática dos soldados do exército em marchar sobre o ministério imperial sem ordem escrita da Igreja.",
            "A apatia e o distanciamento do povo comum, que assistiu à movimentação militar como se fora um simples desfile.",
            "A greve geral decretada pelos sindicatos ferroviários que paralisou a distribuição de alimentos na Corte da Guanabara."
        ],
        "D",
        "O autor resgata a frase de Aristides Lobo para evidenciar a exclusão das massas populares no nascimento da República brasileira."
    ),
    # q31 - Gab E
    (
        "EM13CHS603",
        "A reação tenentista em São Paulo na Revolta de 1924, comandada pelo general Isidoro Dias Lopes, resultou em:",
        [
            "A tomada permanente do governo paulista e a expulsão definitiva de todos os barões do café do território nacional.",
            "O bombardeio naval ordenado pela corte de Londres contra as fortalezas militares situadas no litoral de Santos.",
            "A aprovação imediata do sufrágio universal feminino e a reforma agrária integral em todos os municípios paulistas.",
            "A proclamação da independência da província de São Paulo com apoio financeiro e diplomático da Argentina.",
            "A ocupação armada da capital por quase um mês, severo bombardeio governamental e a posterior junção na Coluna Prestes."
        ],
        "E",
        "Após combates violentos na cidade de São Paulo, os rebeldes retiraram-se para o interior e uniram-se aos gaúchos para formar a Coluna Prestes."
    ),
    # q32 - Gab A
    (
        "EM13CHS606",
        "A fundação do Partido Comunista do Brasil (PCB) em março de 1922 refletiu um novo contexto social caracterizado por:",
        [
            "O crescimento do operariado urbano decorrente do surto industrial e o impacto internacional da Revolução Russa de 1917.",
            "A aliança política formal firmada entre grandes fazendeiros escravistas e diplomatas da corte imperial alemã.",
            "A tentativa dos oficiais da Guarda Nacional de organizar um partido político subordinado aos padres jesuítas.",
            "O desinteresse total dos trabalhadores das fábricas por greves, preferindo a obediência aos chefes de oficinas.",
            "A extinção definitiva dos sindicatos de gráficos e sapateiros por decretos de anistia emitidos pelo Congresso."
        ],
        "A",
        "O PCB nasceu em Niterói sob a inspiração do bolchevismo soviético e do avanço das mobilizações operárias nas principais cidades brasileiras."
    ),
    # q33 - Gab B
    (
        "EM13CHS603",
        "Qual papel os jornais da época desempenharam no episódio das chamadas 'cartas falsas' atribuídas a Artur Bernardes em 1921?",
        [
            "Provocaram a desistência imediata de todos os candidatos militares que disputavam eleições para a presidência da República.",
            "Insultavam os militares e o Marechal Hermes da Fonseca, acirrando o ódio da oficialidade do Exército contra as oligarquias.",
            "Denunciavam um plano secreto de oficiais da Marinha para assassinar os membros do Supremo Tribunal de Justiça.",
            "Comprovavam a existência de depósitos bancários secretos pertencentes a ministros civis em bancos de Zurique.",
            "Exaltavam a harmonia exemplar entre generais do exército e os cafeicultores que controlavam o Partido Republicano Paulista."
        ],
        "B",
        "As cartas forjadas publicadas no Correio da Manhã ofendiam os militares e geraram enorme indignação armada, preparando o terreno para 1922."
    ),
    # q34 - Gab C
    (
        "EM13CHS602",
        "A prática de 'degolar' parlamentares da oposição baseava-se em um dispositivo regimental que conferia à Câmara dos Deputados o poder de:",
        [
            "Determinar o fuzilamento sumário de juízes de paz que permitissem o voto de analfabetos no interior dos Estados.",
            "Requisitar esquadrões de cavalaria da Marinha de Guerra para prender candidatos derrotados nas seções eleitorais.",
            "Julgar soberanamente a validade dos diplomas e eleições de seus próprios membros antes de empossá-los.",
            "Suspender os mandatos de governadores que se recusassem a enviar remessas financeiras para o tesouro nacional.",
            "Submeter todas as atas eleitorais municipais ao veredito emitido pelo embaixador dos Estados Unidos na capital."
        ],
        "C",
        "Ao verificar os títulos dos eleitos, a maioria governista da Câmara simplesmente invalidava os diplomas de opositores sob alegação de fraude."
    ),
    # q35 - Gab D
    (
        "EM13CHS401",
        "O fenômeno do Cangaço no sertão nordestino, associado a bandos armados como o de Lampião, é interpretado pela sociologia como:",
        [
            "Uma vanguarda militar comunista treinada no exterior para implantar a coletivização de terras no sertão.",
            "Um movimento pacifista de vaqueiros letrados que reivindicava a construção de escolas primárias em feiras livres.",
            "Uma força auxiliar regular criada pelo Ministério da Guerra para combater as tropas rebeldes da Coluna Prestes.",
            "Uma expressão de banditismo social em resposta à extrema concentração fundiária, à seca e à ausência da justiça estatal.",
            "Uma irmandade religiosa devota que pretendia fundar um Estado teocrático subordinado às autoridades do Vaticano."
        ],
        "D",
        "O Cangaço refletiu a violência endêmica de uma sociedade agrária opressiva, oscilando entre o crime, a vingança e alianças com coronéis."
    ),
    # q36 - Gab E
    (
        "EM13CHS603",
        "Durante o governo de Artur Bernardes (1922–1926), a República Velha viveu em quase permanente estado de sítio motivado por:",
        [
            "A invasão de frotas navais mercantes da Alemanha que tentavam capturar prisioneiros de guerra no litoral fluminense.",
            "A revolta generalizada dos juízes togados que se recusavam a aplicar sentenças condenatórias aos líderes do PRP.",
            "A deserção de todos os regimentos de artilharia para proclamar a independência soberana da Bacia Amazônica.",
            "A quebra da Bolsa de Valores de Nova York que paralisou imediatamente todas as colheitas agrícolas de café.",
            "A intensa agitação tenentista, a marcha da Coluna Prestes e a oposição sistemática de setores civis descontentes."
        ],
        "E",
        "O governo Bernardes enfrentou rebeliões militares contínuas (1922 e 1924), governando sob censura à imprensa e perseguições políticas."
    ),
    # q37 - Gab A
    (
        "EM13CHS602",
        "Como a rede de compadrio e apadrinhamento operava na base municipal do coronelismo para garantir a disciplina eleitoral?",
        [
            "O coronel oferecia favores materiais, remédios e proteção policial, exigindo em contrapartida a submissão nas urnas.",
            "O grande fazendeiro organizava assembleias sindicais secretas para orientar os colonos a votarem contra o governo.",
            "O proprietário rural financiava viagens marítimas de estudos na Europa para os filhos de todos os agregados pobres.",
            "O chefe político local distribuía títulos de terras legalmente registrados para cada família de lavradores sertanejos.",
            "O fazendeiro era obrigado pela lei municipal a dividir metade de seus lucros anuais com os trabalhadores do eito."
        ],
        "A",
        "As relações clientelistas de compadrio transformavam a dependência do morador em obrigação moral e eleitoral para com o coronel protetor."
    ),
    # q38 - Gab B
    (
        "EM13CHS603",
        "A criação das 'volantes' policiais pelo poder público durante a República Velha no Nordeste tinha como função central:",
        [
            "Supervisionar a vacinação obrigatória de crianças e idosos nas aldeias indígenas situadas no vale do São Francisco.",
            "Perseguir e exterminar os bandos de cangaceiros que desafiavam a ordem e a autoridade dos grandes fazendeiros.",
            "Garantir a contagem transparente das cédulas eleitorais contra as adulterações praticadas por juízes de paz.",
            "Proteger os pequenos posseiros rurais contra as invasões de terras conduzidas por companhias ferroviárias inglesas.",
            "Impedir a prisão de líderes sindicais operários que fugiam da repressão policial deflagrada na capital da República."
        ],
        "B",
        "As volantes eram pequenos destacamentos militares móveis encarregados de caçar os grupos de cangaceiros nos sertões nordestinos."
    ),
    # q39 - Gab C
    (
        "EM13CHS401",
        "A crise econômica decorrente da Grande Depressão de 1929 impactou drasticamente a ordem oligárquica brasileira porque:",
        [
            "Provocou a suspensão da imigração de colonos europeus e a imediata reintrodução do tráfico de escravizados africanos.",
            "Forçou o governo imperial britânico a fechar todas as agências bancárias que operavam empréstimos em Belo Horizonte.",
            "Derrubou os preços internacionais do café e fechou mercados externos, inviabilizando a sustentação financeira do setor cafeeiro.",
            "Determinou a queima imediata de todas as fábricas têxteis paulistas por exigência dos banqueiros de Wall Street.",
            "Impediu que os Estados produtores de gado vendessem charque para os portos da França e dos Países Baixos."
        ],
        "C",
        "Com o colapso de Wall Street, as exportações de café desabaram, gerando crise de divisas e acelerando a ruptura política entre as elites."
    ),
    # q40 - Gab D
    (
        "EM13CHS603",
        "A vitória da Revolução de 1930 representou o fim da Primeira República brasileira ao determinar:",
        [
            "A proclamação da República Socialista dos Conselhos Operários chefiada pelos líderes sindicais do porto de Santos.",
            "O retorno de Dom Pedro II ao trono imperial e a restituição de todos os poderes do Conselho de Estado monárquico.",
            "A dissolução do Exército nacional e a transferência da segurança pública para milícias organizadas por juízes de paz.",
            "A deposição de Washington Luís, a anulação da posse de Júlio Prestes e a entrega do poder a Getúlio Vargas.",
            "A declaração de independência internacional de todos os Estados do Nordeste reunidos na Confederação do Equador."
        ],
        "D",
        "O levante armado de outubro de 1930 impediu a posse do candidato eleito Júlio Prestes e empossou Getúlio Vargas no Palácio do Catete."
    ),
]

# 20 Difíceis (q41-q60)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS602",
        "Ao examinar a engrenagem institucional da Política dos Governadores de Campos Sales, conclui-se que o sistema assegurava a estabilidade oligárquica através de:",
        [
            "Um equilíbrio democrático genuíno onde os partidos de oposição alternavam mandatos federais a cada biênio legislativo.",
            "A subordinação do Ministério da Fazenda às deliberações de uma comissão de fiscais sindicais eleita pelos operários cariocas.",
            "A realização de auditorias internacionais compulsórias sobre todas as contas públicas dos municípios do interior paulista.",
            "A outorga do direito de voto secreto exclusivo aos coronéis detentores de grandes latifúndios de cana-de-açúcar.",
            "Um pacto piramidal fechado em que o poder federal legitimava as oligarquias estaduais em troca de maioria parlamentar dócil."
        ],
        "E",
        "- **Etapa 1:** Analisar a arquitetura política montada por Campos Sales para superar a instabilidade dos governos militares anteriores.\n- **Etapa 2:** Identificar a articulação dos três níveis de poder: presidência da República, governos estaduais e coronéis municipais.\n- **Etapa 3:** Concluir que a garantia mútua de não intervenção federal e lealdade no Congresso blindava as oligarquias contra dissidências."
    ),
    # q42 - Gab A
    (
        "EM13CHS601",
        "A tese de Victor Nunes Leal em 'Coronelismo, Enxada e Voto' desconstrói a ideia simplista de que o coronel exercia autoridade ilimitada ao evidenciar que:",
        [
            "O poder do coronel era vulnerável e dependia do apoio do Estado para nomear delegados, juízes e obter recursos para obras.",
            "Os coronéis eram líderes religiosos eleitos por aclamação que renunciavam ao uso de forças armadas de capangas e jagunços.",
            "O avanço das leis trabalhistas urbanas retirou imediatamente a força de trabalho camponesa do controle das fazendas rurais.",
            "Os grandes fazendeiros obedeciam fielmente às decisões das câmaras municipais compostas por agregados e meeiros pobres.",
            "A autoridade agrária restringia-se ao cultivo de alimentos, sendo vedada qualquer intervenção senhorial nas eleições locais."
        ],
        "A",
        "- **Etapa 1:** Compreender a abordagem sociológica e jurídica de Victor Nunes Leal sobre o coronelismo oitocentista e republicano.\n- **Etapa 2:** Perceber a decadência econômica relativa do latifúndio tradicional frente à urbanização e à centralização burocrática.\n- **Etapa 3:** Reconhecer que o coronel só mantinha o prestígio local porque o governo estadual lhe delegava a gestão da máquina pública municipal."
    ),
    # q43 - Gab B
    (
        "EM13CHS603",
        "A contradição histórica entre o liberalismo formal da Constituição de 1891 e a realidade sociopolítica da Primeira República manifestava-se em:",
        [
            "Proclamação de direitos operários avançados que foram fielmente aplicados nos galpões fabris e oficinas mecânicas do país.",
            "Instituição teórica de uma república democrática universal convivendo com o voto aberto, fraudes massivas e exclusão popular.",
            "Criação de um Estado laico rigoroso que, no entanto, entregava o comando do Supremo Tribunal a cardeais da cúria romana.",
            "Defesa intransigente do livre mercado capitalista que resultou na imediata abolição de todas as tarifas alfandegárias de portos.",
            "Previsão de um modelo unitário centralizado que foi sabotado por revoltas camponesas messiânicas nas capitais do Sul."
        ],
        "B",
        "- **Etapa 1:** Confrontar a letra jurídica da Constituição de 1891 (presidencialismo, separação de poderes, liberdades civis) com a prática real.\n- **Etapa 2:** Analisar os mecanismos excludentes: proibição do voto ao analfabeto e manutenção da coação pelo voto não secreto.\n- **Etapa 3:** Concluir que a cidadania republicana permaneceu restrita a uma fração ínfima da sociedade, mantendo a grande maioria na marginalidade."
    ),
    # q44 - Gab C
    (
        "EM13CHS401",
        "A destruição violenta do arraial de Canudos (1897) e do Contestado (1916) revela que a República brasileira tratava movimentos messiânicos rurais como:",
        [
            "Parceiros estratégicos para a expansão da reforma agrária e da distribuição justa de terras comunais no interior sertanejo.",
            "Núcleos de vanguarda revolucionária proletária que deveriam ser incorporados aos ministérios civis da capital federal.",
            "Ameaças intoleráveis à ordem republicana e ao latifúndio que precisavam ser aniquiladas pela força destrutiva das armas.",
            "Missões colonizadoras autônomas que tinham o direito de cunhar moedas próprias com a autorização do Ministério da Fazenda.",
            "Agremiações cívicas legítimas cuja autonomia jurídica era protegida por tratados internacionais assinados na Europa."
        ],
        "C",
        "- **Etapa 1:** Analisar o perfil social das comunidades de Canudos e Contestado: camponeses marginalizados que buscavam sobrevivência e fé.\n- **Etapa 2:** Observar a reação histerizada das elites oligárquicas, que taxavam os sertanejos de 'fanáticos monarquistas' rebeldes.\n- **Etapa 3:** Constatar que o Estado utilizou a guerra de extermínio para reafirmar a soberania e a inviolabilidade da grande propriedade."
    ),
    # q45 - Gab D
    (
        "EM13CHS606",
        "A análise da Comissão Verificadora de Poderes como 'filtro oligárquico' da Câmara dos Deputados comprova que o Legislativo republicano funcionava para:",
        [
            "Fiscalizar com total independência moral todos os atos administrativos praticados pelo presidente da República.",
            "Garantir a representação paritária de todas as etnias e classes sociais que compunham a população nacional.",
            "Auditar as despesas militares do Ministério da Marinha impedindo gastos supérfluos com festas oficiais na capital.",
            "Homologar acordos prévios das elites e barrar vozes dissidentes através da impugnação arbitrária de opositores.",
            "Estimular a formação de uma vibrante federação partidária operária com assento permanente em comissões temáticas."
        ],
        "D",
        "- **Etapa 1:** Compreender o funcionamento do processo de diplomação eleitoral sob a regência do artigo da Câmara.\n- **Etapa 2:** Analisar o papel da 'degola' como mecanismo institucionalizado de eliminação de deputados oposicionistas legitimamente eleitos.\n- **Etapa 3:** Concluir que o Congresso era transformado em caixa de ressonância das oligarquias dominantes, impossibilitando reformas pelo voto."
    ),
    # q46 - Gab E
    (
        "EM13CHS603",
        "O impacto da Revolta da Chibata (1910) sobre o pensamento social brasileiro consiste em desmascarar a modernização republicana ao expor:",
        [
            "A incapacidade de oficiais da Armada em pilotar os navios de guerra modernos comprados na Inglaterra.",
            "O plano de marinheiros rebelados para bombardear a cidade de Santos e anexar as lavouras cafeeiras aos pampas.",
            "A total inexistência de preconceito racial nas forças armadas do país após a assinatura da Lei Áurea de 1888.",
            "A cooperação fraterna entre comandantes navais aristocráticos e marinheiros recrutados em praças sertanejas.",
            "A persistência de práticas escravocratas e castigos físicos bárbaros no seio das instituições de ponta do Estado nacional."
        ],
        "E",
        "- **Etapa 1:** Contextualizar o episódio: a compra de encouraçados ultramodernos ('Minas Gerais' e 'São Paulo') pela República.\n- **Etapa 2:** Perceber a brutal defasagem humana: tecnologia bélica de ponta convivendo com o uso da chibata contra marinheiros negros e pobres.\n- **Etapa 3:** Identificar que a revolta liderada por João Cândido evidenciou a continuidade da herança escravista no novo regime republicano."
    ),
    # q47 - Gab A
    (
        "EM13CHS401",
        "Ao correlacionar a reforma urbana do Rio de Janeiro de Pereira Passos (1902–1906) com a Revolta da Vacina (1904), constata-se que a modernização da capital:",
        [
            "Priorizou a estética e a circulação de capitais, empurrando as populações pobres dos cortiços para os morros e periferias.",
            "Construiu vilas residenciais populares e gratuitas no centro da cidade para abrigar todos os operários e estivadores.",
            "Preservou integralmente os casarões coloniais históricos para incentivar o turismo cultural de viajantes estrangeiros.",
            "Subordinou a engenharia de trânsito à aprovação prévia em assembleias sindicais convocadas pela Federação Operária.",
            "Eliminou em definitivo a febre amarela e a varíola sem recorrer a qualquer tipo de coação policial sobre os cidadãos."
        ],
        "A",
        "- **Etapa 1:** Analisar o projeto urbanístico e higienista inspirado no modelo parisiense do Barão Haussmann.\n- **Etapa 2:** Observar a violência do 'bota-abaixo': destruição de moradias coletivas populares sem indenização adequada.\n- **Etapa 3:** Concluir que a imposição autoritária da vacina agiu como detonador de uma revolta popular contra a exclusão social e espacial."
    ),
    # q48 - Gab B
    (
        "EM13CHS603",
        "A ideologia do Tenentismo nos anos 1920 apresentava uma postura contraditória em relação à democracia ao defender:",
        [
            "O retorno imediato do voto censitário baseado na posse de escravizados para excluir comerciantes estrangeiros.",
            "A moralização cívica e o voto secreto através de uma ditadura modernizadora conduzida por uma vanguarda militar patriótica.",
            "A dissolução do Exército federal para entregar a defesa das fronteiras a sindicatos operários anarquistas.",
            "O apoio incondicional à autonomia fiscal dos barões paulistas do café para manter os privilégios das exportações.",
            "A entrega da administração das jazidas minerais nacionais a companhias de exploração dos Estados Unidos."
        ],
        "B",
        "- **Etapa 1:** Analisar o programa tenentista: crítica feroz à politicagem oligárquica, defesa da instrução pública e do voto secreto.\n- **Etapa 2:** Identificar a concepção de mudança: descrença na capacidade de organização autônoma das massas populares desprovidas de instrução.\n- **Etapa 3:** Constatar que os oficiais viam o Exército como única corporação capaz de regenerar a nação de cima para baixo por via autoritária."
    ),
    # q49 - Gab C
    (
        "EM13CHS606",
        "Em 'A República Velha: instituições e classes sociais', o historiador Edgard Carone demonstra que o pacto oligárquico manteve-se estável porque:",
        [
            "A economia brasileira diversificou-se rapidamente, superando a dependência do café logo na década de 1890.",
            "Os trabalhadores do campo e das cidades tinham seus direitos trabalhistas garantidos por fiscais do Ministério do Trabalho.",
            "A elite agroexportadora controlava o aparelho de Estado, usando recursos públicos para socializar seus prejuízos privados.",
            "Os partidos políticos nacionais possuíam diretórios democráticos ativos em todos os municípios da federação.",
            "A Igreja Católica administrava a arrecadação de tributos aduaneiros sob rigorosa fiscalização parlamentar."
        ],
        "C",
        "- **Etapa 1:** Analisar a simbiose entre classe dominante cafeeira e poder estatal na Primeira República.\n- **Etapa 2:** Examinar medidas como o Convênio de Taubaté: o Estado endividava-se no exterior para socorrer fazendeiros em crises de superprodução.\n- **Etapa 3:** Concluir que o Estado oligárquico funcionava como comitê gestor dos negócios agrários, transferindo os custos para toda a sociedade."
    ),
    # q50 - Gab D
    (
        "EM13CHS401",
        "O impacto da Semana de Arte Moderna de 1922 sobre a cultura brasileira residiu em articular modernismo estético e crítica social ao:",
        [
            "Exaltar os tratados de aliança militar assinados com a corte de Portugal e defender o retorno ao classicismo renascentista.",
            "Impor o ensino exclusivo da língua inglesa nas escolas para acelerar a inserção do país no comércio internacional.",
            "Exigir a destruição das tipografias e fábricas de papel para preservar a tradição exclusivamente oral dos povos sertanejos.",
            "Romper com a subserviência colonial aos padrões europeus, propondo a deglutição crítica de influências externas na identidade nacional.",
            "Defender o fechamento de teatros e museus públicos para economizar recursos fiscais durante a crise do café."
        ],
        "D",
        "- **Etapa 1:** Compreender a proposta antropofágica e modernista sintetizada por Oswald de Andrade e Mário de Andrade em 1922.\n- **Etapa 2:** Confrontar a retórica do beletrismo acadêmico parnasiano (típico da elite oligárquica) com a busca de uma linguagem viva e miscigenada.\n- **Etapa 3:** Reconhecer que o movimento inaugurou uma reflexão profunda sobre o que significava ser brasileiro no século XX."
    ),
    # q51 - Gab E
    (
        "EM13CHS603",
        "A Coluna Prestes (1925–1927), apesar de não ter conseguido derrubar o presidente Artur Bernardes, produziu enorme impacto político ao:",
        [
            "Entregar o controle das fronteiras do extremo sul do país às tropas de choque do governo constitucional do Uruguai.",
            "Convencer todos os governadores da federação a renunciarem a seus mandatos em benefício de oficiais generais da Marinha.",
            "Exigir o imediato retorno da escravidão nas fazendas de café paulistas para forçar o apoio da aristocracia rural ao levante.",
            "Impor a divisão pacífica das terras comunais da Bacia do Prata entre soldados desertores da Guerra do Paraguai.",
            "Desmoralizar a capacidade repressiva do governo federal e difundir pelo interior o sentimento de revolta contra a opressão oligárquica."
        ],
        "E",
        "- **Etapa 1:** Acompanhar a rota militar e a tática de guerra de movimento da Coluna liderada por Prestes e Miguel Costa.\n- **Etapa 2:** Analisar a incapacidade das forças do Exército e das polícias estaduais em encurralar a marcha guerrilheira por dois anos.\n- **Etapa 3:** Concluir que a Coluna funcionou como mito político e catalisador da crise institucional que culminaria na Revolução de 1930."
    ),
    # q52 - Gab A
    (
        "EM13CHS602",
        "A relação entre a política do café com leite e o predomínio de São Paulo e Minas Gerais expressava uma dinâmica na qual:",
        [
            "O poder econômico do café paulista somava-se à força eleitoral da bancada mineira para controlar o colégio eleitoral.",
            "A produção açucareira mineira subordinava as ferrovias paulistas através de decretos do Ministério dos Transportes.",
            "O café paulista era vendido exclusivamente para abastecer as padarias e fábricas de queijo do interior de Minas Gerais.",
            "Os governadores mineiros indicavam todos os generais do Exército, enquanto os paulistas controlavam a Igreja Católica.",
            "As duas oligarquias concordaram em proibir a criação de partidos oposicionistas em todos os Estados do Norte e do Sul."
        ],
        "A",
        "- **Etapa 1:** Compreender a mecânica do pacto interestadual dominante na Primeira República.\n- **Etapa 2:** Identificar a complementariedade: São Paulo detinha a supremacia financeira e exportadora, e Minas detinha o maior número de deputados.\n- **Etapa 3:** Reconhecer que esse arranjo garantia a primazia do eixo Centro-Sul sobre as demais regiões da federação."
    ),
    # q53 - Gab B
    (
        "EM13CHS603",
        "A chamada 'política das salvações' implementada durante o governo do Marechal Hermes da Fonseca (1910–1914) consistiu em:",
        [
            "Um plano de socorro financeiro internacional para perdoar todas as dívidas dos pequenos produtores rurais maranhenses.",
            "Intervenções militares federais para derrubar oligarquias estaduais tradicionais e substituí-las por grupos leais ao presidente.",
            "A criação de um fundo de pensão estatal vitalício para os sobreviventes da campanha de Canudos e da Revolta da Chibata.",
            "A distribuição de remédios e vacinas gratuitas em vilas sertanejas para erradicar epidemias tropicais no Nordeste.",
            "O fechamento das estradas de ferro administradas por companhias estrangeiras para entregá-las a cooperativas de soldados."
        ],
        "B",
        "- **Etapa 1:** Analisar a diretriz do governo militar de Hermes da Fonseca no início da década de 1910.\n- **Etapa 2:** Identificar a intervenção federal em Estados como Bahia, Ceará, Alagoas e Pernambuco sob a justificativa de moralizar a política.\n- **Etapa 3:** Constatar que a política apenas substituiu velhas oligarquias por novas facções submissas ao Catete, gerando violentas revoltas locais."
    ),
    # q54 - Gab C
    (
        "EM13CHS601",
        "A exclusão do voto das mulheres durante toda a Primeira República brasileira, apesar da ausência de proibição textual na Carta de 1891, decorreu de:",
        [
            "Tratados assinados com o parlamento da Inglaterra que proibiam expressamente o sufrágio feminino na América do Sul.",
            "Uma emenda constitucional aprovada por unanimidade em 1895 banindo o comparecimento de mulheres a repartições públicas.",
            "Uma interpretação jurídica machista e patriarcal consolidada pelas comissões eleitorais e tribunais controlados por homens.",
            "A recusa espontânea das lideranças feministas em votar, preferindo a militância exclusiva em irmandades religiosas.",
            "Um parecer emitido pela Suprema Corte dos Estados Unidos que impôs o modelo de sufrágio britânico a todos os países latinos."
        ],
        "C",
        "- **Etapa 1:** Analisar a redação do artigo 70 da Constituição de 1891, que falava em 'cidadãos maiores de 21 anos' sem especificar sexo.\n- **Etapa 2:** Observar a resistência dos juízes e políticos em aceitar o alistamento feminino, alegando que o papel da mulher era doméstico.\n- **Etapa 3:** Concluir que a barreira ao voto feminino era reflexo do patriarcalismo estrutural que dominava as instituições do Estado oligárquico."
    ),
    # q55 - Gab D
    (
        "EM13CHS603",
        "A tese de Boris Fausto em 'A Revolução de 1930: história e historiografia' desconstrói a visão de que o movimento foi uma revolução burguesa ao demonstrar que:",
        [
            "O levante de 1930 foi conduzido unicamente por camponeses comunistas que pretendiam abolir o comércio externo de café.",
            "A ordem oligárquica foi mantida intacta sem qualquer modificação nas relações de poder entre a capital e as províncias.",
            "Os generais do Exército agiram como mercenários contratados por banqueiros alemães para reprimir o operariado carioca.",
            "A ruptura resultou de uma cisão no seio das próprias elites dominantes, abrindo espaço para um Estado centralizador e mediador.",
            "A queda de Washington Luís decorreu exclusivamente de uma intervenção armada comandada pelo governo dos Estados Unidos."
        ],
        "D",
        "- **Etapa 1:** Compreender a revisão historiográfica de Boris Fausto sobre a natureza de classe de 1930.\n- **Etapa 2:** Analisar os atores da Aliança Liberal: setores oligárquicos dissidentes (RS, MG, PB), tenentes e burocracia militar.\n- **Etapa 3:** Reconhecer que o novo Estado pós-1930 não foi burguês puro, mas atuou como árbitro entre classes no vazio deixado pelos cafeicultores."
    ),
    # q56 - Gab E
    (
        "EM13CHS401",
        "O papel desempenhado pelo Padre Cícero Romão Batista em Juazeiro do Norte (CE) na Primeira República ilustra a complexa relação entre religiosidade e política ao evidenciar que:",
        [
            "Líderes carismáticos religiosos eram sempre reprimidos com armas pelo exército federal, como ocorreu no arraial de Canudos.",
            "O clero católico local recusava firmemente qualquer contato com chefes políticos e fazendeiros da região do Cariri.",
            "A devoção popular foi desmantelada pelas tropas de choque estaduais que fecharam todas as capelas construídas no sertão.",
            "O Vaticano declarou Juazeiro como sede independente da Igreja, rompendo todos os tratados diplomáticos com a República.",
            "O líder religioso aliou sua imensa liderança espiritual à condição de coronel e chefe político, servindo de sustentáculo oligárquico."
        ],
        "E",
        "- **Etapa 1:** Analisar a trajetória de Padre Cícero após o 'milagre da hóstia' em Juazeiro do Norte a partir de 1889.\n- **Etapa 2:** Perceber a singularidade: diferentemente de Conselheiro, Padre Cícero converteu seu prestígio religioso em cargo político (prefeito e vice-governador).\n- **Etapa 3:** Concluir que a aliança entre carisma messiânico e mandonismo local garantiu a governabilidade conservadora no Ceará."
    ),
    # q57 - Gab A
    (
        "EM13CHS606",
        "A precariedade do registro civil e a ausência de fiscalização independente durante as eleições da República Velha geravam o bizarro fenômeno dos 'fantasmas eleitorais', consistente em:",
        [
            "Cidadãos mortos há anos cujos nomes eram lançados nas atas eleitorais pelas mesas como tendo votado nos candidatos da situação.",
            "Eleitores que compareciam às seções vestidos com túnicas brancas para assustar os fiscais partidários oposicionistas.",
            "Soldados da guarda imperial que fingiam ter morrido durante as batalhas no Prata para fugir ao cumprimento de ordens.",
            "Urnas eleitorais de madeira que desapareciam misteriosamente durante a travessia de canoas no interior da Amazônia.",
            "Diplomatas estrangeiros que votavam disfarçados em comarcas sertanejas utilizando identidades falsas de fazendeiros."
        ],
        "A",
        "- **Etapa 1:** Compreender a vulnerabilidade documental dos livros de votação controlados por párocos e juízes de paz.\n- **Etapa 2:** Identificar a fraude clássica: escrivães e membros da mesa eleitoral assinavam as cédulas em nome de falecidos para garantir vitória folgada.\n- **Etapa 3:** Constatar que o cinismo eleitoral era generalizado e fazia parte da engrenagem estrutural de sustentação do coronelismo."
    ),
    # q58 - Gab B
    (
        "EM13CHS603",
        "Ao romper a aliança do café com leite em 1930, o presidente Washington Luís justificou a indicação de Júlio Prestes argumentando que:",
        [
            "Minas Gerais havia declarado a abolição dos impostos de exportação sobre queijo, traindo os princípios da federação.",
            "A gravidade da crise econômica mundial exigia um presidente paulista experiente para gerenciar a salvação da lavoura cafeeira.",
            "Os generais do Exército aquartelados no Rio Grande do Sul haviam se amotinado em favor de tropas revolucionárias soviéticas.",
            "O Partido Republicano Mineiro havia assinado um pacto militar com a marinha de guerra alemã para invadir a capital.",
            "A Constituição de 1891 proibia terminantemente que cidadãos nascidos em Minas Gerais exercessem a chefia de governo."
        ],
        "B",
        "- **Etapa 1:** Contextualizar o cenário de 1929/1930 após o crash da Bolsa de Nova York e o pânico financeiro mundial.\n- **Etapa 2:** Analisar o cálculo de Washington Luís: a defesa do café e a manutenção do padrão cambial exigiam a continuidade paulista no poder.\n- **Etapa 3:** Concluir que a intransigência paulista em abrir mão do Catete desfez o arranjo de compromisso com a oligarquia mineira."
    ),
    # q59 - Gab C
    (
        "EM13CHS401",
        "A Revolta de Princesa, ocorrida na Paraíba no início de 1930 sob a liderança do coronel Zé Pereira, constituiu um episódio chave porque:",
        [
            "Pretendia proclamar uma república comunista camponesa independente nas encostas da serra da Borborema.",
            "Foi um levante da Marinha de Guerra para expulsar os comerciantes ingleses que dominavam os armazéns de algodão.",
            "Consistiu em uma rebelião armada incentivada pelo governo federal para desestabilizar o governador oposicionista João Pessoa.",
            "Exigiu a coroação imediata da Princesa Isabel como rainha soberana das províncias açucareiras do Nordeste.",
            "Uniu pecuaristas do sertão e operários têxteis em greve geral contra as tarifas alfandegárias de transportes fluviais."
        ],
        "C",
        "- **Etapa 1:** Analisar a disputa entre o presidente da Paraíba, João Pessoa (da Aliança Liberal), e os coronéis do interior paraibano.\n- **Etapa 2:** Identificar a ingerência do Catete: Washington Luís apoiou a revolta armada do município de Princesa para sangrar a candidatura adversária.\n- **Etapa 3:** Reconhecer que o conflito armado acirrou as tensões extremas que culminaram no assassinato de João Pessoa em Recife."
    ),
    # q60 - Gab D
    (
        "EM13CHS603",
        "Em síntese, o colapso da República Velha em 1930 decorreu do esgotamento histórico de um modelo político que já não conseguia absorver:",
        [
            "As ordens diplomáticas do papa que exigiam o restabelecimento da Inquisição e a queima de livros modernistas nas praças.",
            "A recusa unânime de todos os agricultores do país em plantar produtos destinados à alimentação básica de suas famílias.",
            "A pressão de frotas mercantes asiáticas que pretendiam comprar todas as empresas ferroviárias situadas no litoral.",
            "As demandas de novos atores sociais (classes médias urbanas, operariado, tenentes e oligarquias dissidentes) fora do pacto cafeeiro.",
            "A exigência de governadores nordestinos para transformar o Brasil em uma monarquia absolutista nos moldes do Oriente Médio."
        ],
        "D",
        "- **Etapa 1:** Sintetizar os fatores estruturais da crise da Primeira República na década de 1920: urbanização, industrialização e tenentismo.\n- **Etapa 2:** Analisar a rigidez institucional da ordem oligárquica, que bloqueava a representação e reprimia os movimentos sociais como 'questão de polícia'.\n- **Etapa 3:** Concluir que a aliança entre elites dissidentes e militares rebeldes canalizou o descontentamento geral para sepultar a República do café com leite."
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
        'objeto_de_conhecimento: "A Transição para a República no Brasil e a Exclusão Popular: A Constituição Republicana de 1891 (Presidencialismo, Federalismo Oligárquico, Fim do Voto Censitário, mas Manutenção do Voto Aberto e Exclusão de Analfabetos, Mulheres e Soldados); A \'Política dos Governadores\' de Campos Sales e a Aliança do \'Café com Leite\' (São Paulo e Minas Gerais); O Fenômeno Sociopolítico do Coronelismo: Redes de Compadrio e Clientelismo, Jagunçagem, \'Voto de Cabresto\' e as Fraudes Sistemáticas da Comissão de Verificação de Poderes (\'Degola\')."',
        'ebook_fonte: "em-his-c07-republica-oligarquica-coronelismo-mandonismo.md"',
        'habilidades: "EM13CHS401, EM13CHS602, EM13CHS603, EM13CHS606"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — A República Oligárquica no Brasil: Coronelismo, Mandonismo Local e Voto de Cabresto",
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
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CARONE, Edgard. **A República Velha: instituições e classes sociais (1889-1930)**. 5. ed. São Paulo: Difel, 2001.")
    linhas.append("- CARVALHO, José Murilo de. **Os Bestializados: o Rio de Janeiro e a República que não foi**. 3. ed. São Paulo: Companhia das Letras, 1987.")
    linhas.append("- CUNHA, Euclides da. **Os Sertões: campanha de Canudos**. Edição crítica de Walnice Nogueira Galvão. São Paulo: Ática, 2001.")
    linhas.append("- FAUSTO, Boris. **A Revolução de 1930: história e historiografia**. 16. ed. São Paulo: Companhia das Letras, 2006.")
    linhas.append("- FAUSTO, Boris. **História do Brasil**. 13. ed. São Paulo: Edusp, 2008.")
    linhas.append("- LEAL, Victor Nunes. **Coronelismo, Enxada e Voto: o município e o regime representativo no Brasil**. 7. ed. São Paulo: Companhia das Letras, 2012.")
    linhas.append("- QUEIROZ, Maria Isaura Pereira de. **O Mandonismo Local na Vida Política Brasileira e Outros Ensaios**. São Paulo: Alfa-Omega, 1976.")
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
        print("Sucesso absoluto! Capítulo 07 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

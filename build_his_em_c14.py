# -*- coding: utf-8 -*-
"""
Script de construção e validação da lista de exercícios:
Capítulo 14 - Servidão Feudal, Corporações de Ofício e a Gênese do Trabalho Livre na Europa
História - Ensino Médio - Volume Único - Eixo II: Trabalho, Modos de Produção e Relações de Classe
60 Questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Gabaritos: 12 A, 12 B, 12 C, 12 D, 12 E (Streak max 1)
Destino: content/medio/volume-unico/historia/eixo-2-trabalho-producao/cap-14-servidao-feudal-corporacoes-oficio-capitalismo-comercial/ebooks/em-his-c14-servidao-feudal-corporacoes-oficio-capitalismo-comercial-exercicios.md
"""

import os
import sys
import subprocess
from collections import Counter

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-14-servidao-feudal-corporacoes-oficio-capitalismo-comercial\ebooks\em-his-c14-servidao-feudal-corporacoes-oficio-capitalismo-comercial-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c14.md")

slug_objeto = "servidao-feudal-corporacoes-oficio-trabalho-livre-europa"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS401",
        "Ao contrário do escravo antigo, considerado mera propriedade e mercadoria vendável, o servo da gleba no feudalismo medieval caracterizava-se por:",
        [
            "Receber salários mensais em moeda de ouro fixados por convenções trabalhistas sindicais de operários fabris.",
            "Possuir liberdade de transferir-se a qualquer momento para reinos vizinhos com sua família e ferramentas de ferro.",
            "Ser proprietário privado absoluto do feudo, podendo expulsar cavaleiros e bispos de suas terras senhoriais.",
            "Comandar as frotas navais mercantes nos mares do norte da Europa durante as expedições de navegação de cabotagem.",
            "Estar juridicamente preso à terra, possuindo o direito de usufruto de um lote familiar (manso servil) em troca de tributos e serviços servis."
        ],
        "E",
        "O servo não era mercadoria móvel como o escravo antigo: ele estava vinculado à gleba, detinha a posse útil de seu lote e dele não podia ser apartado."
    ),
    # q02 - Gab A
    (
        "EM13CHS401",
        "Na estrutura senhorial feudal, a 'corveia' constituía uma das mais pesadas obrigações servis e consistia na:",
        [
            "Prestação de trabalho gratuito e compulsório de alguns dias por semana nas terras de cultivo exclusivo do senhor (o manso senhorial).",
            "Entrega de metade de todos os bezerros e cordeiros nascidos nos celeiros das famílias camponesas para os mosteiros.",
            "Taxa monetária anual recolhida pelos xerifes reais para financiar a iluminação pública das vias de tráfego de carretas.",
            "Obrigação de combater como soldado montado na infantaria pesada de mercenários em campanhas militares na Sicília.",
            "Dotação de armas de fogo e canhões aos filhos de camponeses que decidissem ingressar em ordens clericais de clausura."
        ],
        "A",
        "A corveia era o trabalho direto não remunerado no manso senhorial (arar, semear, colher, consertar pontes e fossos do castelo)."
    ),
    # q03 - Gab B
    (
        "EM13CHS401",
        "O tributo feudal denominado 'talha' incidia sobre a produção camponesa e definia-se como:",
        [
            "A exigência de que os jovens servos prestassem juramento de lealdade cavaleiresca nos torneios festivos de verão.",
            "A entrega compulsória de uma parcela substancial da colheita e dos animais criados no manso servil ao senhor do feudo.",
            "O pagamento de tarifas alfandegárias cobradas em portos marítimos sobre a importação de especiarias e tecidos finos.",
            "O imposto sobre o lucro financeiro recolhido por banqueiros judeus nas feiras da região de Champagne.",
            "A indenização paga pelo nobre ao rei soberano em retribuição à concessão de títulos de conde ou duque provincial."
        ],
        "B",
        "A talha confiscava parte importante da produção agrícola colhida pelos servos em seus próprios lotes para abastecer o celeiro senhorial."
    ),
    # q04 - Gab C
    (
        "EM13CHS401",
        "As 'banalidades' representavam uma exação feudal que obrigava os camponeses a pagarem taxas em produtos ou moedas pelo:",
        [
            "Direito de professar crenças religiosas pagãs em santuários florestais nas noites de lua cheia de solstício.",
            "Comparecimento semanal obrigatório a sermões eclesiásticos proferidos em catedrais de dioceses vizinhas.",
            "Uso obrigatório de equipamentos essenciais de beneficiamento que eram monopólio do castelo senhorial, como moinhos, fornos e lagares.",
            "Alistamento de seus filhos mais velhos em escolas de letrados e escribas mantidas por bispos de capitais episcopais.",
            "Consumo de sal marinho importado de entrepostos comerciais operados por mercadores genoveses e venezianos."
        ],
        "C",
        "O senhor detinha o monopólio técnico do moinho (moer trigo), forno (assar pão) e lagar (prensar uva/azeitona), cobrando taxas pelo seu uso."
    ),
    # q05 - Gab D
    (
        "EM13CHS201",
        "A ideologia medieval das 'Três Ordens', sintetizada por bispos como Adalberon de Laon e analisada por Georges Duby, dividia a sociedade cristã em:",
        [
            "Senadores republicanos, magistrados togados e operários de manufaturas têxteis industriais mecanizadas.",
            "Comerciantes marítimos, banqueiros de câmbio de moedas e oficiais de marinha mercante de cabotagem.",
            "Monarcas absolutos, embaixadores de cortes estrangeiras e guardas de fronteira de passos montanhosos.",
            "Os que oram (*oratores* / clero), os que guerreiam (*bellatores* / nobreza) e os que trabalham (*laboratores* / camponeses e servos).",
            "Mestres artesãos, aprendizes de oficinas urbanas e filósofos doutores de academias laicas da capital."
        ],
        "D",
        "O esquema trifuncional legitimava a ordem feudal como vontade divina: os clérigos oravam, os nobres protegiam com armas e os servos trabalhavam para todos."
    ),
    # q06 - Gab E
    (
        "EM13CHS402",
        "O Renascimento Comercial e Urbano na Baixa Idade Média (a partir do século XI) transformou a economia europeia ao impulsionar o surgimento dos:",
        [
            "Mosteiros de contemplação isolados no topo de cordilheiras montanhosas desprovidos de contato com viajantes.",
            "Conselhos de generais romanos que assumiram a cobrança de tributos nas antigas vias provinciais de transporte.",
            "Latifúndios de monocultura escravista voltados exclusivamente à exportação de algodão em rama para a América.",
            "Tribunais eclesiásticos encarregados de proibir a realização de feiras periódicas em comarcas do interior.",
            "Burgos (cidades medievais) e a ascensão da burguesia mercantil, dinamizando feiras periódicas e rotas comerciais de longa distância."
        ],
        "E",
        "A retomada das cidades e das rotas comerciais (feiras de Champagne, Flandres, comércio do Mediterrâneo) deu vida aos burgos e à classe burguesa."
    ),
    # q07 - Gab A
    (
        "EM13CHS402",
        "A máxima medieval de origem germânica 'Stadtluft macht frei' ('O ar da cidade liberta') expressava uma conquista jurídica fundamental ao garantir que:",
        [
            "O servo fugitivo que permanecesse vivendo em um burgo livre por um ano e um dia sem ser reclamado por seu senhor conquistava a liberdade pessoal.",
            "Os camponeses que inalassem o ar das praças urbanas ficavam milagrosamente curados de qualquer epidemia infecciosa.",
            "As cidades feudais eram obrigadas a queimar resinas perfumadas em suas muralhas para purificar os ventos que sopravam das florestas.",
            "Os mercadores ambulantes estavam dispensados de pagar pedágios sobre o transporte de trigo em pontes fluviais provinciais.",
            "Todos os artesãos urbanos tinham o direito de ocupar gratuitamente as moradias abandonadas por cavaleiros da nobreza militar."
        ],
        "A",
        "O costume urbano assegurava a liberdade ao servo após um ano e um dia de residência contínua na cidade, rompendo o vínculo servil feudal."
    ),
    # q08 - Gab B
    (
        "EM13CHS401",
        "Nas cidades medievais, as associações que monopolizavam a produção e organizavam as diversas profissões artesanais eram conhecidas como:",
        [
            "Ligas aduaneiras de navegação oceânica subordinadas ao comando das autoridades ministeriais da corte papal.",
            "Corporações de ofício (misteres ou guildas), que regulavam preços, técnicas de produção, qualidade dos produtos e a jornada de trabalho.",
            "Comitês operários fabris encarregados de organizar greves de protesto por salários mínimos reajustados pela inflação.",
            "Sindicatos patronais industriais que utilizavam teares mecânicos movidos pela força hidráulica de represas fluviais.",
            "Bancas de auditores fiscais independentes nomeadas por eleição direta de cidadãos de todas as paróquias urbanas."
        ],
        "B",
        "As corporações de ofício exerciam rígido controle corporativo sobre a confecção de produtos em cada ramo artesanal, vedando a concorrência desleal."
    ),
    # q09 - Gab C
    (
        "EM13CHS401",
        "A hierarquia interna das corporações de ofício medievais organizava-se em três graus estritos de qualificação profissional, constituídos por:",
        [
            "Presidentes executivos, auditores de contas e estagiários universitários matriculados em cursos de teologia escolástica.",
            "Generais de brigada, sargentos de guarda de muralha e conscritos recrutados compulsoriamente nas comarcas rurais.",
            "Mestre artesão (proprietário da oficina), oficiais ou jornaleiros (trabalhadores remunerados) e aprendizes (jovens em formação sem salário).",
            "Bispos diocesanos, cônegos de catedral e noviços encarregados da transcrição manual de códices eclesiásticos antigos.",
            "Comandantes de navios mercantes, contramestres de convés e remadores cativos comprados em feiras do norte da África."
        ],
        "C",
        "A corporação estruturava-se piramidalmente: o aprendiz aprendia o ofício, o jornaleiro trabalhava por jornada/jornal e o mestre detinha a oficina."
    ),
    # q10 - Gab D
    (
        "EM13CHS401",
        "Para que um oficial ou jornaleiro medieval pudesse ascender à condição de mestre artesão e abrir sua própria oficina, era mandatório que:",
        [
            "Comprovasse ter participado de expedições armadas de cruzada para recuperar castelos no reino latino de Jerusalém.",
            "Realizasse uma doação financeira de cem moedas de ouro aos cofres do bispado municipal de sua comarca de nascimento.",
            "Casasse obrigatoriamente com a viúva de um cavaleiro nobre falecido em torneios festivos de cavalaria medieval.",
            "Submetesse à avaliação rigorosa dos mestres da corporação uma 'obra-prima', demonstrando domínio perfeito da arte do ofício.",
            "Apresentasse um diploma de pós-graduação acadêmica emitido por reitores das faculdades de artes e direito da capital."
        ],
        "D",
        "A obra-prima (*chef-d'œuvre*) era a prova máxima de habilidade técnica e estética exigida para que a corporação concedesse o título de mestre."
    ),
    # q11 - Gab E
    (
        "EM13CHS404",
        "No clássico estudo 'Tempo da Igreja e Tempo do Mercador', o historiador Jacques Le Goff analisa a mudança de mentalidades medievais destacando que:",
        [
            "A Igreja Católica apoiava com entusiasmo a prática da usura e da cobrança de juros compostos em empréstimos de dinheiro.",
            "Os mercadores medievais recusavam-se a consultar calendários solares para organizar as viagens de suas caravanas terrestres.",
            "Os bispos e cardeais construíram os primeiros teares a vapor da Europa para baratear a confecção de túnicas litúrgicas de lã.",
            "Os artesãos urbanos trabalhavam dia e noite sem interrupção de feriados litúrgicos por determinação de bulas apostólicas papais.",
            "O tempo sagrado da Igreja (tempo de Deus, que não podia ser vendido) foi confrontado pelo tempo do mercador (tempo mensurável e monetizado pelos relógios)."
        ],
        "E",
        "Le Goff mostra como o relógio mecânico das torres urbanas substituiu os sinos das igrejas, secularizando o tempo como medida de trabalho e lucro comercial."
    ),
    # q12 - Gab A
    (
        "EM13CHS402",
        "A Peste Negra (1347–1351), epidemia devastadora de peste bubônica que varreu a Europa medieval, provocou no plano socioeconômico:",
        [
            "A morte de cerca de um terço da população europeia, gerando uma escassez aguda de mão de obra camponesa nos feudos ocidentais.",
            "A imediata erradicação da pobreza e a distribuição igualitária de castelos nobres a todas as famílias camponesas sobreviventes.",
            "A conversão de todos os mosteiros beneditinos em bancos de crédito comercial geridos por ordens de cavaleiros templários.",
            "O cancelamento permanente de todas as rotas de comércio marítimo no mar Báltico e na bacia do rio Danúbio até o século dezenove.",
            "A obrigatoriedade de que todos os médicos das cortes reais adotassem o modelo fabril de vacinação profilática industrial."
        ],
        "A",
        "A hecatombe demográfica da Peste Negra dizimou milhões de trabalhadores, tornando a força de trabalho camponesa escassa e valorizada."
    ),
    # q13 - Gab B
    (
        "EM13CHS402",
        "Diante da escassez de trabalhadores rurais após a Peste Negra, a nobreza senhorial tentou impor a chamada 'reação feudal', que consistia em:",
        [
            "Libertar voluntariamente todos os servos da gleba e conceder-lhes salários dobrados em moedas de ouro certificadas por reis.",
            "Aumentar impostos servis, revogar concessões de liberdade e tentar restaurar pela força as antigas obrigações de trabalho compulsório.",
            "Transferir a administração das terras de cultivo para cooperativas de tecelões autônomos de cidades portuárias do Mediterrâneo.",
            "Abolir a cobrança de dízimos eclesiásticos para incentivar o consumo de vinho e azeite em feiras provinciais de verão.",
            "Subordinar as decisões das cortes senhoriais à aprovação dos embaixadores de reinos do extremo oriente asiático."
        ],
        "B",
        "A tentativa da aristocracia feudal de congelar salários e reatar os laços servis arcaicos provocou uma onda violenta de insatisfação popular."
    ),
    # q14 - Gab C
    (
        "EM13CHS402",
        "A violenta revolta camponesa que eclodiu na França em 1358, durante a Guerra dos Cem Anos, ficou historicamente conhecida como:",
        [
            "A Revolta dos Niveladores (Levellers), que exigiam a partilha de terras comunais entre soldados do exército republicano de Cromwell.",
            "A Fronda Parlamentar, que reuniu magistrados e príncipes de sangue contra o absolutismo centralizador da dinastia dos Bourbon.",
            "A 'Jacquerie', na qual camponeses enfurecidos (chamados pejorativamente de 'Jacques') incendiaram castelos e atacaram nobres feudais.",
            "A Guerra dos Camponeses Alemães, liderada por Thomas Müntzer com base em profecias teológicas de inspiração anabatista.",
            "A Revolta da Chibata, protagonizada por marinheiros de navios encouraçados no litoral leste da América do Sul."
        ],
        "C",
        "A *Jacquerie* foi uma rebelião camponesa espontânea e furiosa contra as pilhagens da nobreza e a cobrança abusiva de tributos senhoriais."
    ),
    # q15 - Gab D
    (
        "EM13CHS402",
        "A Grande Revolta Camponesa de 1381 na Inglaterra, liderada por Wat Tyler e pelo pregador radical John Ball, teve como estopim imediato:",
        [
            "A proibição do consumo de chá e especiarias asiáticas pelos servos residentes em aldeias do condado de Kent.",
            "A exigência de que todos os operários das manufaturas de tecidos se alistassem na marinha de guerra inglesa.",
            "O fechamento das universidades de Oxford e Cambridge por ordem de bispos contrários ao estudo da filosofia natural.",
            "A cobrança de um imposto per capita regressivo (a *Poll Tax*) para custear campanhas militares na Guerra dos Cem Anos.",
            "A doação compulsória de rebanhos de ovelhas inglesas para mosteiros franciscanos instalados no norte da Itália."
        ],
        "D",
        "A instituição da Poll Tax (imposto por cabeça cobrado igualmente de ricos e pobres) detonou a marcha de milhares de camponeses armados sobre Londres."
    ),
    # q16 - Gab E
    (
        "EM13CHS201",
        "Durante a Revolta de Wat Tyler na Inglaterra em 1381, o pregador John Ball celebrizou uma pergunta subversiva que resumia o repúdio à desigualdade feudal:",
        [
            "'Se os deuses do Olimpo residem nas nuvens, por que os homens devem construir muralhas de pedra em torno de suas cidades?'",
            "'Por que os generais da cavalaria devem receber pagamentos em ouro se os marinheiros de frotas mercantes navegam à vela?'",
            "'Quem autorizou o imperador da Pérsia a desviar as águas dos rios Eufrates e Tigre para abastecer pomares aristocráticos?'",
            "'Acaso as estrelas do firmamento não brilham com igual intensidade sobre os castelos de nobres e as cabanas de pastores?'",
            "'Quando Adão cavava e Eva fiava, quem era então o fidalgo?' (*When Adam delved and Eve span, who was then the gentleman?*)."
        ],
        "E",
        "A célebre fórmula de John Ball questionava a origem sagrada da nobreza, lembrando que na Criação divina original não existiam nobres nem servos."
    ),
    # q17 - Gab A
    (
        "EM13CHS401",
        "A obrigação senhorial feudal conhecida como 'mão-morta' consistia na taxa que os dependentes de um servo falecido eram coagidos a pagar para:",
        [
            "Manter o direito de herdar a posse e o usufruto do lote camponês (manso servil) onde a família trabalhava e residia.",
            "Custear a construção de monumentos tumulares de mármore esculpido nos cemitérios paroquiais da comarca urbana.",
            "Contratar médicos formados em universidades de Salerno para realizar autópsias em corpos de monges envenenados.",
            "Adquirir armaduras de ferro forjado para enviar o filho mais velho a torneios militares de combate apeado.",
            "Obter a isenção perpétua de tributos eclesiásticos devidos aos mosteiros beneditinos da província natal."
        ],
        "A",
        "A mão-morta cobrava o melhor animal ou peça de vestuário da família enlutada como condição legal para que os herdeiros permanecessem no manso servil."
    ),
    # q18 - Gab B
    (
        "EM13CHS401",
        "No pensamento econômico e ético da Escolástica medieval, sintetizado por São Tomás de Aquino, o conceito do 'justo preço' estabelecia que:",
        [
            "O comerciante tinha a obrigação moral de doar cem por cento dos produtos de sua oficina aos mendigos da cidade episcopal.",
            "As mercadorias deviam ser vendidas por um valor equivalente ao custo dos materiais e ao trabalho despendido, sem lucros desmedidos ou especulação.",
            "Os preços deviam flutuar livremente nas bolsas de mercadorias de acordo com a lei irrestrita da oferta e da procura internacional.",
            "O valor de venda de um artigo manufaturado era determinado pela quantidade de moedas de prata guardadas nos cofres do castelo senhorial.",
            "Os grandes latifundiários tinham autorização para fixar arbitrariamente o preço do pão multiplicando-o por dez em tempos de seca prolongada."
        ],
        "B",
        "O justo preço tomista condenava o lucro especulativo e a usura, defendendo que a troca mercantil devia cobrir honestamente custos e subsistência condigna."
    ),
    # q19 - Gab C
    (
        "EM13CHS402",
        "Na obra 'Os Contos de Cantuária', escrita por Geoffrey Chaucer no final do século XIV, a diversidade dos peregrinos (cavaleiro, moleiro, tecelã, mercador) revela:",
        [
            "O isolamento absoluto das comunidades camponesas, que desconheciam qualquer tipo de contato com habitantes de outros feudos vizinhos.",
            "A rigidez perpétua da ordem senhorial trifuncional, na qual nenhum indivíduo podia exercer ofícios diferentes dos de seus antepassados ancestrais.",
            "A complexificação social e a emergência de novos estratos urbanos e rurais na Baixa Idade Média, que desafiavam o esquema estático tradicional.",
            "A extinção do sentimento religioso cristão e a adoção maciça de cultos dedicados a divindades marinhas fenícias no interior da Inglaterra.",
            "A proibição do uso de idiomas vernáculos na literatura em benefício exclusivo de composições poéticas redigidas em latim arcaico."
        ],
        "C",
        "Chaucer retrata uma sociedade em efervescência, onde tipos urbanos, comerciantes e artesãos conviviam e ironizavam os velhos papéis feudais."
    ),
    # q20 - Gab D
    (
        "EM13CHS401",
        "O desfecho histórico de longo prazo das grandes crises e insurreições camponesas do século XIV na Europa Ocidental manifestou-se na:",
        [
            "Restauração do modo de produção escravista clássico nos moldes em que era praticado nos campos da Roma republicana.",
            "Proibição do comércio de cereais e vinho em todo o continente europeu por determinação irrecorrível de concílios eclesiásticos.",
            "Transformação de todas as cidades medievais em fortalezas militares de clausura subordinadas a bispos de confissão luterana.",
            "Erosão progressiva dos laços servis tradicionais e a gradual substituição das obrigações compulsórias por contratos agrários de arrendamento e trabalho livre.",
            "Estatização de todas as propriedades rurais por governos centralizados que distribuíram ferramentas elétricas aos lavradores."
        ],
        "D",
        "Na Europa Ocidental, a crise do século XIV acelerou o colapso da servidão, empurrando a nobreza a comutar corveias em rendas monetárias de arrendamento."
    )
]


# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS401",
        "Ao examinar a transição do escravismo antigo para a servidão medieval, o historiador Marc Bloch ressalta como traço definidor da condição servil:",
        [
            "A liberdade irrestrita do camponês de alienar seu lote de terra no mercado financeiro provincial.",
            "A obrigatoriedade de alistamento naval de todos os homens adultos nas marinhas mercantes do mar Báltico.",
            "O direito de eleger juízes togados para fiscalizar as contas correntes dos mosteiros beneditinos da capital.",
            "O recebimento de soldos em moedas de ouro pagas mensalmente pelos cavaleiros da corte senhorial.",
            "A posse útil da terra combinada com a impossibilidade jurídica de ser despojado da gleba ou vendido isoladamente como mercadoria avulsa."
        ],
        "E",
        "Diferente do escravo que era uma coisa (res), o servo medieval detinha direitos consuetudinários de posse sobre a terra e família protegida pelo costume."
    ),
    # q22 - Gab A
    (
        "EM13CHS402",
        "A economia feudal da Alta Idade Média (séculos VIII a X) caracterizava-se por um modelo predominantemente autárquico porque:",
        [
            "A produção agrícola voltava-se ao consumo local de subsistência, com baixíssima circulação monetária e comércio reduzido a trocas esporádicas.",
            "As cidades medievais exportavam milhões de toneladas de artigos têxteis e armas de cerco para dinastias imperiais chinesas.",
            "Os camponeses compravam todas as suas ferramentas e víveres em grandes redes de mercados varejistas instaladas nos burgos.",
            "O comércio de ouro e prata era controlado exclusivamente por associações sindicais de pescadores dos lagos alpinos.",
            "A nobreza guerreira proibia o cultivo de trigo e cereais para priorizar a exploração de jazidas de petróleo bruto no solo."
        ],
        "A",
        "O isolamento provocado pelas invasões e a ruralização converteram os senhorios em unidades agrícolas de subsistência quase fechadas sobre si mesmas."
    ),
    # q23 - Gab B
    (
        "EM13CHS201",
        "Na engrenagem fiscal do feudalismo cristão, a cobrança do 'dízimo' eclesiástico garantia a manutenção material da Igreja ao estabelecer que:",
        [
            "Todos os nobres deviam doar metade de suas armaduras de ferro forjado aos bispados vizinhos no dia de Natal.",
            "Cada produtor camponês devia entregar a décima parte de toda a sua produção agrária e criatória para o clero paroquial.",
            "Os mosteiros deveriam pagar tributos aduaneiros anuais aos reis de França para financiar expedições diplomáticas na Ásia.",
            "Os artesãos urbanos estavam isentos de qualquer contribuição religiosa desde que frequentassem missas litúrgicas semanais.",
            "Os servos que não pagassem o tributo em dinheiro vivo deveriam ser banidos imediatamente para o território do império bizantino."
        ],
        "B",
        "O dízimo eclesiástico transferia 10% da produção agropastoril camponesa para a Igreja, sustentando a imensa riqueza e poder da instituição clerical."
    ),
    # q24 - Gab C
    (
        "EM13CHS402",
        "As Feiras de Champagne, sediadas no nordeste da França durante os séculos XII e XIII, desempenharam papel crucial na economia medieval porque:",
        [
            "Funcionavam como praças de touros sagradas onde cavaleiros competiam em jogos olímpicos dedicados a deuses pagãos.",
            "Monopolizavam a fabricação de armaduras e canhões pesados de ferro fundido para as cruzadas territoriais no leste europeu.",
            "Constituíram o grande ponto de encontro e compensação financeira entre os comerciantes de tecidos do norte (Flandres) e os mercadores italianos do sul.",
            "Eram feiras agrícolas fechadas onde era proibida a entrada de negociantes que não pertencessem a linhagens nobiliárquicas.",
            "Dedicavam-se exclusivamente à venda de manuscritos bíblicos traduzidos para idiomas vernáculos das montanhas bascas."
        ],
        "C",
        "Champagne tornou-se a capital comercial da Europa: mercadores flamengos trocavam tecidos de lã por especiarias e sedas trazidas por italianos."
    ),
    # q25 - Gab D
    (
        "EM13CHS402",
        "A Liga Hanseática (ou Hansa Teutônica), que articulou dezenas de cidades alemãs no norte da Europa a partir do século XIII, destacou-se por:",
        [
            "Defender a abolição da propriedade privada e a entrega das oficinas artesanais para ligas de marinheiros analfabetos.",
            "Organizar expedições armadas conjuntas com o Império Otomano para conquistar castelos feudais no vale do rio Loire.",
            "Impor o isolamento aduaneiro das cidades nórdicas, proibindo qualquer tipo de navegação mercantil nos mares Báltico e do Norte.",
            "Monopolizar o comércio marítimo setentrional, controlando o transporte de mercadorias estratégicas a granel como arenque, trigo, linho e madeira.",
            "Exigir que todos os governantes de cidades mercantis fossem monges beneditinos consagrados em mosteiros da Baviera."
        ],
        "D",
        "A Hansa uniu cidades como Lübeck e Hamburgo em uma poderosa confederação comercial e militar que dominou as rotas e feiras do mar do Norte e Báltico."
    ),
    # q26 - Gab E
    (
        "EM13CHS401",
        "A gradual substituição da corveia física pelo pagamento de censos em moeda corrente (comutação servil), nos séculos XIII e XIV, decorreu:",
        [
            "Da recusa dos nobres feudais em consumirem alimentos e bebidas produzidos por lavradores que não falassem latim eclesiástico.",
            "Do fechamento compulsório de todas as estradas pavimentadas e pontes fluviais por determinação de tribunais paroquiais.",
            "Da decisão dos reis absolutistas de extinguirem a moeda metálica para instituir o escambo direto de sacas de sal marinho.",
            "Da transferência de todas as oficinas mecânicas das cidades para os pátios internos de castelos fortificados das montanhas.",
            "Da expansão do comércio urbano e da necessidade dos senhores de obterem moeda sonante para adquirir artigos de luxo nas feiras."
        ],
        "E",
        "Desejosos de sedas, vinhos finos e joias das feiras, os senhores preferiram receber dinheiro a dias de trabalho forçado e ineficiente de servos desmotivados."
    ),
    # q27 - Gab A
    (
        "EM13CHS402",
        "A promulgação do Estatuto dos Trabalhadores de 1351 na Inglaterra, após a catástrofe demográfica da Peste Negra, revelou:",
        [
            "A tentativa violenta da classe senhorial de conter o encarecimento da mão de obra, congelando salários e proibindo a mobilidade camponesa.",
            "A adesão entusiástica dos grandes latifundiários à criação de cooperativas agrícolas geridas por delegados de aldeias de servos.",
            "A concessão imediata de aposentadoria integral a todos os idosos que residissem em vilarejos afetados pela epidemia.",
            "A determinação de que todos os operários de Londres recebessem títulos de cavaleiros da corte com assento vitalício no Parlamento.",
            "A proibição do uso de foices e arados de ferro para forçar a contratação de imigrantes vindos das ilhas mediterrânicas."
        ],
        "A",
        "A escassez de braços gerada pela peste permitiu aos camponeses exigir salários maiores; a nobreza reagiu com leis punitivas para segurar o valor do trabalho."
    ),
    # q28 - Gab B
    (
        "EM13CHS402",
        "A violência e a fúria das 'Jacqueries' camponesas que incendiaram o norte da França em 1358 foram precipitadas por um quadro de:",
        [
            "Estabilidade econômica e fartura agrícola combinada com doações monetárias concedidas por reis da dinastia dos Bourbon.",
            "Pilhagens contínuas praticadas por mercenários e nobres desocupados durante a Guerra dos Cem Anos, associadas à miséria e pesados tributos.",
            "Intervenção de tropas navais portuguesas que ocuparam as cidades litorâneas para exigir o recolhimento de impostos alfandegários.",
            "Cancelamento de todas as festividades religiosas da primavera por ordem de bispos simpatizantes de heresias orientais.",
            "Obrigatoriedade de que todos os lavradores de trigo se matriculassem em faculdades de medicina da Universidade de Paris."
        ],
        "B",
        "Humilhados pela derrota militar francesa em Poitiers e saqueados por bandos de nobres e mercenários, os camponeses ('Jacques') explodiram em revolta vingadora."
    ),
    # q29 - Gab C
    (
        "EM13CHS402",
        "As expedições de Cruzadas ao Oriente Médio (séculos XI a XIII) produziram profundas transformações econômicas na Europa Ocidental ao:",
        [
            "Provocarem o fechamento definitivo de todos os portos comerciais do mar Mediterrâneo por quase quatrocentos anos.",
            "Obrigarem os mercadores das cidades italianas a abandonarem a navegação marítima para se dedicarem à vida eremítica em cavernas.",
            "Reabrir as rotas de comércio no Mediterrâneo oriental, enriquecendo cidades portuárias como Veneza e Gênova com o comércio de especiarias e tecidos de luxo.",
            "Eliminar completamente o uso de tecidos de lã e linho em todas as províncias da cristandade ocidental.",
            "Transferir a sede do papado romano para entrepostos comerciais instalados nas margens do mar Cáspio."
        ],
        "C",
        "O transporte de cruzados e suprimentos abriu os canais do Levante para as frotas de Veneza e Gênova, impulsionando a acumulação mercantil europeia."
    ),
    # q30 - Gab D
    (
        "EM13CHS401",
        "Os conflitos jurídicos e políticos frequentes entre os senhores feudais e os burgueses medievais tinham como cerne:",
        [
            "A exigência dos comerciantes de que os nobres de castelo passassem a trabalhar manualmente em sapatarias e tecelagens urbanas.",
            "A recusa dos artesãos das cidades em permitirem a entrada de clérigos e pregadores religiosos nos templos paroquiais municipais.",
            "A disputa pela posse de minas de ouro e diamantes descobertas nas margens dos canais de navegação da Escandinávia.",
            "O choque entre a justiça senhorial arbitrária e os pesados pedágios feudais contra a demanda burguesa por segurança, liberdade e tribunais autônomos.",
            "A tentativa dos mercadores de restaurar as legiões armadas do Império Romano para dissolver as monarquias cristãs territoriais."
        ],
        "D",
        "Os mercadores necessitavam de estradas seguras, pesos e medidas unificados e tribunais próprios, chocando-se com a fragmentação e tributação feudal."
    ),
    # q31 - Gab E
    (
        "EM13CHS401",
        "Nas oficinas e corporações de ofício medievais, a participação feminina caracterizava-se historicamente por:",
        [
            "Ocupar de modo exclusivo todas as posições de liderança e chefia nos conselhos de julgamento de mestres artesãos das cidades.",
            "Ser totalmente proibida em qualquer ramo produtivo, sendo vedada a presença de mulheres em feiras e oficinas comerciais.",
            "Receber salários três vezes superiores aos dos mestres artesãos do setor de tecelagem e olaria da capital.",
            "Comandar os destacamentos armados das milícias urbanas encarregadas da guarda das muralhas e torres de defesa dos burgos.",
            "Atuar intensamente em ramos têxteis, de fiação e alimentação, mas com remunerações inferiores e barreiras formais para assumir o mestrado corporativo."
        ],
        "E",
        "Mulheres trabalhavam intensamente no universo produtivo medieval (fiações, costura, comércio de alimentos), mas sofriam subordinação salarial e institucional."
    ),
    # q32 - Gab A
    (
        "EM13CHS404",
        "A teoria escolástica do 'justo preço' elaborada por Santo Tomás de Aquino buscava conciliar a prática mercantil com a moral cristã ao defender que:",
        [
            "O valor da mercadoria não devia ser determinado pela avidez do vendedor nem pela penúria do comprador, devendo cobrir custos e manutenção decente do artesão.",
            "O comerciante que vendesse artigos por valor inferior ao dobro de seu custo de fabricação cometia pecado mortal punível com excomunhão.",
            "O preço de qualquer artigo alimentar devia ser tabelado em cinquenta moedas de prata pelos generais da guarda de fronteira militar.",
            "As mercadorias deviam ser distribuídas gratuitamente a todos os nobres de castelos que participassem de cruzadas contra reinos orientais.",
            "A especulação imobiliária era a forma mais santa de acumular capitais para financiar a construção de catedrais góticas monumentais."
        ],
        "A",
        "Para Santo Tomás de Aquino, o justo preço repudiava a especulação e a cobrança abusiva na escassez, ancorando a troca na justiça comutativa."
    ),
    # q33 - Gab B
    (
        "EM13CHS401",
        "Na diversificada estratificação do campesinato medieval europeu, os chamados 'vilões' (*rustici* livres) distinguiam-se dos servos da gleba por:",
        [
            "Não pagarem qualquer tipo de imposto ou dízimo a nobres de castelos nem a padres de dioceses paroquiais.",
            "Desfrutarem de liberdade jurídica pessoal, podendo abandonar o feudo e casar-se sem necessidade de autorização ou pagamento de taxas ao senhor.",
            "Serem cavaleiros de infantaria pesada com direito a participar de torneios nobiliárquicos na corte imperial.",
            "Comandarem as oficinas corporativas de armaduras e ferramentas de cerco instaladas nos bairros comerciais de Paris.",
            "Viverem exclusivamente da caça de cervos e javalis em florestas pertencentes à coroa sem prestar serviços de lavoura."
        ],
        "B",
        "Embora explorados pelo senhorio, os camponeses livres (vilões) não tinham seus corpos atados à terra nem precisavam pagar taxas de casamento (*formariage*)."
    ),
    # q34 - Gab C
    (
        "EM13CHS402",
        "Em meio ao terror generalizado provocado pela propagação da Peste Negra entre 1348 e 1350, a ignorância médica e o fanatismo religioso resultaram em:",
        [
            "Adoção de métodos industriais de saneamento básico e filtração de águas encanadas por prefeituras comunais de cidades alemãs.",
            "Libertação pacífica de todos os servos e entrega dos bens da Igreja a médicos formados em faculdades de Pádua e Bolonha.",
            "Massacres e perseguições sangrentas contra comunidades judaicas e minorias, falsamente acusadas de provocarem a peste envenenando poços d'água.",
            "Proibição do culto a santos católicos em todas as paróquias urbanas e fechamento compulsório de mosteiros beneditinos.",
            "Assinatura de tratados de paz perpétua entre todas as monarquias feudais da Europa para combater a poluição de rios navegáveis."
        ],
        "C",
        "Buscando bodes expiatórios para o flagelo divino da peste, multidões enlouquecidas promoveram terríveis pogroms e queima de comunidades judaicas na Europa."
    ),
    # q35 - Gab D
    (
        "EM13CHS201",
        "O ritual feudo-vassálico da 'homenagem' e 'investidura', que unia membros da aristocracia militar (suseranos e vassalos), estruturava-se por meio de:",
        [
            "Um contrato trabalhista assinado perante tabeliães de cartórios civis com cláusulas de pagamento de salários mensais em dinheiro.",
            "Uma eleição secreta em que os camponeses da aldeia escolhiam quem seria o comandante das tropas de cavaleiros do senhorio.",
            "Um exame acadêmico rigoroso de filosofia escolástica realizado no plenário de universidades de teologia da capital.",
            "Um juramento sagrado de fidelidade com o beijo da paz (*osculum*) e a entrega de um objeto simbólico que representava a concessão do feudo.",
            "A entrega voluntária de todos os animais de corte de uma fazenda aos monges de abadias cistercienses da região de Champagne."
        ],
        "D",
        "O rito da homenagem criava um laço de reciprocidade militar e lealdade sagrada entre nobres livres, distinguindo a nobreza guerreira do campesinato servil."
    ),
    # q36 - Gab E
    (
        "EM13CHS401",
        "O expressivo crescimento populacional europeu entre os séculos XI e XIII foi impulsionado por um conjunto de inovações agrícolas medievais que incluiu:",
        [
            "A eletrificação de celeiros e o uso de tratores mecânicos movidos a carvão mineral nas lavouras do vale do rio Sena.",
            "O abandono total do uso de animais de carga em benefício do transporte manual exclusivo de grãos pelos servos do feudo.",
            "A proibição do corte de árvores florestais e a extinção de moinhos de água para preservar a pureza das nascentes fluviais.",
            "A importação de adubos químicos produzidos por companhias industriais instaladas no litoral oriental da América do Norte.",
            "O arado de ferro com aiveca (a charrua), o atrelamento peitoral de cavalos, a difusão dos moinhos hidráulicos e eólicos e a rotação trienal de culturas."
        ],
        "E",
        "A charrua permitiu sulcar terras pesadas, a rotação trienal evitou o esgotamento do solo e o atrelamento peitoral quadruplicou a força de tração animal."
    ),
    # q37 - Gab A
    (
        "EM13CHS402",
        "A célebre Batalha das Esporas Douradas (1302), na qual milícias comunais de artesãos e tecelões de Flandres derrotaram o exército de cavaleiros nobres da França, demonstrou:",
        [
            "A crescente força militar e política das corporações urbanas organizadas, capazes de abalar a hegemonia militar tradicional da cavalaria feudal.",
            "A submissão total dos mercadores flamengos às diretrizes absolutistas da corte papal de Avinhão e de Roma.",
            "O encerramento imediato do comércio de lã entre a Inglaterra e as cidades têxteis da região dos Países Baixos.",
            "A obrigatoriedade de que todos os operários de oficinas de tingimento de panos fossem clérigos ordenados em mosteiros de clausura.",
            "O triunfo definitivo do modo de produção escravista greco-romano sobre as oficinas de artesanato livre de cidades continentais."
        ],
        "A",
        "Infantes artesãos e tecelões a pé, munidos de lanças (*godendac*), esmagaram a cavalaria nobre francesa em Courtrai, coletando centenas de esporas de ouro."
    ),
    # q38 - Gab B
    (
        "EM13CHS401",
        "No contexto da expansão agrícola medieval dos séculos XII e XIII, as ordens monásticas reformadas (como os Cistercienses) desempenharam papel pioneiro ao:",
        [
            "Proibirem qualquer tipo de trabalho manual nos mosteiros, exigindo que os monges dedicassem suas vidas exclusivamente ao sono reparador.",
            "Colonizar regiões florestadas inóspitas, drenar pântanos, introduzir melhorias na criação de gado e expandir a fronteira agrícola europeia.",
            "Comandarem incursões armadas marítimas para queimar portos comerciais concorrentes no mar Tirreno e no Adriático.",
            "Exigirem que todos os camponeses fossem alfabetizados em hebraico clássico antes de iniciarem o plantio de vinhas e oliveiras.",
            "Financiarem a compra de frotas de caravelas oceânicas para transportar soldados mercenários para as costas da Índia."
        ],
        "B",
        "Seguindo a máxima beneditina *ora et labora* (ora e trabalha), os cistercienses desbravaram matas e pântanos, erguendo granjas exemplares na Europa."
    ),
    # q39 - Gab C
    (
        "EM13CHS401",
        "Ao contrastar o servo da gleba feudal com o operário fabril assalariado do capitalismo industrial, sociólogos do trabalho apontam como distinção basilar:",
        [
            "O operário fabril é proprietário dos meios mecânicos de produção, enquanto o servo medieval não possuía qualquer ferramenta de trabalho.",
            "O servo medieval podia demitir-se a qualquer momento de suas obrigações agrárias sem sofrer qualquer tipo de penalidade jurídica ou senhorial.",
            "O servo mantinha a posse e o controle direto sobre seus instrumentos e sobre o ritmo de seu trabalho no lote; o proletário vende apenas sua força de trabalho desprovido de meios próprios.",
            "O trabalhador assalariado moderno é legalmente proibido de abandonar a cidade onde reside por força de contratos vitalícios de trabalho.",
            "O servo feudal recebia aposentadoria compulsória aos quarenta anos de idade paga por fundos de previdência social do Estado monárquico."
        ],
        "C",
        "O servo produzia seus próprios meios de subsistência e detinha o controle prático do processo de cultivo, ao passo que o proletário vende apenas sua energia laboral."
    ),
    # q40 - Gab D
    (
        "EM13CHS402",
        "O surgimento do 'sistema de produção doméstica' (*putting-out system* ou *Verlagssystem*) a partir do final da Idade Média abalou as corporações de ofício ao:",
        [
            "Determinar que todas as oficinas urbanas fossem transferidas compulsoriamente para catedrais e mosteiros de clausura das capitais.",
            "Proibir o comércio de tecidos finos de lã nos mercados das cidades e nos entrepostos aduaneiros de portos marítimos do norte.",
            "Obrigar os mercadores a pagarem aos aprendizes salários fixados por ministérios do trabalho de cortes reais absolutistas.",
            "Levar comerciantes a distribuírem matérias-primas e ferramentas a camponeses no meio rural, burlando o monopólio e os preços das guildas urbanas.",
            "Exigir que todos os tecidos fossem fabricados exclusivamente por nobres cavaleiros que tivessem lutado em guerras territoriais na Itália."
        ],
        "D",
        "O mercador-capitalista contornou o rígido controle corporativo urbano entregando lã a famílias camponesas no campo, obtendo tecidos mais baratos e flexíveis."
    )
]

# 20 Difíceis (q41-q60) - Resoluções em 3 etapas obrigatórias
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS401",
        "Ao examinar a transição do feudalismo para o capitalismo, historiadores marxistas (como Maurice Dobb e Rodney Hilton) destacam que o fator primário da dissolução feudal residiu na:",
        [
            "Invenção do motor a combustão interna em oficinas artesanais da bacia do Reno no início do século treze.",
            "Recusa dos bispos católicos em ministrarem comunhões e celebrações pascais aos cavaleiros das tropas senhoriais.",
            "Doação espontânea de todos os castelos nobiliárquicos a associações de pescadores de rios navegáveis da Europa Central.",
            "Conversão de todos os generais de cavalaria aos ensinamentos pacifistas formulados por monges eremitas do Tibete.",
            "Crise interna da extração do excedente servil, provocada pela superexploração da força de trabalho camponesa e pelo esgotamento produtivo das terras."
        ],
        "E",
        "- **Etapa 1:** Analisar o 'Debate sobre a Transição': a controvérsia entre o modelo comercial externo (Sweezy) e o modelo das contradições internas (Dobb/Hilton).\n- **Etapa 2:** Observar a tese de Dobb e Hilton: o feudalismo ruiu por suas próprias leis de movimento — os senhores aumentaram as exações servis além da capacidade reprodutiva do campesinato.\n- **Etapa 3:** Concluir que a superexploração gerou escassez de alimentos, revoltas e fugas maciças para os burgos, desmantelando a base econômica senhorial."
    ),
    # q42 - Gab A
    (
        "EM13CHS404",
        "A transformação do 'tempo' na Baixa Idade Média, articulada pela difusão dos relógios mecânicos nas torres dos palácios comunais (estudada por Jacques Le Goff), expressou uma revolução cultural ao:",
        [
            "Secularizar a medição da duração da vida e do trabalho, subordinando a jornada laboral ao cálculo contábil do lucro mercantil e não aos ritmos cósmicos da Igreja.",
            "Obrigar todos os cidadãos dos burgos a acordarem no mesmo horário para realizar orações de joelhos voltados em direção à Terra Santa.",
            "Proibir o comércio de tecidos e grãos durante as horas de solstício de verão em cumprimento a decretos baixados pelo imperador bizantino.",
            "Exigir que todos os sinos das catedrais góticas fossem fundidos para fabricar canhões pesados de defesa de passos montanhosos alpinos.",
            "Subordinar a contratação de aprendizes em oficinas de sapataria à homologação expressa de conselhos de astrônomos de Alexandria."
        ],
        "A",
        "- **Etapa 1:** Compreender o tempo tradicional medieval: tempo da Igreja, de Deus e da natureza (marcado pelas estações, pelo sol e pelas badaladas dos sinos das paróquias).\n- **Etapa 2:** Observar a emergência da classe mercantil urbana: para o comerciante e para a manufatura corporativa, o tempo gasto é custo e dinheiro a ser medido com precisão.\n- **Etapa 3:** Concluir que os relógios mecânicos das torres cívicas simbolizaram a emancipação da razão burguesa sobre a tutela teológica do tempo."
    ),
    # q43 - Gab B
    (
        "EM13CHS402",
        "A divergência histórica no destino do campesinato entre a Europa Ocidental e a Europa Oriental pós-Peste Negra (a chamada 'segunda servidão' a leste do Elba) explica-se pelo fato de que:",
        [
            "Na Europa Oriental, os camponeses fundaram repúblicas comunistas industriais armadas com fuzis importados da costa da China.",
            "Na Europa Ocidental, a força dos burgos e a resistência camponesa enfraqueceram a servidão; a leste, cidades fracas e nobreza forte reataram laços servis brutais.",
            "Os reis de França e Inglaterra ordenaram o confisco de todas as ferramentas de ferro dos artesãos para enviá-las a ferreiros russos.",
            "A Igreja Ortodoxa exigiu a libertação irrestrita de todos os servos russos e poloneses em troca de indulgências papais negociadas em Roma.",
            "Os grandes proprietários rurais ocidentais foram executados em fogueiras públicas erguidas por tribunais da Santa Inquisição espanhola."
        ],
        "B",
        "- **Etapa 1:** Comparar as duas regiões: no Ocidente, a densidade urbana e as fugas para os burgos deram poder de barganha aos camponeses, levando à decadência da servidão.\n- **Etapa 2:** Analisar o Leste europeu (Polônia, Prússia, Rússia): cidades raras e débeis permitiram aos senhores feudais reescravizar os camponeses na terra (*segunda servidão*).\n- **Etapa 3:** Concluir que a geopolítica do comércio de grãos transformou o Leste europeu em celeiro servil para abastecer as cidades em crescimento do Ocidente."
    ),
    # q44 - Gab C
    (
        "EM13CHS401",
        "O fechamento das corporações de ofício medievais nos séculos XIV e XV, caracterizado pela monopolização oligárquica do mestrado pelas famílias mais ricas, gerou como efeito social:",
        [
            "A entrega voluntária de todas as oficinas artesanais para as congregações religiosas de noviços desprovidos de bens pessoais.",
            "A imediata desativação do uso de moedas metálicas de prata nos mercados municipais da região litorânea da Holanda e de Flandres.",
            "A proletarização crônica dos oficiais e jornaleiros, que se viram impedidos de se tornarem mestres e foram reduzidos à condição de assalariados permanentes.",
            "A expulsão de todos os nobres patrícios das capitais dos reinos por ordens emanadas de comitês sindicais de mineiros de carvão.",
            "O restabelecimento do escravismo antigo greco-romano nas oficinas urbanas sob supervisão dos generais da guarda imperial."
        ],
        "C",
        "- **Etapa 1:** Compreender a evolução das guildas: inicialmente corporações abertas com mobilidade social de aprendiz para oficial e de oficial para mestre.\n- **Etapa 2:** Observar o fechamento corporativo: no final da Idade Média, os mestres endureceram as regras, transformando o mestrado em privilégio hereditário familiar.\n- **Etapa 3:** Concluir que essa exclusão barrou a ascensão dos oficiais e jornaleiros, gerando greves urbanas (como a dos *Ciompi* em Florença) e antecipando o proletariado moderno."
    ),
    # q45 - Gab D
    (
        "EM13CHS401",
        "Na análise de Karl Marx em 'O Capital' (Capítulo 24: A Assim Chamada Acumulação Primitiva), o colapso da ordem feudal na Inglaterra caracterizou-se pela:",
        [
            "Doação permanente de todas as glebas agrícolas da coroa aos camponeses pobres sem cobrança de taxas ou arrendamentos.",
            "Transformação de todos os mosteiros e conventos medievais em escolas laicas de formação técnica para condutores de carretas.",
            "Proibição do comércio de lã inglesa com os teares industriais instalados nas comarcas portuárias da província de Flandres.",
            "Expropriação violenta do campesinato de suas terras comunais por meio dos cercamentos (*enclosures*), criando uma massa de trabalhadores despossuídos sem meios de produção.",
            "Subordinação das diretrizes de comércio exterior às bulas de regulamentação monetária aprovadas pelo sínodo dos bispos de Canterbury."
        ],
        "D",
        "- **Etapa 1:** Entender o conceito de acumulação primitiva: o processo histórico de separação violenta entre os produtores diretos e os seus meios de produção.\n- **Etapa 2:** Analisar os cercamentos dos campos (*enclosures*): a terra comunal foi privatizada para a criação de ovelhas (produção de lã), expulsando os camponeses.\n- **Etapa 3:** Concluir que os camponeses expropriados tornaram-se proletários 'livres e desprovidos de tudo', obrigados a vender sua força de trabalho nas manufaturas."
    ),
    # q46 - Gab E
    (
        "EM13CHS201",
        "Ao examinar a função da 'realeza sagrada' e da nobreza guerreira no imaginário medieval feudal, historiadores contemporâneos (como Georges Duby e Marc Bloch) demonstram que:",
        [
            "O poder dos monarcas feudais apoiava-se em corpos de exércitos profissionais assalariados e tributação centralizada exercida por via eletrônica.",
            "A autoridade dos senhores de castelo derivava da concordância formal obtida em eleições secretas realizadas entre os servos de cada manso.",
            "Os cavaleiros militares eram proibidos de portar espadas e lanças de ferro para não ferir a sensibilidade religiosa dos monges clérigos.",
            "A nobreza medieval considerava a atividade mercantil como a mais nobre e honrada ocupação de um descendente de linhagem senhorial.",
            "A legitimidade da exação senhorial sustentava-se no monopólio das armas e na ideologia da proteção militar contra invasores, combinada com a bênção da Igreja."
        ],
        "E",
        "- **Etapa 1:** Compreender a pulverização do poder no feudalismo: o Estado centralizado desapareceu, fragmentando a autoridade entre senhores de castelo (*ban* senhorial).\n- **Etapa 2:** Observar a troca simbólica e material: o senhor feudal justificava cobrar tributos servis alegando garantir a proteção física da comunidade contra bandos armados.\n- **Etapa 3:** Concluir que o monopólio da violência legítima aliou-se à chancela da Igreja para naturalizar a servidão como parte de um pacto cósmico imutável."
    ),
    # q47 - Gab A
    (
        "EM13CHS402",
        "A rebelião dos 'Ciompi' em Florença no ano de 1378 representou um episódio marcante na história das lutas urbanas medievais ao expressar:",
        [
            "A revolta dos trabalhadores desqualificados e sem direitos da indústria da lã, que exigiram representação política na comuna e o direito de constituir sua própria corporação.",
            "Uma tentativa da nobreza florentina de abolir o uso de moedas correntes de ouro (o florim) para restabelecer a economia de troca direta de lã bruta.",
            "A recusa dos monges franciscanos em prestarem assistência espiritual aos comerciantes italianos envolvidos no comércio com o império bizantino.",
            "A aliança armada dos grandes banqueiros da cidade com corporações de navegadores turcos para invadir os portos comerciais de Gênova e Veneza.",
            "A exigência dos mestres tecelões de expulsar todos os médicos e juristas da cidade para fundar uma ditadura autárquica de alfaiates."
        ],
        "A",
        "- **Etapa 1:** Identificar quem eram os *Ciompi*: trabalhadores manuais da indústria de tecidos de Florença (lavadores, cardadores), excluídos das artes e guildas oficiais.\n- **Etapa 2:** Analisar sua pauta de reivindicações: direito de associação corporativa, voz no governo municipal de Florença e proteção contra abusos de patrões.\n- **Etapa 3:** Reconhecer o levante de 1378 como um dos primeiros confrontos abertos entre capital mercantil urbano e proletariado assalariado pré-industrial."
    ),
    # q48 - Gab B
    (
        "EM13CHS401",
        "No confronto teológico e ético medieval sobre o dinheiro e o comércio, a condenação católica da 'usura' (empréstimo a juros) fundamentava-se na doutrina de que:",
        [
            "A posse de moedas de prata e ouro era um pecado imperdoável que impedia qualquer mercador de ser sepultado em solo sagrado da paróquia.",
            "Cobrar juros pelo decurso do tempo constituía a venda pecaminosa do tempo, o qual pertencia exclusivamente a Deus e não podia ser mercantilizado pelos homens.",
            "O comércio de grãos e cereais devia ser praticado exclusivamente por cidadãos que tivessem prestado serviços militares em guarnições de fronteira.",
            "As dívidas contraídas por senhores de castelos deviam ser perdoadas compulsoriamente a cada seis meses por determinação dos bispos provinciais.",
            "Os banqueiros medievais utilizavam balanças fraudulentas que adulteravam o peso do ouro para favorecer a aristocracia militar."
        ],
        "B",
        "- **Etapa 1:** Compreender a doutrina canônica tradicional: baseada em passagens bíblicas (Lucas) e em Aristóteles (*pecunia non parit pecuniam* — o dinheiro não gera dinheiro).\n- **Etapa 2:** Analisar a crítica teológica ao juro: o juro cobra pelo tempo transcorrido entre o empréstimo e a devolução, mercantilizando o tempo divino.\n- **Etapa 3:** Observar as consequências: essa condenação marginalizou inicialmente os mercadores cristãos e justificou a presença de judeus nas finanças medievais."
    ),
    # q49 - Gab C
    (
        "EM13CHS402",
        "A desagregação das rotas comerciais das Feiras de Champagne no final do século XIII e início do século XIV esteve associada à:",
        [
            "Invasão das cidades francesas por corsários escandinavos armados que queimaram todos os depósitos de fardos de seda e linho.",
            "Decisão unânime dos mercadores europeus de abandonar o comércio marítimo para dedicar-se unicamente ao cultivo de uvas em mosteiros.",
            "Abertura de rotas de navegação marítima direta pelo Estreito de Gibraltar entre a Itália e a Flandres, associada à fiscalização e tributação pesada da coroa francesa.",
            "Proibição papal do trânsito de caravanas comerciais que transportassem artigos manufacturados de couro nas estradas imperiais.",
            "Seca generalizada de todos os rios navegáveis da Europa Ocidental que impediu a locomoção de carretas terrestres por duas décadas."
        ],
        "C",
        "- **Etapa 1:** Analisar o auge das Feiras de Champagne: ponto de encontro terrestre entre comerciantes do norte (Flandres/Hansa) e do sul (italianos).\n- **Etapa 2:** Observar a inovação marítima: os marinheiros genoveses e venezianos abriram a rota marítima regular pelo Atlântico contornando a Península Ibérica até Bruges.\n- **Etapa 3:** Concluir que a rota marítima direta, mais barata e livre dos pesados pedágios dos condes franceses, esvaziou as feiras terrestres de Champagne."
    ),
    # q50 - Gab D
    (
        "EM13CHS401",
        "Ao examinar a relação jurídica entre o servo da gleba e a terra que ocupava, historiadores do direito medieval ressaltam a figura do 'duplo domínio', caracterizado por:",
        [
            "O domínio militar soberano exercido por generais de corpos navais e o domínio financeiro conferido a banqueiros de câmbio de moedas.",
            "A propriedade coletiva administrada por assembléias populares em que todos os camponeses votavam com direitos idênticos aos dos nobres.",
            "A autoridade absoluta dos bispos em confiscar a qualquer momento as lavouras sem necessidade de apresentar justificativa de ordem canônica.",
            "A divisão entre o 'domínio eminente' (pertencente ao senhor feudal, garantindo-lhe a cobrança de tributos) e o 'domínio útil' (pertencente ao servo, garantindo-lhe a posse prática e o cultivo da terra).",
            "A proibição legal de que o filho primogênito de um servo continuasse habitando a cabana de seus progenitores após atingir a maioridade civil."
        ],
        "D",
        "- **Etapa 1:** Analisar o conceito moderno de propriedade (exclusiva, una e individual, herdada do direito romano) versus o conceito feudal medieval.\n- **Etapa 2:** Observar a fragmentação feudal dos direitos sobre a terra: nenhum dos dois polos detinha a propriedade plena nos moldes modernos.\n- **Etapa 3:** Identificar a coexistência jurídica: o senhor tinha o domínio eminente (*tributo e justiça*), mas o servo tinha o domínio útil (*posse perpétua e trabalho diário*)."
    ),
    # q51 - Gab E
    (
        "EM13CHS402",
        "O Estatuto dos Trabalhadores de 1351 (*Statute of Labourers*), promulgado pelo Parlamento inglês do rei Eduardo III após a Peste Negra, representou uma medida de controle social ao:",
        [
            "Determinar o fechamento de todas as oficinas têxteis de Londres para forçar os artesãos a migrarem para as comarcas rurais da Escócia.",
            "Exigir que todos os proprietários de castelos doassem quarenta por cento de suas rendas anuais para socorrer as viúvas dos camponeses falecidos.",
            "Proibir o uso de moedas correntes de prata em transações comerciais realizadas fora do perímetro das grandes catedrais góticas.",
            "Conceder anistia judicial ampla e irrestrita a todos os servos que tivessem abandonado os domínios de seus senhores durante o período de epidemia.",
            "Fixar tetos máximos para salários em níveis anteriores à peste e tornar o trabalho obrigatório para todos os homens e mulheres desocupados com menos de sessenta anos."
        ],
        "E",
        "- **Etapa 1:** Analisar a conjuntura pós-Peste Negra: com menos trabalhadores vivos, a lei da oferta e da procura empurrou os salários reais para cima.\n- **Etapa 2:** Observar a reação legislativa da nobreza no parlamento: aprovaram leis duras tentando impedir os camponeses de cobrarem valores mais altos por seu trabalho.\n- **Etapa 3:** Concluir que essa tentativa autoritária de travar salários e amarrar os trabalhadores gerou fúria social acumulada, desembocando na Revolta Camponesa de 1381."
    ),
    # q52 - Gab A
    (
        "EM13CHS401",
        "A estrutura dos chamados 'campos abertos' (*open-field system*) na agricultura senhorial medieval europeia exigia a cooperação camponesa porque:",
        [
            "As faixas de terra de cada família servil eram dispersas e intercaladas com as de outros servos, tornando mandatório o calendário comum de semeadura, rotação e pastoreio coletivo no pousio.",
            "Os senhores feudais proibiam que as famílias camponesas residissem a menos de dez léguas de distância das muralhas fortificadas dos mosteiros beneditinos.",
            "A totalidade das colheitas de cereais era armazenada em cofres subterrâneos fechados com chaves custodiadas exclusivamente por magistrados municipais.",
            "As lavouras de trigo deviam ser cultivadas unicamente por soldados veteranos que tivessem participado de guerras navais no mar Báltico.",
            "A Igreja Católica determinava que os arados de madeira fossem benzidos a cada semana por padres em celebrações litúrgicas públicas."
        ],
        "A",
        "- **Etapa 1:** Compreender a organização espacial da aldeia feudal: não havia cercas separando propriedades privadas familiares contíguas.\n- **Etapa 2:** Analisar as faixas de cultivo: a distribuição em tiras dispersas distribuía o risco entre terras melhores e piores, exigindo decisões coletivas da comunidade aldeã.\n- **Etapa 3:** Identificar que a rotação trienal e o direito de soltar o gado nas faixas em pousio reforçavam laços comunitários que resistiram até os cercamentos modernos."
    ),
    # q53 - Gab B
    (
        "EM13CHS401",
        "A distinção entre as noções medievais de 'corporação de ofício' e o conceito moderno de 'empresa capitalista' reside fundamentalmente no fato de que as corporações:",
        [
            "Buscavam maximizar os lucros financeiros através de investimentos especulativos em bolsas mundiais de mercadorias agrícolas.",
            "Repudiavam a concorrência ilimitada e o livre mercado, priorizando a estabilidade dos produtores, a equidade nos preços e a solidariedade corporativa interna.",
            "Eram organizadas por comissões de operários industriais armados que decidiam os salários por meio de assembleias diretas em praças públicas.",
            "Funcionavam como instituições de caridade eclesiástica sem qualquer vínculo com a produção material ou o aprendizado técnico de ofícios.",
            "Adotavam a produção em série por meio de linhas de montagem automatizadas com operários especializados em tarefas fragmentadas."
        ],
        "B",
        "- **Etapa 1:** Analisar o modelo capitalista moderno: livre concorrência, livre fixação de preços, busca voraz de lucros e divisão extrema do trabalho.\n- **Etapa 2:** Observar a lógica corporativa medieval: produção regulamentada, proibição de publicidade, matérias-primas partilhadas e número fixo de aprendizes por mestre.\n- **Etapa 3:** Concluir que a corporação medieval visava proteger o artesão contra a concorrência voraz, mantendo um equilíbrio social estático subordinado à ética corporativa."
    ),
    # q54 - Gab C
    (
        "EM13CHS201",
        "Ao examinar a instituição da 'paz de Deus' e da 'trégua de Deus' promulgadas por concílios da Igreja a partir do século X, historiadores concluem que tais medidas visavam:",
        [
            "Abolir de vez a autoridade dos tribunais senhoriais e transferir a guarda das florestas para associações civis de pastores da montanha.",
            "Proibir terminantemente que qualquer nobre participasse de guerras territoriais contra cavaleiros vindos das estepes da Ásia Menor.",
            "Disciplinar e limitar a violência endêmica dos cavaleiros feudais, canalizando sua agressividade contra inimigos externos da cristandade (como nas Cruzadas).",
            "Exigir que todos os governantes de castelos se convertessem voluntariamente ao trabalho manual de lavoura de hortas comunitárias urbanas.",
            "Determinar o fechamento de oficinas de fundição de espadas e armaduras em benefício de fundições de arados de madeira para agricultura."
        ],
        "C",
        "- **Etapa 1:** Contextualizar a fragmentação violenta do século X: bandos de cavaleiros nobres assolavam aldeias, pilhando colheitas de camponeses e bens eclesiásticos.\n- **Etapa 2:** Analisar os movimentos da Paz de Deus (*Pax Dei*) e Trégua de Deus (*Treuga Dei*): proibição de atacar clérigos, camponeses e de guerrear em dias santos.\n- **Etapa 3:** Concluir que a Igreja transformou os guerreiros selvagens em 'cavaleiros de Cristo', canalizando sua força bélica para as guerras santas contra os infiéis (Cruzadas)."
    ),
    # q55 - Gab D
    (
        "EM13CHS402",
        "A emergência das chamadas 'cartas de franquia' (*cartas de foral*) outorgadas por reis ou senhores aos burgos medievais adquiriu significado na medida em que:",
        [
            "Subordinou as câmaras de vereadores municipais à fiscalização direta de comandantes de infantaria pesada da guarda feudal.",
            "Proibiu o trânsito de caravanas de comerciantes estrangeiros em portos de mar e rios navegáveis de províncias meridionais da Europa.",
            "Extinguiu as guildas e corporações profissionais para permitir a contratação de trabalhadores rurais sem salário formal em oficinas da capital.",
            "Concedeu autonomia administrativa, judiciária e fiscal às cidades em troca de pagamentos financeiros aos soberanos, enfraquecendo a nobreza local.",
            "Determinou que todos os habitantes urbanos deveriam cumprir três dias semanais de trabalho compulsório de corveia em feudos vizinhos."
        ],
        "D",
        "- **Etapa 1:** Compreender a luta dos burgos contra os senhores feudais vizinhos: as cidades nasciam dentro de senhorios e eram asfixiadas por pedágios e taxas abusivas.\n- **Etapa 2:** Analisar a aliança entre a monarquia e a burguesia: reis necessitavam de dinheiro para centralizar o poder e os burgueses necessitavam de ordem e liberdade jurídica.\n- **Etapa 3:** Concluir que as cartas de franquia arrancaram as cidades da jurisdição feudal, permitindo autogoverno comunal e dinamizando o capitalismo mercantil."
    ),
    # q56 - Gab E
    (
        "EM13CHS401",
        "O fenômeno da 'comutação' das rendas servis, que se disseminou pela Europa Ocidental nos séculos XIII e XIV, consistiu na transformação histórica em que:",
        [
            "Os camponeses passaram a prestar serviços militares perpétuos em embarcações navais em substituição à entrega de animais de corte.",
            "A nobreza aristocrática abriu mão de todos os seus castelos para viver como eremitas contemplativos nas florestas do interior.",
            "As assembleias paroquiais determinaram que os tributos episcopais fossem pagos unicamente em livros manuscritos de filosofia tomista.",
            "Os mestres artesãos das cidades aceitaram a obrigação compulsória de trabalhar nas minas de ferro dos senhores feudais sem receber salário.",
            "As prestações diretas em trabalho (corveia) e produtos agrícolas (talha) foram substituídas por pagamentos em dinheiro vivo fixados em moeda corrente."
        ],
        "E",
        "- **Etapa 1:** Compreender o contexto da monetarização da economia medieval: o ressurgimento do comércio urbano e das feiras fez os senhores desejarem bens de luxo.\n- **Etapa 2:** Observar a mudança tributária: para comprar sedas, armas finas e vinhos exóticos, o nobre precisava de moeda sonante, e não de dias de trabalho ineficiente.\n- **Etapa 3:** Concluir que transformar obrigações servis em aluguéis em dinheiro libertou o camponês da corveia física e preparou o terreno para o mercado moderno de trabalho."
    ),
    # q57 - Gab A
    (
        "EM13CHS404",
        "Ao investigar a relação entre a ética do trabalho medieval e o nascimento da burguesia ocidental, sociólogos e historiadores destacam que:",
        [
            "O mercador medieval enfrentou a ambiguidade de ser socialmente estigmatizado pela Igreja como pecador de usura, enquanto acumulava poder financeiro que sustentava monarquias.",
            "Os grandes comerciantes de tecidos e cereais renunciavam voluntariamente a qualquer lucro monetário para atender a ordens monásticas de pobreza extrema.",
            "A nobreza militar acolheu os comerciantes urbanos com entusiasmo imediato, cedendo-lhes assentos vitalícios nas cortes senhoriais de justiça provincial.",
            "O trabalho manual e o comércio marítimo gozavam de prestígio superior ao da oração e da guerra na literatura cavaleiresca do século doze.",
            "Os banqueiros medievais eram proibidos de financiar expedições comerciais marítimas por expressa determinação de conselhos comunais."
        ],
        "A",
        "- **Etapa 1:** Analisar o lugar incômodo do mercador: para a teologia escolástica tradicional, o mercador vivia do pecado (*homo mercator vix aut nunquam potest Deo placere*).\n- **Etapa 2:** Observar a realidade prática da Baixa Idade Média: reis, nobres e papas dependiam do crédito e das mercadorias de luxo fornecidas pelas casas mercantis.\n- **Etapa 3:** Concluir que essa tensão forçou a Igreja a redefinir doutrinas (como a legitimação do Purgatório, estudada por Le Goff) para absolver a atividade mercantil."
    ),
    # q58 - Gab B
    (
        "EM13CHS401",
        "A persistência de terras comunais (*ager communis*) nos feudos medievais europeus desempenhava uma função de sobrevivência para o campesinato porque:",
        [
            "Permitia que os servos vendessem fardos de lenha e carvão vegetal em portos de mar sem prestar contas aos magistrados urbanos.",
            "Garantia aos camponeses o direito coletivo de pastorear seus animais, recolher lenha para aquecimento e colher frutos em florestas e pastos comuns.",
            "Obrigava os bispos e cardeais a realizarem trabalhos de limpeza e desassoreamento de rios fluviais a cada mudança de estação.",
            "Assegurava aos filhos de servos a matrícula gratuita em escolas de medicina e jurisprudência sediadas na cidade de Bolonha.",
            "Proibia que cavaleiros da corte imperial caçassem cervos e javalis em propriedades particulares de lavradores de pequenas glebas."
        ],
        "B",
        "- **Etapa 1:** Compreender os bens comuns (*commons*): áreas do feudo (bosques, pântanos, pastagens) que não pertenciam a nenhum camponês individualmente.\n- **Etapa 2:** Analisar a economia camponesa: os direitos de uso comum supriam o que o pequeno lote servil não produzia (lenha para o inverno, madeira para reparos, pasto).\n- **Etapa 3:** Identificar que a perda desses direitos comunais na Idade Moderna (com os cercamentos) destruiu o equilíbrio ecológico e social da vida aldeã."
    ),
    # q59 - Gab C
    (
        "EM13CHS402",
        "Ao comparar as revoltas camponesas do século XIV (Jacqueries na França e a Revolta de Wat Tyler na Inglaterra), analistas da historiografia medieval ressaltam que:",
        [
            "Ambas foram movimentos estritamente pacíficos que se limitaram a enviar cartas manuscritas de apelo paternal aos monarcas reinantes.",
            "Ambos os movimentos foram liderados por banqueiros e financistas de cidades portuárias que exigiam a queima de cartórios de dívidas mobiliárias.",
            "A Jacquerie francesa foi uma explosão desorganizada de fúria e desespero; já a revolta inglesa apresentou articulação política sofisticada com programa explícito de reformas sociais.",
            "Os rebeldes franceses conseguiram derrubar a monarquia capetiana e instalar uma república parlamentarista operária nas margens do rio Sena.",
            "A revolta inglesa de 1381 visava coroar o general Wat Tyler como imperador absolutista supremo de todas as ilhas britânicas e de Flandres."
        ],
        "C",
        "- **Etapa 1:** Analisar a Jacquerie de 1358: motim camponês desesperado em meio ao caos da invasão inglesa, sem liderança unificada nem reivindicações institucionais claras.\n- **Etapa 2:** Analisar a Revolta Inglesa de 1381: liderada por Tyler e Ball, marchou sobre a capital com demandas articuladas (fim da servidão, revogação da Poll Tax, igualdade perante a lei).\n- **Etapa 3:** Concluir que, embora ambas tenham sido afogadas em sangue pela nobreza, a revolta inglesa demonstrou um grau sem precedentes de consciência política popular."
    ),
    # q60 - Gab D
    (
        "EM13CHS401",
        "Em síntese histórica de longo curso, a evolução do trabalho servil medieval em direção às formas modernas de trabalho livre na Europa Ocidental resultou da:",
        [
            "Decisão irrecorrível de concílios eclesiásticos de proibir o uso de arados puxados por bois e cavalos em comarcas das bacias do rio Reno.",
            "Extinção das universidades e o fechamento permanente de todas as bibliotecas públicas para isolar a juventude das doutrinas liberais.",
            "Concessão perpétua de títulos nobiliárquicos a todos os descendentes de servos falecidos durante a epidemia da Peste Negra.",
            "Confluência de pressões camponesas por liberdade, monetarização da economia rural, expansão urbana mercantil e centralização política monárquica.",
            "Restauração do absolutismo cesarista imperial romano com a convocação compulsória de operários das manufaturas para as legiões de fronteira."
        ],
        "D",
        "- **Etapa 1:** Articular os fatores determinantes: a resistência das massas rurais (luta de classes), a atração das cidades como refúgios de liberdade e a peste demográfica.\n- **Etapa 2:** Observar a transição econômica: o avanço do comércio e da moeda transformou o trabalho compulsório ineficiente em relações contratuais assalariadas e de arrendamento.\n- **Etapa 3:** Concluir que esse processo histórico secular desmontou a servidão feudal no Ocidente, assentando as bases materiais para o surgimento do capitalismo moderno."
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
        'objeto_de_conhecimento: "As Relações de Trabalho na Idade Média Européia: A Substituição da Escravidão Antiga pelo Colonato e pela Servidão Feudal; A Condição do Servo da Gleba: Obrigações Senhoriais (Corveia, Talha, Banalidades, Tostão de Pedro) e Fixação à Terra; O Renascimento Comercial e Urbano na Baixa Idade Média: O Trabalho Artesanal nas Cidades, As Corporações de Ofício (Mestres, Jornaleiros e Aprendizes); A Crise do Século XIV e as Grandes Revoltas Camponesas contra o Endurecimento Servil (Jacqueries francesas e a Revolta de Wat Tyler na Inglaterra)."',
        'ebook_fonte: "em-his-c14-servidao-feudal-corporacoes-oficio-capitalismo-comercial.md"',
        'habilidades: "EM13CHS201, EM13CHS401, EM13CHS402, EM13CHS404"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — Servidão Feudal, Corporações de Ofício e a Gênese do Trabalho Livre na Europa",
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
    linhas.append("- BLOCH, Marc. **A Sociedade Feudal**. Lisboa: Edições 70, 1987.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CHAUCER, Geoffrey. **Os Contos de Cantuária**. Tradução de Paulo Vizioli. São Paulo: T.A. Queiroz, 1988.")
    linhas.append("- DUBY, Georges. **As Três Ordens ou o Imaginário do Feudalismo**. Lisboa: Editorial Estampa, 1982.")
    linhas.append("- DUBY, Georges. **Guerreiros e Camponeses: o desenvolvimento da economia europeia (séculos VII a XII)**. Lisboa: Editorial Estampa, 1988.")
    linhas.append("- HILTON, Rodney (Org.). **A Transição do Feudalismo para o Capitalismo**. Rio de Janeiro: Paz e Terra, 1977.")
    linhas.append("- LE GOFF, Jacques. **Para um Novo Conceito de Idade Média: tempo, trabalho e cultura no Ocidente**. Lisboa: Editorial Estampa, 1980.")
    linhas.append("- LE GOFF, Jacques. **Tempo da Igreja e Tempo do Mercador e Outros Ensaios de Antropologia Histórica**. Lisboa: Edições 70, 2007.")
    linhas.append("- MARX, Karl. **O Capital: crítica da economia política (Livro I: O processo de produção do capital)**. Tradução de Rubens Enderle. São Paulo: Boitempo, 2013.")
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
        print("Sucesso absoluto! Capítulo 14 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

# -*- coding: utf-8 -*-
"""
Gerador do Capítulo 46: As Reformas Religiosas e a Fratura da Cristandade Ocidental
Gera 60 questões completas alinhadas estritamente ao e-book em-his-c46-reformas-religiosas-fratura-cristandade-ocidental.md
"""

import sys

def build_script():
    script_content = '''# -*- coding: utf-8 -*-
import sys

# Definicao das 60 questoes
questions = []

# ==========================================
# NIVEL BASICO (1 a 20)
# ==========================================

questions.append({
    "num": 1,
    "nivel": "basico",
    "hab": "EM13CHS101",
    "enunciado": "No contexto da crise moral da Igreja Católica no início do século XVI, a prática de simonia consistia em:",
    "alt_a": "comércio venal de cargos eclesiásticos e de relíquias sagradas de autenticidade duvidosa.",
    "alt_b": "doação gratuita de terras monásticas para camponeses desprovidos de meios de subsistência.",
    "alt_c": "recusa sistemática dos sacerdotes em realizar celebrações religiosas em língua latina.",
    "alt_d": "tradução direta dos textos sagrados para as línguas populares sem a prévia autorização papal.",
    "alt_e": "cobrança exclusiva de dízimos para a construção de hospitais públicos nas cidades mercantis.",
    "gabarito": "A",
    "resolucao": "A simonia representava a mercantilização da fé mediante a compra e venda de postos no clero e relíquias, gerando forte revolta moral entre teólogos e fiéis da época."
})

questions.append({
    "num": 2,
    "nivel": "basico",
    "hab": "EM13CHS102",
    "enunciado": "A condenação da usura pela doutrina tradicional da Igreja medieval gerava forte atrito socioeconômico com:",
    "alt_a": "os camponeses servis que exigiam a fixação perpétua de rendas em espécie sobre o trigo.",
    "alt_b": "a burguesia mercantil e financeira que dependia do empréstimo a juros para expandir o comércio.",
    "alt_c": "a nobreza guerreira que rejeitava o pagamento de taxas senhoriais sobre o pastoreio comunal.",
    "alt_d": "as ordens monásticas contemplativas dedicadas exclusivamente à produção agrícola de subsistência.",
    "alt_e": "os mestres de corporação que proibiam a circulação de moedas de prata no mercado urbano.",
    "gabarito": "B",
    "resolucao": "A classe burguesa encontrava-se tolhida pela condenação teológica católica do lucro e da usura, aspirando a uma espiritualidade que legitimasse suas práticas econômicas."
})

questions.append({
    "num": 3,
    "nivel": "basico",
    "hab": "EM13CHS104",
    "enunciado": "O evento histórico ocorrido em 31 de outubro de 1517 considerado o marco inaugural da Reforma Protestante foi:",
    "alt_a": "a execução do monge dominicano Girolamo Savonarola na fogueira em Florença.",
    "alt_b": "a assinatura do Tratado de Tordesilhas entre as monarquias ibéricas e o papa Alexandre VI.",
    "alt_c": "a afixação das 95 Teses por Martinho Lutero na porta da Igreja do Castelo de Wittenberg.",
    "alt_d": "a coroação de Henrique VIII como imperador supremo do Sacro Império Romano-Germânico.",
    "alt_e": "a convocação dos cardeais para a primeira sessão de abertura do Concílio de Trento.",
    "gabarito": "C",
    "resolucao": "A publicação das 95 Teses de Lutero em Wittenberg atacou frontalmente o tráfico de indulgências promovido por Roma, inaugurando a ruptura aberta com a cúria papal."
})

questions.append({
    "num": 4,
    "nivel": "basico",
    "hab": "EM13CHS501",
    "enunciado": "Entre os princípios teológicos basilares formulados por Martinho Lutero, destaca-se a justificação pela fé (Sola Fide), cujo sentido é:",
    "alt_a": "a salvação do fiel é obtida pela estrita obediência aos cânones eclesiásticos do papa.",
    "alt_b": "a salvação depende do acúmulo de esmolas materiais e da compra de indulgências papais.",
    "alt_c": "a salvação do indivíduo decorre da prática ininterrupta de rituais e penitências corporais.",
    "alt_d": "a salvação da alma é uma graça divina concedida pela fé sincera, e não por obras ou compras de perdão.",
    "alt_e": "a salvação depende exclusivamente da intermediação sacerdotal no confessionário perante o bispo.",
    "gabarito": "D",
    "resolucao": "Para Lutero, o ser humano é justificado perante Deus unicamente pela sua fé interior e pela graça (Sola Gratia), descartando a ideia de que boas obras comprem a remissão eterna."
})

questions.append({
    "num": 5,
    "nivel": "basico",
    "hab": "EM13CHS101",
    "enunciado": "A tradução da Bíblia do latim para o alemão por Martinho Lutero no Castelo de Wartburg teve como objetivo central:",
    "alt_a": "reforçar a autoridade do papa Leão X como intérprete exclusivo das Escrituras.",
    "alt_b": "garantir o controle dos mosteiros católicos sobre a alfabetização popular.",
    "alt_c": "restringir a leitura dos textos bíblicos aos príncipes e barões do Sacro Império.",
    "alt_d": "estabelecer o latim clássico como língua obrigatória em toda a administração civil.",
    "alt_e": "viabilizar o princípio do sacerdócio universal e a livre interpretação dos textos pelos próprios fiéis.",
    "gabarito": "E",
    "resolucao": "Ao traduzir a Bíblia para a língua vernácula alemã, Lutero rompeu o monopólio clerical da leitura bíblica, permitindo que todo crente tivesse contato direto com a Palavra."
})

questions.append({
    "num": 6,
    "nivel": "basico",
    "hab": "EM13CHS102",
    "enunciado": "Na doutrina de João Calvino desenvolvida em Genebra, o conceito de predestinação absoluta afirmava que:",
    "alt_a": "Deus já determinou desde a eternidade quem será salvo e quem será condenado, de acordo com Sua vontade insondável.",
    "alt_b": "o livre-arbítrio dos seres humanos decide seu próprio destino espiritual por meio de atos caridosos.",
    "alt_c": "todos os homens e mulheres herdam a salvação automática caso participem dos sete sacramentos.",
    "alt_d": "as orações dos santos e dos mártires podem reverter sentenças condenatórias após o falecimento.",
    "alt_e": "o soberano civil tem o poder sagrado de perdoar os pecados de todos os seus vassalos temporais.",
    "gabarito": "A",
    "resolucao": "O calvinismo defende a soberania absoluta de Deus, que elegeu de antemão aqueles que receberão a vida eterna e aqueles destinados à perdição, sem depender do mérito humano."
})

questions.append({
    "num": 7,
    "nivel": "basico",
    "hab": "EM13CHS104",
    "enunciado": "De acordo com o sociólogo Max Weber em sua célebre tese histórica, a ética calvinista favoreceu o desenvolvimento do capitalismo moderno porque:",
    "alt_a": "proibiu qualquer tipo de atividade comercial ou poupança monetária entre os cidadãos devotos.",
    "alt_b": "enxergava o trabalho disciplinado, a sobriedade e o sucesso material como sinais visíveis da eleição divina.",
    "alt_c": "defendia a distribuição comunal imediata de todas as propriedades fabris entre os mendigos urbanos.",
    "alt_d": "considerava a pobreza extrema como a única condição espiritual indispensável para alcançar o paraíso.",
    "alt_e": "estimulava o consumo ostentoso de bens supérfluos pelas famílias aristocráticas e mercantis.",
    "gabarito": "B",
    "resolucao": "Max Weber demonstrou que a valorização moral do trabalho constante, aliada à condenação do luxo e do desperdício, gerou uma poupança sistemática e o reinvestimento produtivo do capital."
})

questions.append({
    "num": 8,
    "nivel": "basico",
    "hab": "EM13CHS501",
    "enunciado": "O Ato de Supremacia de 1534, promulgado pelo Parlamento inglês durante o reinado de Henrique VIII, teve como consequência imediata:",
    "alt_a": "a subordinação irrestrita da coroa britânica às diretrizes diplomáticas do bispo de Roma.",
    "alt_b": "a extinção de todas as paróquias locais e a destruição total das catedrais góticas da Inglaterra.",
    "alt_c": "a criação da Igreja Anglicana sob a liderança direta do próprio monarca como chefe supremo.",
    "alt_d": "a adesão completa da Inglaterra aos dogmas teológicos e litúrgicos do calvinismo suíço.",
    "alt_e": "a união militar da monarquia inglesa com os exércitos imperiais espanhóis de Carlos V.",
    "gabarito": "C",
    "resolucao": "O Ato de Supremacia rompeu os laços formais com Roma, transformando o rei Henrique VIII no líder soberano da Igreja da Inglaterra e confiscando os bens territoriais da Igreja Católica."
})

questions.append({
    "num": 9,
    "nivel": "basico",
    "hab": "EM13CHS101",
    "enunciado": "A reação institucional da Igreja Católica contra a rápida expansão das confissões protestantes na Europa ficou conhecida como:",
    "alt_a": "Guerra das Duas Rosas.",
    "alt_b": "Renascença Carolíngia.",
    "alt_c": "Paz de Westfália.",
    "alt_d": "Contrarreforma ou Reforma Católica.",
    "alt_e": "Grande Cisma do Oriente.",
    "gabarito": "D",
    "resolucao": "A Contrarreforma compreendeu uma série de medidas defensivas e de renovação interna adotadas pela Sé Romana para combater a expansão protestante e reafirmar sua ortodoxia."
})

questions.append({
    "num": 10,
    "nivel": "basico",
    "hab": "EM13CHS102",
    "enunciado": "O Concílio de Trento (1545-1563) foi convocado pela Sé Romana para definir a estratégia da Contrarreforma. Entre suas principais deliberações dogmáticas, figurou:",
    "alt_a": "a eliminação definitiva do celibato clerical para atrair novos párocos entre a classe nobre.",
    "alt_b": "a aceitação irrestrita do princípio luterano de justificação exclusiva pela fé pessoal.",
    "alt_c": "a redução dos sacramentos sagrados para apenas o batismo e a eucaristia simplificada.",
    "alt_d": "a permissão aos fiéis para redigirem catecismos próprios de acordo com o entendimento de cada paróquia.",
    "alt_e": "a reafirmação inflexível dos sete sacramentos e a confirmação do papa como autoridade máxima da fé cristã.",
    "gabarito": "E",
    "resolucao": "Trento manteve integralmente a doutrina católica dos sete sacramentos, a autoridade dogmática papal e a tradição eclesiástica ao lado das Sagradas Escrituras."
})

questions.append({
    "num": 11,
    "nivel": "basico",
    "hab": "EM13CHS104",
    "enunciado": "No contexto da Contrarreforma, o Tribunal do Santo Ofício da Inquisição tinha como função primordial:",
    "alt_a": "perseguir e julgar indivíduos acusados de heresia, apostasia e desvio da ortodoxia católica.",
    "alt_b": "organizar feiras comerciais livres de impostos alfandegários para a venda de trigo nos portos.",
    "alt_c": "financiar expedições mercantis de armadores particulares para as Índias Orientais.",
    "alt_d": "subsidiar a construção de fábricas têxteis estatais no interior dos reinos ibéricos.",
    "alt_e": "promover conferências de diálogo ecumênico entre teólogos luteranos, calvinistas e católicos.",
    "gabarito": "A",
    "resolucao": "O Santo Ofício, reorganizado pela bula papal de Paulo III em 1542, atuava como instrumento repressivo contra desvios doutrinários, aplicando penas severas que incluíam a fogueira."
})

questions.append({
    "num": 12,
    "nivel": "basico",
    "hab": "EM13CHS501",
    "enunciado": "O Index Librorum Prohibitorum, instituído formalmente pelo papa Paulo IV em 1559, consistia em:",
    "alt_a": "uma lista oficial de livros proibidos cuja leitura e impressão eram vetadas aos católicos sob pena de excomunhão.",
    "alt_b": "um catálogo de tratados jurídicos obrigatórios para os advogados atuantes nas cortes reais europeias.",
    "alt_c": "uma enciclopédia pública contendo as obras completas dos filósofos da Grécia e de Roma.",
    "alt_d": "uma cartilha de gramática vernácula voltada para o aprendizado do povo nas aldeias camponesas.",
    "alt_e": "um manual técnico com orientações sobre navegação astronômica e cartografia oceânica.",
    "gabarito": "A",
    "resolucao": "O Index foi a ferramenta censória da Igreja Católica para impedir a circulação de ideias heréticas, obras protestantes e textos científicos considerados subversivos à fé."
})

questions.append({
    "num": 13,
    "nivel": "basico",
    "hab": "EM13CHS101",
    "enunciado": "A Companhia de Jesus, ordem religiosa fundada por Inácio de Loyola e aprovada em 1540 pelo papa Paulo III, destacou-se por:",
    "alt_a": "abandonar totalmente o estudo da teologia clássica e a vida em comunidades urbanas organizadas.",
    "alt_b": "adotar rígida disciplina militar e atuar intensamente na catequese missionária na América, Ásia e África.",
    "alt_c": "defender abertamente os princípios luteranos de livre exame e casamento para os sacerdotes ordenados.",
    "alt_d": "opor-se à autoridade papal e pregar a subordinação total dos bispos aos monarcas temporais.",
    "alt_e": "promover revoltas camponesas armadas contra os privilégios dos latifundiários católicos na Baviera.",
    "gabarito": "B",
    "resolucao": "Conhecidos como jesuítas, os membros da Companhia de Jesus atuaram como a linha de frente da Igreja Romana, combinando sólida formação intelectual, obediência irrestrita ao papa e evangelização global."
})

questions.append({
    "num": 14,
    "nivel": "basico",
    "hab": "EM13CHS102",
    "enunciado": "A invenção da imprensa de tipos móveis por Johannes Gutenberg, em meados do século XV, foi crucial para a Reforma Protestante porque:",
    "alt_a": "bloqueou a circulação de impressos em toda a bacia do rio Reno devido à censura dos monges copistas.",
    "alt_b": "permitiu a multiplicação rápida e barata de folhetos, tratados e bíblias vernáculas por toda a Europa.",
    "alt_c": "tornou os livros manuscritos muito mais acessíveis e baratos do que as edições impressas industriais.",
    "alt_d": "obrigou Lutero a queimar todas as suas anotações antes de comparecer perante o imperador Carlos V.",
    "alt_e": "restringiu a leitura teológica unicamente às cortes monárquicas da península Itálica.",
    "gabarito": "B",
    "resolucao": "A imprensa possibilitou que as ideias de Lutero e outros reformadores fossem difundidas velozmente em milhares de exemplares em alemão e outras línguas, escapando do controle episcopal."
})

questions.append({
    "num": 15,
    "nivel": "basico",
    "hab": "EM13CHS104",
    "enunciado": "A revolta dos camponeses alemães (1524-1525), liderada pelo pregador Thomas Müntzer, gerou de Martinho Lutero:",
    "alt_a": "apoio incondicional com envio de tropas armadas para derrubar os castelos senhoriais.",
    "alt_b": "total indiferença, recusando-se a escrever qualquer palavra sobre a rebelião rural.",
    "alt_c": "dura condenação da insurreição e incentivo explícito aos príncipes para reprimirem os rebeldes com rigor.",
    "alt_d": "adesão ao programa anabatista de abolição imediata da propriedade privada da terra.",
    "alt_e": "aliança estratégica com os camponeses para fundar uma república democrática na Turíngia.",
    "gabarito": "C",
    "resolucao": "Lutero dependia da proteção política dos príncipes alemães contra o imperador e o papa; por isso, condenou veementemente a insurreição de Müntzer no panfleto Contra as Hordas Ladras e Assassinas de Camponeses."
})

questions.append({
    "num": 16,
    "nivel": "basico",
    "hab": "EM13CHS501",
    "enunciado": "Na Suíça e na França, os seguidores da vertente reformada orientada pelas teses de João Calvino foram chamados historicamente de:",
    "alt_a": "franciscanos e dominicanos.",
    "alt_b": "huguenotes e puritanos.",
    "alt_c": "anglicanos e marranos.",
    "alt_d": "ortodoxos e coptas.",
    "alt_e": "jesuítas e beneditinos.",
    "gabarito": "B",
    "resolucao": "Os calvinistas receberam denominações regionais: huguenotes na França, puritanos na Inglaterra, presbiterianos na Escócia e reformados nos Países Baixos e na Suíça."
})

questions.append({
    "num": 17,
    "nivel": "basico",
    "hab": "EM13CHS101",
    "enunciado": "A Paz de Augsburgo (1555) estabeleceu no Sacro Império Romano-Germânico o célebre princípio jurídico 'cuius regio, eius religio', significando que:",
    "alt_a": "cada príncipe soberano tinha o direito de determinar a religião oficial (católica ou luterana) de seu território.",
    "alt_b": "o papa em Roma passava a nomear diretamente todos os governadores das cidades alemãs.",
    "alt_c": "os cidadãos comuns tinham plena liberdade de fundar qualquer culto sem supervisão estatal.",
    "alt_d": "o luteranismo foi declarado a única fé autorizada em todo o continente europeu.",
    "alt_e": "a Igreja Católica abriu mão de todas as suas catedrais situadas ao norte dos Alpes.",
    "gabarito": "A",
    "resolucao": "O princípio consagrava que a religião do governante seria a religião de seus súditos, reconhecendo a legalidade da fé luterana ao lado da católica nos principados alemães."
})

questions.append({
    "num": 18,
    "nivel": "basico",
    "hab": "EM13CHS102",
    "enunciado": "O monge dominicano Johann Tetzel ficou marcado nos acontecimentos pré-Reforma na Alemanha pela venda de indulgências com o lema popular de que:",
    "alt_a": "a oração silenciosa liberta a mente sem nenhuma necessidade de ouro ou prata.",
    "alt_b": "assim que a moeda cai na caixa e tilinta, a alma salta do purgatório para o céu.",
    "alt_c": "apenas os reis coroados por Deus possuem a chave sagrada das portas celestes.",
    "alt_d": "a leitura da Bíblia em alemão é o único remédio verdadeiro para curar as almas.",
    "alt_e": "os mosteiros devem abrir suas despensas e doar grãos para alimentar os necessitados.",
    "gabarito": "B",
    "resolucao": "Tetzel utilizava uma retórica apelativa e mercantil para convencer a população a comprar cartas de indulgência, fato que precipitou a indignação de Martinho Lutero em 1517."
})

questions.append({
    "num": 19,
    "nivel": "basico",
    "hab": "EM13CHS104",
    "enunciado": "A cidade de Genebra, durante o período em que esteve sob a liderança teológica e cívica de João Calvino a partir de 1541, caracterizou-se por:",
    "alt_a": "uma monarquia parlamentar com ampla tolerância religiosa para todas as correntes filosóficas.",
    "alt_b": "uma democracia direta que aboliu totalmente qualquer controle de conduta moral sobre os cidadãos.",
    "alt_c": "uma teocracia republicana com vigilância austera dos costumes e repressão a heresias e desvios morais.",
    "alt_d": "um protetorado militar espanhol que restabeleceu a missa tridentina e a submissão aos cardeais.",
    "alt_e": "um centro de teatro satírico onde as autoridades religiosas eram ridicularizadas publicamente.",
    "gabarito": "C",
    "resolucao": "Genebra transformou-se na Roma do protestantismo, regida por um Consistório eclesiástico que fiscalizava a vida pública e privada, banindo o luxo, os jogos, as danças e punindo a dissidência."
})

questions.append({
    "num": 20,
    "nivel": "basico",
    "hab": "EM13CHS501",
    "enunciado": "Em relação à autoridade papal, os reformadores Martinho Lutero e João Calvino convergiam no ponto de que:",
    "alt_a": "o papa exercia uma sucessão divina legítima instituída diretamente pelo apóstolo Pedro.",
    "alt_b": "a cúria pontifícia de Roma detinha a primazia irrevogável sobre a interpretação das Escrituras.",
    "alt_c": "as bulas papais possuíam valor sagrado igual ou superior ao dos textos bíblicos originais.",
    "alt_d": "o papa não possuía infalibilidade nem jurisdição divina sobre as consciências dos cristãos.",
    "alt_e": "o bispo de Roma deveria assumir o trono político unificado de todos os reinos ocidentais.",
    "gabarito": "D",
    "resolucao": "Ambos os reformadores rejeitaram categoricamente a primazia e a infalibilidade do papado, afirmando que a autoridade soberana e exclusiva reside na Palavra de Deus (Sola Scriptura)."
})

# ==========================================
# NIVEL INTERMEDIARIO (21 a 40)
# ==========================================

questions.append({
    "num": 21,
    "nivel": "intermediario",
    "hab": "EM13CHS101",
    "enunciado": "Analise a conexão socioeconômica entre os interesses da nobreza alemã e o apoio conferido à pregação de Martinho Lutero contra a Sé de Roma:\\n\\nI. A nobreza almejava apropriar-se do vasto patrimônio fundiário da Igreja Católica em seus domínios territoriais.\\nII. Os príncipes desejavam estancar a evasão de capitais e tributos senhoriais remetidos anualmente para a cúria pontifícia.\\nIII. Os governantes germânicos pretendiam estabelecer um governo camponês comunista baseado na abolição do dízimo senhorial.\\n\\nEstá correto o que se afirma em:",
    "alt_a": "I e II, apenas.",
    "alt_b": "III, apenas.",
    "alt_c": "I e III, apenas.",
    "alt_d": "II e III, apenas.",
    "alt_e": "I, II e III.",
    "gabarito": "A",
    "resolucao": "As proposições I e II expressam as motivações materiais da nobreza (apropriação de terras e corte de envio de tributos a Roma). A proposição III é falsa, pois os nobres esmagaram as rebeliões camponesas."
})

questions.append({
    "num": 22,
    "nivel": "intermediario",
    "hab": "EM13CHS102",
    "enunciado": "Ao comparar a concepção de fé entre Martinho Lutero e a teologia tradicional católica reafirmada no Concílio de Trento, constata-se que:",
    "alt_a": "Trento aceitou a justificação pela fé pura, eliminando a exigência de penitências e obras de caridade.",
    "alt_b": "Lutero defendeu a cooperatividade das boas obras e dos sacramentos sacerdotais como necessários para a justificação.",
    "alt_c": "Trento estipulou que a salvação requer a fé associada às boas obras e aos sacramentos ministrados pela Igreja.",
    "alt_d": "ambas as partes concordaram que a leitura individual da Bíblia dispensa qualquer guia espiritual ordenado.",
    "alt_e": "Lutero manteve a celebração da missa obrigatória em latim para preservar o mistério dos sacramentos.",
    "gabarito": "C",
    "resolucao": "Enquanto Lutero sustentou o Sola Fide (justificação somente pela fé como dom de Deus), Trento manteve o dogma de que a salvação opera por meio da fé unida às boas obras e sacramentos administrados pelo clero."
})

questions.append({
    "num": 23,
    "nivel": "intermediario",
    "hab": "EM13CHS104",
    "enunciado": "A ruptura de Henrique VIII com o papado romano por meio do Ato de Supremacia de 1534 esteve intrinsecamente vinculada a motivações de caráter:",
    "alt_a": "exclusivamente ascético e monástico, buscando restaurar o ideal primitivo dos primeiros eremitas cristãos.",
    "alt_b": "político, dinástico e fiscal, envolvendo a sucessão do trono Tudor e a expropriação de terras e mosteiros católicos.",
    "alt_c": "social e camponês, com a meta de entregar latifúndios para o cultivo coletivo dos servos despossuídos.",
    "alt_d": "militar e defensivo, para impedir a invasão do litoral britânico por frotas navais holandesas e genovesas.",
    "alt_e": "teológico rigoroso, adotando de imediato e sem reservas todos os dogmas eclesiásticos de Calvino.",
    "gabarito": "B",
    "resolucao": "Henrique VIII precisava de um herdeiro varão (negado pelo casamento com Catarina de Aragão, o que motivou o pedido de anulação negado por Clemente VII) e aproveitou a ruptura para consolidar o absolutismo real e enriquecer o Tesouro com terras monásticas."
})

questions.append({
    "num": 24,
    "nivel": "intermediario",
    "hab": "EM13CHS501",
    "enunciado": "O conflito teológico e político que culminou na execução do médico espanhol Miguel Servet na fogueira de Genebra em 1553 evidencia:",
    "alt_a": "a perfeita harmonia entre a liderança calvinista e as diversas vozes divergentes do pensamento renascentista.",
    "alt_b": "a subordinação imediata dos magistrados de Genebra às determinações do tribunal inquisitorial da Espanha.",
    "alt_c": "a tolerância irrestrita com minorias intelectuais que criticavam o dogma católico da virgindade perpétua de Maria.",
    "alt_d": "o rigor dogmático da teocracia genebrina, que não hesitava em punir com pena de morte a contestação da Trindade.",
    "alt_e": "a completa extinção da pena de morte nos territórios governados pelas igrejas oriundas da Reforma.",
    "gabarito": "D",
    "resolucao": "A execução de Servet demonstrou que a Reforma não significou tolerância religiosa imediata; as novas ortodoxias protestantes, como a genebrina de Calvino, também reprimiam duramente divergências teológicas consideradas heréticas."
})

questions.append({
    "num": 25,
    "nivel": "intermediario",
    "hab": "EM13CHS101",
    "enunciado": "A política de criação de seminários para a formação de padres, oficializada pelas resoluções do Concílio de Trento, teve como objetivo direto combater:",
    "alt_a": "a ausência de mosteiros contemplativos nas regiões rurais da península Itálica.",
    "alt_b": "o despreparo teológico, o concubinato e o desconhecimento dos cânones pelos membros do clero secular.",
    "alt_c": "o crescimento do número de monges dedicados à tradução dos textos bíblicos para o latim.",
    "alt_d": "a cobrança de dízimos para a construção de palácios episcopais na cidade de Roma.",
    "alt_e": "a presença de cavaleiros cruzados no comando das escolas paroquiais católicas.",
    "gabarito": "B",
    "resolucao": "Trento percebeu que a fraqueza moral e intelectual do baixo clero abria flancos para o avanço protestante; por isso instituiu seminários em cada diocese para educar, moralizar e preparar os sacerdotes."
})

questions.append({
    "num": 26,
    "nivel": "intermediario",
    "hab": "EM13CHS102",
    "enunciado": "Sob a perspectiva sociológica de Max Weber, a grande afinidade eletiva entre a ética calvinista e a consolidação do modo de produção capitalista decorreu:",
    "alt_a": "da eliminação da propriedade privada e da criação de manufaturas estatais no território suíço.",
    "alt_b": "da transmutação do trabalho profissional em um dever moral e na legitimação do acúmulo de riqueza sem ostentação.",
    "alt_c": "do estímulo ao esbanjamento de moedas em festividades populares para dinamizar o comércio exterior.",
    "alt_d": "da condenação definitiva do comércio marítimo internacional por julgá-lo pecaminoso e degradante.",
    "alt_e": "da recusa dos calvinistas em pagar juros ou emitir letras de câmbio nas praças financeiras.",
    "gabarito": "B",
    "resolucao": "O ascetismo intramundano do calvinismo encarava o trabalho metódico como vocação divina (Beruf), e o lucro gerado, em vez de consumido no luxo supérfluo, era continuamente poupado e reinvestido."
})

questions.append({
    "num": 27,
    "nivel": "intermediario",
    "hab": "EM13CHS104",
    "enunciado": "A postura adotada por Martinho Lutero durante a Dieta de Worms (1521), diante do imperador Carlos V e dos dignitários da Igreja Católica, notabilizou-se por:",
    "alt_a": "uma retratação imediata e submissão aos anátemas lançados pela bula papal Exsurge Domine.",
    "alt_b": "um pedido formal de auxílio financeiro à cúria de Roma para construir sua própria universidade.",
    "alt_c": "a recusa enfática em revogar seus escritos, declarando-se cativo unicamente da Palavra de Deus e de sua consciência.",
    "alt_d": "a assinatura de um pacto secreto de vassalagem perante o rei da França Francisco I contra o imperador.",
    "alt_e": "o compromisso de aceitar todos os decretos dos concílios eclesiásticos como infalíveis.",
    "gabarito": "C",
    "resolucao": "Em Worms, Lutero afirmou sua famosa declaração de que não podia nem queria retratar-se de nada, a menos que fosse convencido pelo testemunho das Escrituras ou por razão evidente, pois agir contra a consciência não é seguro."
})

questions.append({
    "num": 28,
    "nivel": "intermediario",
    "hab": "EM13CHS501",
    "enunciado": "A atuação da Companhia de Jesus no continente americano, com destaque para a colonização portuguesa no Brasil e espanhola no Rio da Prata, pautou-se fundamentalmente por:",
    "alt_a": "um esforço de catequização e aculturação das populações indígenas, aliado à formação de colégios para a elite colonial.",
    "alt_b": "um incentivo aberto à revolta militar dos povos originários contra a autoridade metropolitana das coroas ibéricas.",
    "alt_c": "uma recusa sistemática em aprender as línguas nativas ou adaptar elementos rituais para a evangelização.",
    "alt_d": "uma pregação baseada nos postulados luteranos de eliminação do batismo infantil e rejeição aos santos católicos.",
    "alt_e": "uma exclusão proposital dos filhos de colonizadores brancos das salas de aula dos colégios fundados nas cidades.",
    "gabarito": "A",
    "resolucao": "Os jesuítas expandiram a fé católica nas possessões ultramarinas por meio das missões/aldeamentos com os indígenas e da instrução clássica e teológica ministrada aos filhos das classes dirigentes coloniais."
})

questions.append({
    "num": 29,
    "nivel": "intermediario",
    "hab": "EM13CHS101",
    "enunciado": "A disseminação do anabatismo durante a Reforma radical na Europa Central provocou intensa perseguição tanto por católicos quanto por luteranos e calvinistas porque os anabatistas:",
    "alt_a": "pregavam a obediência cega aos decretos inquisitoriais e a queima imediata de qualquer texto bíblico vernáculo.",
    "alt_b": "defendiam o batismo apenas na idade adulta, a separação radical entre Igreja e Estado e o pacifismo ou comunitarismo de bens.",
    "alt_c": "exigiam que o papa reassumisse o comando político supremo de todas as cidades mercantis independentes.",
    "alt_d": "rejeitavam a crença na existência de Cristo e adotavam cultos pagãos recuperados da Antiguidade clássica.",
    "alt_e": "propunham que os monarcas absolutistas acumulassem também o cargo de bispos diocesanos perpétuos.",
    "gabarito": "B",
    "resolucao": "Os anabatistas representavam a ala radical da Reforma: rejeitavam o batismo infantil (rebatizando adultos conscientes), recusavam juramentos cívicos e serviço militar e muitas vezes propunham a partilha de bens, o que desafiava a ordem feudal e burguesa."
})

questions.append({
    "num": 30,
    "nivel": "intermediario",
    "hab": "EM13CHS102",
    "enunciado": "O massacre da Noite de São Bartolomeu, ocorrido em Paris em 24 de agosto de 1572, ilustra de forma dramática:",
    "alt_a": "a assinatura pacífica de um tratado de livre comércio entre os reinos da França, da Inglaterra e da Suécia.",
    "alt_b": "a derrocada definitiva do catolicismo na corte francesa e a consagração do luteranismo como religião da dinastia Valois.",
    "alt_c": "a violência sectária das guerras religiosas, com o assassinato em massa de milhares de nobres e burgueses protestantes huguenotes.",
    "alt_d": "a invasão da cidade de Paris por esquadras espanholas sob o comando direto dos generais calvinistas de Flandres.",
    "alt_e": "o motim de camponeses contra a introdução da imprensa de Gutenberg nos ateliês de gravuras da capital.",
    "gabarito": "C",
    "resolucao": "A matança de milhares de huguenotes durante a Noite de São Bartolomeu, orquestrada por facções ultracatólicas da nobreza francesa, representou o ponto culminante das sangrentas Guerras de Religião na França."
})

questions.append({
    "num": 31,
    "nivel": "intermediario",
    "hab": "EM13CHS104",
    "enunciado": "O Edito de Nantes, promulgado em 1598 pelo rei Henrique IV de França, representou um marco histórico na transição moderna porque:",
    "alt_a": "concedeu aos protestantes calvinistas (huguenotes) liberdade de culto e posse de praças-fortes militares no território francês.",
    "alt_b": "expulsou todos os comerciantes católicos das principais cidades portuárias do reino da França.",
    "alt_c": "proibiu terminantemente a celebração de qualquer culto religioso cristão que utilizasse a língua francesa.",
    "alt_d": "subordinou as finanças da coroa de Paris às ordens diretas emanadas pelo Santo Ofício de Roma.",
    "alt_e": "determinou a destruição obrigatória de todas as prensas de tipos móveis instaladas no vale do Loire.",
    "gabarito": "A",
    "resolucao": "O Edito de Nantes encerrou temporariamente as Guerras de Religião na França ao garantir tolerância religiosa e direitos cívicos aos huguenotes, constituindo uma precoce experiência de conciliação confessional."
})

questions.append({
    "num": 32,
    "nivel": "intermediario",
    "hab": "EM13CHS501",
    "enunciado": "A decisão tomada por Henrique VIII de dissolver e confiscar as propriedades dos mosteiros católicos na Inglaterra entre 1536 e 1540 produziu como impacto duradouro:",
    "alt_a": "o enfraquecimento fiscal definitivo da monarquia inglesa perante os parlamentos locais.",
    "alt_b": "o fortalecimento econômico da coroa e a transferência de extensos latifúndios para a nobreza rural leal (gentry).",
    "alt_c": "a devolução imediata de todas as terras eclesiásticas aos antigos servos da gleba sem nenhuma compensação em dinheiro.",
    "alt_d": "o restabelecimento forçado da suserania feudal dos papas sobre a arrecadação da lã britânica.",
    "alt_e": "a imediata conversão da nobreza inglesa aos princípios teológicos do anabatismo revolucionário.",
    "gabarito": "B",
    "resolucao": "A venda e doação das terras confiscadas dos mosteiros fortaleceram a monarquia com receitas imediatas e criaram uma aliança sólida com a nobreza de terras (gentry) e a burguesia, que enriqueceram e apoiaram o cisma."
})

questions.append({
    "num": 33,
    "nivel": "intermediario",
    "hab": "EM13CHS101",
    "enunciado": "No campo litúrgico e doutrinário, a Reforma Anglicana estruturou-se sob a rainha Elizabeth I (1558-1603) como uma via média (via media), caracterizada por:",
    "alt_a": "recusa em manter bispos ou qualquer hierarquia eclesiástica formal no território do reino.",
    "alt_b": "adoção integral da teologia papal com submissão expressa ao patriarca de Constantinopla.",
    "alt_c": "uma síntese que combinava doutrina teológica de traços protestantes moderados com liturgia e estrutura episcopal herdadas do catolicismo.",
    "alt_d": "proibição total de qualquer menção a Jesus Cristo ou aos Evangelhos durante os sermões dominicais.",
    "alt_e": "extinção da monarquia britânica e instituição de uma teocracia calvinista comandada por pastores escoceses.",
    "gabarito": "C",
    "resolucao": "O arranjo elisabetano consolidou o anglicanismo como uma solução intermediária: teologicamente próximo à teologia reformada em artigos essenciais, mas preservando o rito cerimonial e o governo episcopal."
})

questions.append({
    "num": 34,
    "nivel": "intermediario",
    "hab": "EM13CHS102",
    "enunciado": "Em relação à arte e à arquitetura religiosa, a Contrarreforma Católica impulsionou decisivamente o estilo Barroco com a finalidade de:",
    "alt_a": "promover a austeridade geométrica e o despojamento total de cores nos templos paroquiais.",
    "alt_b": "eliminar todas as esculturas e pinturas sacras para cumprir a proibição bíblica de imagens de culto.",
    "alt_c": "emocionar, arrebatar e doutrinar visualmente os fiéis por meio de contrastes de luz, movimento e suntuosidade.",
    "alt_d": "reproduzir exclusivamente a arquitetura minimalista dos salões de oração calvinistas da Suíça.",
    "alt_e": "evitar qualquer referência estética aos sofrimentos e às visões místicas dos mártires católicos.",
    "gabarito": "C",
    "resolucao": "O Barroco foi a linguagem estética privilegiada da Contrarreforma: um estilo grandioso e teatral destinado a seduzir os sentidos do fiel, reafirmando o culto aos santos, a presença da Virgem e a glória da Igreja militante."
})

questions.append({
    "num": 35,
    "nivel": "intermediario",
    "hab": "EM13CHS104",
    "enunciado": "A doutrina luterana dos dois reinos (o Reino Espiritual e o Reino Temporal) estabelecia que o cristão deveria:",
    "alt_a": "rebelar-se militarmente contra qualquer soberano secular que cobrasse impostos sobre o comércio de grãos.",
    "alt_b": "submeter-se espiritualmente apenas a Deus, mas prestar obediência cívica irrestrita aos magistrados e príncipes terrenos ordenados por Deus.",
    "alt_c": "subordinar os reis e governantes civis à vontade soberana e direta do bispo de Roma.",
    "alt_d": "abandonar as cidades e fundar colônias isoladas nas florestas sem qualquer autoridade legal ou jurídica.",
    "alt_e": "destituir qualquer juiz civil que não pertencesse à ordem dos monges agostinianos de Wittenberg.",
    "gabarito": "B",
    "resolucao": "Lutero separava a ordem espiritual (regida pela graça e pelo Evangelho) da ordem secular (regida pela espada dos magistrados para conter a maldade humana), prescrevendo submissão cívica às autoridades legítimas."
})

questions.append({
    "num": 36,
    "nivel": "intermediario",
    "hab": "EM13CHS501",
    "enunciado": "O conceito de 'vocação' (em alemão, Beruf), reformulado no pensamento protestante da época moderna, implicava:",
    "alt_a": "o confinamento dos indivíduos vocacionados dentro de mosteiros fechados e isolados da vida pública.",
    "alt_b": "a atribuição de valor sagrado e dignidade espiritual a qualquer atividade profissional exercida honestamente no mundo secular.",
    "alt_c": "a desvalorização do trabalho manual camponês, considerado inferior às orações cantadas em coro latino.",
    "alt_d": "a proibição de buscar melhorias na condição material ou no rendimento dos negócios agrícolas familiares.",
    "alt_e": "a exigência de que todos os cidadãos deixassem seus empregos civis para tornarem-se pregadores ambulantes.",
    "gabarito": "B",
    "resolucao": "Ao abolir a distinção entre a perfeição clerical e a vida secular profana, a teologia reformada santificou o trabalho cotidiano: cumprir com empenho sua profissão mundana passou a ser entendido como realização de uma vocação divina."
})

questions.append({
    "num": 37,
    "nivel": "intermediario",
    "hab": "EM13CHS101",
    "enunciado": "A respeito dos sacramentos, enquanto a Igreja Católica em Trento reiterou os sete sacramentos tradicionais, Martinho Lutero reconheceu em seus tratados dogmáticos:",
    "alt_a": "apenas o batismo e a eucaristia (Santa Ceia) como fundamentados explicitamente no texto evangélico de Cristo.",
    "alt_b": "a ordenação sacerdotal e a extrema-unção como os únicos sacramentos indispensáveis à salvação eterna.",
    "alt_c": "a abolição absoluta de todo e qualquer sacramento, adotando rituais desprovidos de elementos visíveis.",
    "alt_d": "a confissão auricular ao padre como o sacramento mais importante e suficiente para apagar todos os pecados.",
    "alt_e": "a inclusão do casamento e da crisma ao lado de sete novos ritos criados na corte da Saxônia.",
    "gabarito": "A",
    "resolucao": "Lutero examinou as Escrituras e concluiu que apenas o Batismo e a Eucaristia foram expressamente instituídos por Cristo nos Evangelhos, reduzindo os sacramentos de sete para dois."
})

questions.append({
    "num": 38,
    "nivel": "intermediario",
    "hab": "EM13CHS102",
    "enunciado": "A reação papista consubstanciada na reorganização do Santo Ofício da Inquisição Romana por meio da bula Licet ab initio (1542), promulgada por Paulo III sob influência do cardeal Gian Pietro Carafa, distinguiu-se da Inquisição medieval por:",
    "alt_a": "conceder ampla liberdade de defesa aos acusados e eliminar o uso de tortura nas sessões de inquérito.",
    "alt_b": "funcionar como uma congregação centralizada e permanente em Roma, dotada de jurisdição universal para perseguir a heresia em qualquer território cristão.",
    "alt_c": "limitar sua fiscalização unicamente aos delitos de falsificação de moedas cometidos por barões feudais.",
    "alt_d": "autorizar teólogos luteranos a participar dos tribunais para garantir o contraditório jurídico nas sentenças.",
    "alt_e": "transferir o controle dos julgamentos doutrinários para as corporações de artesãos e sapateiros urbanos.",
    "gabarito": "B",
    "resolucao": "A Inquisição romana renasceu como um aparato burocrático altamente centralizado em Roma, diretamente subordinado ao papa e com alcance internacional sobre a ortodoxia de todos os fiéis."
})

questions.append({
    "num": 39,
    "nivel": "intermediario",
    "hab": "EM13CHS104",
    "enunciado": "A eclosão da Guerra dos Trinta Anos (1618-1648), que devastou o coração do Sacro Império Romano-Germânico, iniciou-se como um confronto de matriz:",
    "alt_a": "puramente mercantil entre as frotas pesqueiras do mar Báltico e as companhias de comércio do Índico.",
    "alt_b": "religiosa entre príncipes protestantes e a dinastia imperial católica dos Habsburgo, evoluindo para disputa geopolítica de hegemonia na Europa.",
    "alt_c": "antifeudal em que as guildas de ferreiros de Nuremberg tentaram fundar uma federação autônoma de comunas.",
    "alt_d": "colonial envolvendo a partilha das minas de ouro do Peru entre navegadores dinamarqueses e suíços.",
    "alt_e": "dinástica na corte russa pela sucessão dos czares moscovitas contra as ordens de cavaleiros teutônicos.",
    "gabarito": "B",
    "resolucao": "A Guerra dos Trinta Anos nasceu da fratura confessional (o estopim foi a Defenestração de Praga) entre estados católicos e protestantes, transformando-se em uma devastadora conflagração pelo equilíbrio geopolítico do continente."
})

questions.append({
    "num": 40,
    "nivel": "intermediario",
    "hab": "EM13CHS501",
    "enunciado": "A Paz de Westfália (1648), que pôs termo à Guerra dos Trinta Anos, consolidou uma transformação fundamental na geopolítica ocidental ao:",
    "alt_a": "restaurar a autoridade teocrática universal do bispo de Roma sobre todos os tronos coroados do Ocidente.",
    "alt_b": "extinguir totalmente as fronteiras estatais na Europa, criando uma única república militar sem divisões linguísticas.",
    "alt_c": "reconhecer a soberania territorial de cada Estado e consagrar a coexistência pacífica e legal entre nações de diferentes confissões religiosas.",
    "alt_d": "proibir a existência de qualquer culto religioso cristão em território situado ao norte dos Alpes.",
    "alt_e": "unificar as coroas da Espanha e da França sob a liderança direta de um monarca luterano sueco.",
    "gabarito": "C",
    "resolucao": "Westfália inaugurou o sistema interestatal moderno baseado na soberania nacional, na não ingerência em assuntos internos e no reconhecimento oficial do pluralismo religioso (católico, luterano e calvinista)."
})

# ==========================================
# NIVEL DIFICIL (41 a 60)
# ==========================================

questions.append({
    "num": 41,
    "nivel": "dificil",
    "hab": "EM13CHS101",
    "enunciado": "Considere o texto a seguir extraído da 27ª Tese de Martinho Lutero (1517):\\n\\n'Pregam doutrina puramente humana aqueles que dizem que, logo que o dinheiro cai na caixa e tilinta, a alma sai voando do purgatório.'\\n\\nCom base na análise documental e nas tensões institucionais do período, examine de que modo esse excerto sintetiza a crítica de Lutero à economia da salvação praticada pela Sé Romana.",
    "alt_a": "A tese denuncia a mercantilização grosseira da graça divina e ataca a autoridade papal em pretender precificar a remissão dos pecados mediante pagamento financeiro.",
    "alt_b": "O trecho propõe que o dinheiro recolhido nas indulgências seja integralmente revertido em soldos militares para os príncipes alemães em campanha.",
    "alt_c": "Lutero pretendia validar a venda de indulgências desde que as moedas tilintassem exclusivamente em cofres de ordens monásticas locais.",
    "alt_d": "O documento atesta a concordância do reformador com o dogma do purgatório administrado pelas corporações de ofício das cidades livres.",
    "alt_e": "A frase buscava defender a elevação dos preços das indulgências para impedir o acesso de camponeses pobres às cartas de remissão.",
    "gabarito": "A",
    "resolucao_etapas": [
        "Identificar o contexto da crítica de Lutero à atuação de pregadores como Tetzel, que exploravam o pavor popular do purgatório com promessas monetárias fáceis.",
        "Compreender que, para a teologia luterana, a salvação é dádiva gratuita de Deus (Sola Gratia) acessada pela fé viva (Sola Fide), sendo intolerável sua comercialização.",
        "Concluir que a 27ª Tese atinge o cerne da arrecadação de Roma, desqualificando a pretensão clerical de trocar remissão espiritual por moeda sonante."
    ]
})

questions.append({
    "num": 42,
    "nivel": "dificil",
    "hab": "EM13CHS102",
    "enunciado": "Avalie a tese sociológica de Max Weber sobre a ética protestante e o espírito do capitalismo frente às visões historiográficas tradicionais sobre a economia moderna. De acordo com o autor, qual é o papel desempenhado pelo conceito de predestinação calvinista na conduta dos fiéis?",
    "alt_a": "Gerou resignação passiva e indolência econômica, pois sabendo-se salvos ou condenados, os homens abandonaram os negócios cotidianos.",
    "alt_b": "Criou uma profunda angústia existencial na busca de indícios da condição de eleito, convertendo a disciplina do trabalho metódico e o sucesso econômico em sinal exterior de graça.",
    "alt_c": "Estimulou a dissipação frenética de bens em banquetes e construções palacianas para desfrutar a vida antes do julgamento final.",
    "alt_d": "Fez com que os calvinistas transferissem todas as suas posses para os magistrados municipais, instaurando o cooperativismo agrário estatal.",
    "alt_e": "Afastou os protestantes das finanças marítimas, concentrando suas energias apenas em orações místicas dentro de templos fechados.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Analisar o dilema existencial criado pelo dogma calvinista da predestinação: como o ser humano não pode saber com certeza se é salvo, surge a busca por confirmações empíricas.",
        "Reconhecer que os pastores calvinistas apontavam o cumprimento do dever profissional (Beruf) e a prosperidade conquistada sem fraude como evidências visíveis da bênção divina.",
        "Articular esse comportamento metódico com a restrição ascética ao consumo supérfluo, gerando poupança acumulada indispensável ao dinamismo do capitalismo nascente."
    ]
})

questions.append({
    "num": 43,
    "nivel": "dificil",
    "hab": "EM13CHS104",
    "enunciado": "Ao analisar a Reforma Luterana, o historiador Jean Delumeau destaca que o movimento não constituiu um fenômeno exclusivamente religioso, mas uma profunda reconfiguração política das relações de poder no Sacro Império. A proteção decisiva concedida a Martinho Lutero pelo príncipe eleitor Frederico, o Sábio, da Saxônia, explicava-se por:",
    "alt_a": "uma conversão prévia do príncipe aos dogmas anabatistas de abolição da nobreza de espada.",
    "alt_b": "o desejo de evitar o pagamento de rendas à monarquia britânica de Henrique VIII durante a colheita de trigo.",
    "alt_c": "o interesse político e patrimonial dos príncipes alemães em afirmar sua autonomia perante a autoridade do imperador católico Carlos V e cortar a drenagem de rendas para Roma.",
    "alt_d": "uma manobra militar para ceder as cidades alemãs ao controle administrativo e confessional do reino da Suécia.",
    "alt_e": "a intenção do eleitor da Saxônia de assumir o título de novo papa e transferir a Sé Apostólica de Roma para Wittenberg.",
    "gabarito": "C",
    "resolucao_etapas": [
        "Contextualizar a fragmentação política da Alemanha no início do século XVI, onde príncipes locais resistiam ao centralismo do imperador Habsburgo Carlos V.",
        "Identificar o imenso volume de tributos que deixava os principados em direção à corte papal romana, empobrecendo os cofres das nobrezas regionais.",
        "Concluir que apoiar a causa de Lutero conferia aos príncipes uma justificativa moral e teológica para fortalecer sua soberania e nacionalizar bens territoriais da Igreja."
    ]
})

questions.append({
    "num": 44,
    "nivel": "dificil",
    "hab": "EM13CHS501",
    "enunciado": "A convocação e as conclusões dogmáticas do Concílio de Trento (1545-1563) expressaram um delicado equilíbrio de forças políticas entre as monarquias católicas e a Sé Apostólica. Do ponto de vista doutrinário e institucional, pode-se afirmar que Trento:",
    "alt_a": "promoveu concessões substantivas às teses luteranas, como a abolição do culto à Virgem Maria e o livre exame bíblico.",
    "alt_b": "reafirmou intransigentemente a ortodoxia dogmática (sete sacramentos, primado papal, culto aos santos), mas aprovou reformas disciplinares para moralizar o clero e reprimir a corrupção interna.",
    "alt_c": "extinguiu a Companhia de Jesus e baniu os tribunais inquisitoriais das possessões imperiais espanholas.",
    "alt_d": "permitiu a ordenação de sacerdotes casados em dioceses situadas nas Américas para acelerar o batismo de nativos.",
    "alt_e": "declarou que as obras de salvação eram inúteis e que apenas a graça predestinada definia o destino das almas.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Examinar a dupla dimensão do Concílio de Trento: preservação inflexível da tradição teológica contra o avanço das formulações protestantes.",
        "Observar a resposta prática aos desvios morais denunciados: proibição da venda de indulgências, obrigatoriedade de seminários para padres e imposição de residência episcopal.",
        "Reconhecer que essa combinação de rigidez doutrinária com saneamento administrativo permitiu à Igreja Católica revitalizar-se e frear perdas territoriais na Europa."
    ]
})

questions.append({
    "num": 45,
    "nivel": "dificil",
    "hab": "EM13CHS101",
    "enunciado": "A violenta insurreição dos camponeses alemães (1524-1525) liderada por Thomas Müntzer colocou em evidência as contradições entre a liberdade espiritual proclamada pela Reforma e a ordem social feudal. Diante da rebelião rural, a posição assumida por Martinho Lutero fundamentou-se em qual pressuposto teológico-político?",
    "alt_a": "A liberdade do cristão concerne exclusivamente à esfera da consciência perante Deus, devendo o crente obedecer incondicionalmente à espada dos governantes na vida civil.",
    "alt_b": "A mensagem do Evangelho exige a partilha imediata de todas as propriedades fundiárias e o armamento da plebe contra os castelos.",
    "alt_c": "Os camponeses deveriam submeter-se ao papa Leão X, considerado pelo reformador como o único líder capacitado a fazer justiça social.",
    "alt_d": "O dízimo senhorial constituía pecado de heresia, justificando plenamente o extermínio armado das linhagens principescas alemãs.",
    "alt_e": "A Bíblia proibia a existência de qualquer tribunal secular ou cobrança de impostos em territórios cristãos.",
    "gabarito": "A",
    "resolucao_etapas": [
        "Diferenciar a concepção de liberdade interior formulada por Lutero em Da Liberdade do Cristão da apropriação social radical feita pelos camponeses nos Doze Artigos.",
        "Constatar que Müntzer e os anabatistas viram na Reforma um chamado divino para erradicar a opressão senhorial e comunalizar terras e recursos.",
        "Compreender que Lutero reagiu com veemência em defesa dos príncipes, afirmando que a rebelião temporal violava a ordem sagrada instituída por Deus na Terra."
    ]
})

questions.append({
    "num": 46,
    "nivel": "dificil",
    "hab": "EM13CHS102",
    "enunciado": "O processo de centralização monárquica na Inglaterra durante o governo de Henrique VIII alcançou momento culminante com a promulgação do Ato de Sucessão e do Ato de Supremacia (1534). A recusa do jurista e humanista católico Thomas More (autor de 'Utopia') em prestar juramento de fidelidade ao Ato de Supremacia decorreu de:",
    "alt_a": "sua concordância com os princípios anabatistas de insubordinação cívica a qualquer rei da Terra.",
    "alt_b": "sua defesa inegociável da unidade da Igreja Católica sob a jurisdição do papa, recusando atribuir ao governante secular a soberania espiritual sobre a fé cristã.",
    "alt_c": "sua adesão secreta à doutrina da predestinação absoluta formulada por João Calvino em Genebra.",
    "alt_d": "seu desejo pessoal de derrubar a dinastia Tudor para instaurar uma república mercantil aliada aos portos flamengos.",
    "alt_e": "sua rejeição à tradução da Bíblia para o idioma latino promovida pelas cortes episcopais de Londres.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Analisar o impacto do Ato de Supremacia, que declarou o rei Henrique VIII o chefe supremo da Igreja na Inglaterra, unificando poder temporal e religioso.",
        "Compreender o dilema de consciência enfrentado por intelectuais humanistas católicos como Thomas More perante a imposição do juramento monárquico compulsório.",
        "Concluir que a fidelidade incondicional de More ao magistério papal e à unidade da Cristandade o levou à execução por traição, marcando o absolutismo religioso Tudor."
    ]
})

questions.append({
    "num": 47,
    "nivel": "dificil",
    "hab": "EM13CHS104",
    "enunciado": "A respeito do modelo teológico e governamental implantado por João Calvino em Genebra a partir de 1541, a criação do Consistório eclesiástico representou:",
    "alt_a": "um órgão independente composto por juízes laicos encarregado de incentivar espetáculos teatrais e feiras populares livres de censura.",
    "alt_b": "um conselho ecumênico dedicado a acolher e integrar pacificamente teólogos católicos, judeus e anabatistas em cargos diretivos da cidade.",
    "alt_c": "uma estrutura mista de pastores e anciãos civis encarregada de vigiar a vida moral dos cidadãos e reprimir desvios doutrinários e comportamentos considerados pecaminosos.",
    "alt_d": "uma corte militar sob comando do imperador Carlos V destinada a prender huguenotes franceses em fuga.",
    "alt_e": "uma assembleia estudantil responsável por distribuir donativos financeiros para a compra de bíblias em língua latina.",
    "gabarito": "C",
    "resolucao_etapas": [
        "Examinar o funcionamento das Ordenações Eclesiásticas elaboradas por Calvino para estruturar a vida pública de Genebra após sua ruptura com a diocese católica.",
        "Identificar o papel do Consistório, que congregava pastores e presbíteros eleitos entre os magistrados civis para exercer severa disciplina moral e vigilância dos costumes.",
        "Constatar que esse modelo transformou a cidade suíça em uma cidadela moral disciplinada, na qual a esfera religiosa exercia controle quase absoluto sobre a conduta cívica."
    ]
})

questions.append({
    "num": 48,
    "nivel": "dificil",
    "hab": "EM13CHS501",
    "enunciado": "Analise criticamente o papel geopolítico da dinastia Habsburgo (em especial sob o imperador Carlos V e o rei Felipe II de Espanha) durante o século XVI europeu. A defesa intransigente do catolicismo promovida por essa dinastia esteve diretamente entrelaçada com:",
    "alt_a": "o financiamento militar e logístico da frota otomana no mar Mediterrâneo contra o comércio de Veneza.",
    "alt_b": "a estratégia de preservação da hegemonia territorial de um vasto império universal dinástico frente à emergência de Estados nacionais soberanos e príncipes contestadores.",
    "alt_c": "o projeto de fundar um pacto republicano baseado na rotatividade de presidentes eleitos pelas cidades marítimas de Flandres.",
    "alt_d": "a doação incondicional das pratas de Potosí e Zacatecas para a reconstrução dos mosteiros luteranos da Saxônia.",
    "alt_e": "o apoio irrestrito à independência política e confessional das Províncias Unidas dos Países Baixos.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Caracterizar o projeto imperial dos Habsburgo: a criação de uma monarquia universal católica unificada capaz de governar boa parte da Europa e os impérios ultramarinos.",
        "Perceber que a fragmentação protestante na Alemanha e nos Países Baixos minava a autoridade jurídica e fiscal do imperador, alimentando revoltas de emancipação política.",
        "Concluir que as guerras religiosas sustentadas pela coroa espanhola/austríaca tinham como horizonte a defesa da unidade imperial sob o manto da fé romana."
    ]
})

questions.append({
    "num": 49,
    "nivel": "dificil",
    "hab": "EM13CHS101",
    "enunciado": "A difusão da imprensa de tipos móveis criada por Gutenberg tem sido apontada por historiadores como um dos fatores materiais decisivos para o êxito da Reforma Luterana. Do ponto de vista da circulação de ideias e da sociologia da comunicação, esse impacto decorreu do fato de que:",
    "alt_a": "a imprensa era um monopólio exclusivo da cúria papal em Roma, que decidiu apoiar a publicação dos escritos de Lutero para testar sua popularidade.",
    "alt_b": "a produção rápida de impressos em larga escala aliou o texto vernáculo a xilogravuras populares, tornando a mensagem crítica acessível tanto a leitores letrados quanto a analfabetos.",
    "alt_c": "as oficinas tipográficas germânicas proibiram expressamente a circulação de bulas pontifícias e catecismos católicos em todo o território europeu.",
    "alt_d": "os livros impressos eram objetos caros e inacessíveis, impedindo que as classes subalternas tomassem contato com os debates religiosos da época.",
    "alt_e": "o uso da imprensa foi rapidamente abandonado pelos luteranos em benefício da tradição oral transmitida unicamente por cavaleiros andantes.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Compreender a revolução da imprensa como catalisadora de debates públicos, multiplicando opúsculos, panfletos satíricos e canções religiosas em poucos dias.",
        "Valorizar a utilização didática de gravuras em madeira (xilogravuras) produzidas por artistas como Lucas Cranach, permitindo que a mensagem alcançasse estratos não alfabetizados.",
        "Reconhecer que essa velocidade na replicação dos textos tornou ineficaz a tradicional censura manual episcopal, garantindo ressonância imediata à crítica protestante."
    ]
})

questions.append({
    "num": 50,
    "nivel": "dificil",
    "hab": "EM13CHS102",
    "enunciado": "Considere o seguinte trecho da obra 'O Concílio de Trento' do historiador Adriano Prosperi:\\n\\n'Trento não foi apenas uma barreira erguida contra o protestantismo; foi também o ponto de partida de uma gigantesca operação de reeducação e disciplinamento social das populações católicas.'\\n\\nSob essa ótica, qual das seguintes medidas conciliares corporifica mais nitidamente a engrenagem desse processo de controle e moralização social das comunidades?",
    "alt_a": "A extinção definitiva de todos os tribunais episcopais em matéria de matrimônio e sucessão hereditária.",
    "alt_b": "A obrigatoriedade dos registros paroquiais de batismo, casamento e óbito, bem como a confissão e comunhão anuais sob vigilância do pároco residente.",
    "alt_c": "A entrega da fiscalização sanitária dos portos às companhias mercantis de banqueiros holandeses e genoveses.",
    "alt_d": "A autorização aos pais de família para realizarem a celebração da missa tridentina dentro de seus próprios lares.",
    "alt_e": "O fechamento de todas as escolas dominicais e orfanatos geridos por irmandades e confrarias de leigos.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Apreender o conceito historiográfico de 'disciplinamento social' e 'confessionalização', que descreve a modernização e o controle biopolítico e comportamental dos fiéis.",
        "Identificar os decretos de Trento que impuseram aos párocos a obrigação de registrar minuciosamente batismos, casamentos e enterros, fixando as identidades civis da população.",
        "Concluir que essas medidas estreitaram a vigilância eclesiástica sobre o ciclo vital dos indivíduos, consolidando a presença institucional cotidiana da paróquia."
    ]
})

questions.append({
    "num": 51,
    "nivel": "dificil",
    "hab": "EM13CHS104",
    "enunciado": "A comparação entre as trajetórias de expansão do Luteranismo e do Calvinismo na Europa ocidental revela que, enquanto o primeiro manteve-se restrito predominantemente ao mundo germânico e escandinavo, o segundo apresentou notável flexibilidade e dinamismo internacional em centros urbanos desenvolvidos. Essa diferença de difusão relaciona-se principalmente:",
    "alt_a": "à insistência do calvinismo na submissão incondicional aos bispos imperiais católicos nomeados por Roma.",
    "alt_b": "à dependência que o luteranismo guardou em relação à autoridade dos príncipes territoriais territoriais, contrastando com o modelo eclesial presbiteriano-sinodal e a afinidade burguesa do calvinismo.",
    "alt_c": "à recusa de Lutero em permitir a tradução de seus tratados para qualquer língua que não fosse o latim clássico.",
    "alt_d": "ao pacifismo absoluto dos mercadores huguenotes franceses que recusavam a posse de armas de fogo em suas cidades.",
    "alt_e": "ao abandono de qualquer pregação religiosa nas praças mercantis dos Países Baixos e da Inglaterra.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Observar a imbricação entre o luteranismo e os príncipes territoriais alemães e monarcas escandinavos, que assumiram a chefia de suas igrejas territoriais sob o princípio cuius regio, eius religio.",
        "Constatar que a eclesiologia calvinista estruturava-se a partir de comunidades autogovernadas por conselhos de leigos (presbíteros) e pastores, adaptando-se com facilidade a repúblicas urbanas e minorias sob Estados hostis.",
        "Articular essa estrutura organizativa descentralizada com a validação ética das atividades mercantis e financeiras, conferindo ao calvinismo forte enraizamento burguês internacional."
    ]
})

questions.append({
    "num": 52,
    "nivel": "dificil",
    "hab": "EM13CHS501",
    "enunciado": "A instituição do Index Librorum Prohibitorum e a reativação da Inquisição Romana geraram impactos profundos na vida intelectual dos países do sul da Europa (Itália, Espanha e Portugal). Entre essas consequências no campo do conhecimento e da produção científica, destacou-se:",
    "alt_a": "o rápido desenvolvimento de teorias cosmológicas heliocêntricas sem qualquer interferência censória das cortes episcopais.",
    "alt_b": "a criação de uma atmosfera de censura prévia, autocensura e vigilância ideológica que culminou em condenações emblemáticas como a de Giordano Bruno e o processo contra Galileu Galilei.",
    "alt_c": "o banimento definitivo de qualquer estudo sobre a gramática latina e a física aristotélica nas academias da Toscana.",
    "alt_d": "a conversão compulsória de todas as faculdades de medicina em centros de treinamento para missionários navais.",
    "alt_e": "o apoio institucional e financeiro da Inquisição aos cientistas que contestavam a cosmologia geocêntrica de Ptolomeu.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Avaliar a ação censória exercida pelo Santo Ofício e pelo Index sobre o ambiente intelectual do Renascimento e do alvorecer da Revolução Científica.",
        "Relembrar casos paradigmáticos de repressão inquisitorial a hipóteses astronômicas e metafísicas que desafiassem a interpretação literal das Escrituras e a cosmologia aristotélica.",
        "Concluir que o controle ideológico provocou um recuo de vanguardas intelectuais nos domínios católicos ibéricos e italianos frente aos centros de pesquisa do norte europeu."
    ]
})

questions.append({
    "num": 53,
    "nivel": "dificil",
    "hab": "EM13CHS101",
    "enunciado": "No contexto da Reforma Anglicana sob o reinado da católica Maria I ('Maria Sangrenta', 1553-1558), a monarquia tentou restabelecer a aliança formal com Roma e revogar as leis protestantes do período henriquino e eduardino. O fracasso dessa tentativa de restauração católica deveu-se principalmente:",
    "alt_a": "à completa aniquilação física do clero católico que havia permanecido fiel ao bispo de Roma nas ilhas britânicas.",
    "alt_b": "à resistência obstinada das elites fundiárias que temiam perder as antigas terras monásticas confiscadas e à impopularidade do casamento da rainha com o monarca espanhol Felipe II.",
    "alt_c": "à invasão militar de Londres pelas tropas francesas comandadas pessoalmente por pastores huguenotes de Genebra.",
    "alt_d": "à adesão fervorosa do Parlamento inglês à teologia anabatista de distribuição universal de heranças rurais.",
    "alt_e": "ao desinteresse do papado em readmitir a Inglaterra no seio da comunhão católica internacional.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Examinar o reinado de Maria I e a reação contra a Reforma mediante perseguições violentas a bispos e fiéis protestantes.",
        "Identificar o obstáculo socioeconômico: a nobreza e a burguesia detinham as terras confiscadas dos mosteiros por Henrique VIII e não aceitavam devolvê-las à Sé romana.",
        "Somar a isso o repúdio nacionalista ao casamento dinástico com o príncipe herdeiro da Espanha absolutista, pavimentando a consolidação final do anglicanismo com Elizabeth I."
    ]
})

questions.append({
    "num": 54,
    "nivel": "dificil",
    "hab": "EM13CHS102",
    "enunciado": "A teologia calvinista do 'pacto' (covenant) e a estrutura presbiteriana de governança eclesial tiveram profundos desdobramentos políticos na Inglaterra do século XVII, culminando nas tensões da Guerra Civil Inglesa (Revolução Puritana). Os puritanos ingleses utilizavam essas ideias teológicas para legitimar:",
    "alt_a": "o direito divino dos reis absolutistas da dinastia Stuart de governarem sem a aprovação do Parlamento.",
    "alt_b": "a restrição do poder monárquico absolutista e a resistência política contra tiranias que violassem as leis divinas e civis da nação.",
    "alt_c": "o restabelecimento perpétuo da autoridade da cúria papal sobre as alfândegas mercantis dos portos ingleses.",
    "alt_d": "a obrigatoriedade de pagamento compulsório de dízimos para a construção de mosteiros franciscanos em Londres.",
    "alt_e": "a extinção de qualquer julgamento por jurados e a entrega das cortes reais aos soldados mercenários suíços.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Compreender a transposição das noções calvinistas de concerto ou pacto (covenant) para a teoria política da soberania compartilhada e representativa.",
        "Observar que a oposição puritana enxergava o rei Carlos I como um tirano potencial que violava o pacto fundamental firmado com Deus e com o povo representado no Parlamento.",
        "Concluir que a teologia reformada forneceu as armas ideológicas e o vocabulário ético para a contestação antiautocrática que levou à decapitação do monarca em 1649."
    ]
})

questions.append({
    "num": 55,
    "nivel": "dificil",
    "hab": "EM13CHS104",
    "enunciado": "Durante os debates do Concílio de Trento a respeito da justificação dos crentes, uma corrente minoritária de prelados italianos (conhecidos como spirituali) tentou aproximar as posições católicas de formulações luteranas brandas sobre a primazia da graça. A derrota definitiva desse grupo e o triunfo da facção intransigente liderada pelo cardeal Carafa consolidaram:",
    "alt_a": "uma postura de conciliação ecumênica que autorizou o uso exclusivo das línguas vernáculas em todas as missas católicas.",
    "alt_b": "uma linha estrita de intolerância dogmática e vigilância inquisitorial que fechou as portas para compromissos teológicos com o protestantismo.",
    "alt_c": "o abandono do latim pela cúria romana e a adoção do alemão como língua oficial das bulas apostólicas.",
    "alt_d": "a demissão voluntária de todos os cardeais da cúria romana e a eleição de bispos por sorteio direto entre artesãos.",
    "alt_e": "a aliança militar da Sé Romana com o príncipe Frederico da Saxônia contra o imperador da Áustria.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Compreender as disputas internas de facções dentro da Igreja Católica nos anos que antecederam e durante as primeiras sessões de Trento.",
        "Identificar a derrota dos moderados (spirituali, como o cardeal Contarini) e a ascensão dos rigoristas (zelanti, liderados por Carafa, futuro Paulo IV).",
        "Concluir que essa vitória consagrou uma Contrarreforma intransigente, orientada pelo combate sem trégua a qualquer acomodação doutrinária com o pensamento reformado."
    ]
})

questions.append({
    "num": 56,
    "nivel": "dificil",
    "hab": "EM13CHS501",
    "enunciado": "Considere o texto a seguir de Martinho Lutero em seu tratado 'À Nobreza Cristã da Nação Alemã' (1520):\\n\\n'Inventaram que o papa, bispos, padres e monges são chamados de estado espiritual, enquanto príncipes, senhores, artesãos e camponeses são o estado temporal. Isso é pura impostura e hipocrisia. Todos os cristãos pertencem verdadeiramente ao estado espiritual e não há entre eles diferença alguma, a não ser por causa do ofício.'\\n\\nNesse manifesto, Lutero formula um dos princípios mais revolucionários de sua eclesiologia, que consiste:",
    "alt_a": "no sacerdócio universal de todos os crentes, desmantelando a superioridade ontológica do clero e submetendo todos à igualdade batismal.",
    "alt_b": "na defesa do domínio absoluto e vitalício dos monges agostinianos sobre as decisões tributárias dos reinos.",
    "alt_c": "na proposta de transferir os direitos de cobrança de dízimo para os tribunais mercantis das guildas tecelãs.",
    "alt_d": "na consagração do papa de Roma como única entidade com autoridade para governar as propriedades dos camponeses.",
    "alt_e": "na proibição aos príncipes civis de interferirem na regulação de crimes comuns cometidos por sacerdotes.",
    "gabarito": "A",
    "resolucao_etapas": [
        "Analisar o trecho do manifesto de Lutero: ataque direto à divisão medieval clássica entre estado espiritual privilegiado e estado temporal subordinado.",
        "Identificar o dogma do Sacerdócio Universal de Todos os Crentes: todo batizado tem acesso direto a Deus através de Cristo, sem necessidade da mediação ontológica de castas clericais.",
        "Compreender o impacto político: esse princípio legitimou que magistrados e príncipes laicos atuassem na reforma da Igreja em seus próprios territórios soberanos."
    ]
})

questions.append({
    "num": 57,
    "nivel": "dificil",
    "hab": "EM13CHS101",
    "enunciado": "A respeito do papel desempenhado pelas mulheres nas diferentes correntes da Reforma Religiosa do século XVI, a historiografia contemporânea assinala uma dinâmica complexa: embora a abolição dos conventos femininos nas áreas protestantes tenha eliminado uma importante via de autonomia intelectual e celibatária para as mulheres, em contrapartida:",
    "alt_a": "as igrejas luteranas instituíram imediatamente a ordenação feminina ao episcopado e ao papado de Wittenberg.",
    "alt_b": "o protestantismo elevou a dignidade espiritual da mulher no lar como educadora dos filhos na leitura cotidiana da Bíblia vernácula.",
    "alt_c": "o catolicismo tridentino permitiu que as freiras passassem a pregar a missa em latim e exercer a confissão sacramental.",
    "alt_d": "as mulheres calvinistas assumiram o comando militar exclusivo das tropas huguenotes nas guerras de religião francesas.",
    "alt_e": "o movimento anabatista proibiu que as mulheres aprendessem a ler ou fossem rebatizadas nas assembleias de fé.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Examinar o impacto ambíguo da Reforma sobre a condição feminina: o fechamento dos mosteiros encerrou a carreira conventual que abrigava mulheres letradas.",
        "Reconhecer que o imperativo protestante de leitura bíblica individual nas línguas vernáculas estimulou a alfabetização feminina no âmbito doméstico.",
        "Concluir que, ao santificar a família cristã e o casamento contra o celibato compulsório clerical, o protestantismo conferiu novo relevo ao papel materno na instrução religiosa dos filhos."
    ]
})

questions.append({
    "num": 58,
    "nivel": "dificil",
    "hab": "EM13CHS102",
    "enunciado": "A chamada 'teoria da dupla predestinação' desenvolvida por João Calvino em sua monumental obra 'As Institutas da Religião Cristã' postula que Deus, por Seu decreto soberano e imutável:",
    "alt_a": "concedeu a faculdade de salvação universal a todas as almas criadas, independentemente de sua fé ou comportamento moral.",
    "alt_b": "ordenou uns para a vida eterna e outros para a eterna condenação, manifestando simultaneamente Sua misericórdia inesgotável e Sua justa glória punitiva.",
    "alt_c": "determinou que o destino espiritual das pessoas seria recalculado anualmente pelo colégio de pastores de Genebra.",
    "alt_d": "deixou o futuro da humanidade inteiramente ao sabor das escolhas do livre-arbítrio sem qualquer intervenção divina prévia.",
    "alt_e": "reservou o paraíso somente àqueles reis que conseguissem conquistar cidades mercantis no norte do mar Báltico.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Definir a essência doutrinária da predestinação dupla em Calvino: eleição de uns para a salvação eterna e reprovação de outros para a condenação eterna.",
        "Compreender que, para o reformador, essa determinação não repousa em méritos previstos por Deus, mas no mistério inescrutável de Sua soberana vontade.",
        "Perceber como essa doutrina acentuava o desamparo humano perante o Criador e forçava o indivíduo a uma vida de autovigilância e devoção incansável."
    ]
})

questions.append({
    "num": 59,
    "nivel": "dificil",
    "hab": "EM13CHS104",
    "enunciado": "A Paz de Augsburgo (1555) solucionou temporariamente as guerras de religião na Alemanha, mas continha fissuras estruturais que acabaram por desestabilizar o Sacro Império décadas mais tarde. A principal limitação jurídica desse tratado residia no fato de que:",
    "alt_a": "proibiu terminantemente o culto católico nos territórios controlados pela dinastia austríaca dos Habsburgo.",
    "alt_b": "reconheceu apenas a coexistência entre o catolicismo e o luteranismo, excluindo de qualquer legalidade institucional o calvinismo e as correntes anabatistas.",
    "alt_c": "exigiu que o rei da França governasse diretamente a cidade imperial de Frankfurt am Main.",
    "alt_d": "obrigou todos os cidadãos das cidades livres a abandonarem a leitura dos Evangelhos em língua alemã.",
    "alt_e": "determinou a entrega de toda a renda alfandegária do rio Elba à Sé Apostólica em Roma.",
    "gabarito": "B",
    "resolucao_etapas": [
        "Analisar o alcance do compromisso assinado em Augsburgo entre o imperador Carlos V e a Liga de Esmalcalda dos príncipes protestantes.",
        "Identificar a exclusão expressa das outras vertentes evangélicas: o tratado contemplava exclusivamente luteranos e católicos, ignorando o rápido avanço do calvinismo na região renana.",
        "Concluir que essa marginalização jurídica dos príncipes calvinistas (como os do Palatinado) acumulou tensões sectárias que culminariam na eclosão da sangrenta Guerra dos Trinta Anos em 1618."
    ]
})

questions.append({
    "num": 60,
    "nivel": "dificil",
    "hab": "EM13CHS501",
    "enunciado": "Ao analisar a fratura da Cristandade ocidental em perspectiva de longa duração histórica, o historiador G. R. Elton ressalta que as Reformas do século XVI inauguraram uma nova era de pluralismo confessional e fragmentação moral. No entanto, um efeito paradoxal imediato desse processo sobre a esfera política europeia foi:",
    "alt_a": "o desarmamento total dos exércitos reais e o fim definitivo de todos os conflitos bélicos entre as nações cristãs.",
    "alt_b": "o enfraquecimento repentino do aparelho estatal diante do poder crescente das corporações de sapateiros e padeiros.",
    "alt_c": "o fortalecimento sem precedentes do poder do Estado absolutista soberano, que absorveu funções regulatórias da religião e utilizou a uniformidade confessional como instrumento de controle de seus súditos.",
    "alt_d": "a transferência de todos os poderes fiscais das coroas nacionais para o Tribunal do Santo Ofício instalado na Suíça.",
    "alt_e": "a unificação de todas as igrejas europeias sob uma liderança partilhada entre o patriarca de Moscou e os bispos de Londres.",
    "gabarito": "C",
    "resolucao_etapas": [
        "Articular a dissolução da autoridade universal papal com o processo de centralização das monarquias absolutistas modernas na Europa.",
        "Observar que, tanto nos países protestantes (onde o rei virou chefe da Igreja ou os príncipes impunham sua fé) quanto nos católicos (onde a Coroa controlava as nomeações eclesiásticas via padroado), o Estado expandiu sua tutela sobre a vida social.",
        "Concluir que o fenômeno da confessionalização serviu como um dos motores mais eficientes de disciplinamento da população e consolidação do Estado moderno territorial."
    ]
})

# ==========================================
# GERACAO DO TEXTO FINAL MARKDOWN
# ==========================================

header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Ruptura Religiosa na Europa do Século XVI: A Crise Institucional e Moral do Clero Romano (Simonia e Venda de Indulgências); Martinho Lutero e a Reforma Luterana na Alemanha (As 95 Teses de Wittenberg, A Salvação pela Fé e a Livre Interpretação das Escrituras); João Calvino e a Teoria da Predestinação Absoluta (A Relação Histórica entre a Ética Calvinista e o Espírito do Capitalismo); O Cisma Anglicano de Henrique VIII na Inglaterra; A Contrarreforma Católica: O Concílio de Trento, O Tribunal do Santo Ofício da Inquisição, O Index Librorum Prohibitorum e a Criação da Companhia de Jesus."
ebook_fonte: "em-his-c46-reformas-religiosas-fratura-cristandade-ocidental.md"
habilidades: "EM13CHS101, EM13CHS102, EM13CHS104, EM13CHS501"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# A Ruptura Religiosa na Europa do Século XVI: A Crise Institucional e Moral do Clero Romano (Simonia e Venda de Indulgências); Martinho Lutero e a Reforma Luterana na Alemanha (As 95 Teses de Wittenberg, A Salvação pela Fé e a Livre Interpretação das Escrituras); João Calvino e a Teoria da Predestinação Absoluta (A Relação Histórica entre a Ética Calvinista e o Espírito do Capitalismo); O Cisma Anglicano de Henrique VIII na Inglaterra; A Contrarreforma Católica: O Concílio de Trento, O Tribunal do Santo Ofício da Inquisição, O Index Librorum Prohibitorum e a Criação da Companhia de Jesus.

"""

output = [header]

# Secao Basico
output.append("## Nível Básico (Questões 1-20)\\n")
for q in questions[:20]:
    q_str = f"<!-- id: q{q['num']:02d} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['nivel']} | objeto: a-ruptura-religiosa-na-europa-do-seculo-xvi -->\\n"
    q_str += f"### Questão {q['num']:02d}\\n\\n"
    q_str += f"{q['enunciado']}\\n\\n"
    q_str += f"- a) {q['alt_a']}\\n"
    q_str += f"- b) {q['alt_b']}\\n"
    q_str += f"- c) {q['alt_c']}\\n"
    q_str += f"- d) {q['alt_d']}\\n"
    q_str += f"- e) {q['alt_e']}\\n\\n"
    q_str += f"**Gabarito Oficial:** Alternativa {q['gabarito']}\\n\\n"
    q_str += f"**Resolução:** {q['resolucao']}\\n"
    output.append(q_str)

# Secao Intermediario
output.append("## Nível Intermediário (Questões 21-40)\\n")
for q in questions[20:40]:
    q_str = f"<!-- id: q{q['num']:02d} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['nivel']} | objeto: a-ruptura-religiosa-na-europa-do-seculo-xvi -->\\n"
    q_str += f"### Questão {q['num']:02d}\\n\\n"
    q_str += f"{q['enunciado']}\\n\\n"
    q_str += f"- a) {q['alt_a']}\\n"
    q_str += f"- b) {q['alt_b']}\\n"
    q_str += f"- c) {q['alt_c']}\\n"
    q_str += f"- d) {q['alt_d']}\\n"
    q_str += f"- e) {q['alt_e']}\\n\\n"
    q_str += f"**Gabarito Oficial:** Alternativa {q['gabarito']}\\n\\n"
    q_str += f"**Resolução:** {q['resolucao']}\\n"
    output.append(q_str)

# Secao Dificil
output.append("## Nível Difícil (Questões 41-60)\\n")
for q in questions[40:]:
    q_str = f"<!-- id: q{q['num']:02d} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['nivel']} | objeto: a-ruptura-religiosa-na-europa-do-seculo-xvi -->\\n"
    q_str += f"### Questão {q['num']:02d}\\n\\n"
    q_str += f"{q['enunciado']}\\n\\n"
    q_str += f"- a) {q['alt_a']}\\n"
    q_str += f"- b) {q['alt_b']}\\n"
    q_str += f"- c) {q['alt_c']}\\n"
    q_str += f"- d) {q['alt_d']}\\n"
    q_str += f"- e) {q['alt_e']}\\n\\n"
    q_str += f"**Gabarito Oficial:** Alternativa {q['gabarito']}\\n\\n"
    q_str += "**Resolução Detalhada:**\\n"
    q_str += f"- **Etapa 1:** {q['resolucao_etapas'][0]}\\n"
    q_str += f"- **Etapa 2:** {q['resolucao_etapas'][1]}\\n"
    q_str += f"- **Etapa 3:** {q['resolucao_etapas'][2]}\\n"
    output.append(q_str)

# Referencias
referencias = \"\"\"## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- CALVINO, João. *As Institutas ou Instituição da Religião Cristã*. São Paulo: Cultura Cristã, 2006.
- DELUMEAU, Jean. *O Nascimento e a Afirmação da Reforma*. São Paulo: Pioneira, 1989.
- ELTON, G. R. *A Europa Durante a Reforma: 1517-1559*. Lisboa: Editorial Presença, 1982.
- HILL, Christopher. *O Eleito de Deus: Oliver Cromwell e a Revolução Inglesa*. São Paulo: Companhia das Letras, 1990.
- LUTERO, Martinho. *Da Liberdade do Cristão*. São Paulo: Unesp, 1998.
- PROSPERI, Adriano. *O Concílio de Trento: Uma Introdução Histórica*. São Paulo: Loyola, 2013.
- WEBER, Max. *A Ética Protestante e o "Espírito" do Capitalismo*. Tradução de José Marcos Mariani de Macedo. São Paulo: Companhia das Letras, 2004.
\"\"\"

output.append(referencias)

full_content = "\\n".join(output)

# Salvar rascunho
with open("temp_draft_c46.md", "w", encoding="utf-8") as f:
    f.write(full_content)

# Verificacao de gabaritos
gabs = [q["gabarito"].lower() for q in questions]
from collections import Counter
counts = Counter(gabs)
print("Contagem de gabaritos:", dict(counts))
print("Rascunho temp_draft_c46.md gerado com sucesso!")
'''
    with open("build_his_em_c46.py", "w", encoding="utf-8") as f:
        f.write(script_content)
    print("Script build_his_em_c46.py criado com sucesso!")

if __name__ == "__main__":
    build_script()

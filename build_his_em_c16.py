# -*- coding: utf-8 -*-
"""
Script de construção e validação da lista de exercícios:
Capítulo 16 - O Trabalho Indígena nas Américas Coloniais: Escravidão, Mita e Encomienda
História - Ensino Médio - Volume Único - Eixo II: Trabalho, Modos de Produção e Relações de Classe
60 Questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Gabaritos: 12 A, 12 B, 12 C, 12 D, 12 E (Streak max 1)
Destino: content/medio/volume-unico/historia/eixo-2-trabalho-producao/cap-16-trabalho-indigena-americas-coloniais-mita-encomienda/ebooks/em-his-c16-trabalho-indigena-americas-coloniais-mita-encomienda-exercicios.md
"""

import os
import sys
import subprocess
from collections import Counter

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-16-trabalho-indigena-americas-coloniais-mita-encomienda\ebooks\em-his-c16-trabalho-indigena-americas-coloniais-mita-encomienda-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c16.md")

slug_objeto = "trabalho-indigena-americas-coloniais-mita-encomienda"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS102",
        "Nos primeiros trinta anos de presença portuguesa no litoral brasileiro (1500–1530), a exploração do pau-brasil baseou-se primordialmente no:",
        [
            "Trabalho assalariado moderno regulado por convenções sindicais de marinheiros do porto de Lisboa.",
            "Cativeiro compulsório de todos os povos originários que foram acorrentados nas praias de Salvador.",
            "Plantio em grande escala de mudas de cana em fazendas familiares comunitárias do sertão nordestino.",
            "Pagamento em barras de ouro certificadas por bancos comerciais de companhias mercantis de Flandres.",
            "Escambo, sistema de trocas no qual os indígenas cortavam e transportavam as toras em troca de facas, machados e tecidos."
        ],
        "E",
        "No período pré-colonial, a extração florestal do pau-brasil dependia da cooperação indígena por meio do escambo de artefatos de ferro e miudezas."
    ),
    # q02 - Gab A
    (
        "EM13CHS401",
        "Na capitania de São Paulo durante os séculos XVI e XVII, a expressão 'negros da terra' era utilizada pelos colonizadores para designar:",
        [
            "Os indígenas capturados no sertão e escravizados nas lavouras e vilas paulistas em virtude da pobreza dos colonos locais.",
            "Os mineradores de diamantes que imigravam voluntariamente das montanhas da cordilheira dos Andes para o Sudeste.",
            "Os operários de manufaturas mecânicas de relógios suíços que residiam em bairros comerciais da capital da colônia.",
            "Os sacerdotes franciscanos que celebravam missas em idiomas orientais nos mosteiros do litoral santista.",
            "Os soldados de cavalaria da marinha real que patrulhavam as bacias fluviais do rio Tietê contra invasões holandesas."
        ],
        "A",
        "Estudados por John Manuel Monteiro, os 'negros da terra' eram os indígenas escravizados pelos paulistas, que não tinham capital para comprar cativos africanos."
    ),
    # q03 - Gab B
    (
        "EM13CHS401",
        "As expedições armadas organizadas em São Paulo conhecidas como 'bandeiras de apresamento' tinham como principal objetivo:",
        [
            "A construção de estradas de ferro ligando o porto de Santos às cidades mineradoras de prata do Vice-Reino do Peru.",
            "A captura violenta de indígenas no interior do continente para abastecer de mão de obra as fazendas de trigo e cana.",
            "A entrega gratuita de sementes e ferramentas agrícolas aos chefes tribais que habitavam as bacias fluviais do Paraná.",
            "A realização de missões diplomáticas pacíficas para estabelecer alianças comerciais com o imperador dos astecas no México.",
            "A fundação de escolas públicas de astronomia e física nas aldeias que aceitassem prestar obediência ao governador."
        ],
        "B",
        "As bandeiras de apresamento caçavam indígenas no sertão para vendê-los como escravos, invadindo e destruindo aldeias nativas e missões jesuíticas."
    ),
    # q04 - Gab C
    (
        "EM13CHS204",
        "Os ataques destruidores promovidos pelos bandeirantes paulistas (como Antônio Raposo Tavares) contra as missões jesuíticas do Guairá visavam capturar:",
        [
            "Manuscritos bíblicos raros redigidos em hebraico clássico guardados nos arquivos das igrejas paroquiais.",
            "Cavalos de guerra de raça pura criados por cavaleiros templários em granjas fortificadas da fronteira sulina.",
            "Indígenas guaranis já aldeados, aculturados ao trabalho disciplinado da lavoura e concentrados em grandes povoados sem armas de fogo.",
            "Artesãos franceses especializados na fabricação de tecidos finos de seda e carrilhões de catedrais góticas.",
            "Moedas de ouro e prata cunhadas secretamente por bispos da corte espanhola em oficinas de comarcas fluviais."
        ],
        "C",
        "Os jesuítas reuniam milhares de indígenas guaranis pacificados e habituados ao trabalho regular, tornando as reduções alvos perfeitos para os traficantes paulistas."
    ),
    # q05 - Gab D
    (
        "EM13CHS102",
        "No Império Incaico pré-hispânico, a 'mita' era uma instituição tradicional que consistia em:",
        [
            "Um imposto monetário cobrado anualmente em moedas de cobre de todos os comerciantes que navegassem no lago Titicaca.",
            "Um sacrifício humano compulsório de todos os primogênitos masculinos nos altares dos templos dedicados à deusa Lua.",
            "Uma assembleia democrática em que os camponeses votavam leis orçamentárias que regulavam a importação de tecidos finos.",
            "Uma prestação de trabalho coletivo rotativo para obras públicas e lavouras estatais, fundamentada na reciprocidade e amparo do Inca.",
            "Um torneio de combate individual entre generais para escolher o sucessor legítimo do trono imperial em Cusco."
        ],
        "D",
        "A mita inca original era um sistema rotativo de trabalho comunitário: o Estado inca em troca distribuía alimentos e lã dos armazéns em épocas de crise."
    ),
    # q06 - Gab E
    (
        "EM13CHS401",
        "A administração colonial espanhola no Vice-Reino do Peru apropriou-se da mita pré-hispânica, transformando-a em uma forma brutal de:",
        [
            "Trabalho assalariado voluntário em oficinas de relojoaria com jornadas semanais de trinta horas de trabalho supervisionado.",
            "Serviço militar na marinha imperial com direito à aposentadoria integral após três meses de navegação costeira.",
            "Educação profissionalizante gratuita em universidades de teologia mantidas por ordens dominicanas da capital.",
            "Comércio livre de ouro e prata em que os camponeses indígenas retinham noventa por cento de todo o minério extraído.",
            "Trabalho compulsório desumano e letal nas minas de prata (como em Potosí) e de mercúrio (em Huancavelica) sob remuneração irrisória."
        ],
        "E",
        "Os colonizadores espanhóis desvirtuaram a mita, arrancando os 'mitayos' de suas comunidades e forçando-os a morrer nas galerias tóxicas de Potosí."
    ),
    # q07 - Gab A
    (
        "EM13CHS401",
        "No Vice-Reino da Nova Espanha (atual México), a modalidade de trabalho indígena forçado temporário e rotativo nas minas e campos recebia o nome de:",
        [
            "Repartimiento ou Cuatequil, no qual os aldeamentos nativos eram forçados a fornecer cotas de trabalhadores para os colonos espanhóis.",
            "Aparelhamento naval mercantil, que obrigava os camponeses maias a construírem caravelas de combate apeado no golfo do México.",
            "Corporação de ofício régia, na qual os indígenas presidiam as sessões de fiscalização dos preços de alimentos básicos.",
            "Colonato perpétuo europeu, que exigia a fixação de operários fabris em fábricas de armamentos metálicos da capital.",
            "Escravismo antigo cesarista, que permitia aos camponeses comprarem ações de bancos de crédito comercial da corte de Madrid."
        ],
        "A",
        "O repartimiento (ou cuatequil no México) funcionava de modo similar à mita andina: fornecimento compulsório de levas de trabalhadores para lavouras e minas."
    ),
    # q08 - Gab B
    (
        "EM13CHS401",
        "O sistema da 'Encomienda', amplamente implantado pela coroa espanhola nas colônias americanas, consistia na concessão régia pela qual o encomendero:",
        [
            "Tinha o direito de comprar e vender os indígenas em feiras de escravos internacionais instaladas nas capitais europeias.",
            "Recebia o direito de usufruir do trabalho compulsório ou cobrar tributos de uma comunidade indígena, em troca de sua proteção e catequese cristã.",
            "Obrigava-se a doar metade de todas as suas terras agrícolas particulares aos chefes das aldeias originárias do altiplano.",
            "Assumia o dever de construir hospitais laicos e universidades públicas para ensinar astronomia e geometria aos povos nativos.",
            "Renunciava ao uso de moedas correntes e vivia como eremita contemplativo em mosteiros franciscanos do interior."
        ],
        "B",
        "A encomienda não concedia a posse da terra, mas o direito de explorar o trabalho servil dos indígenas sob o pretexto paternalista de evangelizá-los."
    ),
    # q09 - Gab C
    (
        "EM13CHS102",
        "A montanha de Potosí (o 'Cerro Rico'), situada no atual território da Bolívia, adquiriu notoriedade mundial no século XVI e XVII porque:",
        [
            "Abrigava o maior santuário budista da América do Sul onde monges celebravam festas de meditação e paz universal.",
            "Foi o único centro de mineração da América que utilizou exclusivamente trabalhadores livres protegidos por leis trabalhistas sindicais.",
            "Tornou-se o maior centro de extração de prata do planeta, sustentado pela exploração de milhares de indígenas e financiando o império espanhol.",
            "Produzia carvão mineral e ferro fundido utilizados na construção de ferrovias que ligavam Lima aos portos do oceano Atlântico.",
            "Era uma reserva ambiental sagrada protegida por decretos papais que proibiam qualquer tipo de atividade de exploração econômica."
        ],
        "C",
        "Potosí foi a capital mundial da prata: um monumento à riqueza imperial espanhola erguido sobre a hecatombe humana de dezenas de milhares de mitayos."
    ),
    # q10 - Gab D
    (
        "EM13CHS204",
        "O massacre demográfico que dizimou de 80 a 90 por cento da população nativa americana no primeiro século de colonização decorreu da combinação entre:",
        [
            "A expulsão espontânea dos povos originários que migraram de navio para viver em arquipélagos do oceano Pacífico Sul.",
            "A recusa dos indígenas em consumirem alimentos de origem vegetal, optando pelo jejum absoluto como protesto contra os colonos.",
            "A realização de competições esportivas violentas em estádios de madeira construídos por missionários jesuítas na selva.",
            "Epidemias devastadoras trazidas pelos europeus (varíola, sarampo, gripe), violência militar da conquista e superexploração do trabalho.",
            "O alistamento voluntário de milhões de guerreiros incas e astecas nas marinhas de guerra que combatiam no canal da Mancha."
        ],
        "D",
        "O choque biológico das epidemias desconhecidas na América aliou-se ao terror militar e ao trabalho forçado, provocando a maior catástrofe demográfica da história."
    ),
    # q11 - Gab E
    (
        "EM13CHS204",
        "A célebre 'Controvérsia de Valladolid' (1550–1551), realizada na corte do rei Carlos V da Espanha, constituiu um debate histórico sobre:",
        [
            "A partilha territorial das terras da bacia do rio Danúbio entre príncipes protestantes e generais católicos do Sacro Império.",
            "A autorização para a construção de teares mecânicos movidos pela força hidráulica nas cidades mercantis da província de Flandres.",
            "A concessão de títulos de nobreza patrícia aos navegadores que completassem a viagem de circunavegação da Terra pelo estreito de Magalhães.",
            "A proibição do uso de caravelas comerciais que transportassem cargas de canela e pimenta-do-reino através do mar Vermelho.",
            "A humanidade dos povos indígenas americanos e a legitimidade ética e jurídica de sua escravização ou tutela espiritual pela coroa espanhola."
        ],
        "E",
        "Valladolid foi o primeiro grande debate de direitos humanos da modernidade: confrontou a visão defensora de Las Casas com a tese escravista de Sepúlveda."
    ),
    # q12 - Gab A
    (
        "EM13CHS204",
        "Na Controvérsia de Valladolid, o frade dominicano Bartolomé de Las Casas defendeu ardorosamente a causa indígena sustentando que:",
        [
            "Os povos originários eram seres humanos dotados de razão e dignidade, capazes de receber a fé cristã pelo amor e não pela violência das armas.",
            "Os indígenas pertenciam a uma espécie de animais desprovidos de alma imortal e deviam ser eliminados compulsoriamente das terras da colônia.",
            "A coroa espanhola tinha a obrigação moral de doar todas as minas de prata de Potosí aos corsários ingleses que navegavam no Caribe.",
            "As civilizações ameríndias deveriam ser bombardeadas com canhões pesados até que aceitassem falar o idioma flamengo de Bruxelas.",
            "O imperador dos astecas devia ser coroado como monarca absolutista perpétuo de todas as províncias do império espanhol no continente."
        ],
        "A",
        "Las Casas denunciou os massacres em sua 'Brevíssima Relação da Destruição das Índias', proclamando a plena humanidade e direitos naturais dos povos nativos."
    ),
    # q13 - Gab B
    (
        "EM13CHS204",
        "Em oposição a Las Casas em Valladolid, o filósofo humanista Juan Ginés de Sepúlveda utilizou argumentos aristotélicos para justificar a conquista, alegando que:",
        [
            "A monarquia espanhola devia abolir a cobrança de tributos e viver unicamente do comércio marítimo de especiarias com o império japonês.",
            "Os indígenas eram 'escravos por natureza' devido a costumes como a idolatria e os sacrifícios humanos, legitimando a 'guerra justa' para civilizá-los.",
            "Os generais do exército imperial deveriam abandonar as armas de fogo para adotar arcos e flechas confeccionados em madeira de lei tropical.",
            "A fé católica devia ser banida das colônias americanas para permitir a difusão irrestrita de filosofias pagãs da Grécia antiga.",
            "Os camponeses de Castela deveriam ser enviados como cativos para trabalhar nas lavouras de milho do planalto central mexicano."
        ],
        "B",
        "Sepúlveda aplicou a teoria do escravo por natureza de Aristóteles aos ameríndios, defendendo que a tutela forçada e a guerra justa eram obrigações cristãs."
    ),
    # q14 - Gab C
    (
        "EM13CHS601",
        "A Grande Rebelião Andina liderada por José Gabriel Condorcanqui (Túpac Amaru II) em 1780 no Vice-Reino do Peru representou um levante contra:",
        [
            "O fechamento das bibliotecas de filosofia iluminista na capital imperial da França durante o governo do rei Luís XIV.",
            "A chegada de contingentes de soldados mercenários alemães contratados para proteger os canais fluviais da foz do rio da Prata.",
            "A exploração desumana da mita mineradora, o sistema abusivo de cobrança de tributos e os desmandos dos corregedores espanhóis sobre os povos indígenas.",
            "A proibição da exportação de tecidos finos de lã de vicunha para os mercados portuários do extremo norte da Europa.",
            "A assinatura de um tratado comercial que concedia privilégios aduaneiros a corporações de pescadores de bacalhau do mar do Norte."
        ],
        "C",
        "Descendente dos imperadores incas, Túpac Amaru II sublevou mais de 80 mil combatentes indígenas e mestiços contra a opressão da mita e dos corregedores."
    ),
    # q15 - Gab D
    (
        "EM13CHS601",
        "A brutal repressão das autoridades espanholas à Rebelião de Túpac Amaru II em 1781 culminou no seu suplício em Cusco e na decretação de medidas como:",
        [
            "A entrega da chefia do governo do Vice-Reino do Peru para os líderes de irmandades religiosas camponesas do vale sagrado.",
            "A concessão de anistia geral e a abolição imediata de todos os tributos aduaneiros sobre a circulação de mercadorias no planalto andino.",
            "A fundação de conselhos municipais operários encarregados de administrar a extração de prata nas montanhas de Potosí.",
            "O desmembramento do corpo de Túpac Amaru em praça pública e a proibição da língua quéchua, das vestimentas e das tradições incaicas ancestrais.",
            "A obrigatoriedade de que todos os oficiais militares espanhóis passassem a residir permanentemente em palácios de pedra incaicos."
        ],
        "D",
        "Para apagar a memória da rebelião, a coroa esquartejou o líder e impôs uma política etnocida, banindo o idioma quéchua e a nobreza incaica."
    ),
    # q16 - Gab E
    (
        "EM13CHS204",
        "A doutrina jurídica e filosófica do teólogo espanhol Francisco de Vitória (Escola de Salamanca), desenvolvida no século XVI, é considerada precursora do:",
        [
            "Direito absolutista monárquico que concedia aos reis o poder de executar qualquer cidadão sem necessidade de processo judicial.",
            "Sistema bancário de empréstimos especulativos com cobrança de juros compostos em praças financeiras do mar Báltico.",
            "Modelo de corporações de ofício que monopolizavam a fabricação de sapatos e arreios de couro em cidades da província da Catalunha.",
            "Direito de pirataria marítima internacional concedido a corsários que atacassem navios que transportassem alimentos pelo Mediterrâneo.",
            "Direito Internacional e dos Direitos Humanos, ao reconhecer que os indígenas eram donos legítimos de suas terras e não podiam ser espoliados sem causa justa."
        ],
        "E",
        "Francisco de Vitória sustentou o direito das gentes (*ius gentium*), afirmando que os povos originários eram senhores de suas terras e soberanias."
    ),
    # q17 - Gab A
    (
        "EM13CHS102",
        "A célebre obra 'As Veias Abertas da América Latina', escrita por Eduardo Galeano, sintetiza o impacto da exploração colonial da prata de Potosí afirmando que:",
        [
            "Potosí gerou uma montanha de prata que custou uma montanha de vidas humanas indígenas, transferindo a riqueza americana para o enriquecimento da Europa.",
            "A prata extraída no Peru permaneceu integralmente nos cofres das comunidades camponesas andinas, eliminando para sempre a pobreza local.",
            "Os operários de Potosí enriqueceram e fundaram dinastias nobiliárquicas que governaram o comércio internacional de seda no oceano Pacífico.",
            "A mineração andina utilizava robôs mecânicos movidos a energia solar que preservavam a integridade física e a saúde de todos os mineradores.",
            "Os povos originários do continente americano recusavam a exploração de metais para viver exclusivamente do comércio marítimo de peixes."
        ],
        "A",
        "Galeano eternizou a tragédia colonial: a prata de Potosí financiou o desenvolvimento europeu ao custo do sacrifício e da morte de milhões de mitayos andinos."
    ),
    # q18 - Gab B
    (
        "EM13CHS503",
        "No Brasil colonial, o desenvolvimento do 'Nheengatu' (a Língua Geral de base tupi), difundida por jesuítas e colonos a partir do século XVI, representou:",
        [
            "A imposição obrigatória da língua inglesa em todas as vilas açucareiras do Recôncavo Baiano por ordem de frotas mercantes britânicas.",
            "Um instrumento linguístico de comunicação interétnica e mediação cultural que se tornou a língua mais falada em São Paulo e na Amazônia até o século XVIII.",
            "A proibição do uso de qualquer idioma falado nas capitanias do Sul em virtude de bulas de excomunhão lavradas pelo papa de Roma.",
            "A criação de um dialeto secreto utilizado exclusivamente por contrabandistas de pau-brasil nas ilhas desabitadas do litoral fluminense.",
            "A conversão compulsória de todos os colonos portugueses às práticas xamânicas dos pajés que habitavam as bacias dos rios pantaneiros."
        ],
        "B",
        "A Língua Geral (Nheengatu) foi a língua franca colonial do Brasil profundo, falada por paulistas, indígenas e missionários até ser proibida pelo Marquês de Pombal."
    ),
    # q19 - Gab C
    (
        "EM13CHS204",
        "No livro 'A Conquista da América: a questão do outro', o semiólogo Tzvetan Todorov analisa a vitória fulminante de Hernán Cortés sobre o Império Asteca destacando:",
        [
            "A superioridade numérica esmagadora das tropas espanholas que desembarcaram com duzentos mil soldados de infantaria blindada.",
            "A ausência completa de armas de ferro ou cavalos de guerra entre as forças militares lideradas pelos conquistadores castelhanos.",
            "A capacidade dos espanhóis de manipular a comunicação simbólica, explorar rivalidades entre povos subjugados pelos astecas e o impacto das epidemias.",
            "A decisão unânime do imperador Montezuma de renunciar ao trono imperial para fundar um mosteiro franciscano na cidade de Sevilha.",
            "O cancelamento das campanhas militares em cumprimento a tratados bilaterais de livre comércio aduaneiro assinados no Caribe."
        ],
        "C",
        "Todorov mostra que a conquista operou por manipulação de signos, aliança tática com povos oprimidos pelos mexicas (como os tlaxcaltecas) e peste biológica."
    ),
    # q20 - Gab D
    (
        "EM13CHS401",
        "A resistência armada dos indígenas guaranis aldeados nas missões contra as forças conjuntas de Portugal e Espanha (a Guerra Guaranítica de 1753–1756) foi detonada pelo:",
        [
            "Fechamento das universidades católicas de Córdoba e Buenos Aires por ordem de tribunais judiciais de primeira instância provincial.",
            "Decreto que proibiu a extração de erva-mate nas comarcas fluviais da bacia do rio Paraná para incentivar o cultivo de trigo europeu.",
            "Obrigatoriedade de que todos os soldados indígenas se alistassem na marinha de guerra francesa para combater na Guerra dos Sete Anos.",
            "Tratado de Madri (1750), que determinou a entrega dos Sete Povos das Missões a Portugal e a expulsão forçada de cerca de trinta mil indígenas de suas terras.",
            "Alistamento compulsório de mulheres indígenas em mosteiros de clausura localizados nas capitanias açucareiras do Recôncavo Baiano."
        ],
        "D",
        "Liderados pelo lendário Sepé Tiaraju ('Esta terra tem dono!'), os guaranis pegaram em armas para não serem expulsos de suas cidades missionais."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS401",
        "O conceito colonial de 'guerra justa' (*bellum iustum*), amplamente invocado por autoridades portuguesas e espanholas para legitimar a escravização indígena, aplicava-se quando:",
        [
            "Os líderes tribais exigiam o pagamento de tributos em açúcar das caravelas mercantes que atracassem no litoral colonial.",
            "Os povos originários assinavam tratados de comércio exclusivo com companhias têxteis de cidades flamengas do mar do Norte.",
            "As comunidades aldeadas recusavam-se a prestar juramento de vassalagem a príncipes imperiais de dinastias germânicas.",
            "Os artesãos nativos utilizavam moedas de prata cunhadas em entrepostos comerciales de nações do continente africano.",
            "Os povos indígenas recusavam a evangelização, praticavam a antropofagia, atacavam colonos cristãos ou quebravam alianças formais de submissão."
        ],
        "E",
        "A guerra justa fornecia a brecha jurídica para capturar e escravizar legalmente povos rebeldes que resistissem ao avanço territorial e religioso colonial."
    ),
    # q22 - Gab A
    (
        "EM13CHS204",
        "A estratégia missionária dos jesuítas na América do Sul, caracterizada pela criação das 'reduções' ou 'aldeamentos', fundamentava-se na diretriz de:",
        [
            "Isolar os indígenas do contato corruptor dos colonos leigos, concentrando-os em povoados autossuficientes sob tutela religiosa para aculturá-los à fé cristã.",
            "Estimular a miscigenação imediata e forçada com marinheiros europeus para acelerar o processo de branqueamento da população colonial.",
            "Entregar o comando das missões a generais das tropas de cavalaria do exército metropolitano encarregados de recolher impostos aduaneiros.",
            "Proibir o cultivo de lavouras de subsistência nas aldeias para forçar os indígenas a comprarem alimentos em armazéns de comerciantes do litoral.",
            "Subordinar as decisões espirituais das missões à homologação de xamãs e pajés tradicionais consagrados em templos da floresta."
        ],
        "A",
        "As missões visavam criar comunidades cristãs ideais, blindando os indígenas da escravização dos colonos, mas impondo-lhes rigorosa disciplina moral e de trabalho."
    ),
    # q23 - Gab B
    (
        "EM13CHS401",
        "O confronto armado de Mbororé (1641), travado nas águas do rio Uruguai, representou uma virada histórica na resistência indígena platina porque:",
        [
            "As tropas de infantaria do exército britânico desembarcaram para queimar todas as fortalezas fluviais da coroa de Castela.",
            "Milícias indígenas guaranis, treinadas militarmente pelos padres jesuítas e armadas com armas de fogo, derrotaram fragorosamente os bandeirantes paulistas.",
            "Os colonizadores de São Paulo conseguiram capturar e escravizar cem por cento da população nativa de todas as comarcas da bacia do Prata.",
            "O imperador da dinastia dos Habsburgos decretou a dissolução imediata da Companhia de Jesus em todo o território americano.",
            "Os povos guaranis abdicaram de suas terras ancestrais para viver como marinheiros em frotas comerciais que cruzavam o canal da Mancha."
        ],
        "B",
        "Em Mbororé, os guaranis munidos de canhões de taquara e mosquetes impuseram uma derrota humilhante aos bandeirantes, travando o avanço escravizador sobre o Sul."
    ),
    # q24 - Gab C
    (
        "EM13CHS102",
        "A extração de mercúrio nas minas de Huancavelica, no altiplano peruano, desempenhava um papel técnico e econômico insubstituível para a exploração de Potosí ao ser utilizado na:",
        [
            "Pintura artística das fachadas de palácios governamentais e catedrais barrocas das capitais do vice-reino.",
            "Fabricação de munições explosivas e canhões pesados de ferro fundido para a guarda costeira de portos do oceano Pacífico.",
            "Amalgamação da prata, processo químico que permitia separar o metal precioso das impurezas da rocha bruta com alta eficiência.",
            "Alimentação diária fornecida aos trabalhadores mitaios para garantir a resistência biológica contra epidemias infecciosas.",
            "Cunhagem de medalhas honoríficas distribuídas a magistrados municipais que fiscalizassem a cobrança do quinto régio."
        ],
        "C",
        "O método do amálgama dependia do mercúrio (*azougue*) de Huancavelica para purificar a prata de Potosí, em um processo altamente tóxico que envenenava os mineiros."
    ),
    # q25 - Gab D
    (
        "EM13CHS401",
        "As 'Leyes Nuevas' (Leis Novas) promulgadas pela coroa espanhola em 1542, sob forte influência das denúncias de Bartolomé de Las Casas, buscaram:",
        [
            "Autorizar a execução sumária de qualquer missionário jesuíta que defendesse a integridade física dos camponeses ameríndios.",
            "Determinar o confisco de todas as minas de prata de Potosí para transferi-las à gestão autônoma de sindicatos de carvoeiros.",
            "Proibir o comércio de manufaturas têxteis nos mercados urbanos de Lima e da Cidade do México para favorecer a importação asiática.",
            "Proibir a escravização dos indígenas e limitar a transmissão hereditária da encomienda, provocando revoltas armadas dos colonos encomenderos.",
            "Exigir que todos os governadores provinciais fossem escolhidos exclusivamente entre os caciques tradicionais de etnias maias."
        ],
        "D",
        "A coroa tentou frear a feudalização dos colonos com as Leis Novas, mas a violenta rebelião dos encomenderos no Peru forçou o rei a recuar em vários pontos."
    ),
    # q26 - Gab E
    (
        "EM13CHS204",
        "A noção de 'reciprocidade assimétrica' que caracterizou as relações de encomienda e mita colonial na América Hispânica expressava-se pelo fato de que:",
        [
            "Os colonizadores espanhóis entregavam metade de suas colheitas aos templos religiosos incas em agradecimento à fertilidade do solo.",
            "Os chefes tribais indígenas tinham autoridade judiciária soberana para destituir os vice-reis nomeados pelo rei de Espanha.",
            "O Estado colonial financiava viagens de intercâmbio filosófico para que jovens ameríndios estudassem em universidades da Alemanha.",
            "Os trabalhadores das minas recebiam salários pagos em moedas de ouro que permitiam acumular grandes patrimônios imobiliários.",
            "O colonizador exigia tributos extenuantes e trabalho compulsório, devolvendo apenas a catequese forçada e a desestruturação dos modos de vida ancestrais."
        ],
        "E",
        "Ao contrário da reciprocidade incaica pré-hispânica, o sistema colonial espanhol operava por extorsão unilateral sem qualquer amparo material compensatório."
    ),
    # q27 - Gab A
    (
        "EM13CHS401",
        "O papel desempenhado pelas lideranças indígenas intermediárias na América Espanhola (os chamados 'caciques' ou 'kurakas') caracterizou-se pela ambivalência de:",
        [
            "Atuarem como elos de transmissão das ordens coloniais (recolhendo a cota de mitayos e tributos), enquanto tentavam proteger suas comunidades do aniquilamento.",
            "Comandarem as frotas de navios de guerra de patrulha do oceano Atlântico com soldos pagos em libras esterlinas pelo parlamento britânico.",
            "Exigirem que todos os soldados espanhóis fossem batizados em rituais xamânicos nas margens do lago Titicaca.",
            "Renunciarem a qualquer autoridade tradicional sobre as aldeias para viverem como monges em abadias cistercienses da Europa central.",
            "Proibirem o comércio de produtos agrícolas nativos nos mercados e feiras municipais das capitais provinciais."
        ],
        "A",
        "Os kurakas ocupavam posição dramática: pressionados pelo corregedor espanhol para entregar tributos e cotas de mitayos, e cobrados por sua gente por proteção."
    ),
    # q28 - Gab B
    (
        "EM13CHS503",
        "A proibição do uso e da difusão do 'Nheengatu' no Brasil em meados do século XVIII, por determinação do Marquês de Pombal (Diretório dos Índios de 1757), visava:",
        [
            "Garantir a preservação da autonomia cultural e religiosa das tribos indígenas que habitavam as bacias dos rios amazônicos.",
            "Impor o idioma português como padrão linguístico obrigatório em todo o território e enfraquecer o poder e a influência dos jesuítas na colônia.",
            "Permitir que os povos originários adotassem o francês clássico como idioma administrativo das capitanias do Nordeste.",
            "Transformar as missões religiosas em repúblicas independentes aliadas às frotas mercantes da marinha dos Países Baixos.",
            "Subordinar as decisões das câmaras de vereadores municipais a conselhos de sábios anciãos de etnias tupinambás."
        ],
        "B",
        "Pombal expulsou os jesuítas e baniu o Nheengatu para secularizar o controle sobre os povos originários e integrar linguisticamente a colônia à autoridade da metrópole."
    ),
    # q29 - Gab C
    (
        "EM13CHS401",
        "A chamada 'bula Sublimis Deus' (1537), promulgada pelo Papa Paulo III a respeito dos povos indígenas americanos, estabeleceu como marco doutrinário que:",
        [
            "Os povos originários das Américas pertenciam a uma espécie inferior de animais que não tinham capacidade para herdar bens patrimoniais.",
            "Todos os indígenas deviam ser enviados compulsoriamente como marinheiros para trabalhar nas frotas de guerra da Santa Sé.",
            "Os indígenas eram verdadeiros homens e dotados de alma imortal, proibindo que fossem privados de sua liberdade e de seus bens materiais.",
            "A coroa de Castela estava autorizada a destruir todas as cidades ameríndias que não aceitassem queimar seus livros astronômicos sagrados.",
            "Os magistrados civis das colônias tinham a obrigação de deportar todos os pregadores dominicanos que defendessem a causa dos povos nativos."
        ],
        "C",
        "A bula papal proclamou a humanidade plena dos ameríndios e seu direito à liberdade e propriedade, embora colonos e autoridades tenham ignorado o decreto na prática."
    ),
    # q30 - Gab D
    (
        "EM13CHS102",
        "O impacto da colonização espanhola sobre a agricultura tradicional andina (centrada em terraços irrigados, no milho e na batata) caracterizou-se pela:",
        [
            "Introdução de métodos modernos de irrigação computadorizada que elevaram a produtividade agrícola em quinhentos por cento.",
            "Conversão voluntária de todos os latifúndios aristocráticos em reservas florestais protegidas por leis de preservação ecológica.",
            "Proibição do cultivo de trigo e uva para incentivar o consumo exclusivo de folhas de coca em todas as províncias do império.",
            "Desestruturação dos complexos sistemas de terraços e canais em virtude do deslocamento forçado de camponeses para as minas e da invasão do gado europeu.",
            "Doação permanente de todas as ferramentas agrícolas de ferro aos filhos de camponeses que prestassem serviços em feiras urbanas."
        ],
        "D",
        "A mineração predatória arrancou braços da terra e o gado bovino/ovino pisoteou os terraços milenares incas, provocando fomes crônicas no altiplano andino."
    ),
    # q31 - Gab E
    (
        "EM13CHS204",
        "A atuação dos colonizadores espanhóis diante da escrita pictoglífica e dos códices das civilizações mesoamericanas (como Maias e Astecas) caracterizou-se pela:",
        [
            "Tradução de todos os manuscritos para o latim clássico com publicação em gráfica moderna nas universidades de Salamanca.",
            "Entrega dos arquivos imperiais de Tenochtitlán à guarda de comitês laicos de arqueólogos de universidades do norte da Europa.",
            "Distribuição de cópias impressas dos textos sagrados nativos para todas as famílias camponesas que habitassem o litoral do Caribe.",
            "Obrigatoriedade de que todos os oficiais militares do exército espanhol aprendessem a decifrar a escrita maia em escolas de gramática.",
            "Destruição sistemática e queima em fogueiras públicas de bibliotecas e códices indígenas sagrados, considerados obras demoníacas de heresia."
        ],
        "E",
        "Bispos como Diego de Landa em Yucatán promoveram autos de fé que queimaram códices milenares inestimáveis, perpetrando um trágico epistemicídio cultural."
    ),
    # q32 - Gab A
    (
        "EM13CHS401",
        "A fundação da cidade de São Paulo em 1554, a partir do colégio de Piratininga liderado por Manuel da Nóbrega e José de Anchieta, esteve articulada à estratégia de:",
        [
            "Aldear os povos indígenas do planalto em torno do colégio para catequizá-los e utilizá-los como barreira de proteção militar contra incursões inimigas.",
            "Fundar uma base naval para construção de galeões de combate destinados a patrulhar as rotas marítimas do estreito de Gibraltar.",
            "Exportar café e soja para entrepostos comerciais do mar Negro em cumprimento a tratados bilaterais assinados com o império otomano.",
            "Proibir terminantemente a presença de colonos portugueses em terras situadas a menos de cinquenta léguas do litoral de Santos.",
            "Exigir que todos os moradores da vila adotassem o modelo fabril de tecelagem mecânica com o emprego de máquinas movidas a vapor."
        ],
        "A",
        "O aldeamento de Piratininga congregou comunidades indígenas sob tutela jesuítica, operando como escudo protetor contra povos hostis do interior."
    ),
    # q33 - Gab B
    (
        "EM13CHS601",
        "O movimento messiânico e anticolonial conhecido como 'Taki Unquy' ('A Dança da Doença'), que eclodiu nos Andes peruanos na década de 1560, pregava:",
        [
            "A conversão imediata de todos os povos indígenas ao protestantismo calvinista para obter armas de fogo de mercadores holandeses.",
            "A rejeição absoluta do cristianismo, das vestimentas e dos costumes espanhóis, profetizando a ressurreição das divindades andinas (*huacas*) para expulsar os invasores.",
            "A entrega voluntária de todas as minas de prata de Potosí aos generais de cavalaria da marinha de guerra do reino de França.",
            "O alistamento de todos os jovens guerreiros incas em companhias mercenárias de navegação marítima através do oceano Pacífico.",
            "A celebração de tratados de livre comércio aduaneiro entre os imperadores incas e os magistrados togados da cidade de Sevilha."
        ],
        "B",
        "O Taki Unquy foi uma profunda rebelião espiritual e cultural: clamava pelo renascimento das huacas sagradas e pelo expurgo total da religião e dos costumes do colonizador."
    ),
    # q34 - Gab C
    (
        "EM13CHS401",
        "A exploração do trabalho indígena na Amazônia colonial portuguesa (Grão-Pará e Maranhão) sustentou-se no regime das 'drogas do sertão', no qual os nativos:",
        [
            "Trabalhavam em refinarias de cana de açúcar mecanizadas instaladas nas praias do litoral equatorial maranhense.",
            "Eram contratados por companhias bancárias estrangeiras para fabricar relógios mecânicos com engrenagens de ferro fundido.",
            "Eram forçados a penetrar nas florestas equatoriais para coletar produtos nativos de alto valor no mercado europeu, como cacau silvestre, baunilha, cravo e guaraná.",
            "Recebiam salários em moedas de prata para cultivar lavouras de trigo e cevada nas margens de rios com cheias periódicas.",
            "Assumiam a gestão financeira dos tribunais de alfândega de portos mercantes do oceano Índico oriental."
        ],
        "C",
        "Na Amazônia, a mão de obra indígena era o motor da coleta das drogas do sertão nos rios e florestas, submetida ao regime de repartição tutelado por missionários e colonos."
    ),
    # q35 - Gab D
    (
        "EM13CHS102",
        "A teoria da 'acumulação por espoliação' na América colonial, articulada por historiadores contemporâneos, demonstra que o enriquecimento metropolitano ibérico:",
        [
            "Originou-se da distribuição gratuita de produtos agrícolas tropicais aos trabalhadores desempregados de cidades portuárias do Mediterrâneo.",
            "Dependeu exclusivamente da cobrança de impostos de renda cobrados de comerciantes autônomos de cidades industriais da Alemanha.",
            "Apoiou-se na preservação pacífica dos direitos de propriedade imobiliária das dinastias reais dos astecas e dos incas.",
            "Baseou-se na pilhagem direta de riquezas acumuladas, na despossessão violenta de territórios indígenas e no consumo letal da força de trabalho nativa nas minas.",
            "Foi viabilizado pela celebração de acordos diplomáticos bilaterais que proibiram a exportação de ouro e prata através do mar do Caribe."
        ],
        "D",
        "A prata americana não foi fruto de comércio equitativo, mas de pilhagem imperial: confisco de tesouros sagrados e esgotamento forçado de corpos indígenas no trabalho mineiro."
    ),
    # q36 - Gab E
    (
        "EM13CHS503",
        "A permanência e a resiliência das línguas originárias nas Américas contemporâneas (como o quéchua e o aimará nos Andes, o guarani no Paraguai e o náuatle no México) revelam que:",
        [
            "As populações indígenas abandonaram completamente suas identidades ancestrais para adotar o espanhol clássico da corte de Toledo.",
            "A colonização ibérica foi um processo pacífico e voluntário em que não houve qualquer conflito linguístico ou cultural entre conquistadores e conquistados.",
            "Os governantes coloniais financiaram academias públicas de gramática indígena para proibir a circulação de livros redigidos em língua castelhana.",
            "Os povos originários foram impedidos de praticar atividades agrícolas por ordens expressas de bispos de dioceses metropolitanas.",
            "A despeito de séculos de violência colonial e imposição cultural, a resistência e a memória coletiva dos povos originários preservaram suas matrizes civilizatórias."
        ],
        "E",
        "A sobrevivência de milhões de falantes de quéchua, guarani e náuatle é a prova viva da vitória da resistência cultural indígena sobre o apagamento colonial."
    ),
    # q37 - Gab A
    (
        "EM13CHS401",
        "A criação das 'aldeias de repartição' no Brasil colonial pela legislação régia e jesuítica do século XVII previa que os indígenas aldeados:",
        [
            "Deveriam prestar serviços temporários aos colonos leigos mediante pagamento de um salário ínfimo tabelado, retornando ao aldeamento após o período fixado.",
            "Tinham o direito soberano de expulsar os governadores das capitanias e assumir a direção dos tribunais de justiça da capital.",
            "Ficavam isentos de qualquer tipo de catequese religiosa e eram incentivados a praticar rituais guerreiros tradicionais de antropofagia.",
            "Eram contratados por companhias de navegação transatlântica com soldos equivalentes aos dos marinheiros de caravelas reais portuguesas.",
            "Deveriam trabalhar exclusivamente na construção de fortalezas marítimas na costa ocidental da Índia e no mar Vermelho."
        ],
        "A",
        "O sistema de repartição oficializou a cessão de cotas de indígenas dos aldeamentos jesuítas para colonos em troca de jornas miseráveis, gerando atritos constantes."
    ),
    # q38 - Gab B
    (
        "EM13CHS204",
        "O impacto ecológico da conquista europeia sobre as Américas, frequentemente denominado pelos historiadores ambientais como 'imperialismo ecológico', manifestou-se na:",
        [
            "Substituição de todas as espécies de árvores da floresta amazônica por plantações de pinheiros importados da Escandinávia.",
            "Introdução de animais domésticos europeus (bois, porcos, cavalos, ovelhas) e plantas exóticas que desestruturaram ecossistemas nativos e lavouras indígenas.",
            "Proibição do uso de águas fluviais para irrigação agrícola em cumprimento a tratados bilaterais de proteção de mananciais hídricos.",
            "Extinção voluntária de todos os rebanhos de camelos trazidos do norte da África para transporte de cargas em serras tropicais.",
            "Obrigatoriedade de que todos os agricultores utilizassem defensivos químicos industriais nas lavouras de milho e feijão do litoral."
        ],
        "B",
        "Rebanhos soltos de gado bovino e ovelhas destruíram plantações de milho e batata dos indígenas, alterando radicalmente a paisagem e a fauna do continente."
    ),
    # q39 - Gab C
    (
        "EM13CHS401",
        "A revolta dos colonos paulistas contra a Companhia de Jesus no episódio conhecido como a 'Aclamação de Amador Bueno' (1641) e a expulsão dos jesuítas em 1640 tinham como cerne:",
        [
            "A exigência dos fazendeiros de que os padres jesuítas fechassem os mosteiros e se alistassem na marinha de guerra de Portugal.",
            "A recusa dos jesuítas em permitirem que os colonos comercializassem sapatos de couro e ferramentas de ferro nas feiras da capitania.",
            "A oposição encarniçada dos colonos à bula papal e às leis reais que proibiam a escravização indígena, da qual dependia toda a economia de São Paulo.",
            "A tentativa dos jesuítas de entregar a capitania de São Paulo para tropas invasoras comandadas por marinheiros da marinha francesa.",
            "A disputa pela posse de minas de petróleo bruto recém-descobertas nas margens dos afluentes do rio Paraíba do Sul."
        ],
        "C",
        "Os colonos paulistas expulsaram os jesuítas porque estes defendiam a liberdade dos indígenas aldeados, colidindo frontalmente com a fome bandeirante por braços escravos."
    ),
    # q40 - Gab D
    (
        "EM13CHS601",
        "Na Confederação dos Tamoios (1554–1567), travada no litoral sudeste do Brasil (Rio de Janeiro e São Paulo), diversas etnias indígenas uniram-se para:",
        [
            "Fundar uma dinastia imperial absolutista aliada aos corsários espanhóis que navegavam nas bacias dos rios da Prata.",
            "Construir templos monumentais dedicados aos deuses gregos do Olimpo nas encostas florestadas da serra da Mantiqueira.",
            "Apoiar o monopólio comercial das caravelas mercantes portuguesas na exportação de cana de açúcar para a Europa central.",
            "Resistir à escravização sistemática e à invasão de suas terras pelos portugueses, aliando-se taticamente aos franceses da França Antártica.",
            "Exigir a cobrança de tributos aduaneiros em ouro de todos os navegadores que cruzassem as águas do canal da Sicília."
        ],
        "D",
        "Liderados por caciques como Cunhambebe e Aimberê, os Tamoios aliaram-se aos franceses para lutar contra a escravização imposta pelos portugueses de São Vicente."
    )
]

# 20 Difíceis (q41-q60) - Resoluções em 3 etapas obrigatórias
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS204",
        "Ao investigar a controvérsia teológica e jurídica sobre a escravidão indígena no século XVI, o historiador Tzvetan Todorov ressalta que o debate encobria uma questão ideológica crucial:",
        [
            "A decisão da coroa espanhola de transferir sua capital administrativa para as margens do lago Texcoco no México central.",
            "A disputa entre ordens monásticas sobre a legalidade de confeccionar hóstias sagradas com farinha de trigo importada da Sicília.",
            "A determinação imperial de proibir o uso de armas de ferro em todas as expedições de navegação militar pelo oceano Atlântico.",
            "A exigência de que todos os filósofos humanistas de Salamanca prestassem juramento de lealdade cívica a generais mercenários germânicos.",
            "O dilema filosófico e moral do colonizador europeu em reconhecer o indígena como um 'Outro' igual em direitos ou reduzi-lo a um objeto inferior de dominação."
        ],
        "E",
        "- **Etapa 1:** Analisar a tese central de Todorov: o encontro colonial representou o confronto supremo da civilização ocidental com a alteridade radical do 'Outro'.\n- **Etapa 2:** Observar a bifurcação ideológica do colonizador: assimilar o indígena apagando sua identidade (igualdade na submissão) ou declará-lo bárbaro inferior (desigualdade que legitima a escravidão).\n- **Etapa 3:** Concluir que ambas as posturas negavam a verdadeira soberania e autonomia cultural do indígena, subordinando sua existência aos interesses imperiais da Europa."
    ),
    # q42 - Gab A
    (
        "EM13CHS401",
        "Na análise de John Manuel Monteiro em 'Negros da Terra', a particularidade da escravidão indígena em São Paulo durante o século XVII revelou que:",
        [
            "A sociedade paulista estruturou-se inteiramente sobre a posse e a exploração do cativeiro indígena, desafiando leis reais e bulas papais por meio do poder militar bandeirante.",
            "Os colonos paulistas libertaram voluntariamente todos os indígenas em cumprimento a alvarás baixados pela dinastia de Avis na metrópole.",
            "A economia de São Paulo era fundamentada exclusivamente no comércio marítimo de escravizados africanos importados do porto de Luanda.",
            "Os bandeirantes realizavam expedições sertanejas com a finalidade exclusiva de converter povos nativos ao pacifismo pregado por ordens monásticas.",
            "Os cativos indígenas tinham direitos de voto nas sessões das Câmaras Municipais para decidir a tabela de preços do trigo e do milho."
        ],
        "A",
        "- **Etapa 1:** Romper com o mito do bandeirante desbravador heróico: Monteiro demonstra que as bandeiras eram empreendimentos sistemáticos de caça a homens e mulheres indígenas.\n- **Etapa 2:** Analisar a base material paulista: desprovida de canaviais ricos e de ouro no século XVII, São Paulo usava o indígena como única riqueza e moeda viva de troca.\n- **Etapa 3:** Concluir que a oligarquia paulista montou uma sociedade escravista sui generis, erguida sobre a violência contínua contra os povos do sertão."
    ),
    # q43 - Gab B
    (
        "EM13CHS102",
        "A comparação entre a mita colonial nas minas de prata de Potosí e o repartimiento na agricultura da Nova Espanha evidencia uma diferença estrutural na medida em que:",
        [
            "Na mita de Potosí os trabalhadores recebiam ações de bancos de crédito mercantil, enquanto no repartimiento eram remunerados em terras agrícolas particulares.",
            "A mita de Potosí combinava trabalho compulsório rotativo com altíssima taxa de letalidade e toxicidade por mercúrio; já o repartimiento rural mantinha laços mais diretos com a subsistência aldeã.",
            "O repartimiento mexicano utilizava exclusivamente escravizados africanos trazidos dos portos comerciais do mar Mediterrâneo oriental.",
            "A mita andina funcionava como uma cooperativa comunitária autônoma na qual os indígenas decidiam a cota diária de extração mineral.",
            "Ambos os sistemas foram extintos no primeiro ano de colonização por decretos expedidos pelos bispos franciscanos de Guadalajara."
        ],
        "B",
        "- **Etapa 1:** Analisar as condições em Potosí: o trabalho em galerias a mais de 4.000 metros de altitude, respirando poeira silicosa e vapores de mercúrio, acelerava mortes em massa.\n- **Etapa 2:** Analisar o repartimiento agrário no México: embora exploratório e coercitivo, envolvia tarefas agrícolas sazonais que permitiam retorno mais frequente às aldeias de origem.\n- **Etapa 3:** Concluir que a mineração andina constituiu o ápice da destrutividade humana colonial, operando como um moedor implacável de populações quéchuas e aimarás."
    ),
    # q44 - Gab C
    (
        "EM13CHS204",
        "Ao examinar os fundamentos jurídicos da Escola de Salamanca sobre a conquista da América, Francisco de Vitória formulou a tese revolucionária de que:",
        [
            "O papa de Roma detinha a propriedade jurídica soberana e absoluta sobre todas as terras habitadas do planeta Terra.",
            "A recusa em aceitar a pregação da fé católica autorizava o massacre militar imediato e a escravização sumária de todos os habitantes de um território.",
            "A infidelidade religiosa ou os pecados morais dos povos ameríndios não lhes retiravam o direito natural de posse legítima sobre suas terras e soberanias políticas.",
            "Os reis de Castela tinham o direito divino de escravizar qualquer povo que não soubesse expressar-se fluentemente em língua castelhana.",
            "As civilizações que desconhecessem a tecnologia de armas de fogo deveriam ser despojadas de seus bens em benefício de corporações de ofício de Sevilha."
        ],
        "C",
        "- **Etapa 1:** Compreender a inovação de Francisco de Vitória: rompeu com a teocracia medieval que subordinava a posse legítima à fé cristã (*dominium per fidem*).\n- **Etapa 2:** Afirmar o direito natural universal: ser pagão não tira a condição humana nem a propriedade sobre a terra e o governo próprio (*dominium per naturam*).\n- **Etapa 3:** Reconhecer Vitória como fundador do Direito Internacional Moderno, embora seus princípios tenham sido frequentemente contornados pelos colonizadores com a teoria do 'direito de comunicação'."
    ),
    # q45 - Gab D
    (
        "EM13CHS601",
        "A análise do programa político e social da Rebelião de Túpac Amaru II (1780–1781) demonstra seu caráter radical e plural ao propor:",
        [
            "A submissão incondicional de todos os povos andinos à autoridade suprema dos generais do exército absolutista britânico.",
            "A expulsão imediata de todos os padres católicos e a restauração de cultos monoteístas importados do extremo oriente asiático.",
            "O retorno exato à estrutura feudal da Idade Média europeia com a instauração de relações servis obrigatórias nos vales montanhosos.",
            "A abolição da mita mineradora, o fim dos impostos abusivos, a libertação de escravizados negros e uma aliança entre indígenas, mestiços e crioulos contra o despotismo colonial.",
            "A renúncia voluntária ao cultivo de milho e batata para transformar todo o território do altiplano em campos de pastoreio de ovelhas de corte."
        ],
        "D",
        "- **Etapa 1:** Analisar os decretos de Túpac Amaru: foi o primeiro líder na América a decretar a libertação dos escravizados negros (novembro de 1780).\n- **Etapa 2:** Observar a frente ampla anticolonial: buscou unir indígenas, mestiços e espanhóis americanos (*criollos*) contra os abusos dos corregedores peninsulares.\n- **Etapa 3:** Identificar que o temor de uma revolução social de massas indígenas assustou a elite crioula, que traiu o movimento e uniu-se à repressão espanhola."
    ),
    # q46 - Gab E
    (
        "EM13CHS401",
        "A contradição entre a legislação régia portuguesa (que protegia formalmente a liberdade indígena) e a prática colonial em São Paulo e na Amazônia explica-se porque:",
        [
            "Os governadores de capitania obedeciam cegamente a bulas de excomunhão lavradas pelos bispos diocesanos de Salvador e Olinda.",
            "A coroa de Portugal era proprietária exclusiva de todas as feitorias de escravizados instaladas na costa da Índia e no mar Vermelho.",
            "Os povos originários exigiam a condição de servos da gleba para obter a proteção das tropas armadas da marinha metropolitana.",
            "As câmaras de vereadores municipais eram presididas por missionários jesuítas contrários a qualquer tipo de comércio lucrativo.",
            "A metrópole criava exceções jurídicas (a 'guerra justa', o 'resgate' de cativos de corda e o Diretório dos Índios) que permitiam a exploração compulsória da mão de obra nativa."
        ],
        "E",
        "- **Etapa 1:** Compreender a hipocrisia legalista colonial: a coroa emitia alvarás proibindo escravizar indígenas para agradar a Igreja e consolidar a soberania régia.\n- **Etapa 2:** Analisar os subterfúgios legais: criava cláusulas abertas como o 'resgate' (comprar indígenas condenados à morte por tribos rivais) e a 'guerra justa'.\n- **Etapa 3:** Concluir que, diante da fraqueza do Estado no interior e da necessidade econômica de braços, a lei tornava-se letra morta para acomodar a elite colonial."
    ),
    # q47 - Gab A
    (
        "EM13CHS102",
        "Ao examinar a transição da exploração da prata de Potosí para a decadência mineral no século XVIII, historiadores econômicos ressaltam que o declínio decorreu de:",
        [
            "Esgotamento das jazidas mais superficiais e ricas, encarecimento do mercúrio de Huancavelica, inundações de galerias profundas e colapso demográfico dos mitayos.",
            "Invenção do motor a vapor nas oficinas artesanais de Cusco que substituiu toda a mão de obra humana por maquinários mecânicos pesados.",
            "Decisão unânime dos reis da dinastia dos Bourbon de proibir o uso de moedas de prata no comércio com os portos das capitais europeias.",
            "Expulsão voluntária de todos os mineradores espanhóis que decidiram dedicar suas vidas exclusivamente à poesia pastoral em Sevilha.",
            "Conversão dos veios de prata em jazidas de petróleo bruto exploradas por companhias privadas da América do Norte."
        ],
        "A",
        "- **Etapa 1:** Analisar a curva de produção de Potosí: o auge deu-se entre 1580 e 1620; a partir de então, o minério tornou-se cada vez mais pobre e profundo.\n- **Etapa 2:** Observar os custos crescentes: escavar galerias submersas exigia drenagem cara, e as minas de mercúrio de Huancavelica sofreram desabamentos letais.\n- **Etapa 3:** Concluir que o extermínio demográfico das comunidades mitaias quebrou a base biológica da exploração, provocando o declínio secular da prata andina."
    ),
    # q48 - Gab B
    (
        "EM13CHS503",
        "A imposição do modelo de família monogâmica patriarcal e do batismo cristão sobre as sociedades indígenas coloniais cumpriu a função sociológica de:",
        [
            "Garantir a preservação da sucessão matrilinear e a igualdade de gênero nas assembleias políticas tradicionais das aldeias.",
            "Desestruturar as redes tradicionais de parentesco, solidariedade comunitária e liderança coletiva, facilitando o controle social e fiscal colonial.",
            "Incentivar o cultivo de lavouras de trigo e vinhedos para abastecer frotas mercantes que cruzavam o estreito de Magalhães.",
            "Subordinar a autoridade dos bispos católicos aos decretos laicos emitidos por caciques eleitos democraticamente no planalto.",
            "Assegurar a autonomia militar das milícias nativas encarregadas de vigiar as fronteiras contra incursões de marinheiros franceses."
        ],
        "B",
        "- **Etapa 1:** Compreender a organização social indígena originária: redes complexas de parentesco extenso, poliginia em certas lideranças e matrilinearidade.\n- **Etapa 2:** Analisar a imposição eclesiástica: o casamento monogâmico cristão fragmentou a grande família aldeã em células nucleares isoladas e fáceis de vigiar.\n- **Etapa 3:** Concluir que a catequese operou como arma de engenharia social, desmontando a solidariedade tribal indispensável à resistência coletiva."
    ),
    # q49 - Gab C
    (
        "EM13CHS204",
        "A historiografia contemporânea sobre as Missões Jesuíticas (como nos estudos de Manuela Carneiro da Cunha) supera a visão idílica do 'paraíso jesuítico' ao demonstrar que:",
        [
            "Os padres jesuítas praticavam a venda diária de cativos guaranis em feiras públicas de escravos instaladas no porto de Buenos Aires.",
            "Os missionários utilizavam teares elétricos industriais movidos pela energia gerada nas quedas d'água das cataratas do Iguaçu.",
            "Embora protegessem os indígenas da escravização laica, os jesuítas impunham rigorosa aculturação, disciplina de trabalho alienante e controle moral repressivo.",
            "Os aldeamentos eram fortalezas militares comunistas que tinham como meta proclamar a independência armada de uma república laica no Prata.",
            "A administração das missões era exercida exclusivamente por generais reformados da infantaria mercenária suíça."
        ],
        "C",
        "- **Etapa 1:** Desmistificar a lenda dourada: as reduções jesuíticas não eram utopias paradisíacas de liberdade sem conflito.\n- **Etapa 2:** Analisar a rotina missional: sinos cronometravam as orações e o trabalho, a sexualidade e as danças eram vigiadas e castigos físicos eram aplicados pelo padre.\n- **Etapa 3:** Reconhecer o papel contraditório: salvavam o corpo indígena do ferro bandeirante, mas desmantelavam sua cosmovisão xamânica originária."
    ),
    # q50 - Gab D
    (
        "EM13CHS401",
        "O impacto da catástrofe demográfica indígena sobre a economia colonial da América Espanhola forçou os proprietários rurais a estruturarem a 'hacienda', caracterizada por:",
        [
            "Uma propriedade agrícola autogerida por cooperativas de camponeses livres com divisão igualitária dos lucros das colheitas.",
            "Uma indústria manufatureira têxtil mecanizada que exportava tecidos finos para as cortes principescas da Europa Ocidental.",
            "Um modelo autárquico de subsistência sustentado unicamente por doações financeiras voluntárias enviadas pelo Vaticano.",
            "Um grande latifúndio agropecuário voltado ao abastecimento de mercados urbanos e mineiros, retendo camponeses despossuídos pelo endividamento sistemático (*peonaje*).",
            "Uma base militar fortificada que tinha o monopólio da cunhagem de moedas de prata e ouro no território do vice-reino."
        ],
        "D",
        "- **Etapa 1:** Observar o declínio da encomienda no século XVII: com a mortandade indígena, a coroa retirou o controle direto dos índios das mãos dos colonos.\n- **Etapa 2:** Analisar a emergência da *hacienda*: os fazendeiros passaram a comprar ou usurpar a própria terra, transformando-se em latifundiários privados.\n- **Etapa 3:** Identificar o regime do *peonaje*: adiantavam roupas e alimentos no armazém da fazenda, prendendo o camponês por uma dívida eterna e impagável."
    ),
    # q51 - Gab E
    (
        "EM13CHS102",
        "Ao examinar a relação entre o escambo de pau-brasil e a subsequente montagem dos engenhos de cana no Brasil colonial, conclui-se que a transição decorreu:",
        [
            "Do esgotamento imediato de todas as reservas florestais de pau-brasil em menos de dez anos de presença lusitana no litoral.",
            "Da decisão dos comerciantes portugueses de abandonarem o comércio mercantil para viverem como eremitas contemplativos nas praias.",
            "Da exigência de concílios eclesiásticos de proibir o uso de tecidos tingidos de vermelho em todas as monarquias cristãs europeias.",
            "Da assinatura de tratados diplomáticos bilaterais que proibiram a exportação de mercadorias nativas através do oceano Atlântico.",
            "Da necessidade geopolítica de colonizar e povoar o solo para afastar invasores e fixar uma atividade agroexportadora altamente rentável no mercado mundial."
        ],
        "E",
        "- **Etapa 1:** Analisar a fragilidade do modelo do escambo de pau-brasil: atividade extrativa nômade que não fixava população e deixava a costa vulnerável a franceses.\n- **Etapa 2:** Observar a ameaça geopolítica e a crise do comércio das Índias: Portugal precisava de um negócio lucrativo e permanente para ocupar a terra americana.\n- **Etapa 3:** Concluir que a agroindústria canavieira exigiu fixação à terra, vultosos investimentos de capital e controle violento da mão de obra, forçando a escravização."
    ),
    # q52 - Gab A
    (
        "EM13CHS503",
        "A tese de Tzvetan Todorov sobre a conquista da América como o evento fundante da modernidade ocidental sustenta que:",
        [
            "Ao descobrir e subjugar o continente americano e seus povos originários, a Europa forjou sua própria identidade através da negação e dominação violenta da alteridade.",
            "A civilização ocidental renunciou aos seus ideais científicos para adotar a astronomia sagrada e os rituais das pirâmides maias de Yucatán.",
            "As nações ibéricas aboliram a monarquia absolutista para instaurar repúblicas parlamentaristas operárias no continente europeu.",
            "A colonização das Américas foi um episódio insignificante que não exerceu qualquer influência sobre a filosofia e o comércio mundial.",
            "O capitalismo moderno nasceu nos mosteiros beneditinos da Idade Média sem qualquer relação com a exploração de metais nas colônias."
        ],
        "A",
        "- **Etapa 1:** Analisar a data inaugural de 1492: para Todorov, o ano da viagem de Colombo e da queda de Granada marca o nascimento do mundo moderno globalizado.\n- **Etapa 2:** Observar a construção do sujeito moderno: o europeu define-se como universal, racional e superior exatamente ao rebaixar o 'Outro' indígena a bárbaro dominável.\n- **Etapa 3:** Concluir que a modernidade nasceu indissociável da colonialidade, do etnocídio e da apropriação predatória das riquezas das Américas."
    ),
    # q53 - Gab B
    (
        "EM13CHS204",
        "O conceito de 'etnocídio', frequentemente aplicado por antropólogos e historiadores à catequese e à colonização das Américas, diferencia-se do 'genocídio' por referir-se:",
        [
            "À execução física sumária de populações civis desarmadas por meio de armas de fogo e epidemias contagiosas em campos de batalha.",
            "À destruição sistemática da cultura, das línguas, das crenças religiosas e dos modos de vida de um povo, mesmo sem necessariamente eliminá-lo fisicamente.",
            "À libertação pacífica de todos os prisioneiros de guerra com concessão de títulos de nobreza patrícia por cortes régias.",
            "Ao comércio legal de manufacturas têxteis e especiarias asiáticas em portos de mar abertos a todas as nações do Mediterrâneo.",
            "À preservação integral de reservas ambientais florestais sob a gestão exclusiva de conselhos comunitários de anciãos tribais."
        ],
        "B",
        "- **Etapa 1:** Definir genocídio: extermínio físico e biológico deliberado de um grupo humano (como ocorreu nas matanças militares e guerras de conquista).\n- **Etapa 2:** Definir etnocídio: o assassinato da alma e da memória de um povo — proibição de sua língua, de seus deuses, rituais e costumes tradicionais.\n- **Etapa 3:** Concluir que a colonização ibérica praticou ambos: dizimou milhões de corpos biológicos (genocídio) e trabalhou para apagar suas cosmovisões (etnocídio)."
    ),
    # q54 - Gab C
    (
        "EM13CHS401",
        "A contradição entre a postura dos jesuítas em relação aos indígenas (proteção contra a escravidão) e em relação aos africanos (apoio à escravidão) explica-se porque:",
        [
            "Os sacerdotes jesuítas consideravam que os africanos eram povos de ascendência anglo-saxônica convertidos a doutrinas luteranas.",
            "A coroa portuguesa proibiu a celebração de batismos em praças litorâneas de qualquer indivíduo nascido no continente americano.",
            "Os jesuítas viam os indígenas como súditos do rei a serem catequizados em sua terra, enquanto os africanos eram vistos como mercadorias legítimas de 'guerra justa' no Atlântico.",
            "Os proprietários de engenho do Nordeste financiavam a construção de templos pagãos dedicados aos orixás nas cidades litorâneas.",
            "Os missionários acreditavam que o trabalho no corte de cana era uma atividade recreativa benéfica para a saúde cardiovascular de marinheiros."
        ],
        "C",
        "- **Etapa 1:** Analisar o estatuto dos indígenas para os jesuítas: eram 'folhas em branco' na sua terra natal, pagãos inocentes a serem tutelados pelo rei e pela Igreja.\n- **Etapa 2:** Analisar a visão jesuítica sobre os africanos: eram prisioneiros de 'guerras justas' na África comprados no comércio legítimo, cuja escravidão salvava a alma do paganismo.\n- **Etapa 3:** Identificar a aliança estrutural da Companhia de Jesus com a ordem colonial: os próprios colégios jesuíticos possuíam e exploravam centenas de escravizados africanos."
    ),
    # q55 - Gab D
    (
        "EM13CHS601",
        "A Guerra dos Bárbaros (ou Levante dos Cariris), ocorrida entre 1683 e 1713 nos sertões do Nordeste brasileiro, constituiu uma das mais ferozes lutas coloniais ao expressar:",
        [
            "A tentativa de soldados holandeses de fundar uma república de tecelões calvinistas nas margens do rio São Francisco.",
            "A insurreição pacífica de monges beneditinos contra a cobrança de tributos episcopais devidos à corte de Roma.",
            "O conflito comercial entre mercadores ingleses e companhias de caravelas francesas pela compra de animais de tração no litoral.",
            "A desesperada e heroica resistência armada de dezenas de etnias indígenas do semiárido contra o avanço predatório dos currais de gado e a escravização.",
            "A recusa dos grandes fazendeiros de pecuária em venderem couro e carne-seca para as cidades litorâneas do Recôncavo Baiano."
        ],
        "D",
        "- **Etapa 1:** Contextualizar o avanço da pecuária sertaneja: os currais de gado avançaram pelo interior do Ceará, Rio Grande do Norte, Paraíba e Bahia, invadindo territórios cariris.\n- **Etapa 2:** Analisar a resposta indígena: os povos do sertão uniram-se em uma confederação armada brutal que combateu tropas regulares e terços de bandeirantes por 30 anos.\n- **Etapa 3:** Concluir que a 'Guerra dos Bárbaros' foi a mais encarniçada guerra de resistência indígena do Brasil colonial, afogada em sangue pela chacina dos sertanistas paulistas."
    ),
    # q56 - Gab E
    (
        "EM13CHS204",
        "O legado historiográfico da obra 'Brevíssima Relação da Destruição das Índias', de Bartolomé de Las Casas, tornou-se objeto de disputas políticas ao ser utilizado:",
        [
            "Pelo senado imperial de Castela para justificar a invasão armada das ilhas britânicas por frotas da Invencível Armada.",
            "Por generais mercenários da cavalaria romana para exigir a concessão de pensões perpétuas pagas por bispos diocesanos.",
            "Por conselhos comunitários de artesãos flamengos para proibir a exportação de tecidos finos de lã para o norte da África.",
            "Pelos missionários franciscanos para incentivar a reabertura das escolas de gladiadores nas capitais do Mediterrâneo ocidental.",
            "Pelas potências rivais da Espanha (como Inglaterra e Holanda) na construção da chamada 'Lenda Negra' antiespanhola, instrumentalizando denúncias para legitimar seus próprios impérios coloniais."
        ],
        "E",
        "- **Etapa 1:** Ler o impacto da obra de Las Casas: relato visceral e impiedoso dos massacres, empalações, torturas e queima viva de indígenas por conquistadores espanhóis.\n- **Etapa 2:** Observar a apropriação geopolítica: protestantes ingleses, holandeses e franceses traduziram a obra e a ilustraram com gravuras de De Bry para denunciar a 'crueldade papista espanhola'.\n- **Etapa 3:** Concluir que a 'Lenda Negra' foi manipulada cinicamente por impérios rivais que praticavam atrocidades idênticas em suas próprias colônias na América e na Ásia."
    ),
    # q57 - Gab A
    (
        "EM13CHS102",
        "A análise da exploração do trabalho indígena sob a ótica da ecologia política contemporânea demonstra que a mineração colonial de metais preciosos provocou:",
        [
            "Contaminação sistemática e duradoura de bacias hidrográficas e solos por mercúrio, desflorestamento massivo para lenha de fornalhas e perda irreparável da soberania alimentar nativa.",
            "Melhoria substantiva da qualidade das águas fluviais em razão da utilização de filtros mecânicos instalados por engenheiros da corte metropolitana.",
            "Recuperação das áreas florestadas degradadas através de campanhas públicas de reflorestamento patrocinadas pela coroa de Castela.",
            "Proibição do uso de ferramentas cortantes de ferro para evitar a alteração da cobertura vegetal nativa das encostas andinas.",
            "Extinção de todas as espécies de pragas agrícolas em virtude de orações coletivas ministradas por pregadores de ordens religiosas."
        ],
        "A",
        "- **Etapa 1:** Analisar o consumo de energia da mineração: para fundir a prata e manter as fornalhas de Potosí, florestas inteiras foram derrubadas por centenas de quilômetros ao redor.\n- **Etapa 2:** Observar o rastro do mercúrio: o veneno do amálgama contaminou os rios andinos e os lençóis freáticos, deixando sequelas de intoxicação até os dias de hoje.\n- **Etapa 3:** Concluir que a mineração colonial inaugurou o extrativismo predatório que destruiu a simbiose ecológica milenar dos povos originários com seus territórios."
    ),
    # q58 - Gab B
    (
        "EM13CHS401",
        "Ao examinar a relação entre o bandeirismo paulista e o Tratado de Tordesilhas (1494), conclui-se que as expedições de apresamento indígena desempenharam o papel geopolítico involuntário de:",
        [
            "Restabelecer a vigência estrita das fronteiras estabelecidas pelo Papa Alexandre VI na bula Inter Coetera de 1493.",
            "Ultrapassar a linha imaginária do meridiano de Tordesilhas, expandindo as fronteiras da América portuguesa muito a oeste sobre terras nominais da coroa espanhola.",
            "Subordinar a cidade de São Paulo ao comando administrativo e fiscal do Vice-Reino do Peru sediado na cidade de Lima.",
            "Devolver compulsoriamente todas as comarcas da bacia do rio Paraguai às lideranças de tribos que habitavam a costa da Patagônia.",
            "Proibir que qualquer cidadão de origem portuguesa residisse em terras situadas a oeste da serra do Mar."
        ],
        "B",
        "- **Etapa 1:** Compreender a linha de Tordesilhas: passava a 370 léguas de Cabo Verde, deixando apenas uma estreita faixa litorânea sob domínio de Portugal.\n- **Etapa 2:** Analisar a perambulação bandeirante: ao perseguirem indígenas fugitivos até o Guairá, Mato Grosso e bacia do Prata, os paulistas rasgaram a fronteira de Tordesilhas.\n- **Etapa 3:** Concluir que, ao expulsarem as missões espanholas e fundarem arraiais, os bandeirantes garantiram a Portugal o argumento jurídico do *uti possidetis* no Tratado de Madri (1750)."
    ),
    # q59 - Gab C
    (
        "EM13CHS503",
        "A literatura contemporânea latino-americana de vertente indigenista e de memória andina (como nas obras de José María Arguedas) resgata o legado das lutas originárias ao evidenciar que:",
        [
            "As populações indígenas dos Andes integraram-se pacificamente à ordem capitalista liberal sem preservar qualquer traço de suas cosmovisões ancestrais.",
            "Os mitos e rituais sagrados incaicos desapareceram por completo após o julgamento e execução de Túpac Amaru II pelas autoridades espanholas.",
            "O universo andino pulsa em uma rica e dolorosa heterogeneidade cultural, na qual a língua quéchua e o senso comunitário do 'ayllu' resistem como trincheiras de dignidade e identidade.",
            "Os camponeses peruanos e bolivianos renunciaram voluntariamente ao uso de trajes e instrumentos musicais tradicionais de sopro e corda.",
            "O romance indigenista foi financiado por companhias transnacionais de mineração para incentivar a privatização de terras comunais nativas."
        ],
        "C",
        "- **Etapa 1:** Conhecer a obra de José María Arguedas (*Os Rios Profundos*): escritor bilíngue (quéchua/espanhol) que colocou a alma indígena no centro da literatura universal.\n- **Etapa 2:** Observar a persistência do *ayllu*: a comunidade de trabalho coletivo e afeto comunal andino que resistiu à mita, à hacienda e ao neoliberalismo.\n- **Etapa 3:** Concluir que a memória andina permanece como uma força viva de contestação política, afirmando a soberania e a beleza civilizatória dos povos da cordilheira."
    ),
    # q60 - Gab D
    (
        "EM13CHS401",
        "Em síntese histórica de conjunto, o estudo comparado do trabalho indígena nas Américas coloniais portuguesa e espanhola revela que:",
        [
            "O trabalho compulsório indígena foi praticado apenas durante os primeiros cinco anos de presença ibérica, sendo logo abolido em benefício de contratos salariais livres.",
            "A exploração da mão de obra indígena limitou-se ao setor da navegação de cabotagem oceânica, sem qualquer interferência na produção agrária ou mineral.",
            "As autoridades metropolitanas de Lisboa e Madri concederam títulos de nobreza monárquica hereditária a todos os caciques e xamãs das tribos que aceitassem a fé cristã.",
            "A espoliação do trabalho indígena constituiu a base primordial da colonização inicial de ambos os impérios, adaptando e desvirtuando costumes nativos para alimentar a acumulação mercantil europeia.",
            "As civilizações ameríndias abdicaram voluntariamente de sua soberania territorial por considerarem os invasores europeus como divindades imortais enviadas pelos astros."
        ],
        "D",
        "- **Etapa 1:** Articular a experiência ibérica integrada: tanto na América espanhola (mita, encomienda) quanto na portuguesa (escambo, apresamento, missões), o indígena foi a base da força de trabalho inicial.\n- **Etapa 2:** Compreender a violência da adaptação colonial: os ibéricos usaram instituições existentes (mita inca, reciprocidade tupi) esvaziando seu sentido ético para transformá-las em máquinas de exploração servil.\n- **Etapa 3:** Concluir que a riqueza originária do império colonial e a fundação das sociedades americanas foram pagas com o sangue, o labor compulsório e a resistência indefectível dos povos nativos."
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
        'objeto_de_conhecimento: "As Modalidades de Exploração do Trabalho dos Povos Originários: O Escambo de Pau-Brasil e a Posterior Escravização Indígena no Brasil Colonial; As Bandeiras de Apresamento e os Conflitos entre Colonos e Jesuítas em Torno da Mão de Obra das Missões/Aldeamentos; A América Colonial Espanhola: A Apropriação e Desvirtuamento das Tradições Nativas — A Mita no Vice-Reino do Peru (Mineração Brutal de Potosí) e o Repartimiento/Cuatequil no Vice-Reino da Nova Espanha; O Sistema da Encomienda e a Tutela Espiritual Compulsória."',
        'ebook_fonte: "em-his-c16-trabalho-indigena-americas-coloniais-mita-encomienda.md"',
        'habilidades: "EM13CHS102, EM13CHS204, EM13CHS401, EM13CHS503, EM13CHS601"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — O Trabalho Indígena nas Américas Coloniais: Escravidão, Mita e Encomienda",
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
    linhas.append("- ARISTÓTELES. **A Política**. Tradução de Mário da Gama Kury. Brasília: Editora UnB, 1997.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CUNHA, Manuela Carneiro da (Org.). **História dos Índios no Brasil**. São Paulo: Companhia das Letras, 1992.")
    linhas.append("- GALEANO, Eduardo. **As Veias Abertas da América Latina**. Tradução de Sérgio Faraco. Porto Alegre: L&PM, 2010.")
    linhas.append("- LAS CASAS, Bartolomé de. **Brevíssima Relação da Destruição das Índias**. Porto Alegre: L&PM, 2001.")
    linhas.append("- MONTEIRO, John Manuel. **Negros da Terra: índios e bandeirantes nas origens de São Paulo**. São Paulo: Companhia das Letras, 1994.")
    linhas.append("- TODOROV, Tzvetan. **A Conquista da América: a questão do outro**. Tradução de Beatriz Perrone-Moisés. São Paulo: Martins Fontes, 1983.")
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
        print("Sucesso absoluto! Capítulo 16 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

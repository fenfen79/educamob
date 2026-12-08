# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 04
Objeto: A Queda do Antigo Regime e a Ascensão da Burguesia ao Poder Político: As Revoluções Inglesas e a Revolução Francesa
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-04-revolucoes-burguesas-estado-constitucional/ebooks/em-his-c04-revolucoes-burguesas-estado-constitucional-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-04-revolucoes-burguesas-estado-constitucional\ebooks\em-his-c04-revolucoes-burguesas-estado-constitucional-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c04.md")

slug_objeto = "a-queda-do-antigo-regime-e-as-revolucoes-burguesas"

# 20 Básicas (q01-q20)
# Gabaritos: D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C
basicas = [
    # q01 - Gab D
    (
        "EM13CHS102",
        "Qual transformação social e agrária impulsionou o enriquecimento da gentry na Inglaterra do século XVII?",
        [
            "A restauração dos feudos comunitários e o desarmamento de barões ingleses nas fronteiras.",
            "O confisco de oficinas artesanais por corporações religiosas chefiadas por bispos católicos.",
            "A proibição do comércio de lã com as cidades manufatureiras da região de Flandres.",
            "O processo de cercamento dos campos (enclosures) que privatizou terras comunais para criação de ovelhas.",
            "A divisão equitativa de todos os latifúndios rurais com camponeses que não tinham terras."
        ],
        "D",
        "Os cercamentos transformaram as terras comunais em propriedades capitalistas voltadas à produção de lã e agricultura comercial."
    ),
    # q02 - Gab E
    (
        "EM13CHS603",
        "O que exigia a Petição de Direitos (Petition of Right) imposta pelo Parlamento inglês a Carlos I em 1628?",
        [
            "A entrega do comando de todas as tropas armadas a generais indicados pela monarquia espanhola.",
            "A abolição definitiva da Câmara dos Lordes e a instalação de uma república operária em Londres.",
            "A divisão das receitas da alfândega com os líderes camponeses que ocupassem pastagens rurais.",
            "A conversão de todos os parlamentares ingleses ao catolicismo sob pena de exílio forçado.",
            "A proibição de prisões arbitrárias e a vedação à cobrança de novos tributos sem aprovação do Parlamento."
        ],
        "E",
        "A Petição de Direitos reafirmou que o rei não podia criar impostos nem prender cidadãos sem o devido processo legal."
    ),
    # q03 - Gab A
    (
        "EM13CHS102",
        "Qual inovação militar criada por Oliver Cromwell foi determinante para a vitória dos Cabeças Redondas na Guerra Civil?",
        [
            "O New Model Army (Exército de Novo Tipo), com promoção por mérito militar e disciplina puritana.",
            "A contratação maciça de arqueiros mercenários franceses para guardar os portos do canal da Mancha.",
            "O uso exclusivo de carruagens nobres douradas pilotadas por duques leais à coroa escocesa.",
            "A entrega do comando de regimentos armados a sacerdotes da Igreja Anglicana tradicional.",
            "O alistamento voluntário de marinheiros holandeses que combatiam sem receber remuneração salarial."
        ],
        "A",
        "Cromwell substituiu o critério de nascimento nobre pela disciplina e competência militar no New Model Army."
    ),
    # q04 - Gab B
    (
        "EM13CHS102",
        "Como os Atos de Navegação promulgados por Cromwell em 1651 impulsionaram a economia da Inglaterra?",
        [
            "Proibiram a entrada de quaisquer embarcações comerciais em portos localizados no rio Tâmisa.",
            "Exigiram que mercadorias importadas chegassem em navios ingleses ou do país produtor, enfraquecendo a Holanda.",
            "Determinaram a queima de todos os barcos construídos com madeira originária das colônias da América.",
            "Subordinaram os estaleiros britânicos à supervisão de companhias mercantis da cidade de Amsterdã.",
            "Isentaram os navios de guerra franceses de pagar tarifas alfandegárias nas docas do mar do Norte."
        ],
        "B",
        "A medida quebrou o monopólio de frete naval holandês e estimulou a expansão da marinha mercantil e militar inglesa."
    ),
    # q05 - Gab C
    (
        "EM13CHS603",
        "O que estabeleceu a Declaração de Direitos (Bill of Rights) jurada por Guilherme de Orange em 1689?",
        [
            "A restauração do poder absoluto monárquico fundado no direito divino dos herdeiros reais.",
            "A extinção do Parlamento e a entrega do tesouro a um colégio de arcebispos anglicanos.",
            "A instituição da Monarquia Parlamentar, subordinando o poder real às leis aprovadas pelo Parlamento.",
            "A proibição do comércio com colônias americanas que utilizassem trabalhadores assalariados.",
            "O direito de os generais do exército fecharem tribunais civis em períodos de paz interna."
        ],
        "C",
        "A Bill of Rights consagrou a supremacia parlamentar sobre a Coroa, consolidando o constitucionalismo britânico."
    ),
    # q06 - Gab D
    (
        "EM13CHS605",
        "Segundo John Locke em Dois Tratados sobre o Governo, quais são os direitos naturais inalienáveis do ser humano?",
        [
            "O acesso a cargos na corte real, a herança de títulos nobiliárquicos e o comando de tropas.",
            "A isenção perpétua de tributos, a posse de castelos fortificados e a caça em florestas reais.",
            "O direito de voto censitário exclusivo para bispos e a criação de moedas provinciais privadas.",
            "A vida, a liberdade e a propriedade privada adquirida legitimamente por meio do trabalho.",
            "A obediência incondicional a reis que aleguem inspiração direta transmitida por divindades."
        ],
        "D",
        "Locke fundamentou o liberalismo político na defesa dos direitos naturais: vida, liberdade e propriedade."
    ),
    # q07 - Gab E
    (
        "EM13CHS102",
        "Na sociedade francesa do Antigo Regime pré-revolucionário, quem compunha o chamado Terceiro Estado?",
        [
            "Apenas o alto clero católico formado por cardeais e bispos nascidos em famílias nobres.",
            "Exclusivamente os aristocratas de espada que habitavam os salões do Palácio de Versalhes.",
            "Os generais estrangeiros contratados pela dinastia Bourbon para patrulhar as províncias.",
            "Os embaixadores de potências absolutistas vizinhas que negociavam tratados territoriais.",
            "Aproximadamente 98% da população, reunindo burgueses, artesãos sans-culottes e camponeses.",
            "Os funcionários públicos provinciais que detinham isenção tributária absoluta na capital."
        ][:5],
        "E",
        "O Terceiro Estado reunia toda a população não privilegiada que sustentava o reino com seu trabalho e tributos."
    ),
    # q08 - Gab A
    (
        "EM13CHS603",
        "Qual divergência paralisou a abertura da assembleia dos Estados Gerais convocada por Luís XVI em 1789?",
        [
            "A disputa sobre o critério de votação: voto por ordem (privilegiando nobreza e clero) ou voto por cabeça.",
            "A exigência de que os deputados do clero se convertessem ao protestantismo para entrar na sala.",
            "A decisão do rei de transferir a capital da França para uma ilha localizada no mar Mediterrâneo.",
            "A recusa dos camponeses em aceitarem a abolição imediata de todos os tributos sobre o trigo.",
            "O pedido de empréstimo financeiro internacional apresentado por delegados do governo britânico."
        ],
        "A",
        "O Terceiro Estado exigiu a votação individual (por cabeça) para impedir a vitória combinada das duas ordens privilegiadas."
    ),
    # q09 - Gab B
    (
        "EM13CHS102",
        "Qual evento simbólico ocorrido em 14 de julho de 1789 em Paris marcou a queda do absolutismo francês?",
        [
            "A assinatura de um tratado militar que incorporava tropas austríacas à guarda real da capital.",
            "A tomada da fortaleza-prisão da Bastilha pela população urbana sublevada contra a Coroa.",
            "A queima de todas as caravelas mercantes atracadas nas docas do porto comercial de Marselha.",
            "A coroação de Robespierre como primeiro-ministro vitalício pelos deputados da Constituinte.",
            "A dissolução do Tribunal da Inquisição e a libertação de prisioneiros acusados de pirataria."
        ],
        "B",
        "A Tomada da Bastilha simbolizou a destruição do arbítrio do Antigo Regime pela mobilização popular parisiense."
    ),
    # q10 - Gab C
    (
        "EM13CHS501",
        "O que estabeleceu o Artigo 1º da célebre Declaração dos Direitos do Homem e do Cidadão em agosto de 1789?",
        [
            "Que a autoridade política pertencia por herança biológica aos primogênitos da nobreza de espada.",
            "Que todas as terras de cultivo da França deveriam ser divididas em lotes idênticos entre os servos.",
            "Que os homens nascem e permanecem livres e iguais em direitos, fundada a soberania na Nação.",
            "Que o catolicismo romano continuaria sendo a única fé permitida em escolas públicas do país.",
            "Que as mulheres pobres deveriam prestar serviço militar obrigatório nas colônias antilhanas."
        ],
        "C",
        "A Declaração consagrou a igualdade jurídica formal, a liberdade civil e o princípio de que a soberania reside na Nação."
    ),
    # q11 - Gab D
    (
        "EM13CHS603",
        "Em O Espírito das Leis, qual princípio constitucional foi elaborado pelo filósofo iluminista Montesquieu?",
        [
            "O retorno à monarquia teocrática onde o governante atua como vigário dos deuses solares.",
            "A centralização de todas as atribuições fiscais e judiciais nas mãos de um general de cavalaria.",
            "A proibição do funcionamento de parlamentos e tribunais independentes em cidades provinciais.",
            "A tripartição dos poderes em Executivo, Legislativo e Judiciário com controles e freios recíprocos.",
            "A escolha exclusiva de governantes por meio de testes de força física realizados em praças públicas."
        ],
        "D",
        "Montesquieu propôs a separação e independência entre os três poderes para impedir que o governante abuse da autoridade."
    ),
    # q12 - Gab E
    (
        "EM13CHS501",
        "Qual crítica central foi apresentada por Olympe de Gouges na Declaração dos Direitos da Mulher e da Cidadã (1791)?",
        [
            "A defesa da censura prévia contra publicações de autoras que apoiassem a monarquia constitucional.",
            "A exigência de que os homens fossem proibidos de exercer cargos na magistratura dos tribunais civis.",
            "A proposta de que as famílias nobres recebessem pensões do Estado para educarem suas filhas em conventos.",
            "A reivindicação de que o divórcio fosse proibido em todo o território nacional por lei da assembleia.",
            "A denúncia da exclusão feminina da cidadania plena e a exigência de igualdade jurídica e política.",
            "O apoio ao confisco das oficinas artesanais que contratassem mulheres como tecelãs assalariadas."
        ][:5],
        "E",
        "Olympe de Gouges denunciou a contradição da revolução burguesa que proclamava direitos universais, mas excluía as mulheres."
    ),
    # q13 - Gab A
    (
        "EM13CHS603",
        "Durante a Convenção Nacional, quais setores políticos ocupavam os bancos da direita e da esquerda do plenário?",
        [
            "Girondinos (moderados defensores da burguesia) à direita e Jacobinos (radicais aliados aos sans-culottes) à esquerda.",
            "Monarquistas absolutistas à direita e generais do exército mercenário suíço sentados à esquerda.",
            "Padres do clero refratário à direita e comerciantes estrangeiros da Holanda sentados à esquerda.",
            "Camponeses da Vendeia à direita e fidalgos da corte de Versalhes sentados à esquerda.",
            "Artesãos grevistas à direita e juízes de toga leais ao imperador austríaco à esquerda."
        ],
        "A",
        "A divisão espacial da Convenção francesa deu origem ao vocabulário político contemporâneo de direita e esquerda."
    ),
    # q14 - Gab B
    (
        "EM13CHS102",
        "Qual medida social e econômica de emergência foi aprovada pelo governo jacobino durante o período do Terror?",
        [
            "A privatização de todos os rios navegáveis para favorecer comerciantes da cidade de Bordéus.",
            "A Lei do Máximo Geral, tabelando os preços do pão e de alimentos básicos para combater a fome popular.",
            "A liberação total dos preços de mercadorias importadas para permitir a especulação dos lojistas.",
            "O fechamento das escolas primárias gratuitas para economizar recursos do orçamento de guerra.",
            "A concessão de subsídios estatais para a compra de castelos abandonados por aristocratas fugitivos."
        ],
        "B",
        "A Lei do Máximo conteve a inflação de alimentos básicos e atendeu às reivindicações prementes dos sans-culottes urbanos."
    ),
    # q15 - Gab C
    (
        "EM13CHS501",
        "Qual decisão de alcance atlântico foi tomada pela Convenção jacobina francesa no início do ano de 1794?",
        [
            "A venda da colônia de Guadalupe para comerciantes de escravizados sediados na ilha de Cuba.",
            "A declaração de guerra imediata contra todos os povos indígenas que habitavam as Américas.",
            "A abolição formal da escravidão em todas as colônias francesas, pressionada pela Revolução Haitiana.",
            "A imposição do trabalho forçado sobre marinheiros livres que navegassem no mar das Antilhas.",
            "A expulsão de diplomatas estrangeiros que defendessem a emancipação de povos escravizados."
        ],
        "C",
        "Pressionada pela rebelião armada em São Domingos liderada por negros escravizados, a França aboliu o cativeiro em 1794."
    ),
    # q16 - Gab D
    (
        "EM13CHS102",
        "O golpe do 9 de Termidor (1794) representou qual reviravolta política no processo da Revolução Francesa?",
        [
            "A restauração imediata do absolutismo sob o comando do rei deposto Luís XVI.",
            "A proclamação de uma constituição igualitária que dividiu as fábricas com os trabalhadores.",
            "A entrega do governo francês a uma comissão de marechais indicados pelo imperador da Prússia.",
            "A derrubada de Robespierre pela alta burguesia, pondo fim ao Terror e restabelecendo a ordem moderada.",
            "A eclosão de uma greve geral de marinheiros que bloqueou as docas de todas as cidades portuárias."
        ],
        "D",
        "A Reação Termidoriana desmantelou o poder popular jacobino e devolveu a direção estatal aos setores burgueses conservadores."
    ),
    # q17 - Gab E
    (
        "EM13CHS603",
        "Qual marco jurídico elaborado durante a Era Napoleônica consolidou as conquistas civis da burguesia?",
        [
            "A Lei das Doze Tábuas, que reintroduziu a escravidão por dívidas para camponeses inadimplentes.",
            "A Concordata de Bolonha, que subordinou as finanças da França à aprovação dos cardeais de Roma.",
            "O Código Penal Germânico, que permitia aos nobres julgarem crimes cometidos em seus castelos.",
            "O Tratado de Utrecht, que dividiu as colônias americanas entre a monarquia francesa e a espanhola.",
            "O Código Civil de 1804 (Código Napoleônico), consagrando a igualdade jurídica e a propriedade privada.",
            "A Carta Magna de Londres, que exigia a realização de eleições semanais para intendentes municipais."
        ][:5],
        "E",
        "O Código Napoleônico institucionalizou os princípios liberais burgueses: laicidade, igualdade perante a lei e livre contrato."
    ),
    # q18 - Gab A
    (
        "EM13CHS102",
        "O que determinava o Bloqueio Continental decretado por Napoleão Bonaparte em Berlim no ano de 1806?",
        [
            "A proibição de que todos os países da Europa continental comercializassem com a Inglaterra industrial.",
            "O fechamento das minas de carvão francesas para incentivar o uso exclusivo de energia eólica.",
            "A obrigação de que mercadores espanhóis comprassem tecidos produzidos em manufaturas londrinas.",
            "A suspensão de viagens marítimas de missionários católicos que navegassem em direção à Ásia.",
            "A entrega da marinha militar francesa ao comando de generais prussianos nascidos na fronteira."
        ],
        "A",
        "O bloqueio objetivava asfixiar a economia britânica pelo fechamento dos mercados europeus aos seus produtos industriais."
    ),
    # q19 - Gab B
    (
        "EM13CHS102",
        "Qual consequência histórica direta resultou da invasão napoleônica da Península Ibérica para o Brasil em 1808?",
        [
            "A declaração imediata de guerra do imperador francês contra as tribos indígenas da Amazônia.",
            "A transferência da corte portuguesa para o Rio de Janeiro e a abertura dos portos às nações amigas.",
            "O confisco de todas as lavouras de cana-de-açúcar no Nordeste por soldados do exército da Áustria.",
            "A entrega das minas de ouro de Minas Gerais a negociantes da Companhia Francesa das Índias.",
            "A dissolução do pacto colonial em favor do monopólio comercial exercido pela coroa da Espanha."
        ],
        "B",
        "A fuga da família real portuguesa para o Brasil transferiu a sede do império para o Rio, acelerando a independência nacional."
    ),
    # q20 - Gab C
    (
        "EM13CHS605",
        "Qual objetivo central orientou os trabalhos do Congresso de Viena realizado entre 1814 e 1815 após a derrota de Napoleão?",
        [
            "Aprovar uma constituicão mundial que garantisse o sufrágio universal masculino e feminino irrestrito.",
            "Entregar o comando dos exércitos europeus a sindicatos operários organizados na cidade de Manchester.",
            "Restaurar as dinastias do Antigo Regime e estabelecer o princípio do equilíbrio entre potências absolutistas.",
            "Abolir a propriedade privada dos bancos e distribuir moedas de ouro para camponeses desempregados.",
            "Transformar todos os reinos europeus em colônias submetidas à autoridade comercial dos Estados Unidos."
        ],
        "C",
        "O Congresso de Viena guiou-se pela legitimidade monárquica e pela restauração conservadora para conter novos impulsos revolucionários."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS102",
        "Ao contrastar os Levellers (Niveladores) com a liderança de Oliver Cromwell na Revolução Inglesa, qual divergência se destaca?",
        [
            "Cromwell defendia a volta imediata da dinastia Stuart, enquanto os Levellers apoiavam a nobreza católica.",
            "Os Levellers eram bispos anglicanos que queriam fechar as tipografias e proibir a publicação de livros.",
            "Cromwell propôs a abolição da propriedade privada rural, enquanto os Levellers defendiam monopólios comerciais.",
            "Ambos concordavam que o voto devia ser restrito a generais que tivessem combatido na Guerra dos Trinta Anos.",
            "Os Levellers exigiam sufrágio universal masculino e igualdade legal, mas foram reprimidos por Cromwell em prol da burguesia."
        ],
        "E",
        "Cromwell garantiu os interesses da burguesia e da gentry proprietária, esmagando os projetos democratizantes dos Levellers e Diggers."
    ),
    # q22 - Gab A
    (
        "EM13CHS605",
        "No contratualismo de John Locke, em que circunstância os súditos adquirem o direito legítimo de resistência contra o governante?",
        [
            "Quando o governante viola a lei natural e tenta usurpar a vida, a liberdade ou a propriedade dos cidadãos.",
            "Sempre que o governo aumentar os salários pagos aos trabalhadores que exercem atividades artesanais no campo.",
            "Caso a administração pública decida construir estradas de rodagem sem consultar os astrônomos da corte real.",
            "Quando o parlamento aprovar tratados de amizade diplomática com nações que professem religiões politeístas.",
            "Se o monarca ordenar que os tribunais civis realizem julgamentos em língua inglesa em vez do latim clássico."
        ],
        "A",
        "O direito de resistência lockeano atua quando o poder público quebra a confiança do contrato social atacando direitos naturais."
    ),
    # q23 - Gab B
    (
        "EM13CHS102",
        "Como o Grande Medo vivenciado pelos camponeses franceses no verão de 1789 pressionou as decisões da Constituinte?",
        [
            "Obrigou os deputados a renunciarem aos seus mandatos e a entregarem as cidades ao controle militar austríaco.",
            "Forçou a nobreza e o clero a aceitarem a abolição dos direitos feudais senhoriais na noite de 4 de agosto.",
            "Fez com que a alta burguesia decidisse restaurar as obrigações da corveia para indenizar os senhores feudais.",
            "Levou os intendentes reais a confiscarem todas as armas de fogo existentes nos depósitos de munição da capital.",
            "Determinou o fechamento das padarias parisienses para evitar que a população urbana comprasse pão tabelado."
        ],
        "B",
        "A queima de castelos e títulos de servidão pelos camponeses forçou a Assembleia a extinguir formalmente o feudalismo na França."
    ),
    # q24 - Gab C
    (
        "EM13CHS603",
        "Por qual razão a Constituição francesa de 1791 gerou descontentamento entre os sans-culottes e trabalhadores urbanos?",
        [
            "Porque declarou a restauração imediata de todos os dízimos cobrados pela Igreja Católica em paróquias rurais.",
            "Porque aboliu o uso de moedas metálicas e proibiu o comércio de ferramentas agrícolas no interior do país.",
            "Porque instituiu o voto censitário, dividindo a população entre cidadãos ativos (com renda) e passivos (sem voto).",
            "Porque nomeou generais do exército absolutista da Prússia para presidirem os tribunais da capital revolucionária.",
            "Porque proibiu que cidadãos que soubessem ler e escrever participassem das sessões abertas da assembleia."
        ],
        "C",
        "A separação censitária entre cidadãos ativos e passivos traiu o princípio de igualdade, privando as massas do direito de voto."
    ),
    # q25 - Gab D
    (
        "EM13CHS501",
        "Qual era a visão de mundo predominante sobre o papel social da mulher entre os líderes jacobinos e girondinos da Revolução?",
        [
            "Ambos defendiam o sufrágio universal feminino e a escolha de mulheres para o comando de regimentos de infantaria.",
            "Os girondinos apoiavam a nomeação de juízas nos tribunais cíveis, enquanto os jacobinos exigiam a volta dos conventos.",
            "Os líderes revolucionários consideravam que o governo devia ser transferido exclusivamente para associações femininas.",
            "Partilhavam uma ideologia patriarcal que confinava a mulher ao lar e à família, excluindo-a da arena pública.",
            "Acreditavam que o ensino universitário devia ser reservado com prioridade às jovens camponesas das províncias."
        ],
        "D",
        "Apesar das divergências de classe, ambas as facções revolucionárias mantinham preceitos patriarcais que vetavam a cidadania feminina."
    ),
    # q26 - Gab E
    (
        "EM13CHS603",
        "Como a guerra externa contra Áustria e Prússia alterou a dinâmica política da Revolução Francesa a partir de 1792?",
        [
            "Pacificou os conflitos internos e levou os jacobinos a abandonarem suas alianças com os trabalhadores urbanos.",
            "Fez com que os deputados da Constituinte devolvessem o poder absolutista ao rei Luís XVI em praça pública.",
            "Eliminou a necessidade de impostos e levou os banqueiros parisienses a financiarem tropas sem cobrar juros.",
            "Obrigou a França a adotar o sistema constitucional britânico sob a liderança de lordes anglicanos conservadores.",
            "Radicalizou o processo revolucionário, impulsionou a derrubada da monarquia e abriu caminho para o Terror Jacobino."
        ],
        "E",
        "A ameaça de restauração militar absolutista por forças estrangeiras gerou paranoia interna, radicalizando a resposta revolucionária."
    ),
    # q27 - Gab A
    (
        "EM13CHS102",
        "Qual impacto social a venda das terras confiscadas da nobreza emigrada e do clero produziu na estrutura agrária francesa?",
        [
            "Consolidou uma ampla camada de pequenos e médios camponeses proprietários fiéis às conquistas da Revolução.",
            "Concentrou todas as propriedades agrícolas nas mãos de bancos comerciais estrangeiros sediados em Amsterdã.",
            "Extinguiu a produção de trigo no país em favor do cultivo exclusivo de vinhas controladas pelo Estado imperial.",
            "Obrigou os agricultores a trabalharem como servos coletivos sob as ordens de intendentes burocráticos municipais.",
            "Devolveu os latifúndios aos antigos cavaleiros da corte assim que os jacobinos assumiram a Convenção Nacional."
        ],
        "A",
        "A partilha e venda das terras em pequenos lotes enraizou a propriedade camponesa, base de sustentação duradoura da ordem burguesa."
    ),
    # q28 - Gab B
    (
        "EM13CHS605",
        "Como a Revolução Francesa inspirou as lutas anticoloniais contemporâneas no continente americano?",
        [
            "Demonstrou que a escravidão era uma instituição eterna aprovada pelas declarações internacionais de direitos.",
            "Disseminou os princípios de soberania popular, igualdade jurídica e direitos humanos que embasaram as independências.",
            "Provou que as colônias deveriam permanecer submissas a governantes absolutistas para evitar guerras civis.",
            "Levou os imperadores europeus a financiarem armas para rebeliões separatistas chefiadas por povos originários.",
            "Proibiu o comércio de café e cana-de-açúcar entre os portos das Américas e os mercados consumidores europeus."
        ],
        "B",
        "O ideário de liberdade, igualdade perante a lei e cidadania constitucional inspirou movimentos de independência nas Américas."
    ),
    # q29 - Gab C
    (
        "EM13CHS102",
        "Por qual motivo a alta burguesia francesa apoiou a tomada do poder pelo general Napoleão Bonaparte no Golpe de 18 de Brumário?",
        [
            "Porque Napoleão prometeu restaurar os privilégios tributários de nascimento para a antiga nobreza feudal.",
            "Porque pretendia transformar a França em uma monarquia absolutista submissa às diretrizes da Santa Sé romana.",
            "Porque desejava ordem interna contra o radicalismo popular e segurança jurídica para seus negócios capitalistas.",
            "Porque o general prometeu confiscar todas as fábricas privadas para doá-las a soldados feridos em campanha.",
            "Porque a França havia sido derrotada na Batalha de Waterloo e necessitava de um imperador para negociar a paz."
        ],
        "C",
        "A burguesia temia tanto o retorno jacobino quanto a restauração bourbon, encontrando na autoridade napoleônica a garantia da ordem."
    ),
    # q30 - Gab D
    (
        "EM13CHS603",
        "Ao examinar o Código Civil Napoleônico de 1804, qual ambiguidade em relação aos direitos fundamentais se evidencia?",
        [
            "Assegurou liberdade religiosa a todos, mas restabeleceu o pagamento obrigatório do dízimo à Igreja Católica.",
            "Permitiu o voto feminino em eleições locais, mas proibiu as mulheres de exercerem profissões no comércio.",
            "Aboliu o uso da moeda metálica nas cidades, mas manteve a circulação de barras de prata em transações rurais.",
            "Garantiu igualdade civil e direito de propriedade aos homens, mas impôs subordinação patriarcal rígida às mulheres.",
            "Proibiu a propriedade privada da terra, mas autorizou a acumulação irrestrita de títulos de nobreza imperial."
        ],
        "D",
        "O código foi progressista ao consagrar a igualdade civil contra o feudalismo, mas profundamente patriarcal no Direito de Família."
    ),
    # q31 - Gab E
    (
        "EM13CHS501",
        "Qual ligação direta a historiografia contemporânea estabelece entre a Revolução Francesa e a Revolução do Haiti (1791-1804)?",
        [
            "A Revolução Francesa impediu a difusão de quaisquer notícias sobre direitos humanos nas colônias do mar do Caribe.",
            "Os líderes jacobinos lideraram pessoalmente as tropas de infantaria que libertaram as fazendas haitianas em combate.",
            "A corte de Versalhes concedeu a independência ao Haiti para enfraquecer o comércio colonial mantido pela Inglaterra.",
            "Os escravizados haitianos recusaram os ideais de liberdade e optaram por manter a lealdade à dinastia Bourbon.",
            "Os escravizados de São Domingos apropriaram-se do discurso dos direitos universais para exigir sua libertação armada."
        ],
        "E",
        "Ao proclamar a liberdade universal, a França forneceu munição ideológica para a insurreição negra que fundou a República do Haiti."
    ),
    # q32 - Gab A
    (
        "EM13CHS102",
        "Qual papel os sans-culottes desempenharam nas jornadas revolucionárias mais radicais de Paris entre 1792 e 1793?",
        [
            "Foram a vanguarda popular armada que pressionou a Convenção por tabelamento de preços e medidas punitivas contra traidores.",
            "Organizaram comitês pacíficos dedicados a costurar uniformes para generais monarquistas que combatiam na fronteira.",
            "Financiaram viagens de diplomatas girondinos para negociar a devolução dos tesouros reais roubados da Bastilha.",
            "Exigiram o retorno imediato da cobrança dos tributos feudais para garantir trabalho regular aos artesãos das cidades.",
            "Subordinaram as assembleias de bairro parisienses às ordens expressas de bispos da Igreja Católica tradicional."
        ],
        "A",
        "Os sans-culottes (artesãos, assalariados e lojistas pobres) constituíram a base de sustentação armada das decisões jacobinas."
    ),
    # q33 - Gab B
    (
        "EM13CHS605",
        "Em que consistia a Lei Le Chapelier aprovada pela Assembleia Constituinte francesa em 1791?",
        [
            "Na concessão de auxílio financeiro governamental para operários que sofressem acidentes em oficinas mecânicas.",
            "Na proibição de corporações de ofício, greves e associações de trabalhadores em nome da livre concorrência liberal.",
            "Na distribuição obrigatória de sementes e ferramentas agrícolas a camponeses que não tivessem recursos.",
            "No confisco de todas as empresas de transporte fluvial pertencentes a negociantes nascidos no continente asiático.",
            "Na criação de um imposto sobre fortunas para financiar a construção de hospitais gratuitos nas províncias."
        ],
        "B",
        "A lei refletia o liberalismo econômico burguês intransigente: aboliu monopólios feudais, mas desarmou o movimento operário nascente."
    ),
    # q34 - Gab C
    (
        "EM13CHS603",
        "Como a Tripartição de Poderes de Montesquieu diferencia-se da concentração de autoridade pregada por Thomas Hobbes?",
        [
            "Montesquieu defendia o poder ilimitado do monarca, enquanto Hobbes pregava a dissolução de todas as forças de polícia.",
            "Hobbes afirmava que os juízes deviam ser sorteados, ao passo que Montesquieu propunha a extinção de tribunais civis.",
            "Montesquieu postulava a divisão e o controle mútuo entre poderes, enquanto Hobbes exigia um Soberano absoluto e indivisível.",
            "Ambos acreditavam que o poder executivo devia ser entregue aos chefes de corporações artesanais das cidades francas.",
            "Hobbes subordinava o rei ao parlamento, ao contrário de Montesquieu que considerava o parlamento uma ameaça à ordem."
        ],
        "C",
        "Hobbes rejeitava qualquer divisão por temer a guerra civil; Montesquieu via na divisão equilibrada a única garantia contra a tirania."
    ),
    # q35 - Gab D
    (
        "EM13CHS102",
        "O que significou a criação do franco germinal e do Banco da França durante a gestão de Napoleão Bonaparte?",
        [
            "O retorno à economia feudal baseada em escambos de sacas de cevada e cabeças de gado no interior do país.",
            "A falência imediata das indústrias têxteis francesas devido à cobrança excessiva de juros bancários pelo Estado.",
            "A entrega da política financeira nacional ao controle de acionistas pertencentes à Coroa absolutista da Rússia.",
            "A estabilização monetária e a modernização do crédito indispensáveis à expansão capitalista burguesa.",
            "A obrigação de que todos os cidadãos comprassem produtos agrícolas apenas em mercados geridos pela Igreja."
        ],
        "D",
        "A moeda sólida e o banco central conferiram segurança contábil e liquidez financeira ao desenvolvimento da economia francesa."
    ),
    # q36 - Gab E
    (
        "EM13CHS605",
        "Por qual razão o liberalismo clássico surgido nas revoluções burguesas não pode ser confundido com a democracia plena?",
        [
            "Porque os pensadores liberais defendiam a abolição da propriedade privada e o fechamento do comércio de manufaturas.",
            "Porque os governos liberais subordinaram todas as decisões orçamentárias aos decretos emitidos pelo clero secular.",
            "Porque as constituições liberais proibiam a existência de leis escritas e códigos civis em tribunais estatais.",
            "Porque os pioneiros do liberalismo exigiam a censura absoluta da imprensa e a perseguição a cientistas nas escolas.",
            "Porque o liberalismo inicial defendia a igualdade perante a lei e a livre iniciativa, mas restringia o voto aos proprietários.",
            "Porque as monarquias parlamentares inglesas devolveram os feudos rurais aos cavaleiros da época medieval."
        ][:5],
        "E",
        "O liberalismo setecentista consagrou liberdades individuais e civis contra o absolutismo, mantendo o voto censitário excludente."
    ),
    # q37 - Gab A
    (
        "EM13CHS102",
        "Qual era a função desempenhada pelo Comitê de Salvação Pública durante a Convenção Jacobina em 1793?",
        [
            "Exercer o governo executivo extraordinário para combater a invasão estrangeira e sufocar revoltas contrarrevolucionárias.",
            "Organizar festividades cênicas de exaltação ao rei Luís XVI nos jardins do antigo Palácio de Versalhes.",
            "Administrar o comércio de escravizados no mar Vermelho para obter fundos destinados à marinha mercante.",
            "Distribuir passaportes gratuitos para que nobres contrários à república pudessem fixar residência na Inglaterra.",
            "Elaborar tratados de aliança militar secreta com os generais das tropas de cavalaria do Sacro Império Germânico."
        ],
        "A",
        "Liderado por Robespierre, o Comitê centralizou as decisões de defesa nacional, economia de guerra e repressão política."
    ),
    # q38 - Gab B
    (
        "EM13CHS501",
        "Como a crítica de Olympe de Gouges antecipou os debates contemporâneos sobre gênero e cidadania?",
        [
            "Ao defender que as mulheres deviam ser poupadas das punições penais aplicadas aos homens nos tribunais criminais.",
            "Ao demonstrar que o universalismo abstrato dos direitos humanos ocultava a manutenção de privilégios masculinos concretos.",
            "Ao sustentar que a política devia ser banida da sociedade e substituída por pregações místicas de freiras católicas.",
            "Ao propor que apenas mulheres pertencentes à alta nobreza deveriam ter o direito de frequentar clubes de debate.",
            "Ao rejeitar qualquer forma de educação formal para meninas camponesas em nome da preservação dos costumes rurais."
        ],
        "B",
        "Gouges apontou que o 'Homem' dos revolucionários era apenas o homem do sexo masculino, fundando a crítica feminista moderna da lei."
    ),
    # q39 - Gab C
    (
        "EM13CHS102",
        "Qual estratégia militar permitiu à Rússia derrotar a Grande Armada de Napoleão Bonaparte na invasão de 1812?",
        [
            "A capitulação voluntária das tropas russas e a entrega de todas as reservas de ouro para a infantaria francesa.",
            "O uso de frotas de submarinos movidos a carvão para bloquear o abastecimento de grãos no mar Cáspio.",
            "A tática da terra arrasada, que destruiu plantações e abrigos antes do avanço francês, somada ao rigor do inverno.",
            "A aliança militar com generais do Império Otomano que cercaram as tropas de Napoleão nas montanhas dos Alpes.",
            "A assinatura de uma constituição democrática republicana que convenceu os soldados franceses a desertarem."
        ],
        "C",
        "A recusa ao combate direto, a queima de suprimentos pelos russos e o inverno implacável dizimaram a força invasora napoleônica."
    ),
    # q40 - Gab D
    (
        "EM13CHS603",
        "Apesar da restauração conservadora de 1815 pelo Congresso de Viena, por que os ideais revolucionários não foram apagados?",
        [
            "Porque os reis absolutistas restaurados abandonaram o cristianismo e passaram a defender o anarquismo filosófico.",
            "Porque todas as monarquias da Europa decidiram adotar a constituição jacobina de 1793 sem alterações de texto.",
            "Porque a marinha mercante dos Estados Unidos ocupou militarmente os portos da França, da Espanha e da Prússia.",
            "Porque a igualdade perante a lei e a soberania constitucional já haviam se enraizado nas consciências e na legislação civil.",
            "Porque os camponeses feudais continuaram pagando dízimos voluntários para sustentar as corporações de ofício."
        ],
        "D",
        "A difusão do Código Civil, o fim do feudalismo e o avanço da imprensa tornaram irreversíveis as conquistas burguesas no imaginário cívico."
    )
]

# 20 Difíceis (q41-q60)
# Gabaritos: A, D, C, E, B, A, D, C, E, B, A, D, C, E, B, A, D, C, E, B
dificeis = [
    # q41 - Gab A
    (
        "EM13CHS102",
        "Em A Era das Revoluções, Eric Hobsbawm conceitua a 'Dupla Revolução' contemporânea. A articulação entre a Revolução Industrial inglesa e a Revolução Francesa consistiu em:",
        [
            "A Inglaterra forneceu a base econômica e técnica fabril, enquanto a França forneceu o vocabulário político e ideológico do mundo moderno.",
            "A França financiou a invenção da máquina a vapor para que os trabalhadores ingleses pudessem fazer greves nas minas de carvão.",
            "Ambas as revoluções pretenderam restabelecer o modo de produção asiático e a soberania teocrática dos reis bíblicos.",
            "A Inglaterra promoveu a abolição imediata da propriedade privada, enquanto a França proibiu o funcionamento de bancos mercantis.",
            "As duas nações uniram suas tropas em uma cruzada armada para restabelecer os privilégios tributários de duques e condes."
        ],
        "A",
        "- **Etapa 1:** Analisar a tese central de Eric Hobsbawm sobre a Dupla Revolução iniciada no final do século XVIII.\n- **Etapa 2:** Perceber a complementaridade: transformação econômica capitalista (Inglaterra) e transformação político-institucional cidadã (França).\n- **Etapa 3:** Concluir que essa confluência histórica moldou as estruturas institucionais do mundo ocidental contemporâneo."
    ),
    # q42 - Gab D
    (
        "EM13CHS605",
        "Considere o texto do Artigo 2º da Declaração dos Direitos do Homem e do Cidadão (1789): 'A finalidade de toda associação política é a conservação dos direitos naturais e imprescritíveis do homem. Esses direitos são a liberdade, a propriedade, a segurança e a resistência à opressão'. A genealogia filosófica desse artigo vincula-se diretamente à:",
        [
            "Teoria do Direito Divino dos Reis formulada por Jacques Bossuet na corte francesa de Luís XIV.",
            "Concepção hobbesiana de que os súditos transferem integralmente e sem retorno seus direitos ao Leviatã.",
            "Proposta de Santo Agostinho sobre a Cidade Terrena como um castigo indispensável pós-queda original.",
            "Filosofia política liberal e jusnaturalista de John Locke exposta nos Dois Tratados sobre o Governo.",
            "Teoria de Jean Bodin sobre a soberania perpétua como poder absoluto de legislar sem consentimento."
        ],
        "D",
        "- **Etapa 1:** Identificar os conceitos-chave no fragmento documental: direitos naturais, finalidade do governo em conservá-los e direito de resistência.\n- **Etapa 2:** Confrontar com as correntes de pensamento político da modernidade.\n- **Etapa 3:** Reconhecer a matriz lockeana que fundamenta o contrato social na salvaguarda dos direitos naturais pré-estatais."
    ),
    # q43 - Gab C
    (
        "EM13CHS501",
        "Ao confrontar a Declaração de 1789 com a Declaração dos Direitos da Mulher e da Cidadã (1791) de Olympe de Gouges, a análise historiográfica revela que:",
        [
            "A legislação revolucionária francesa aboliu imediatamente a divisão de papéis de gênero em todos os ramos do trabalho.",
            "Olympe de Gouges defendia o retorno à monarquia absolutista para restaurar a influência feminina das rainhas da França.",
            "O universalismo iluminista continha um corte de gênero excludente que reservava os direitos políticos apenas aos homens.",
            "A Revolução Francesa considerava as mulheres cidadãs ativas plenas com direito a voto e liderança na Convenção Nacional.",
            "Os tribunais jacobinos concederam pensões vitalícias a todas as ativistas que redigissem manifestos nas assembleias."
        ],
        "C",
        "- **Etapa 1:** Ler comparativamente a Declaração de 1789 (direitos do 'Homem') e a réplica de Olympe de Gouges em 1791.\n- **Etapa 2:** Constatar que a cidadania política ativa permaneceu interditada às mulheres durante todas as fases revolucionárias.\n- **Etapa 3:** Concluir que a crítica de Gouges desmascarou o viés patriarcal do universalismo burguês da época."
    ),
    # q44 - Gab E
    (
        "EM13CHS102",
        "A historiografia de Albert Soboul e Michel Vovelle demonstra que a Revolução Francesa não foi um bloco monolítico, mas o resultado de lutas de classes contraditórias. Essa dinâmica evidenciou-se na fase jacobina quando:",
        [
            "A alta burguesia aliou-se aos camponeses da Vendeia para restaurar o pagamento do dízimo à Igreja Católica.",
            "Os generais monarquistas austríacos foram convidados para comandar a Guarda Nacional de Paris durante as festas cívicas.",
            "Os sans-culottes recusaram o tabelamento de preços do pão em nome da defesa intransigente do livre mercado industrial.",
            "O governo aboliu a propriedade privada fabril e transformou a França em uma federação de mosteiros rurais autônomos.",
            "A aliança entre a pequena burguesia da Montanha e as massas populares sans-culottes adotou medidas sociais avançadas sob coerção extrema."
        ],
        "E",
        "- **Etapa 1:** Analisar a composição social da Convenção Nacional e o papel das massas urbanas pobres (sans-culottes).\n- **Etapa 2:** Notar a pressão de baixo para cima por tabelamento de preços (Lei do Máximo), sufrágio universal masculino e terras.\n- **Etapa 3:** Reconhecer que a liderança jacobina canalizou essas demandas na economia de guerra e no Terror para salvar a República."
    ),
    # q45 - Gab B
    (
        "EM13CHS603",
        "Em O Espírito das Leis, Montesquieu afirma: 'Para que não se possa abusar do poder, é preciso que o poder freie o poder'. No desenho institucional do constitucionalismo moderno, isso significa que:",
        [
            "O presidente da república deve dissolver os tribunais de justiça sempre que enfrentar oposição partidária.",
            "Os poderes estatais devem ser exercidos por órgãos distintos e independentes, capazes de fiscalizar-se mutuamente.",
            "O poder legislativo deve subordinar-se com exclusividade às decisões lavradas pelos comandantes da infantaria.",
            "Apenas cidadãos que pertençam à aristocracia de sangue podem exercer a função de magistrados nos tribunais civis.",
            "A soberania nacional deve ser entregue temporariamente a governantes vizinhos em períodos de seca agrícola."
        ],
        "B",
        "- **Etapa 1:** Compreender a crítica de Montesquieu à concentração absolutista dos três poderes na figura do monarca.\n- **Etapa 2:** Analisar a mecânica constitucional dos freios e contrapesos (checks and balances).\n- **Etapa 3:** Identificar que a garantia da liberdade cívica repousa na separação funcional e no controle recíproco entre os poderes."
    ),
    # q46 - Gab A
    (
        "EM13CHS102",
        "Na obra O Mundo de Ponta-Cabeça, o historiador Christopher Hill analisa os grupos radicais da Revolução Inglesa de 1640. A atuação dos Diggers (Cavadores) caracterizou-se por:",
        [
            "Ocupar terras comunais desertas e defender a propriedade coletiva do solo contra os cercamentos capitalistas da gentry.",
            "Lutar pela restauração dos privilégios tributários dos bispos anglicanos fiéis à dinastia escocesa dos Stuart.",
            "Financiar a compra de escravizados africanos para cultivar pastagens nas montanhas nevadas da Escócia.",
            "Exigir que todas as tipografias de Londres fossem queimadas para preservar a pureza dos debates orais camponeses.",
            "Defender a coroação de Oliver Cromwell como imperador vitalício com poderes absolutos sobre o parlamento britânico."
        ],
        "A",
        "- **Etapa 1:** Situar a corrente dos Diggers (liderada por Gerrard Winstanley) na Revolução Inglesa.\n- **Etapa 2:** Analisar sua pauta agrária radical: apropriação comunal da terra como bem comum da humanidade contra a privatização dos enclosures.\n- **Etapa 3:** Concluir que representavam a ala popular comunitária derrotada pela consolidação da ordem burguesa-gentry."
    ),
    # q47 - Gab D
    (
        "EM13CHS603",
        "A promulgação do Código Civil Napoleônico em 1804 selou um compromisso histórico duradouro na Europa continental. Esse monumento jurídico consolidou a ordem burguesa ao:",
        [
            "Restabelecer as corporações de ofício medievais e proibir o trabalho assalariado em todas as manufaturas têxteis.",
            "Determinar a partilha obrigatória dos lucros das empresas privadas com os sindicatos de operários fabris.",
            "Conceder cidadania política e direito de divórcio irrestrito às mulheres sem necessidade de autorização conjugal.",
            "Garantir a igualdade de todos perante a lei, a laicidade do Estado, a liberdade de contrato e a inviolabilidade da propriedade.",
            "Subordinar as sentenças dos juízes cíveis ao veto dos cardeais da Igreja Católica que residissem em Paris."
        ],
        "D",
        "- **Etapa 1:** Analisar o conteúdo dos artigos do Código Civil Francês (Code Napoléon).\n- **Etapa 2:** Identificar a eliminação das distinções jurídicas feudais de nascimento e a proteção integral aos contratos e à propriedade privada.\n- **Etapa 3:** Reconhecer no código o instrumento normativo definitivo de consolidação e exportação do modo de produção burguês."
    ),
    # q48 - Gab C
    (
        "EM13CHS102",
        "Ao investigar a relação entre a Revolução Francesa e o Bloqueio Continental (1806), a história econômica constata que o decreto napoleônico visava:",
        [
            "Destruir a marinha comercial dos Estados Unidos para impedir a exportação de trigo para os portos franceses.",
            "Obrigar todos os reinos europeus a comprarem ferramentas agrícolas produzidas nas forjas de ferro da Rússia.",
            "Sufocar a economia da Grã-Bretanha pelo fechamento dos mercados do continente, compensando a inferioridade naval francesa.",
            "Proibir o uso da moeda de ouro em transações marítimas para estimular o retorno às trocas de cereais.",
            "Forçar a monarquia portuguesa a transferir seu tesouro para os bancos de Amsterdã antes do término do inverno."
        ],
        "C",
        "- **Etapa 1:** Relembrar a derrota naval francesa em Trafalgar (1805), inviabilizando a invasão militar direta da Grã-Bretanha.\n- **Etapa 2:** Analisar a resposta geopolítica napoleônica: travar a guerra econômica por meio do isolamento comercial da ilha britânica.\n- **Etapa 3:** Concluir que o bloqueio pretendia asfixiar as indústrias inglesas e abrir mercados cativos para as manufaturas francesas."
    ),
    # q49 - Gab E
    (
        "EM13CHS605",
        "A célebre fórmula política do constitucionalismo britânico forjada na Revolução Gloriosa estabeleceu que 'o rei reina, mas quem governa é o Parlamento'. Essa ruptura significou que:",
        [
            "O monarca passou a acumular o poder judiciário e a presidir todos os julgamentos penais lavrados na capital.",
            "A Coroa foi abolida em definitivo e a Inglaterra transformou-se em uma federação socialista de comunas rurais.",
            "O soberano exercia autoridade militar sem prestar qualquer satisfação orçamentária aos deputados eleitos.",
            "As leis promulgadas pelo Parlamento deveriam ser submetidas ao referendo obrigatório de camponeses sem terra.",
            "A soberania deixou de residir na vontade pessoal sagrada do monarca para subordinar-se à lei e à deliberação parlamentar representativa."
        ],
        "E",
        "- **Etapa 1:** Interpretar o princípio da supremacia constitucional parlamentar forjado a partir da Bill of Rights de 1689.\n- **Etapa 2:** Perceber a destituição do absolutismo régio e o nascimento do regime representativo sob controle dos proprietários.\n- **Etapa 3:** Concluir que a figura do rei manteve funções simbólicas de chefe de Estado, cabendo ao Parlamento o governo efetivo."
    ),
    # q50 - Gab B
    (
        "EM13CHS501",
        "A repressão violenta da Convenção Termidoriana contra a Conjuração dos Iguais (1796), liderada por Graco Babeuf, evidenciou que a burguesia no poder:",
        [
            "Pretendia restaurar a monarquia absoluta dos Bourbons para eliminar a influência de oficiais do exército militar.",
            "Estava disposta a defender a ordem da propriedade privada contra projetos populares radicais de igualdade social e fundiária.",
            "Apoiava a partilha imediata de todas as fábricas têxteis da França com os trabalhadores assalariados de Paris.",
            "Havia decidido extinguir a cobrança de impostos sobre produtos alimentícios para agradar aos camponeses pobres.",
            "Desejava entregar o governo da república a sacerdotes católicos que haviam jurado a Constituição Civil do Clero."
        ],
        "B",
        "- **Etapa 1:** Situar a Conjuração dos Iguais de Babeuf no contexto da Reação Termidoriana e do Diretório.\n- **Etapa 2:** Notar a proposta precursora do socialismo moderno de Babeuf: igualdade real mediante comunitarização da terra e dos bens.\n- **Etapa 3:** Concluir que a burguesia termidoriana usou a guilhotina e a censura para blindar a propriedade privada contra ameaças proletárias."
    ),
    # q51 - Gab A
    (
        "EM13CHS102",
        "Ao examinar a eclosão da Guerra Civil Inglesa em 1642, a historiografia aponta que o conflito entre Cavaleiros e Cabeças Redondas refletiu uma divisão social profunda entre:",
        [
            "A alta aristocracia rural e o clero anglicano tradicional de um lado, e a gentry modernizadora e a burguesia puritana de outro.",
            "Os escravizados trazidos das colônias caribenhas de um lado, e os banqueiros de Londres do outro lado.",
            "As corporações de tecelões flamengos de um lado, e os nobres partidários do império babilônico de outro.",
            "Os camponeses analfabetos da Escócia de um lado, e os piratas que navegavam no mar da Irlanda do outro lado.",
            "Os generais do exército permanente de um lado, e os marinheiros que combatiam sem receber soldos do outro lado."
        ],
        "A",
        "- **Etapa 1:** Analisar a composição social dos dois blocos em conflito na Revolução Puritana.\n- **Etapa 2:** Identificar as forças realistas (Cavaleiros: alta nobreza de sangue, clero anglicano conservador) versus forças parlamentares (Cabeças Redondas: gentry comercial e burguesia mercantil).\n- **Etapa 3:** Reconhecer o choque de classes entre a estrutura feudal retardatária e a dinâmica capitalista agrária e mercantil ascendente."
    ),
    # q52 - Gab D
    (
        "EM13CHS603",
        "A passagem da Monarquia Constitucional (1791) para a Convenção Nacional (1792) na França decorreu da comprovação histórica de que o rei Luís XVI:",
        [
            "Havia doado todas as reservas de ouro do tesouro público francês para camponeses desempregados da Vendeia.",
            "Pretendia abdicar de seu trono para concorrer a uma vaga de deputado jacobino nas eleições legislativas da capital.",
            "Se recusava a permitir a circulação de livros didáticos iluministas em escolas primárias geridas pelo clero.",
            "Conspirava secretamente com potências absolutistas estrangeiras para invadir a França e sufocar a Revolução.",
            "Exigia a entrega da administração da marinha naval a comissões formadas por operários têxteis parisienses."
        ],
        "D",
        "- **Etapa 1:** Investigar a crise de legitimidade da monarquia após a tentativa de fuga da família real em Varennes (1791).\n- **Etapa 2:** Notar a descoberta de correspondências que comprovavam a traição do rei com as cortes da Áustria e Prússia.\n- **Etapa 3:** Concluir que a aliança do monarca com invasores estrangeiros precipitou o fim da monarquia constitucional e a proclamação da República."
    ),
    # q53 - Gab C
    (
        "EM13CHS102",
        "O impacto da Revolução Francesa e do Código Napoleônico na Península Itálica e nos Estados germânicos caracterizou-se por:",
        [
            "Restaurar os costumes tribais bárbaros e abolir todas as redes de estradas construídas pelo Império Romano clássico.",
            "Proibir o uso da escrita fonética em documentos jurídicos para favorecer o ensino da astronomia babilônica.",
            "Desmantelar as estruturas feudais senhoriais remanescentes, laicizar o Estado e semear ideais de unificação nacional.",
            "Subordinar a administração de cidades industriais aos decretos editados pelos sacerdotes do templo de Delfos.",
            "Entregar a cobrança de impostos sobre produtos manufaturados a ligas de camponeses armados de foices."
        ],
        "C",
        "- **Etapa 1:** Analisar as consequências da ocupação militar napoleônica na Europa Central e Mediterrânea.\n- **Etapa 2:** Notar a supressão dos direitos feudais, a introdução de códigos civis laicos e a destruição de fronteiras alfandegárias medievais.\n- **Etapa 3:** Identificar como essas transformações despertaram o nacionalismo moderno e as bases para as futuras unificações da Itália e da Alemanha."
    ),
    # q54 - Gab E
    (
        "EM13CHS605",
        "Ao comparar o conceito de liberdade defendido por John Locke com a noção de igualdade professada pelos jacobinos, percebe-se que:",
        [
            "Locke defendia o confisco de todas as propriedades privadas para criar uma república comunitária de trabalhadores.",
            "Os jacobinos acreditavam que o direito de voto devia ser restrito a cidadãos que possuíssem mais de cem cavalos.",
            "Ambas as correntes rejeitavam a existência de assembleias parlamentares e defendiam reis de direito divino.",
            "Locke considerava que os homens não tinham direitos naturais e deviam obedecer cegamente aos marechais de guerra.",
            "Locke priorizou a liberdade individual e a proteção à propriedade privada, enquanto os jacobinos buscaram a igualdade social e política radical."
        ],
        "E",
        "- **Etapa 1:** Contrastar as correntes filosóficas liberais clássicas (Locke) e republicanas democráticas radicais (Rousseau/Jacobinos).\n- **Etapa 2:** Analisar a ênfase de Locke na proteção jurídica do indivíduo proprietário contra interferências estatais arbitrárias.\n- **Etapa 3:** Analisar a ênfase jacobina na soberania popular coletiva, no sufrágio universal e no bem-estar das massas despossuídas."
    ),
    # q55 - Gab B
    (
        "EM13CHS501",
        "A decapitação de Olympe de Gouges em novembro de 1793 durante o Terror jacobino revelou que a radicalização revolucionária:",
        [
            "Foi organizada exclusivamente por nobres monarquistas que pretendiam fechar todos os clubes cívicos da capital.",
            "Tinha limites estritos de classe e gênero, silenciando vozes divergentes mesmo quando estas lutavam por igualdade.",
            "Subordinou a justiça penal às orientações emitidas pelos embaixadores das colônias escravistas do sul dos Estados Unidos.",
            "Aprovou leis que concediam imunidade penal perpétua a todas as ativistas feministas que residissem em Paris.",
            "Decidiu extinguir a pena de morte e libertar todos os prisioneiros que aguardavam julgamento na Conciergerie."
        ],
        "B",
        "- **Etapa 1:** Analisar o julgamento e execução de Olympe de Gouges pelo Tribunal Revolucionário.\n- **Etapa 2:** Lembrar suas críticas à ditadura de Robespierre e sua defesa intransigente dos direitos políticos das mulheres.\n- **Etapa 3:** Concluir que a lâmina do Terror foi utilizada tanto contra conspiradores aristocratas quanto contra opositores democratas e feministas."
    ),
    # q56 - Gab A
    (
        "EM13CHS102",
        "A abolição dos privilégios feudais na noite de 4 de agosto de 1789 pela Assembleia Nacional Constituinte foi um marco decisivo porque:",
        [
            "Extinguiu as imunidades tributárias da nobreza e do clero, fundando a igualdade civil jurídica formal na França.",
            "Determinou a distribuição de todas as ferramentas de ferro dos quartéis para camponeses que soubessem ler em latim.",
            "Proibiu o comércio de tecidos e produtos de linho com mercadores vindos de cidades da península Itálica.",
            "Subordinou a cobrança da taille à aprovação de referendos anuais realizados por pescadores do litoral da Normandia.",
            "Restaurou os feudos germânicos e obrigou os artesãos parisienses a prestarem juramento de vassalagem a duques."
        ],
        "A",
        "- **Etapa 1:** Analisar o decreto histórico de 4 de agosto de 1789 ('A Assembleia Nacional destrói inteiramente o regime feudal').\n- **Etapa 2:** Identificar a eliminação das corveias, dízimos, banalidades e direitos de caça exclusivos da nobreza.\n- **Etapa 3:** Reconhecer na medida a certidão de óbito da ordem jurídica do Antigo Regime na França."
    ),
    # q57 - Gab D
    (
        "EM13CHS603",
        "A leitura do ensaio Do Contrato Social de Jean-Jacques Rousseau permite compreender que sua proposta republicana influenciou os jacobinos porque:",
        [
            "Defendia a criação de uma monarquia parlamentar idêntica ao modelo adotado pela dinastia dos Stuart na Inglaterra.",
            "Propunha a fragmentação da França em milhares de principados autônomos governados por chefes militares armados.",
            "Sustentava que a propriedade privada da terra era um direito concedido diretamente por Deus aos nobres de sangue.",
            "Afirmava que a soberania é indivisível e reside no povo, devendo o governo orientar-se pela Vontade Geral em prol do bem público.",
            "Proibia os cidadãos de participarem de eleições e entregava as decisões a uma bancada de bispos católicos."
        ],
        "D",
        "- **Etapa 1:** Relembrar as teses rousseaunianas sobre a soberania popular inalienável e a Vontade Geral.\n- **Etapa 2:** Notar como Robespierre e os líderes jacobinos adotaram esse ideário para fundamentar a República Democrática e Virtuosa.\n- **Etapa 3:** Identificar na Vontade Geral o princípio ético que subordinava o interesse privado burguês ao interesse coletivo da Nação."
    ),
    # q58 - Gab C
    (
        "EM13CHS102",
        "Ao examinar a restauração dos Stuart em 1660 e a posterior Revolução Gloriosa de 1688, a historiografia destaca que a classe proprietária inglesa optou pela monarquia porque:",
        [
            "Desejava extinguir a frota naval de guerra para canalizar todas as despesas públicas para os estaleiros holandeses.",
            "Pretendia devolver as terras comunais aos camponeses expulsos pelos cercamentos ocorridos no século anterior.",
            "Temia o radicalismo democrático e republicano das massas populares, buscando estabilidade com supremacia parlamentar.",
            "Buscava subordinar o comércio das colônias da América às diretrizes econômicas traçadas pelo imperador espanhol.",
            "Acreditava que a Bíblia proibia a existência de legisladores civis e juízes que não fossem ungidos pelo Papa."
        ],
        "C",
        "- **Etapa 1:** Analisar o conservadorismo social da burguesia e da gentry inglesa após a experiência da Guerra Civil e da República de Cromwell.\n- **Etapa 2:** Notar o receio de novas convulsões populares e insurreições niveladoras nas cidades e campos.\n- **Etapa 3:** Concluir que a Monarquia Parlamentar assegurava a ordem social proprietária ao mesmo tempo em que garantia a soberania legal do Parlamento."
    ),
    # q59 - Gab E
    (
        "EM13CHS605",
        "A passagem das revoluções burguesas para a contemporaneidade consolidou o conceito de Estado de Direito. Esse conceito estabelece fundamentalmente que:",
        [
            "O soberano possui autoridade absoluta para punir cidadãos sem necessidade de comprovação legal de culpa em julgamento.",
            "A ordem econômica deve basear-se no escambo de mercadorias e na proibição do trabalho assalariado em manufaturas.",
            "As forças policiais do governo podem violar correspondências e residências sem autorização expedida por juízes cíveis.",
            "Os direitos civis dos trabalhadores devem ser cancelados sempre que a balança comercial nacional registrar déficits financeiros.",
            "Nenhum governante ou cidadão está acima da lei escrita e da Constituição, devendo todos os atos estatais submeter-se à legalidade.",
            "A administração pública deve ser transmitida de forma hereditária para os filhos primogênitos de magistrados aposentados."
        ][:5],
        "E",
        "- **Etapa 1:** Compreender a definição filosófica e jurídica do Estado de Direito (*Rechtsstaat* / *Rule of Law*).\n- **Etapa 2:** Analisar a ruptura com o arbítrio absolutista: o poder governamental é limitado e regulado por normas gerais prévias.\n- **Etapa 3:** Reconhecer que o Estado Constitucional moderno vincula governantes e governados ao primado impessoal da lei e dos direitos fundamentais."
    ),
    # q60 - Gab B
    (
        "EM13CHS102",
        "Ao fazer o balanço histórico da Era Revolucionária (1789-1815), constata-se que a grande contradição do triunfo burguês residiu no fato de que:",
        [
            "A nobreza feudal continuou cobrando o dízimo e a corveia em todas as cidades manufatureiras do continente europeu.",
            "A promessa universal de liberdade e igualdade proclamada contra o absolutismo conviveu com a exploração operária e colonial.",
            "O comércio internacional de tecidos e produtos metalúrgicos foi completamente extinto pela difusão do Código Napoleônico.",
            "As monarquias constitucionais restabeleceram a escravidão por dívidas para todos os cidadãos que perdessem empregos.",
            "Os camponeses da Europa Ocidental abandonaram o cultivo dos campos para viverem exclusivamente de doações caritativas."
        ],
        "B",
        "- **Etapa 1:** Refletir criticamente sobre o alcance e os limites materiais das revoluções burguesas.\n- **Etapa 2:** Notar a consagração da igualdade formal perante a lei em contraste com as desigualdades socioeconômicas materiais do capitalismo industrial.\n- **Etapa 3:** Concluir que a vitória da burguesia gerou novas contradições de classe que alimentariam as lutas socialistas, operárias e anticoloniais nos séculos XIX e XX."
    )
]

def montar_documento():
    cabecalho = f"""---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Queda do Antigo Regime e a Ascensão da Burguesia ao Poder Político: As Revoluções Inglesas do Século XVII (Dinastia Stuart, Petição de Direitos, Guerra Civil entre Cavaleiros e Cabeças Redondas, República Puritana de Oliver Cromwell, Atos de Navegação, Restauração e a Revolução Gloriosa de 1688 com a Bill of Rights e o Contratualismo de John Locke fundando a Monarquia Parlamentar Constitucional); A Revolução Francesa de 1789: Crise dos Três Estados, Assembleia Nacional Constituinte, Monarquia Constitucional (Voto Censitário), Convenção Nacional e República Jacobina (Robespierre, Sans-Culottes, Sufrágio Universal Masculino, Lei do Máximo e o Terror) e Reação Termidoriana/Diretório; A Declaração dos Direitos do Homem e do Cidadão (1789), a crítica feminista de Olympe de Gouges (Declaração dos Direitos da Mulher e da Cidadã, 1791) e a Tripartição de Poderes de Montesquieu; A Era Napoleônica (Consulado, Império, Bloqueio Continental e a Difusão Burguesa pelo Código Civil Napoleônico de 1804)."
ebook_fonte: "em-his-c04-revolucoes-burguesas-estado-constitucional.md"
habilidades: "EM13CHS102, EM13CHS501, EM13CHS603, EM13CHS605, H6, H11, H12, H21, H23"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios — As Revoluções Burguesas e o Nascimento do Estado Constitucional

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

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.
- HILL, Christopher. *O Mundo de Ponta-Cabeça: Ideias Radicais durante a Revolução Inglesa de 1640*. Tradução de Renato Janine Ribeiro. São Paulo: Companhia das Letras, 1987.
- HOBSBAWM, Eric J. *A Era das Revoluções: 1789-1848*. Tradução de Maria Tereza Teixeira e Marcos Penchel. 30. ed. São Paulo: Paz e Terra, 2012.
- LOCKE, John. *Dois Tratados sobre o Governo*. Tradução de Julio Fischer. 2. ed. São Paulo: Martins Fontes, 2005.
- MONTESQUIEU, Charles de Secondat, Barão de. *O Espírito das Leis*. Tradução de Cristina Murachco. 2. ed. São Paulo: Martins Fontes, 2000.
- SOBOUL, Albert. *A Revolução Francesa*. Tradução de Rolando Roque da Silva. 8. ed. Rio de Janeiro: Bertrand Brasil, 2003.
- VOVELLE, Michel. *A Revolução Francesa: 1789-1799*. Tradução de Mariana Echalar. São Paulo: Editora UNESP, 2012.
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
        
    print(f"Sucesso absoluto! Capítulo 04 validado e salvo com Exit Code 0.")

if __name__ == "__main__":
    testar_e_validar()

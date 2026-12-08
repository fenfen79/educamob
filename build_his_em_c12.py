# -*- coding: utf-8 -*-
"""
Script de construção e validação da lista de exercícios:
Capítulo 12 - Democracia, Cidadania e a Crise de Representatividade Política no Século XXI
História - Ensino Médio - Volume Único - Eixo I: Poder, Estado, Regimes Políticos e Cidadania
60 Questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Gabaritos: 12 A, 12 B, 12 C, 12 D, 12 E (Streak max 1)
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-12-democracia-instituicoes-crise-representacao-seculo-xxi/ebooks/em-his-c12-democracia-instituicoes-crise-representacao-seculo-xxi-exercicios.md
"""

import os
import sys
import subprocess
from collections import Counter

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-12-democracia-instituicoes-crise-representacao-seculo-xxi\ebooks\em-his-c12-democracia-instituicoes-crise-representacao-seculo-xxi-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c12.md")

slug_objeto = "democracia-cidadania-e-crise-de-representatividade-seculo-xxi"

# 20 Básicas (q01-q20)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
basicas = [
    # q01 - Gab E
    (
        "EM13CHS603",
        "O movimento dos 'Caras-Pintadas', que reuniu milhares de jovens e estudantes secundaristas nas ruas em 1992, teve como desfecho histórico:",
        [
            "A revogação imediata da Constituição Cidadã e a instalação de uma nova ditadura militar de oficiais generais.",
            "A declaração de guerra naval do Brasil contra nações credoras da dívida externa na Europa Ocidental.",
            "A proibição definitiva de agremiações e diretórios estudantis em universidades federais e estaduais.",
            "O confisco compulsório de todas as cadernetas de poupança bancária dos moradores das periferias urbanas.",
            "A abertura do processo de impeachment e a subsequente renúncia do presidente Fernando Collor de Mello sob denúncias de corrupção."
        ],
        "E",
        "A pressão popular dos Caras-Pintadas e a CPI do PC Farias levaram à condenação política de Collor, coroando o primeiro impeachment da Nova República."
    ),
    # q02 - Gab A
    (
        "EM13CHS101",
        "Implementado em 1994 pela equipe econômica do governo Itamar Franco, sob a coordenação de Fernando Henrique Cardoso, o Plano Real alcançou sucesso ao:",
        [
            "Adotar a Unidade Real de Valor (URV) como transição para uma nova moeda estável, quebrando a memória inflacionária sem congelamentos forçados.",
            "Decretar a moratória total e o cancelamento do pagamento de salários a todos os servidores públicos dos municípios brasileiros.",
            "Fixar a cotação da moeda nacional em paridade com o ouro guardado nos cofres do Banco de Compensações Internacionais.",
            "Impor o racionamento físico de alimentos e o fechamento por tempo indeterminado de todos os postos de combustíveis do país.",
            "Determinar que todas as transações comerciais no comércio varejista fossem efetuadas obrigatoriamente em moeda estrangeira."
        ],
        "A",
        "O Plano Real utilizou a engenhosa indexação prévia com a URV, estabilizando os preços e domando a hiperinflação crônica da década de 1980."
    ),
    # q03 - Gab B
    (
        "EM13CHS603",
        "A aprovação da Emenda Constitucional nº 16 em 1997, durante o primeiro mandato de Fernando Henrique Cardoso, alterou as regras eleitorais brasileiras ao:",
        [
            "Extinguir o voto secreto para cidadãos que residissem em capitais estaduais com mais de um milhão de habitantes.",
            "Permitir uma reeleição consecutiva para os ocupantes de cargos executivos (Presidente da República, Governadores e Prefeitos).",
            "Subordinar a homologação dos resultados eleitorais à autorização expressa dos comandantes das três forças armadas.",
            "Instituir a obrigatoriedade de que todos os parlamentares federais comprovassem títulos de pós-graduação acadêmica.",
            "Proibir o lançamento de candidaturas por partidos de oposição que não atingissem dez por cento dos votos na eleição anterior."
        ],
        "B",
        "A emenda da reeleição modificou profundamente a dinâmica eleitoral brasileira, viabilizando mandatos sucessivos nos poderes executivos."
    ),
    # q04 - Gab C
    (
        "EM13CHS603",
        "A vitória eleitoral de Luiz Inácio Lula da Silva na eleição presidencial de 2002 marcou a história política brasileira contemporânea porque:",
        [
            "Provocou a imediata dissolução do Congresso Nacional e a estatização das redes de telecomunicações privadas.",
            "Foi anulada por decisão monocrática de ministros militares que impediram a posse do candidato vitorioso no Palácio do Planalto.",
            "Consagrou a primeira alternância pacífica do comando do Estado para uma liderança de origem operária e trajetória de esquerda na história do país.",
            "Representou o fim do regime republicano e o início de uma experiência de monarquia constitucional parlamentarista no Sudeste.",
            "Exigiu a assinatura de um tratado diplomático de unificação aduaneira com a Federação Russa e a República Popular da China."
        ],
        "C",
        "A posse pacífica de Lula em 2003 consolidou a maturidade institucional da democracia brasileira, viabilizando a alternância de correntes ideológicas."
    ),
    # q05 - Gab D
    (
        "EM13CHS101",
        "Entre as políticas públicas distributivas de maior impacto social implementadas nos governos do Partido dos Trabalhadores (2003–2016), destacou-se:",
        [
            "A eliminação do salário mínimo nacional para baratear o custo das contratações em cooperativas de plantio de café.",
            "A cobrança de mensalidades compulsórias de todos os estudantes matriculados em colégios públicos de ensino fundamental.",
            "A entrega de todas as reservas de petróleo do pré-sal para empresas petrolíferas estatais da América Central.",
            "O Programa Bolsa Família associado à valorização real contínua do salário mínimo, retirando milhões de famílias da pobreza extrema.",
            "A concessão de isenção total de impostos para a compra de helicópteros e embarcações esportivas particulares de luxo."
        ],
        "D",
        "A combinação de transferências condicionadas de renda (Bolsa Família) e aumento do poder de compra do salário mínimo reduziu a desigualdade de renda."
    ),
    # q06 - Gab E
    (
        "EM13CHS602",
        "As manifestações de rua que tomaram dezenas de capitais brasileiras em 'Junho de 2013' tiveram início a partir de protestos contra:",
        [
            "O fechamento dos canais de televisão abertos pelo Ministério das Comunicações em Brasília.",
            "A realização de eleições gerais convocadas pelo Tribunal Superior Eleitoral para renovar o parlamento.",
            "A cobrança de pedágios para pedestres que caminhassem em calçadas de bairros residenciais periféricos.",
            "A obrigatoriedade de alistamento cívico em brigadas de defesa territorial para estudantes universitários.",
            "O aumento das tarifas de transporte público coletivo em São Paulo, evoluindo para pautas difusas contra a corrupção e os gastos com a Copa do Mundo."
        ],
        "E",
        "Iniciados pelo Movimento Passe Livre contra o aumento de vinte centavos nas passagens, os protestos ganharam dimensão multitudinária e policêntrica."
    ),
    # q07 - Gab A
    (
        "EM13CHS603",
        "O processo de impeachment que culminou no afastamento definitivo da presidente Dilma Rousseff em 2016 teve como base jurídica formal:",
        [
            "A acusação de prática de crimes de responsabilidade fiscal ('pedaladas fiscais') e edição de decretos de crédito sem autorização do Congresso.",
            "O comprovado desvio de reservas de ouro do Banco Central para contas particulares secretas em paraísos fiscais europeus.",
            "A assinatura de uma ordem militar secreta ordenando a invasão das embaixadas de nações integrantes do Mercosul.",
            "A recusa da mandatária em nomear os ministros do Supremo Tribunal Federal aprovados por sabatina no plenário do Senado.",
            "A declaração de estado de guerra unilateral contra países produtores de cobre situados ao longo da cordilheira dos Andes."
        ],
        "A",
        "O fundamento jurídico invocado residiu nas manobras fiscais e decretos suplementares, em meio a uma aguda crise política e recessão econômica."
    ),
    # q08 - Gab B
    (
        "EM13CHS603",
        "Na influente obra 'Como as Democracias Morrem', os cientistas políticos Steven Levitsky e Daniel Ziblatt argumentam que, no século XXI, as democracias:",
        [
            "São invariavelmente derrubadas por coronéis da cavalaria que tomam emissoras de rádio de surpresa em assaltos noturnos armados.",
            "Raramente sucumbem a golpes militares violentos, sendo corroídas por dentro por líderes democraticamente eleitos que enfraquecem as instituições.",
            "Desaparecem unicamente após revoluções comunistas armadas financiadas por partidos clandestinos com base operária no campo.",
            "Deixam de existir quando a taxa anual de crescimento do produto interno bruto ultrapassa a marca de quinze por cento ao ano.",
            "São extintas de modo imediato sempre que o poder judiciário decide anular tratados comerciais de cooperação internacional."
        ],
        "B",
        "Levitsky e Ziblatt mostram que a erosão democrática contemporânea ocorre de forma lenta e legalista, pelas mãos de líderes eleitos nas urnas."
    ),
    # q09 - Gab C
    (
        "EM13CHS603",
        "Segundo Levitsky e Ziblatt, as duas normas não-escritas essenciais que funcionam como os 'guardiões invisíveis' da estabilidade democrática são:",
        [
            "O sigilo bancário irrevogável dos magistrados e a imunidade penal perpétua para chefes de Estado da América do Sul.",
            "A censura prévia de publicações acadêmicas críticas e a realização de sabatinas secretas para cargos ministeriais de gabinete.",
            "A tolerância mútua (reconhecer os adversários como rivais legítimos) e a contenção institucional (não usar poderes legais até o limite extremo).",
            "A obrigatoriedade de juramento cívico diário em quartéis e a proibição da formação de bancadas de oposição no parlamento.",
            "O monopólio governamental da imprensa diária e a entrega de tribunais de contas para conselhos de auditoria militar."
        ],
        "C",
        "A tolerância mútua e a autocontenção institucional são freios informais vitais; quando abandonados, a competição política vira guerra de aniquilação."
    ),
    # q10 - Gab D
    (
        "EM13CHS504",
        "A socióloga norte-americana Shoshana Zuboff formulou o conceito de 'Capitalismo de Vigilância' para descrever uma nova ordem econômica baseada na:",
        [
            "Instalação compulsória de câmeras de vídeo em residências particulares por determinação expressa de tribunais de júri popular.",
            "Substituição de moedas correntes de circulação nacional por títulos da dívida agrária emitidos por sindicatos do meio rural.",
            "Estatização de todas as fábricas montadoras de computadores pessoais e servidores de internet por ministérios do trabalho.",
            "Extração unilateral da experiência humana como matéria-prima comportamental gratuita para processamento em produtos preditivos e monetização.",
            "Proibição do uso de aparelhos celulares móveis por cidadãos que não comprovem aprovação prévia em exames de letramento digital."
        ],
        "D",
        "Zuboff demonstra que as grandes corporações digitais capturam dados íntimos de usuários para prever e modificar seus comportamentos para fins de lucro."
    ),
    # q11 - Gab E
    (
        "EM13CHS504",
        "O fenômeno das 'bolhas de filtro' (filter bubbles) e câmaras de eco nas redes sociais digitais contemporâneas contribui para a crise democrática ao:",
        [
            "Obrigar os usuários a lerem artigos acadêmicos escritos por autores com visões ideológicas frontalmente opostas às suas crenças.",
            "Distribuir o mesmo conteúdo informativo para todos os cidadãos da federação sem qualquer tipo de personalização algorítmica.",
            "Incentivar o diálogo pacífico e a formação de consensos cívicos amplos entre eleitores de partidos políticos concorrentes.",
            "Bloquear o acesso de jovens a postagens que tratem de debates sobre economia de mercado e comércio de bens industrializados.",
            "Isolar os usuários em nichos de confirmação mútua, amplificando o extremismo, o ódio ao divergente e a polarização política afetiva."
        ],
        "E",
        "Os algoritmos privilegiam o engajamento emocional, isolando indivíduos em círculos de certezas absolutas que inviabilizam o debate público racional."
    ),
    # q12 - Gab A
    (
        "EM13CHS606",
        "Aprovado pelo Congresso Nacional brasileiro em 2014, o Marco Civil da Internet (Lei nº 12.965/2014) consolidou princípios democráticos cruciais como:",
        [
            "A neutralidade da rede, a proteção da privacidade dos dados pessoais e a garantia da liberdade de expressão dos cidadãos conectados.",
            "A obrigação de operadoras de telefonia inspecionarem o teor de todas as mensagens privadas enviadas por correio eletrônico comercial.",
            "A entrega da administração dos servidores de hospedagem de páginas na web aos comandos de polícia judiciária dos estados federados.",
            "A cobrança de tarifas telefônicas diferenciadas para cada pesquisa realizada em portais de notícias de circulação regional.",
            "O fechamento preventivo de redes sociais durante os meses em que se realizam votações no plenário da Câmara dos Deputados."
        ],
        "A",
        "O Marco Civil é uma referência internacional ao proteger a neutralidade da rede (tráfego isonômico de dados) e a privacidade dos internautas."
    ),
    # q13 - Gab B
    (
        "EM13CHS605",
        "A Lei de Acesso à Informação (LAI - Lei nº 12.527/2011) representou um salto civilizatório para a consolidação da transparência cívica no Brasil ao:",
        [
            "Determinar que apenas jornalistas com registro profissional ativo possam solicitar dados orçamentários a ministérios e prefeituras.",
            "Estabelecer a publicidade dos atos estatais como regra geral e o sigilo como exceção, assegurando a qualquer cidadão o direito a informações públicas.",
            "Proibir a divulgação dos vencimentos mensais pagos aos ocupantes de cargos de confiança nas empresas públicas da federação.",
            "Exigir que o solicitante apresente justificativa moral formal perante um tabelião antes de consultar relatórios de gastos municipais.",
            "Transformar os arquivos públicos federais em patrimônio imaterial secreto custodiado pelo Conselho de Segurança da Presidência."
        ],
        "B",
        "A LAI inverteu o princípio colonial do segredo de Estado, garantindo o direito universal de acesso a documentos e despesas da administração pública."
    ),
    # q14 - Gab C
    (
        "EM13CHS603",
        "Os ataques antidemocráticos ocorridos em Brasília em 8 de Janeiro de 2023, caracterizados pela invasão e depredação das sedes dos Três Poderes, representaram:",
        [
            "Um protesto pacífico de estudantes secundaristas em defesa do passe livre e de melhorias nos transportes coletivos metropolitanos.",
            "Uma assembleia popular constitucional convocada pelo Supremo Tribunal Federal para revisar normas da legislação trabalhista rural.",
            "Uma grave tentativa de ruptura da ordem democrática voltada a contestar o resultado eleitoral e provocar intervenção militar de Estado.",
            "Uma celebração artística de vanguarda que buscava encenar a arquitetura monumental da Praça dos Três Poderes em escala monumental.",
            "Um desfile cívico oficial planejado pelas representações diplomáticas de nações vizinhas integrantes do bloco regional do Prata."
        ],
        "C",
        "A destruição física do Congresso, Planalto e STF constituiu uma tentativa violenta de abolição do Estado Democrático de Direito pós-eleição de 2022."
    ),
    # q15 - Gab D
    (
        "EM13CHS504",
        "Na análise do filósofo contemporâneo Byung-Chul Han em sua obra 'Infocracia', o regime de informação digital ameaça a democracia porque:",
        [
            "Os livros impressos em papel deixaram de ser comercializados em livrarias de bairros centrais das grandes metrópoles.",
            "Os governos estaduais passaram a cobrar tributos alfandegários elevados sobre componentes eletrônicos importados da Ásia.",
            "Os canais de televisão aberta abandonaram a exibição de propagandas comerciais de fabricantes de artigos têxteis e de vestuário.",
            "O dilúvio de dados acelerados e desregulados substitui o discurso reflexivo e a verdade fática pelo ruído e pela distração permanente.",
            "A população recusa-se a emitir opiniões pessoais em debates sobre políticas de saúde e meio ambiente em espaços acadêmicos."
        ],
        "D",
        "Han aponta que a infocracia transforma a esfera pública em uma tempestade de estímulos contínuos, fragmentando a atenção e desfazendo o debate comum."
    ),
    # q16 - Gab E
    (
        "EM13CHS606",
        "No contexto das campanhas eleitorais contemporâneas, a Justiça Eleitoral brasileira tem ampliado resoluções e fiscalizações rigorosas com o propósito de:",
        [
            "Impedir que eleitores utilizem vestimentas com cores alusivas a agremiações desportivas em dias de votação popular.",
            "Proibir o voto de cidadãos residentes em cidades com taxa de desemprego superior à média nacional dos últimos dois anos.",
            "Determinar que os candidatos realizem debates eleitorais exclusivamente por meio de cartas manuscritas enviadas por correio regular.",
            "Subordinar a contagem de votos das urnas eletrônicas a comissões secretas formadas por adidos militares de embaixadas estrangeiras.",
            "Combater o uso de desinformação em massa, o disparo automatizado de notícias fraudulentas e o emprego não declarado de inteligência artificial enganosa."
        ],
        "E",
        "O TSE atua para coibir abusos de poder econômico digital, deepfakes e disparos em massa que manipulam a vontade popular e viciam pleitos eleitorais."
    ),
    # q17 - Gab A
    (
        "EM13CHS602",
        "Ao examinar a eclosão da Primavera Árabe e protestos globais em 2011, o sociólogo Manuel Castells destacou como traço singular dos movimentos contemporâneos:",
        [
            "O papel das redes digitais horizontais na articulação rápida da indignação popular, superando a censura estatal sem necessidade de liderança central rígida.",
            "A dependência absoluta de transmissões de rádio em ondas curtas autorizadas pelos ministérios da guerra de potências estrangeiras.",
            "O recrutamento obrigatório de manifestantes por meio de convocações publicadas em boletins sindicais de operários do setor portuário.",
            "A recusa dos participantes em utilizarem aparelhos de telefonia móvel para registrar abusos cometidos por forças de repressão policial.",
            "O comando supremo das mobilizações cívicas por generais reformados vinculados a cortes de justiça de comarcas provinciais."
        ],
        "A",
        "Castells mostra como as redes sociais criaram 'redes de indignação e esperança', permitindo auto-organização cidadã fora dos canais burocráticos tradicionais."
    ),
    # q18 - Gab B
    (
        "EM13CHS603",
        "No debate sobre a crise da representação política, cientistas sociais definem a 'polarização afetiva' como o fenômeno no qual:",
        [
            "Os eleitores escolhem seus representantes unicamente com base na comparação detalhada de tabelas orçamentárias de investimentos.",
            "A divergência política transforma-se em aversão moral e hostilidade mútua, tratando o opositor não como rival legítimo, mas como inimigo a destruir.",
            "Os governantes promovem a harmonia perfeita entre partidos concorrentes por meio de acordos de cavalheiros em cerimônias públicas.",
            "As famílias abandonam qualquer interesse por temas cívicos para dedicar-se unicamente ao cultivo de hortas comunitárias urbanas.",
            "Os deputados federais renunciam a seus vencimentos para custear bolsas de intercâmbio científico para estudantes de baixa renda."
        ],
        "B",
        "A polarização afetiva corrói a empatia cívica: a discordância de projetos programáticos é substituída pela desumanização mútua entre grupos políticos."
    ),
    # q19 - Gab C
    (
        "EM13CHS603",
        "A ascensão do neopopulismo e de líderes extremistas em democracias consolidadas (como nos Estados Unidos, Hungria e diversas nações europeias) caracteriza-se por:",
        [
            "Uma dedicação absoluta à preservação dos tratados de proteção ambiental e aos direitos das minorias étnicas e imigrantes.",
            "A renúncia voluntária do poder executivo em favor de assembleias de delegados sindicais eleitos em fábricas têxteis.",
            "Uma retórica que contrapõe o 'povo puro' contra uma 'elite corrompida', atacando instituições de freios e contrapesos e a imprensa livre.",
            "A defesa da ampliação dos poderes jurisdicionais de tribunais internacionais de julgamento de crimes contra os direitos humanos.",
            "A extinção do comércio internacional de bens de capital para adotar a autossuficiência agrária dos feudos europeus medievais."
        ],
        "C",
        "Líderes neopopulistas reivindicam representar com exclusividade o 'povo verdadeiro', minando contrapesos constitucionais em nome da vontade majoritária."
    ),
    # q20 - Gab D
    (
        "EM13CHS606",
        "A sanção da Lei nº 12.711/2012 (Lei de Cotas) representou um marco histórico na luta pela democratização do acesso ao ensino superior no Brasil ao:",
        [
            "Determinar que apenas filhos de servidores de corporações policiais tivessem prioridade no preenchimento de vagas universitárias.",
            "Exigir que todos os concluintes de cursos superiores prestassem serviço comunitário gratuito em fazendas de grandes proprietários rurais.",
            "Proibir o ingresso de alunos oriundos de escolas públicas em cursos das áreas de engenharia civil, direito e ciências médicas.",
            "Reservar no mínimo cinquenta por cento das vagas em universidades federais para estudantes de escolas públicas, com subcotas raciais e sociais.",
            "Estabelecer a cobrança de mensalidades em todas as faculdades federais de alunos cujas famílias possuíssem automóveis registrados."
        ],
        "D",
        "A Lei de Cotas transformou o perfil das universidades federais brasileiras, ampliando o acesso de estudantes negros, pardos, indígenas e de baixa renda."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
intermediarias = [
    # q21 - Gab E
    (
        "EM13CHS603",
        "O conceito de 'presidencialismo de coalizão', cunhado pelo cientista político Sérgio Abranches, expressa o dilema institucional brasileiro em que:",
        [
            "O Presidente da República governa com poderes monárquicos absolutos, podendo destituir senadores e governadores por decreto monocrático.",
            "O Poder Legislativo é dissolvido automaticamente a cada seis meses caso não aprove o orçamento federal elaborado pela chefia do Estado.",
            "As decisões de governo dependem exclusivamente de ordens emitidas pelas diretorias de corporações industriais exportadoras de café.",
            "Os partidos políticos clandestinos assumem o controle do Banco Central para administrar a taxa básica de juros de mercado.",
            "O Presidente eleito necessita costurar apoios com uma base parlamentar multipartidária fragmentada para viabilizar maiorias e governar."
        ],
        "E",
        "O sistema brasileiro combina presidencialismo forte com alta fragmentação parlamentar, exigindo concessões ministeriais para aprovar projetos de lei."
    ),
    # q22 - Gab A
    (
        "EM13CHS101",
        "A agenda de privatizações e reformas estruturais implementada no Brasil ao longo dos anos 1990, inspirada pelas diretrizes do Consenso de Washington, visava:",
        [
            "Reduzir a intervenção direta do Estado na economia, abrir mercados ao comércio exterior e atrair investimentos estrangeiros para infraestrutura.",
            "Estatizar as fazendas de soja e gado bovino para instituir fazendas coletivas geridas por conselhos operários de bairros litorâneos.",
            "Eliminar completamente o comércio de bens de consumo duráveis importados de nações pertencentes ao continente asiático.",
            "Proibir que empresas multinacionais contratassem trabalhadores com formação técnica nas cidades do Centro-Sul brasileiro.",
            "Transformar os portos marítimos em fortalezas armadas de custódia aduaneira subordinadas ao comando das capitanias navais."
        ],
        "A",
        "O receituário neoliberal do Consenso de Washington pautou privatizações na siderurgia, telefonia e mineração, buscando equilíbrio fiscal e atração de capital."
    ),
    # q23 - Gab B
    (
        "EM13CHS101",
        "A crise financeira global deflagrada em 2008 pelo colapso das hipotecas 'subprime' nos Estados Unidos teve como impacto tardio sobre a economia brasileira:",
        [
            "A extinção definitiva de todas as cooperativas agrícolas do interior paulista e o colapso dos portos fluviais do rio Tapajós.",
            "O fim do ciclo de alta das commodities mundiais e a redução das receitas externas, agravando a crise fiscal a partir de 2014.",
            "A imediata desativação de todas as plataformas de perfuração de petróleo em águas profundas na bacia de Santos.",
            "O desaparecimento das reservas cambiais do Tesouro Nacional devido a saques voluntários realizados por cidadãos em bancos de varejo.",
            "A suspensão compulsória de todos os voos comerciais de carga entre as capitais do Mercosul e da União Europeia."
        ],
        "B",
        "Embora tenha resistido inicialmente graças ao mercado interno aquecido, o Brasil sentiu a desaceleração global e o tombo das commodities anos depois."
    ),
    # q24 - Gab C
    (
        "EM13CHS603",
        "A Operação Lava Jato, deflagrada pela Polícia Federal e pelo Ministério Público Federal em 2014, adquiriu repercussão política sísmica ao:",
        [
            "Determinar o cancelamento das eleições presidenciais e entregar o Poder Executivo para uma junta de oficiais da aeronáutica.",
            "Proibir a realização de obras de infraestrutura viária e saneamento básico em municípios com menos de cem mil habitantes.",
            "Investigar e punir esquemas de corrupção entre grandes empreiteiras e a Petrobras, provocando forte abalo na classe política tradicional.",
            "Confiscar a produção agrícola de latifúndios monocultores para distribuí-la gratuitamente em praças públicas de capitais litorâneas.",
            "Exigir que todas as empresas privadas do setor financeiro fossem fiscalizadas unicamente por delegados sindicais bancários."
        ],
        "C",
        "A operação revelou esquemas bilionários de corrupção, mas também gerou intensos debates sobre ativismo judicial, garantismo e impactos institucionais."
    ),
    # q25 - Gab D
    (
        "EM13CHS603",
        "O mecanismo de distribuição de verbas parlamentares conhecido como 'Orçamento Secreto' (emendas de relator - RP9), ampliado entre 2020 e 2022, evidenciou:",
        [
            "O fortalecimento da transparência pública com prestação de contas diária e detalhada em plataformas digitais abertas de controle social.",
            "A perda total de poderes dos presidentes da Câmara e do Senado na condução de matérias orçamentárias de interesse nacional.",
            "A obrigatoriedade de que todos os recursos públicos fossem aplicados unicamente na conservação de parques florestais na Amazônia.",
            "A hipertrofia do poder legislativo sobre a execução orçamentária, transferindo bilhões sem critérios técnicos claros de transparência e equidade.",
            "A doação compulsória das emendas orçamentárias de deputados a hospitais de campanha da Organização Mundial da Saúde."
        ],
        "D",
        "As emendas de relator fragmentaram a gestão dos investimentos públicos, esvaziando a capacidade de planejamento do Executivo e reduzindo o controle social."
    ),
    # q26 - Gab E
    (
        "EM13CHS602",
        "Na sociologia contemporânea de Zygmunt Bauman, a metáfora da 'Modernidade Líquida' explica o desencanto com a representação política democrática porque:",
        [
            "As construções civis das capitais litorâneas foram erguidas com materiais que se desgastam facilmente com a umidade oceânica.",
            "Os partidos políticos tornaram-se organizações secretas armadas que recusam a filiação de cidadãos desprovidos de bens imóveis.",
            "A produção agrícola mundial foi transferida para embarcações industriais que navegam permanentemente em águas internacionais.",
            "Os sindicatos operários assumiram o monopólio da gestão de transportes aéreos e redes de energia hidrelétrica da federação.",
            "Os laços sociais, ideológicos e institucionais tornaram-se fluidos e precários, dificultando a construção de projetos coletivos duradouros."
        ],
        "E",
        "Bauman mostra como a privatização da vida e a desintegração de identidades comunitárias estáveis geram angústia e enfraquecem a ação política organizada."
    ),
    # q27 - Gab A
    (
        "EM13CHS602",
        "Ao estudar os movimentos de indignação popular e manifestações urbanas do século XXI, o teórico Manuel Castells aponta que as redes sociais proporcionaram:",
        [
            "Uma comunicação horizontal autônoma e descentralizada, na qual a indignação cívica supera o medo e ocupa o espaço urbano sem mediação de líderes formais.",
            "A centralização autoritária de todas as ordens de marcha em emissoras públicas controladas pelo Ministério da Educação de capitais do Sudeste.",
            "A exigência de que qualquer cidadão interessado em participar de protestos estivesse previamente filiado a um partido político de base fabril.",
            "A cobrança de tarifas bancárias para envio de mensagens digitais de convocação de protestos por meio de despachos em cartórios civis.",
            "A proibição do uso de fotografias e vídeos em protestos para garantir o anonimato de comandantes das corporações militares da guarda."
        ],
        "A",
        "Castells destaca que o espaço público hoje se forma na confluência do espaço cibernético com o espaço urbano, inaugurando novas formas de protesto."
    ),
    # q28 - Gab B
    (
        "EM13CHS504",
        "A transição do modelo informativo tradicional (jornais impressos e telejornais abertos) para o ecossistema das redes digitais provocou uma crise democrática ao:",
        [
            "Garantir a verificação imediata e universal de todos os dados publicados antes de sua divulgação nas linhas do tempo de usuários conectados.",
            "Fragilizar a sustentabilidade financeira do jornalismo profissional investigativo e impulsionar a disseminação viral de conteúdos sensacionalistas.",
            "Subordinar as postagens de redes sociais à revisão prévia de conselhos de professores doutores em linguística de universidades estaduais.",
            "Obrigar todos os leitores de páginas eletrônicas a assinarem contratos de custódia documental em cartórios de registros de títulos da capital.",
            "Eliminar completamente o interesse da sociedade civil por eleições municipais, estaduais e presidenciais no território nacional."
        ],
        "B",
        "O colapso da receita publicitária da imprensa tradicional reduziu redações investigativas, abrindo espaço para desinformação não checada nas plataformas."
    ),
    # q29 - Gab C
    (
        "EM13CHS603",
        "O fenômeno da 'judicialização da política', intensificado no Brasil após 1988, refere-se à tendência na qual:",
        [
            "Os generais do Exército assumem as atribuições de juízes de varas cíveis para acelerar a tramitação de litígios tributários estaduais.",
            "O Congresso Nacional transfere a redação de todas as leis ordinárias e complementares para advogados de câmaras de comércio estrangeiras.",
            "Grandes controvérsias políticas, morais e socioeconômicas não resolvidas no parlamento são transferidas para deliberação do Poder Judiciário (em especial o STF).",
            "Os magistrados de tribunais federais perdem a garantia da vitaliciedade e passam a ser eleitos pelo voto direto da população a cada dois anos.",
            "As ações judiciais sobre disputas trabalhistas rurais são decididas por comitês de bairro formados por líderes comunitários locais."
        ],
        "C",
        "A ampliação do rol de legitimados para acionar o STF e a omissão do Congresso levaram a corte a arbitrar temas centrais da sociedade brasileira."
    ),
    # q30 - Gab D
    (
        "EM13CHS504",
        "A utilização de dados pessoais e algoritmos de segmentação comportamental em pleitos eleitorais (como no caso da Cambridge Analytica em 2016) demonstrou que:",
        [
            "As propagandas políticas em redes sociais tornaram-se incapazes de influenciar eleitores indecisos em disputas parlamentares.",
            "Os eleitores das nações democráticas passaram a exigir comprovantes impressos de todas as mensagens lidas em telefones móveis.",
            "O debate cívico foi substituído pela transmissão compulsória de boletins meteorológicos produzidos por emissoras de TV estatais.",
            "A manipulação psicológica personalizada em massa pode corroer a autodeterminação eleitoral e polarizar eleições democráticas competitivas.",
            "As legislações de proteção de dados e privacidade foram capazes de impedir qualquer tipo de publicidade comercial nas redes digitais."
        ],
        "D",
        "O escândalo da Cambridge Analytica revelou o poder de anúncios hipersegmentados em explorar medos e preconceitos para influenciar votos democraticamente."
    ),
    # q31 - Gab E
    (
        "EM13CHS603",
        "O cientista político Yascha Mounk, em 'O Povo contra a Democracia', descreve a dissociação contemporânea entre duas dimensões do regime liberal-democrático:",
        [
            "A união aduaneira pacífica de todas as nações do Prata e a restauração de tratados coloniais de navegação em rios interiores.",
            "O retorno das corporações de ofício do período moderno e a extinção de assembleias legislativas distritais no interior.",
            "A concessão de títulos de nobreza monárquicos para parlamentares e a proibição da criação de agremiações partidárias regionais.",
            "A substituição de julgamentos por júri popular por sentenças lavradas por conselhos de oficiais de cavalaria da reserva remunerada.",
            "O surgimento da 'democracia iliberal' (eleições sem direitos individuais e sem freios) versus o 'liberalismo não-democrático' (direitos protegidos por tecnocratas sem soberania popular)."
        ],
        "E",
        "Mounk alerta para a fratura entre democracia sem direitos (neopopulismo) e direitos sem voz popular (governo tecnocrático de elites isoladas)."
    ),
    # q32 - Gab A
    (
        "EM13CHS101",
        "A expansão das políticas de combate à fome e de garantia de renda mínima na primeira década dos anos 2000 gerou efeitos econômicos ao:",
        [
            "Injetar recursos diretamente na base da pirâmide social, dinamizando o comércio local e serviços em pequenos municípios e periferias urbanas.",
            "Determinar o confisco compulsório de lucros das pequenas padarias e feiras livres municipais para subsidiar viagens aéreas internacionais.",
            "Proibir a produção de produtos manufaturados por indústrias nacionais instaladas fora das capitais litorâneas.",
            "Reduzir o número de empregos formais na construção civil e no setor automobilístico em virtude de greves de operários fabris.",
            "Exigir que todos os beneficiários de auxílios governamentais realizassem compras exclusivamente em estabelecimentos comerciais estatais."
        ],
        "A",
        "O aumento do consumo das famílias de baixa renda teve efeito multiplicador na economia, estimulando o emprego e o comércio nos rincões do país."
    ),
    # q33 - Gab B
    (
        "EM13CHS603",
        "Pesquisas de opinião pública realizadas na América Latina (como os relatórios do Latinobarômetro) vêm apontando nos últimos anos um sinal de alarme traduzido por:",
        [
            "Uma exigência unânime de todos os cidadãos do continente de extinguir para sempre as eleições municipais e estaduais.",
            "Um expressivo declínio da confiança nos partidos políticos, parlamentos e tribunais, associado a uma crescente indiferença quanto ao tipo de regime político.",
            "A adesão maciça da juventude urbana a ideais absolutistas medievais com defesa de juramentos de vassalagem a príncipes imperiais.",
            "A extinção do interesse da população por problemas socioeconômicos como saúde, segurança pública e qualidade do emprego.",
            "O fechamento voluntário de todas as emissoras comunitárias de rádio e agências de jornalismo investigativo independente."
        ],
        "B",
        "O desencanto com a ineficiência do Estado e os escândalos de corrupção abriram espaço para o cinismo cívico e a atração por saídas autoritárias."
    ),
    # q34 - Gab C
    (
        "EM13CHS606",
        "No Brasil, a utilização do sistema eletrônico de votação e a realização periódica de testes públicos de segurança pela Justiça Eleitoral têm sido fundamentais para:",
        [
            "Permitir que empresas multinacionais auditem as preferências políticas de cada cidadão individualmente antes da diplomação.",
            "Assegurar a contagem manual de cédulas de papel por soldados do Exército em comarcas sertanejas isoladas da federação.",
            "Garantir a celeridade e a integridade da apuração eleitoral, rebatendo desinformações infundadas sobre fraudes nos resultados das urnas.",
            "Impedir a candidatura de cidadãos que não residam nas grandes capitais industriais do Sudeste da República.",
            "Subordinar a posse de prefeitos e governadores eleitos à aprovação de embaixadores de governos do hemisfério norte."
        ],
        "C",
        "As urnas eletrônicas (adotadas em 1996) eliminaram a secular fraude das urnas de lona no Brasil, consolidando um sistema ágil, auditável e seguro."
    ),
    # q35 - Gab D
    (
        "EM13CHS504",
        "O modelo de negócios predominante das grandes corporações de tecnologia (Big Techs), fundamentado na economia da atenção, afeta o ambiente democrático porque:",
        [
            "Incentiva exclusivamente a leitura silenciosa de obras clássicas de filosofia política grega e romana do período antigo.",
            "Bloqueia a circulação de publicidades comerciais em páginas digitais que contenham menções a debates sobre eleições públicas.",
            "Subordina o funcionamento das redes sociais a diretrizes fixadas em assembleias populares de moradores de bairros periféricos.",
            "Maximiza o tempo de retenção do usuário por meio de algoritmos que priorizam postagens provocativas, indignação moral e desinformação viral.",
            "Obriga os assinantes a realizarem doações financeiras mensais a partidos políticos legalizados pelo Tribunal Superior Eleitoral."
        ],
        "D",
        "Como a monetização depende do engajamento contínuo, conteúdos polarizantes e que provocam raiva geram mais cliques e circulação que análises ponderadas."
    ),
    # q36 - Gab E
    (
        "EM13CHS101",
        "No plano socioeconômico, as transformações do trabalho no Brasil do século XXI foram marcadas pela expansão da 'uberização' e do trabalho por aplicativos, gerando:",
        [
            "A concessão automática de estabilidade no emprego e férias anuais remuneradas de quarenta e cinco dias a todos os prestadores.",
            "A entrega da direção dos aplicativos de mobilidade urbana a cooperativas operárias organizadas por sindicatos de condutores.",
            "A proibição do uso de motocicletas e automóveis particulares para entrega de refeições em municípios do interior nordestino.",
            "O aumento dos salários mínimos reais pagos por seguradoras bancárias internacionais a motoristas de transporte individual de carga.",
            "A transferência dos riscos da atividade econômica para o próprio trabalhador, combinada com ausência de proteção social e jornadas extenuantes."
        ],
        "E",
        "A uberização mascara a subordinação sob o discurso do empreendedorismo autônomo, desidratando direitos trabalhistas e previdenciários históricos."
    ),
    # q37 - Gab A
    (
        "EM13CHS603",
        "A instrumentalização política do discurso anticorrupção como arma única de debate cívico pode fragilizar o regime democrático quando:",
        [
            "Criminaliza a atividade política em geral, deslegitima as instituições representativas e abre caminho para figuras salvacionistas autoritárias.",
            "Determina a criação de comissões permanentes de auditoria compostas por professores concursados de universidades públicas federais.",
            "Exige que todos os servidores públicos prestem contas de suas despesas diárias em painéis de transparência acessíveis na internet.",
            "Incentiva o comparecimento de cidadãos a audiências públicas orçamentárias nos plenários de câmaras de vereadores municipais.",
            "Promove a realização de concursos públicos de provas e títulos para provimento de cargos de auditores fiscais da receita nacional."
        ],
        "A",
        "A antipolítica transforma a corrupção em causa única de todos os males nacionais, desacreditando o parlamento e alimentando o clamor por governantes messiânicos."
    ),
    # q38 - Gab B
    (
        "EM13CHS606",
        "No debate sobre governança socioambiental contemporânea, a atuação de órgãos de Estado como o Ibama e o ICMBio adquiriu papel estratégico ao:",
        [
            "Autorizar a queima controlada de reservas biológicas para expansão de loteamentos urbanos residenciais em encostas florestadas.",
            "Fiscalizar o cumprimento da legislação ambiental, combater o desmatamento ilegal na Amazônia e proteger unidades de conservação.",
            "Transferir o patrimônio das terras indígenas demarcadas para empresas de comércio internacional de madeira certificada.",
            "Proibir a realização de pesquisas biológicas de campo em rios de água doce por equipes de cientistas de faculdades nacionais.",
            "Financiar a abertura de garimpos fluviais clandestinos com recursos extraídos de fundos de seguridade social de servidores civis."
        ],
        "B",
        "A preservação dos biomas e dos direitos socioambientais é elemento inseparável da cidadania contemporânea e da soberania ambiental do Brasil."
    ),
    # q39 - Gab C
    (
        "EM13CHS605",
        "A ampliação da 'cidadania digital' no século XXI transcende a mera inclusão digital técnica ao exigir dos cidadãos e das instituições:",
        [
            "A doação compulsória de computadores de mesa obsoletos para repartições de correios e telégrafos de comarcas sertanejas.",
            "O cancelamento de todas as aulas de história e sociologia na grade curricular de escolas de ensino médio da rede pública.",
            "O desenvolvimento do letramento crítico midiático para checagem de fontes, proteção contra fraudes e defesa da privacidade de dados.",
            "A renúncia voluntária do sigilo das comunicações telefônicas pessoais em favor de bancos e operadoras de cartão de crédito.",
            "A permissão para que órgãos de segurança instalem programas espiões em celulares de jornalistas sem necessidade de ordem judicial."
        ],
        "C",
        "A cidadania digital requer pensamento crítico para navegar no mar de estímulos, avaliar a confiabilidade de informações e proteger liberdades individuais."
    ),
    # q40 - Gab D
    (
        "EM13CHS603",
        "A resposta institucional dos Três Poderes da República diante dos ataques golpistas de 8 de Janeiro de 2023 evidenciou a resiliência democrática ao:",
        [
            "Conceder anistia sumária e imediata a todos os invasores e organizadores do levante antes da abertura de qualquer inquérito penal.",
            "Subordinar as decisões do Supremo Tribunal Federal à concordância formal de comandantes de brigadas blindadas do exército.",
            "Determinar o adiamento das eleições municipais subsequentes em todo o país por prazo indefinido de até duas décadas.",
            "Decretar a intervenção federal na segurança pública do Distrito Federal, prender financiadores e executores e julgar os responsáveis no STF.",
            "Transferir a sede do governo federal para uma base naval no litoral baiano para evitar contato com a sociedade civil da capital."
        ],
        "D",
        "A união dos poderes constituídos e a responsabilização judicial dos golpistas demonstraram a robustez dos freios institucionais erguidos pela Carta de 1988."
    )
]

# 20 Difíceis (q41-q60) - Resoluções em 3 etapas obrigatórias
# Gabaritos: E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS504",
        "Ao confrontar a promessa de igualdade política fundamental da democracia moderna com o poder estrutural das plataformas globais de tecnologia, analistas apontam que:",
        [
            "O livre acesso a aparelhos móveis eliminou qualquer tipo de desigualdade econômica ou de representação política entre as classes sociais.",
            "As redes sociais operam sob controle absoluto de órgãos das Nações Unidas, garantindo neutralidade ideológica perfeita e isonômica.",
            "A soberania popular foi plenamente alcançada nas nações em desenvolvimento devido à proibição legal de publicidades comerciais na internet.",
            "Os códigos-fonte dos algoritmos de busca e distribuição de notícias são elaborados por comissões de cidadãos eleitos em bairros residenciais.",
            "O controle privado dos fluxos informacionais globais por um punhado de corporações (Big Techs) cria assimetrias de poder que desafiam a soberania dos Estados nacionais."
        ],
        "E",
        "- **Etapa 1:** Compreender que a democracia pressupõe uma esfera pública aberta e isonômica na qual argumentos concorrem em condições de equilíbrio cívico.\n- **Etapa 2:** Analisar como as Big Techs operam algoritmos proprietários opacos que selecionam o que bilhões de cidadãos veem, priorizando lucros privados e engajamento emocional.\n- **Etapa 3:** Concluir que essa concentração oligopólica submete a formação da vontade democrática aos interesses de corporações multinacionais que escapam ao controle democrático dos parlamentos."
    ),
    # q42 - Gab A
    (
        "EM13CHS504",
        "Na formulação teórica de Shoshana Zuboff em 'A Era do Capitalismo de Vigilância', a inovação crucial do modelo de negócios do Vale do Silício residiu em:",
        [
            "Descobrir que o excedente comportamental dos usuários podia ser capturado, transformado em produtos de predição comportamental e vendido nos 'mercados de comportamentos futuros'.",
            "Cobrar assinaturas mensais em ouro de todos os utilizadores de caixas de correio eletrônico comercial em capitais industriais do Ocidente.",
            "Transferir a gestão de bancos de dados para bibliotecas municipais sob a custódia de arquivistas concursados de secretarias estaduais de cultura.",
            "Eliminar a publicidade comercial na internet em benefício de avisos meteorológicos e campanhas cívicas de vacinação infantil gratuita.",
            "Subordinar a publicação de páginas digitais à aprovação prévia de comissões permanentes nomeadas pelo Senado norte-americano."
        ],
        "A",
        "- **Etapa 1:** Analisar o modelo tradicional de produção (que transforma matéria-prima em bens de uso) em contraste com o modelo digital contemporâneo.\n- **Etapa 2:** Observar a descoberta fundamental da Google e do Facebook: os rastros digitais deixados por usuários (cliques, buscas, curtidas, localização) tornaram-se o principal ativo econômico.\n- **Etapa 3:** Reconhecer que a comodificação do comportamento humano permitiu lucros astronômicos ao antecipar e condicionar decisões de consumo e comportamento político."
    ),
    # q43 - Gab B
    (
        "EM13CHS603",
        "Ao examinar a derrocada da convivência democrática segundo a tese de Steven Levitsky e Daniel Ziblatt, a quebra da 'tolerância mútua' manifesta-se historicamente quando:",
        [
            "Os candidatos derrotados em pleitos presidenciais parabenizam calorosamente os vencedores em pronunciamentos na televisão aberta.",
            "Os atores políticos passam a retratar seus oponentes legítimos como inimigos da pátria, traidores da nação ou criminosos que deveriam ser encarcerados.",
            "Os juízes de primeiro grau de jurisdição decidem suspender temporariamente a tramitação de ações de indenização civil entre cidadãos comuns.",
            "Os ministros das relações exteriores assinam protocolos de livre comércio aduaneiro com nações de continentes vizinhos.",
            "Os cidadãos exercem com plenitude a liberdade de manifestação do pensamento em praças públicas sem qualquer interferência policial."
        ],
        "B",
        "- **Etapa 1:** Compreender a definição de tolerância mútua: o acordo tácito de que adversários políticos possuem o direito igual de existir, competir e governar caso vençam.\n- **Etapa 2:** Analisar episódios em que governantes passam a questionar a lealdade constitucional da oposição, chamando-os de 'traidores', 'terroristas' ou 'inimigos do povo'.\n- **Etapa 3:** Concluir que a destruição desse guardião invisível legitima o uso de instrumentos estatais para perseguir e neutralizar adversários políticos, degradando o Estado de Direito."
    ),
    # q44 - Gab C
    (
        "EM13CHS603",
        "O debate doutrinário e historiográfico sobre a natureza do instituto do 'impeachment' em regimes presidencialistas, à luz das experiências brasileiras de 1992 e 2016, revela que:",
        [
            "O procedimento é um ato estritamente burocrático de contabilidade pública que dispensa qualquer tipo de avaliação de conjuntura ou apoio de deputados.",
            "O processo é conduzido exclusivamente por magistrados togados de tribunais regionais sem qualquer participação de membros do Poder Legislativo.",
            "Trata-se de um julgamento híbrido (político-jurídico) cuja abertura e condenação dependem tanto da tipificação de crimes de responsabilidade quanto da perda de sustentação política no Congresso.",
            "A cassação de mandato presidencial pelo Senado acarreta automaticamente a extinção imediata de todos os partidos de oposição legalizados no território.",
            "O presidente impedido de suas funções tem o direito de continuar residindo no palácio de governo e vetando projetos de lei orçamentária por mais dois anos."
        ],
        "C",
        "- **Etapa 1:** Analisar o desenho constitucional do impeachment (Artigos 85 e 86 da CF/88): exige a comprovação formal de crime de responsabilidade.\n- **Etapa 2:** Observar a dimensão política: o julgamento de mérito cabe ao Senado Federal presidido pelo presidente do STF, funcionando como corte política de representantes do povo.\n- **Etapa 3:** Concluir que um presidente sem apoio popular e sem coalizão parlamentar torna-se extremamente vulnerável a processos de afastamento, evidenciando o caráter híbrido da ferramenta."
    ),
    # q45 - Gab D
    (
        "EM13CHS101",
        "A dinâmica do rentismo e a elevada parcela do orçamento público federal consumida pelo pagamento de juros e amortizações da dívida pública no Brasil contemporâneo geram tensões com a Constituição de 1988 porque:",
        [
            "Obrigam o Banco Central a emitir moedas de prata comemorativas para distribuição gratuita aos estudantes do ensino fundamental.",
            "Proíbem que bancos privados comerciais cobrem tarifas bancárias por transações efetuadas por cidadãos aposentados pelo regime geral.",
            "Determinam o cancelamento das exportações de minério de ferro e grãos para atender às necessidades alimentares do mercado consumidor doméstico.",
            "Comprimem as despesas discricionárias do Estado, impondo tetos de gastos que limitam os investimentos necessários na universalização da saúde, educação e infraestrutura.",
            "Exigem que todos os parlamentares federais doem cinquenta por cento de seus vencimentos aos cofres do Tesouro Nacional para custear a dívida mobiliária."
        ],
        "D",
        "- **Etapa 1:** Compreender a arquitetura financeira do Estado brasileiro pós-Plano Real, estruturada em torno de elevadas taxas de juros reais para contenção da inflação.\n- **Etapa 2:** Analisar o impacto orçamentário da despesa financeira, que drena centenas de bilhões de reais do fundo público para investidores e instituições financeiras.\n- **Etapa 3:** Identificar que essa restrição fiscal impõe medidas de austeridade (como a EC 95/2016) que colidem diretamente com a expansão dos direitos sociais garantidos na Carta de 1988."
    ),
    # q46 - Gab E
    (
        "EM13CHS504",
        "Ao caracterizar a 'crise da verdade' na era da infocracia, Byung-Chul Han ressalta que a proliferação das notícias falsas e da pós-verdade não decorre de mera ignorância individual, mas:",
        [
            "Da escassez de dados informativos em decorrência da censura prévia imposta por governos totalitários do Leste Europeu.",
            "Da impossibilidade material de construir cabos submarinos de fibra óptica entre os continentes americano e africano.",
            "Da recusa dos internautas em utilizarem aparelhos celulares que contenham baterias de íon de lítio de fabricação asiática.",
            "Da cobrança de tarifas aduaneiras elevadas sobre a importação de componentes gráficos utilizados na indústria gráfica de jornais diários.",
            "De uma mutação estrutural na qual a informação desvincula-se da realidade fatual, orientando-se para o estímulo emocional passageiro e a confirmação identitária no mercado da atenção."
        ],
        "E",
        "- **Etapa 1:** Estudar a diferença entre verdade fática (ancorada em evidências, pesquisa e mediação reflexiva) e a informação digital em circulação contínua.\n- **Etapa 2:** Observar a análise de Byung-Chul Han sobre a psicopolítica: a informação hoje opera como afeto que excita, gera dopamina e engajamento imediato nas redes.\n- **Etapa 3:** Concluir que a verdade perde relevância em relação à eficácia emocional da narrativa, desmantelando a base fática comum essencial à deliberação democrática."
    ),
    # q47 - Gab A
    (
        "EM13CHS603",
        "A correlação entre a desregulamentação do mercado de trabalho, a precarização das condições de vida e o crescimento de movimentos autoritários no século XXI é explicada por sociólogos pelo fato de que:",
        [
            "O desamparo social, a insegurança material e o sentimento de perda de status conduzem parcelas da população a buscar respostas simplistas, ordem autoritária e culpabilização de bodes expiatórios.",
            "Os trabalhadores com jornadas de trabalho flexíveis tendem a fundar organizações sindicais armadas em fazendas de plantio de grãos do semiárido.",
            "A ausência de estabilidade laboral obriga os cidadãos das grandes cidades a se matricularem compulsoriamente em cursos de graduação em ciências exatas.",
            "A informalidade econômica promove a redução automática dos preços internacionais de todos os combustíveis fósseis consumidos pelas indústrias.",
            "O desemprego estrutural estimula a celebração de acordos diplomáticos bilaterais entre potências militares para suprimir o comércio de ouro."
        ],
        "A",
        "- **Etapa 1:** Analisar o impacto da globalização neoliberal e da flexibilização do trabalho na classe trabalhadora e nas classes médias baixas do Ocidente.\n- **Etapa 2:** Observar como a perda de direitos, o medo da obsolescência e a dissolução de comunidades geram ressentimento contra as elites e contra grupos vulnerabilizados.\n- **Etapa 3:** Concluir que esse caldo de frustração é habilmente canalizado por discursos populistas radicais que prometem restauração de ordem e pertencimento autoritário."
    ),
    # q48 - Gab B
    (
        "EM13CHS606",
        "O Artigo 19 do Marco Civil da Internet (Lei nº 12.965/2014), que condiciona a responsabilização civil das plataformas por conteúdos de terceiros à ordem judicial prévia específica, é alvo de intenso debate jurídico contemporâneo porque:",
        [
            "Determina que qualquer mensagem publicada por cidadãos deva ser aprovada antes por um cartório distrital de registro civil.",
            "Buscou evitar a censura privada prévia pelas Big Techs, mas mostrou-se insuficiente para conter a propagação veloz de crimes em massa, golpes e discursos de ódio viralizados.",
            "Proíbe o uso de navegadores de internet em repartições públicas municipais das regiões Centro-Oeste e Norte do país.",
            "Autoriza as companhias telefônicas a cobrarem valores diferenciados por cada correio eletrônico comercial enviado a autoridades do Estado.",
            "Elimina a competência dos magistrados de primeira instância para julgar litígios relacionados à proteção da propriedade imobiliária rural."
        ],
        "B",
        "- **Etapa 1:** Compreender o objetivo original do Artigo 19 em 2014: proteger a liberdade de expressão, impedindo que provedores removessem conteúdos por mero receio de processos civis.\n- **Etapa 2:** Analisar a nova realidade das redes sociais: uso de algoritmos de recomendação ativa que lucram com a viralização instantânea de ódio e fake news antes de qualquer ordem judicial.\n- **Etapa 3:** Reconhecer o debate no STF e no Congresso sobre a necessidade de um dever de cuidado (duty of care) das plataformas em relação a conteúdos ilegais graves."
    ),
    # q49 - Gab C
    (
        "EM13CHS602",
        "A análise historiográfica das jornadas de 'Junho de 2013' no Brasil demonstra seu caráter de ponto de inflexão na Nova República na medida em que:",
        [
            "Consagrou a unidade doutrinária de todas as forças políticas em torno de um modelo de governança centralizado no Ministério dos Transportes.",
            "Resultou no fechamento imediato de todas as fábricas automobilísticas do ABC paulista por decisão unânime de assembleias de moradores.",
            "Expressou uma explosão de demandas cívicas difusas que fraturou a hegemonia governamental e abriu caminho para a emergência de novos movimentos de rua de diferentes orientações ideológicas.",
            "Restabeleceu a vigência das leis de censura prévia contra publicações de peças teatrais e espetáculos musicais em capitais litorâneas.",
            "Determinou a proibição do uso de vias públicas para a realização de manifestações políticas em todas as cidades da federação."
        ],
        "C",
        "- **Etapa 1:** Compreender as causas imediatas e profundas de Junho de 2013: tarifas de ônibus, má qualidade dos serviços públicos e indignação contra a corrupção política.\n- **Etapa 2:** Analisar a diversidade e o caráter difuso da multidão nas ruas, que reuniu desde ativistas de esquerda até bandeiras nacionalistas e pautas anticorrupção.\n- **Etapa 3:** Concluir que 2013 rompeu a apatia política tradicional, desestabilizou o pacto lulista de conciliação e serviu de laboratório para a reorganização da direita de rua no país."
    ),
    # q50 - Gab D
    (
        "EM13CHS603",
        "A atuação do Supremo Tribunal Federal por meio da instauração de inquéritos voltados a apurar a desinformação em massa e atos contra o Estado Democrático de Direito (como os Inquéritos nº 4.781 e 4.874) insere-se no debate doutrinário da:",
        [
            "Democracia passiva, na qual o Estado deve renunciar a qualquer defesa jurídica perante insurreições armadas contra as instituições constitucionais.",
            "Ditadura monárquica de conselhos notáveis, que prevê a extinção permanente do Poder Legislativo em tempos de crise orçamentária severa.",
            "Doutrina da anistia preventiva geral, que impede a abertura de inquéritos policiais contra agentes acusados de depredação de prédios federais.",
            "Democracia defensiva (ou militante), na qual as cortes constitucionais utilizam instrumentos jurídicos para proteger o regime democrático contra tentativas de destruição interna.",
            "Teoria do federalismo dual primitivo, que retira dos tribunais superiores a competência de julgar autoridades públicas com foro especial."
        ],
        "D",
        "- **Etapa 1:** Estudar a origem do conceito de 'democracia defensiva' (Karl Loewenstein no pós-Segunda Guerra): a democracia não é obrigada a tolerar os que pretendem destruí-la por dentro.\n- **Etapa 2:** Analisar as medidas cautelares adotadas pelo STF (bloqueio de contas, quebra de sigilo e ordens de remoção de conteúdos golpistas) diante da inércia de outros órgãos de controle.\n- **Etapa 3:** Concluir que, embora criticada por setores liberais pelo risco de excesso procedimental, essa postura operou como escudo institucional contra a intentona golpista de 2023."
    ),
    # q51 - Gab E
    (
        "EM13CHS602",
        "Ao refletir sobre os dilemas do poder no mundo contemporâneo em 'Em Busca da Política', Zygmunt Bauman diagnostica um divórcio estrutural entre 'Poder' e 'Política', significando que:",
        [
            "Os prefeitos municipais adquiriram o poder de assinar acordos de cooperação militar com comandantes das forças navais de outros continentes.",
            "O Poder Judiciário passou a redigir todas as resoluções que disciplinam a exploração de jazidas minerais em leitos oceânicos profundos.",
            "Os cidadãos abandonaram os centros urbanos para fundar pequenas aldeias de subsistência comunitária ao longo de serras do interior.",
            "As agremiações partidárias foram transformadas em departamentos subordinados ao Ministério da Fazenda para fins de arrecadação fiscal.",
            "O Poder emancipou-se e globalizou-se nos fluxos financeiros transnacionais desregulados, enquanto a Política permaneceu presa e impotente nas fronteiras do Estado-nação."
        ],
        "E",
        "- **Etapa 1:** Compreender a tese central de Bauman sobre a globalização: os mercados financeiros, as corporações globais e a tecnologia operam em escala planetária ('espaço de fluxos').\n- **Etapa 2:** Observar a limitação da política democrática: ela continua confinada aos limites territoriais e jurídicos dos Estados nacionais ('espaço de lugares').\n- **Etapa 3:** Concluir que os Estados perderam a capacidade de governar plenamente suas economias, gerando a sensação cidadã de que os governos eleitos nada podem mudar."
    ),
    # q52 - Gab A
    (
        "EM13CHS603",
        "A diferenciação historiográfica entre as crises democráticas do século XX e os retrocessos democráticos do século XXI (o chamado 'retrocesso democrático' ou democratic backsliding) reside no fato de que hoje:",
        [
            "A erosão institucional ocorre sem tanques nas ruas nem suspensão formal da Carta, operando por meio de leis aprovadas por parlamentos e enfraquecimento gradual de contrapesos.",
            "As Forças Armadas utilizam necessariamente batalhões de fuzileiros navais para dissolver todos os partidos políticos na primeira semana de governo.",
            "Os chefes de Estado recusam a realização de eleições populares periódicas, autoproclamando-se imperadores perpétuos com base no direito divino.",
            "As disputas eleitorais são eliminadas por completo em benefício de loterias públicas de sorteio de cidadãos para ocupar assentos no plenário do Senado.",
            "As fronteiras nacionais são desfeitas imediatamente em decorrência de tratados compulsórios assinados no âmbito da Organização dos Estados Americanos."
        ],
        "A",
        "- **Etapa 1:** Analisar o padrão clássico de quebra democrática no século XX: golpes militares explícitos (como no Brasil em 1964 e no Chile em 1973), com fechamento de parlamentos e violência aberta.\n- **Etapa 2:** Observar o padrão contemporâneo: líderes populistas eleitos com ampla votação usam o próprio ordenamento jurídico para aparelhar cortes, mudar regras eleitorais e sufocar a oposição.\n- **Etapa 3:** Identificar que esse processo gradual de desmantelamento das salvaguardas institucionais mantém uma fachada de legalidade, tornando a defesa da democracia muito mais complexa."
    ),
    # q53 - Gab B
    (
        "EM13CHS603",
        "A transformação das emendas orçamentárias parlamentares em recursos de execução obrigatória (emendas impositivas individuais, de bancada e de comissão) na última década alterou o equilíbrio entre os poderes no Brasil ao:",
        [
            "Subordinar todos os deputados federais à aprovação prévia de despesas pelo Ministério da Fazenda antes de qualquer repasse financeiro.",
            "Reduzir drasticamente a margem de manobra do Poder Executivo para articular políticas públicas integradas, transferindo o controle do orçamento para o Legislativo.",
            "Obrigar os municípios a aplicarem noventa por cento de suas receitas tributárias na construção de barragens para retenção de águas fluviais.",
            "Determinar a extinção das câmaras municipais de cidades com arrecadação própria inferior a dez por cento de suas despesas correntes de gabinete.",
            "Exigir que todos os recursos orçamentários fossem aprovados por plebiscitos populares distritais a cada três meses letivos."
        ],
        "B",
        "- **Etapa 1:** Entender a evolução legislativa das emendas impositivas (Emendas Constitucionais nº 86/2015, nº 100/2019 e seguintes): o governo perdeu o poder de contingenciar emendas parlamentares.\n- **Etapa 2:** Observar como o controle de parcelas gigantescas do orçamento de investimentos foi transferido diretamente para parlamentares e lideranças de bancadas.\n- **Etapa 3:** Concluir que essa hipertrofia parlamentar enfraqueceu a coordenação do Plano Plurianual do Executivo e transformou o presidencialismo de coalizão em um semiparlamentarismo orçamentário disfuncional."
    ),
    # q54 - Gab C
    (
        "EM13CHS606",
        "O avanço do desmatamento ilegal, das queimadas criminosas e do crime organizado na Amazônia brasileira contemporânea representa uma ameaça direta à cidadania e aos direitos humanos porque:",
        [
            "Reduz a cotação internacional das ações de mineradoras estrangeiras que operam nas praças financeiras de capitais europeias.",
            "Inviabiliza a cobrança de tributos municipais sobre o comércio de bens manufaturados em feiras de bairro de metrópoles do litoral sul.",
            "Promove a invasão violenta de terras indígenas e unidades de conservação, contaminando rios com mercúrio e ameaçando fisicamente lideranças e guardiões da floresta.",
            "Obriga as forças policiais militares a transferirem seus quartéis de infantaria para os arquipélagos litorâneos da bacia do Paraná.",
            "Determina a proibição definitiva da agricultura familiar e do cultivo de mandioca em comunidades ribeirinhas tradicionais da bacia amazônica."
        ],
        "C",
        "- **Etapa 1:** Analisar o avanço da fronteira predatória do garimpo ilegal, grilagem de terras públicas e narcotráfico transnacional na Amazônia nos últimos anos.\n- **Etapa 2:** Observar a violação contínua dos direitos originários das etnias indígenas (como no drama humanitário dos Yanomami) e o assassinato de defensores ambientais.\n- **Etapa 3:** Reconhecer que a segurança ambiental e a proteção das populações tradicionais são componentes inseparáveis da integridade do Estado Democrático de Direito."
    ),
    # q55 - Gab D
    (
        "EM13CHS504",
        "A crise epistêmica que assola as democracias contemporâneas, alimentada pelo relativismo extremo nas redes sociais e teorias da conspiração, tem como desdobramento perigoso:",
        [
            "O aumento súbito e descontrolado da produção de artigos científicos publicados em periódicos com revisão por pares acadêmicos.",
            "A renúncia coletiva de todos os cientistas das áreas biomédicas para dedicar-se unicamente ao cultivo de hortas residenciais urbanas.",
            "A adesão voluntária de todas as empresas de comunicação digital a códigos de conduta redigidos por bibliotecários de arquivos nacionais.",
            "A erosão da autoridade de instituições tradicionais de validação do conhecimento (ciência, universidades, jornalismo investigativo e cortes de justiça), dificultando o consenso sobre a própria realidade dos fatos.",
            "A imposição de testes de raciocínio lógico obrigatórios para qualquer cidadão que deseje registrar publicações em fóruns públicos virtuais."
        ],
        "D",
        "- **Etapa 1:** Compreender o conceito de crise epistêmica: o colapso dos métodos compartilhados pela sociedade para distinguir o verdadeiro do falso.\n- **Etapa 2:** Analisar como o negacionismo científico (como no combate a vacinas e nas mudanças climáticas) desqualifica especialistas e institutos oficiais em nome de opiniões individuais desinformadas.\n- **Etapa 3:** Concluir que sem uma base factual compartilhada e validada institucionalmente, o debate racional e o planejamento de políticas públicas tornam-se inviáveis."
    ),
    # q56 - Gab E
    (
        "EM13CHS605",
        "No horizonte das reformas democráticas do século XXI, a garantia de uma efetiva 'cidadania digital' exige do Estado contemporâneo:",
        [
            "A proibição do uso de correio eletrônico comercial por cidadãos com mais de cinquenta anos de idade em municípios do interior.",
            "A fiscalização compulsória de todas as conversas mantidas em aplicativos privados de mensagens instantâneas por escrivães de polícia civil.",
            "A cobrança de tarifas bancárias sobre cada página de livro escolar visualizada por estudantes em telas de computadores públicos.",
            "A transferência do domínio de servidores de internet para companhias privadas de navegação de cabotagem oceânica internacional.",
            "Políticas de inclusão digital com acesso universal à banda larga, letramento crítico da informação nas escolas e rigorosa regulação democrática das plataformas e inteligências artificiais."
        ],
        "E",
        "- **Etapa 1:** Entender que a conectividade hoje é um direito fundamental indispensável para o trabalho, educação, saúde e participação cívica.\n- **Etapa 2:** Observar a necessidade de políticas ativas contra a exclusão digital e de capacitação dos cidadãos contra a manipulação e o vazamento de dados privados.\n- **Etapa 3:** Concluir que a cidadania digital requer a submissão das grandes corporações tecnológicas ao primado da soberania popular, dos Direitos Humanos e das leis republicanas."
    ),
    # q57 - Gab A
    (
        "EM13CHS606",
        "O debate global sobre a regulação das plataformas de redes sociais e das inteligências artificiais gerativas busca conciliar dois valores fundamentais da ordem democrática:",
        [
            "A preservação da liberdade de expressão e da inovação tecnológica com a responsabilidade cívica, o combate à desinformação sistêmica e a proteção contra violações aos direitos humanos.",
            "A obrigatoriedade de que todos os usuários de redes declarem seus patrimônios imobiliários em cartórios com a proibição de uso de pseudônimos cívicos.",
            "A entrega da receita publicitária das redes exclusivamente aos cofres de prefeituras de cidades do semiárido nordestino com a extinção de tributos federais.",
            "O fechamento de todas as faculdades de ciências da computação com a obrigatoriedade de uso exclusivo de máquinas mecânicas de escrever em repartições.",
            "A censura prévia de todas as mensagens privadas enviadas por cidadãos aos seus familiares com a imposição de horários rígidos para uso da rede de internet."
        ],
        "A",
        "- **Etapa 1:** Analisar o impasse contemporâneo: a internet nasceu sob o mito da desregulamentação total, mas hoje concentra poder comunicacional sem precedentes na história.\n- **Etapa 2:** Observar iniciativas internacionais (como o Digital Services Act na União Europeia e o debate do PL das Redes Sociais no Brasil): transparência algorítmica e combate ao crime digital.\n- **Etapa 3:** Reconhecer que regular não significa censurar opiniões, mas exigir dever de diligência, transparência de modelos de negócios e proteção dos direitos fundamentais dos cidadãos."
    ),
    # q58 - Gab B
    (
        "EM13CHS603",
        "Ao comparar a crise política brasileira recente (2013–2023) com as grandes rupturas institucionais da história republicana (1930, 1937 e 1964), conclui-se que o diferencial histórico decisivo consistiu na:",
        [
            "Intervenção armada de exércitos estrangeiros que ocuparam as capitais litorâneas e dissolveram os três poderes da República.",
            "Resiliência das instituições desenhadas pela Constituição de 1988, que mantiveram o funcionamento dos poderes civis e garantiram a alternância pacífica do governo pelas urnas.",
            "Substituição imediata do texto constitucional republicano por ordenações monárquicas portuguesas do período de dom Manuel I.",
            "Proibição do funcionamento da Justiça Eleitoral e a nomeação de conselhos vitalícios de oficiais reformados da marinha de guerra.",
            "Extinção completa da liberdade de imprensa e o fechamento permanente de todas as emissoras públicas de rádio e televisão do país."
        ],
        "B",
        "- **Etapa 1:** Relembrar as crises passadas: em 1930, 1937 e 1964, crises de representação e governabilidade culminaram em golpes de Estado e regimes de exceção autoritários.\n- **Etapa 2:** Analisar a crise contemporânea (impeachment de 2016, prisão e soltura de ex-presidente, polarização extrema e intentona de 8 de janeiro de 2023).\n- **Etapa 3:** Concluir que, a despeito do estresse institucional extremo, a democracia suportou os abalos sem romper a legalidade, demonstrando a maturidade inédita da Carta de 1988."
    ),
    # q59 - Gab C
    (
        "EM13CHS603",
        "A dinâmica contemporânea da polarização política extrema no Brasil difere dos confrontos ideológicos clássicos da Guerra Fria porque:",
        [
            "Eliminou completamente as disputas sobre orçamentos públicos e investimentos em infraestrutura de transportes nas bacias fluviais.",
            "Conseguiu unir pacificamente todas as agremiações partidárias em torno de um modelo compartilhado de transição energética limpa.",
            "Articulou a disputa partidária a pautas morais, identitárias e religiosas, operando em redes sociais que fragmentam a sociedade em tribos de mútua rejeição moral.",
            "Proibiu a filiação partidária de cidadãos que possuíssem formação técnica nas áreas de engenharia florestal e ciências agrárias.",
            "Foi conduzida exclusivamente por generais da infantaria blindada em mensagens veiculadas por meio de telegramas postais expressos."
        ],
        "C",
        "- **Etapa 1:** Analisar a polarização da Guerra Fria: centrada primordialmente no debate econômico e geopolítico entre capitalismo e socialismo de Estado.\n- **Etapa 2:** Observar a polarização atual: fortemente ancorada na 'guerra cultural', religião, costumes e teorias conspiratórias impulsionadas pelo design algorítmico das redes.\n- **Etapa 3:** Concluir que a sobreposição de diferenças políticas a valores existenciais e morais profundos torna a negociação republicana muito mais árdua e inflamável."
    ),
    # q60 - Gab D
    (
        "EM13CHS603",
        "Ao projetar os desafios das democracias contemporâneas no século XXI, cientistas políticos e historiadores afirmam que a renovação da promessa democrática depende de:",
        [
            "Restringir o direito de voto unicamente aos proprietários de grandes conglomerados financeiros multinacionais sediados no exterior.",
            "Suspender as eleições diretas nas capitais estaduais para instituir a nomeação vitalícia de prefeitos por tribunais de contas provinciais.",
            "Subordinar a pesquisa científica de ponta às doutrinas teológicas formuladas por conselhos eclesiásticos do período colonial.",
            "Combinar o fortalecimento das instituições republicanas de representação e contenção com a ampliação de mecanismos de participação cívica, combate à desigualdade material e defesa da verdade factual compartilhada.",
            "Abolir o sistema federativo republicano para unificar os poderes em uma junta de generais com poderes executivos irrevogáveis."
        ],
        "D",
        "- **Etapa 1:** Compreender que a democracia não é uma conquista estática, mas um processo vivo em permanente disputa e aprimoramento histórico.\n- **Etapa 2:** Analisar que a apatia e o desencanto popular decorrem da sensação de que a igualdade política formal convive com abismais desigualdades econômicas e de influência.\n- **Etapa 3:** Concluir que a sobrevivência do pacto civilizatório exige instituições transparentes, justiça social distributiva e uma esfera pública saneada contra a mentira industrializada."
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
        'objeto_de_conhecimento: "Os Desafios das Democracias Contemporâneas no Brasil e no Mundo: A Consolidação Institucional da Nova República (Impeachments de 1992 e 2016, Estabilização Monetária com o Plano Real e Alternância de Poder); A Crise Global da Democracia Representativa: Polarização Política Extrema, Desencanto com as Instituições Tradicionais e Ascensão do Neopopulismo e de Extremismos; O Impacto dos Algoritmos e da Desinformação em Massa na Formação da Opinião Pública; Cidadania Digital e Movimentos Sociais em Rede."',
        'ebook_fonte: "em-his-c12-democracia-instituicoes-crise-representacao-seculo-xxi.md"',
        'habilidades: "EM13CHS101, EM13CHS504, EM13CHS602, EM13CHS603, EM13CHS606"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — Democracia, Cidadania e a Crise de Representatividade Política no Século XXI",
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
    linhas.append("- BAUMAN, Zygmunt. **Em Busca da Política**. Rio de Janeiro: Jorge Zahar, 1999.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CARVALHO, José Murilo de. **Cidadania no Brasil: o longo caminho**. 3. ed. Rio de Janeiro: Civilização Brasileira, 2001.")
    linhas.append("- CASTELLS, Manuel. **Redes de Indignação e Esperança: movimentos sociais na era da internet**. Rio de Janeiro: Zahar, 2013.")
    linhas.append("- HAN, Byung-Chul. **Infocracia: digitalização e a crise da democracia**. Petrópolis: Vozes, 2022.")
    linhas.append("- LEVITSKY, Steven; ZIBLATT, Daniel. **Como as Democracias Morrem**. Tradução de Renato Aguiar. Rio de Janeiro: Zahar, 2018.")
    linhas.append("- MOUNK, Yascha. **O Povo contra a Democracia: por que nossa liberdade está em perigo e como salvá-la**. São Paulo: Companhia das Letras, 2019.")
    linhas.append("- ZUBOFF, Shoshana. **A Era do Capitalismo de Vigilância: a luta por um futuro humano na nova fronteira do poder**. Rio de Janeiro: Intrínseca, 2020.")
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
        print("Sucesso absoluto! Capítulo 12 validado e salvo com Exit Code 0.")
    else:
        print(f"Falha na validação. Exit code: {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    validar_e_gerar()

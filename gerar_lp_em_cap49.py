# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 49: O Pré-Modernismo I: Euclides da Cunha, a Fratura dos Sertões, Monteiro Lobato e a Poética de Augusto dos Anjos
Objeto de Conhecimento: O Pré-Modernismo I: Euclides da Cunha, a Fratura dos Sertões, Monteiro Lobato e a Poética de Augusto dos Anjos
E-book Fonte: em-lp-c49-obj1-pre-modernismo-euclides-cunha-sertoes-augusto.md
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis com Etapas 1 e 2)
Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0
"""

import subprocess
import re
from collections import Counter

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Foco: Identificação conceitual direta, 1 passo cognitivo.
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O período histórico e literário de transição compreendido entre 1902 e 1922 na literatura brasileira é tradicionalmente denominado:",
        "alternativas": {
            "a": "Pré-Modernismo.",
            "b": "Romantismo Condoreiro.",
            "c": "Arcadismo Mineiro.",
            "d": "Modernismo de Trinta.",
            "e": "Barroco Baiano."
        },
        "gabarito": "a",
        "resolucao": "O Pré-Modernismo abrange as duas primeiras décadas do século XX (da publicação de Os Sertões e Canaã em 1902 até a Semana de Arte Moderna de 1922), caracterizado pela transição e pela denúncia da realidade brasileira."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A fratura social central que a literatura pré-modernista expôs de forma pioneira foi o contraste entre:",
        "alternativas": {
            "a": "O Brasil oficial (a Belle Époque do litoral europeizado) e o Brasil real (os sertões esquecidos e abandonados).",
            "b": "As tribos indígenas pacíficas e os colonizadores franceses da Baía de Guanabara.",
            "c": "Os cavaleiros medievais nobres e os camponeses feudais da província do Minho.",
            "d": "Os mercadores marítimos britânicos e os corsários espanhóis do Caribe.",
            "e": "Os monges dos conventos de clausura e os soldados da Guarda Suíça papal."
        },
        "gabarito": "a",
        "resolucao": "Os autores pré-modernistas romperam com a ilusão da modernidade cosmopolita da capital e revelaram as chagas do interior do país, dividido entre a fachada europeizada e a miséria do povo esquecido."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A obra-prima monumental publicada em 1902 por Euclides da Cunha retratando a Guerra de Canudos intitula-se:",
        "alternativas": {
            "a": "'Os Sertões: Campanha de Canudos'.",
            "b": "'O Cortiço'.",
            "c": "'Canaã'.",
            "d": "'Urupês'.",
            "e": "'Triste Fim de Policarpo Quaresma'."
        },
        "gabarito": "a",
        "resolucao": "Publicado em 1902, 'Os Sertões', de Euclides da Cunha, é o livro divisor de águas que inaugurou o Pré-Modernismo e transformou a interpretação da sociedade brasileira."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A arquitetura da obra 'Os Sertões' de Euclides da Cunha divide-se rigorosamente em três partes clássicas:",
        "alternativas": {
            "a": "A Terra, O Homem e A Luta.",
            "b": "O Inferno, O Purgatório e O Paraíso.",
            "c": "A Tese, A Antítese e A Síntese.",
            "d": "A Partida, A Travessia e O Retorno.",
            "e": "O Preço, A Quitação e O Resgate."
        },
        "gabarito": "a",
        "resolucao": "A estrutura tripartite de 'Os Sertões' aborda sucessivamente o meio físico e geológico ('A Terra'), a antropologia e a formação étnica do sertanejo ('O Homem') e a crônica da campanha militar ('A Luta')."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A célebre e antológica frase com que Euclides da Cunha define o sertanejo nordestino na Parte II de 'Os Sertões' é:",
        "alternativas": {
            "a": "'O sertanejo é, antes de tudo, um forte.'",
            "b": "'O sertanejo é o homem cordial e alegre.'",
            "c": "'O sertanejo é um ser passivo e desprovido de coragem.'",
            "d": "'O sertanejo é o filho mimado da civilização litorânea.'",
            "e": "'O sertanejo é o monarca absoluto dos mares do sul.'"
        },
        "gabarito": "a",
        "resolucao": "Ao descrever o habitante da caatinga na Parte II de 'Os Sertões', Euclides imortalizou a definição: 'O sertanejo é, antes de tudo, um forte', ressaltando sua capacidade sobre-humana de resistência física."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O líder espiritual e messiânico que reuniu milhares de sertanejos pobres e fundou o arraial comunitário de Canudos no sertão da Bahia foi:",
        "alternativas": {
            "a": "Antônio Conselheiro.",
            "b": "Padre Cícero.",
            "c": "Frei Caneca.",
            "d": "Lampião.",
            "e": "Bento Manuel."
        },
        "gabarito": "a",
        "resolucao": "Antônio Vicente Mendes Maciel, conhecido como Antônio Conselheiro, foi o pregador peregrino que liderou a comunidade camponesa de Belo Monte (Canudos) no sertão baiano."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Ao concluir 'Os Sertões', Euclides da Cunha define o massacre final promovido pelo Exército brasileiro contra Canudos como:",
        "alternativas": {
            "a": "Um crime de Estado hediondo praticado pela República contra o próprio povo.",
            "b": "Uma vitória patriótica gloriosa que enriqueceu a jovem República brasileira.",
            "c": "Um desfile militar ameno e pacífico festejado por todas as famílias sertanejas.",
            "d": "Um acordo diplomático celebrado com apoio de tribunais internacionais de Haia.",
            "e": "Uma celebração religiosa harmoniosa abençoada pelos arcebispos de Salvador."
        },
        "gabarito": "a",
        "resolucao": "Euclides condena severamente a destruição de Canudos, classificando a campanha das forças governamentais republicanas como 'um crime contra a civilização e contra o próprio povo desta terra'."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Na emblemática passagem final da resistência de Canudos descrita por Euclides da Cunha, a cidadela caiu após a morte de seus quatro últimos defensores:",
        "alternativas": {
            "a": "Um velho, dois homens feitos e uma criança, perante cinco mil soldados do Exército.",
            "b": "Quatro generais estrangeiros da armada que pilotavam navios couraçados.",
            "c": "Quatro bandeirantes paulistas armados de canhões e mosquetes de caça.",
            "d": "Quatro diplomatas do governo que negociavam a compra das terras da fazenda.",
            "e": "Quatro monges beneditinos que cantavam hinos em latim na porta da igreja."
        },
        "gabarito": "a",
        "resolucao": "Euclides registra com pungência trágica que Canudos resistiu até o esgotamento: os quatro últimos guerreiros expiraram em silêncio (um velho, dois homens e uma criança) diante de milhares de soldados."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O escritor paulista, fazendeiro e pioneiro editorial que publicou o livro de contos regionalistas 'Urupês' em 1918 foi:",
        "alternativas": {
            "a": "Monteiro Lobato.",
            "b": "Lima Barreto.",
            "c": "Euclides da Cunha.",
            "d": "Graça Aranha.",
            "e": "Mário de Andrade."
        },
        "gabarito": "a",
        "resolucao": "Monteiro Lobato (1882-1948) publicou em 1918 a coletânea 'Urupês', obra de grande repercussão que apresentou ao país a figura arquetípica do caboclo do Vale do Paraíba."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O personagem arquetípico criado por Monteiro Lobato para simbolizar o caboclo do interior paulista, descalço e acocorado, foi:",
        "alternativas": {
            "a": "Jeca Tatu.",
            "b": "Peri.",
            "c": "Leonardo Pataca.",
            "d": "Fabiano.",
            "e": "Policarpo Quaresma."
        },
        "gabarito": "a",
        "resolucao": "Jeca Tatu é a famosa personagem criada por Monteiro Lobato em 'Urupês' para representar o caipira empobrecido, desprovido de assistência do Estado e vítima de doenças tropicais."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Ao revisar sua concepção sobre o caipira após contato com relatórios médicos sanitaristas, Monteiro Lobato cunhou a célebre frase:",
        "alternativas": {
            "a": "'O Jeca não é assim: ele está assim!'",
            "b": "'O homem é o lobo do próprio homem.'",
            "c": "'Ao vencedor, as batatas do banquete!'",
            "d": "'Tudo vale a pena se a alma não é pequena.'",
            "e": "'Navegar é preciso, viver não é preciso.'"
        },
        "gabarito": "a",
        "resolucao": "No folheto 'Jeca Tatu: A Ressurreição' (1919), Lobato reconheceu que a apatia do sertanejo era provocada pelo abandono das endemias rurais, formulando a síntese: 'O Jeca não é assim: ele está assim!'."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Na campanha sanitarista liderada por Monteiro Lobato, a causa real da fraqueza e da indolência do Jeca Tatu foi diagnosticada como:",
        "alternativas": {
            "a": "Doenças endêmicas tratáveis, como a ancilostomíase (amarelão), a malária e a falta de saneamento.",
            "b": "Um defeito moral e biológico hereditário incurável próprio da miscigenação étnica.",
            "c": "A influência nociva de correntes literárias de vanguarda vindas da França e da Itália.",
            "d": "A ingestão excessiva de doces e frutas cristalizadas importadas da corte de Lisboa.",
            "e": "A leitura compulsória de tratados de filosofia alemã durante as noites de tempestade."
        },
        "gabarito": "a",
        "resolucao": "Lobato denunciou que o caipira sofria de verminose crônica (amarelão/ancilostomíase) transmitida pelo solo porque andava descalço, carecendo de saneamento básico e remédios."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O poeta paraibano que publicou em 1912 um livro único e monumental de poemas intitulado 'Eu' foi:",
        "alternativas": {
            "a": "Augusto dos Anjos.",
            "b": "Cruz e Sousa.",
            "c": "Olavo Bilac.",
            "d": "Raimundo Correia.",
            "e": "Alphonsus de Guimaraens."
        },
        "gabarito": "a",
        "resolucao": "Augusto dos Anjos (1884-1914) nasceu na Paraíba e publicou em 1912 'Eu', obra poética de originalidade ímpar na literatura universal, marcada pelo cientificismo e pela obsessão com a decomposição."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Devido à sua poesia focada na decomposição da matéria, nos vermes e na dor cósmica, Augusto dos Anjos foi apelidado de:",
        "alternativas": {
            "a": "O 'Poeta do Hediondo'.",
            "b": "O 'Príncipe dos Poetas'.",
            "c": "O 'Cisne Negro'.",
            "d": "O 'Boca do Inferno'.",
            "e": "O 'Poeta dos Escravos'."
        },
        "gabarito": "a",
        "resolucao": "Pela ousadia de cantar a podridão cadavérica, os micróbios e as afecções corporais sem eufemismos, a crítica da época apelidou Augusto dos Anjos de 'Poeta do Hediondo'."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Uma marca absolutamente singular da linguagem poética de Augusto dos Anjos em seus sonetos é a inclusão de:",
        "alternativas": {
            "a": "Vocábulos científicos, médicos e da química (como citoplasma, ureia, carbono, micróbios e escarro).",
            "b": "Termos exclusivos da marinha militar britânica traduzidos para o idioma latim arcaico.",
            "c": "Cantigas populares rimadas em redondilha menor com refrões folclóricos infantis.",
            "d": "Expressões jurídicas em língua francesa utilizadas em contratos de exportação de café.",
            "e": "Traduções diretas de diálogos teatrais de farsas de Gil Vicente sobre mercadores da corte."
        },
        "gabarito": "a",
        "resolucao": "Augusto dos Anjos causou escândalo na tradição lírica clássica ao introduzir termos médicos e biológicos na tessitura estrófica nobre do soneto decassílabo."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O célebre soneto de Augusto dos Anjos que encerra com o aviso 'O beijo, amigo, é a véspera do escarro, / A mão que afaga é a mesma que apedreja' intitula-se:",
        "alternativas": {
            "a": "'Versos Íntimos'.",
            "b": "'Psicologia de um Vencido'.",
            "c": "'Urupês'.",
            "d": "'Vozes da Morte'.",
            "e": "'Budismo Moderno'."
        },
        "gabarito": "a",
        "resolucao": "'Versos Íntimos' é um dos poemas mais famosos da literatura brasileira, no qual Augusto dos Anjos adverte o leitor contra a ilusão da amizade e a ingratidão humana."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Ao ser enviado para o sertão baiano em 1897, Euclides da Cunha viajou com a missão profissional de atuar como:",
        "alternativas": {
            "a": "Correspondente de guerra do jornal 'O Estado de S. Paulo'.",
            "b": "Comandante-geral da quarta divisão de artilharia pesada do Exército.",
            "c": "Médico sanitarista encarregado de aplicar vacinas contra cólera.",
            "d": "Padre missionário autorizado pelo Vaticano a pregar sermões aos jagunços.",
            "e": "Juiz de direito itinerante encarregado de julgar processos de deserção militar."
        },
        "gabarito": "a",
        "resolucao": "Euclides da Cunha foi contratado pelo jornal O Estado de S. Paulo para relatar os combates da quarta expedição contra Canudos, experiência que gerou o livro 'Os Sertões'."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Na Parte I de 'Os Sertões' ('A Terra'), o bioma da Caatinga é caracterizado por Euclides da Cunha como:",
        "alternativas": {
            "a": "Um labirinto vegetal hostil, espinhoso e acinzentado sob o sol inclemente, moldado pela seca periódica.",
            "b": "Uma floresta tropical verde e úmida povoada por pássaros cantores de plumagens coloridas.",
            "c": "Um vale bucólico e plano repleto de riachos perenes onde pastavam rebanhos europeus de ovelhas.",
            "d": "Um conjunto de montanhas cobertas por neves eternas similares aos vales dos Alpes suíços.",
            "e": "Um pomar doméstico fértil cultivado com árvores frutíferas trazidas da corte de Madri."
        },
        "gabarito": "a",
        "resolucao": "Euclides desmistifica o idílio romântico da natureza: a Caatinga é descrita com rigor geológico e botânico como uma vegetação contorcida, ressequida e espinhosa que desafia a sobrevivência humana."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Dentre os conflitos e revoltas sociais que desestabilizaram a República Velha e dialogaram com o inconformismo do Pré-Modernismo, destacam-se:",
        "alternativas": {
            "a": "A Guerra de Canudos, a Guerra do Contestado, a Revolta da Chibata e a Revolta da Vacina.",
            "b": "A Guerra dos Emboabas, a Revolta de Filipe dos Santos e a Batalha dos Guararapes.",
            "c": "A Revolução Praieira, a Sabinada, a Balaiada e a Cabanagem no século dezenove.",
            "d": "A Batalha de Itamaracá e a expulsão dos corsários franceses da Baía de Guanabara.",
            "e": "Os combates de cavalaria da Revolução Constitucionalista no ano de 1932."
        },
        "gabarito": "a",
        "resolucao": "O início do século XX testemunhou revoltas populares de grande impacto contra o autoritarismo da República oligárquica: Canudos (1897), Vacina (1904), Chibata (1910) e Contestado (1912-1916)."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Sobre a classificação do Pré-Modernismo na historiografia literária brasileira, é teoricamente correto afirmar que:",
        "alternativas": {
            "a": "Não foi uma escola literária unificada, mas um período heterogêneo de transição e denúncia sociopolítica.",
            "b": "Foi um movimento poético rígido com manifestos estéticos assinados em cafés de Paris.",
            "c": "Constituiu uma ordem monástica de escritores que defendiam o retorno à fé católica medieval.",
            "d": "Foi uma academia oficial criada pelo Senado Federal para fiscalizar a métrica dos sonetos.",
            "e": "Restringiu-se a autores que escreviam literatura infantil no interior do estado de São Paulo."
        },
        "gabarito": "a",
        "resolucao": "O Pré-Modernismo é um conceito historiográfico de transição: reúne autores com estilos diversos (o tom épico de Euclides, a sátira caipira de Lobato, o lirismo cientificista de Augusto) unidos pelo olhar crítico sobre o Brasil."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Relações de causa-efeito, comparação entre modelos e contextualização socioliterária.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Ao detalhar a aparência do sertanejo em 'Os Sertões', Euclides da Cunha constrói uma famosa antítese física observando que:",
        "alternativas": {
            "a": "A pé, ele parece um homem torto, desengonçado e fraco; contudo, a cavalo ou perante o perigo, transfigura-se em um guerreiro ágil e destemido.",
            "b": "Ele possui porte atlético de guerreiro grego no repouso, mas perde as forças assim que monta na sela de couro.",
            "c": "Sua compleição física é idêntica à dos aristocratas da corte que passavam os verões nos balneários da Europa.",
            "d": "Ele se recusa a utilizar vestimentas de couro por considerar que o couro atrai tempestades elétricas no sertão.",
            "e": "Sua bravura decorre exclusivamente da ingestão diária de vinhos franceses importados pelos comerciantes da capital."
        },
        "gabarito": "a",
        "resolucao": "Euclides descreve a antítese do sertanejo: desajeitado, curvo e apático no repouso, ele se endireita e transfigura em titã indômito ao montar a cavalo e embrenhar-se pela caatinga espinhosa."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A transformação da perspectiva de Euclides da Cunha ao longo de sua cobertura da Guerra de Canudos caracteriza-se por:",
        "alternativas": {
            "a": "Superar a convicção inicial de que Canudos era uma conspiração monarquista financiada pelo exterior ao presenciar o massacre de um povo faminto.",
            "b": "Renunciar à carreira de escritor para se tornar oficial do exército e chefiar pelotões de artilharia pesada.",
            "c": "Defender a legalidade da degola sumária de prisioneiros de guerra em discursos perante o conselho de ministros.",
            "d": "Negar a existência de secas no nordeste e afirmar que o semiárido era a região mais rica do território imperial.",
            "e": "Atribuir a derrota militar do Exército brasileiro à falta de orações e templos religiosos na capital federal."
        },
        "gabarito": "a",
        "resolucao": "Ao constatar in loco a realidade do sertão, Euclides sofreu uma crise de consciência: desfez a lenda da conspiração monarquista e compreendeu que os sertanejos lutavam pela sobrevivência contra a opressão estatal."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A liderança messiânica de Antônio Conselheiro sobre os sertanejos é explicada por Euclides da Cunha sociologicamente como:",
        "alternativas": {
            "a": "A resposta psíquica e coletiva inevitável de uma população historicamente abandonada pelas leis, pela igreja e pela assistência pública.",
            "b": "O resultado de um plano financeiro arquitetado por banqueiros britânicos para enfraquecer o comércio de café paulista.",
            "c": "Uma simulação teatral sem seguidores reais promovida por atores mambembes que viajavam pelo vale do São Francisco.",
            "d": "A prova cabal de que as populações do interior possuíam profundo domínio das obras filosóficas de Auguste Comte.",
            "e": "Um motim de soldados desertores que pretendiam fundar um principado militar autônomo nas margens do mar."
        },
        "gabarito": "a",
        "resolucao": "Euclides compreendeu que o misticismo conselheirista não era loucura individual, mas a canalização do desespero de um povo esquecido pelo Estado, que encontrou na palavra do beato amparo moral e dignidade comunitária."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Em 'Urupês', ao contrapor a figura de Jeca Tatu ao herói indígena Peri de José de Alencar, Monteiro Lobato realizou:",
        "alternativas": {
            "a": "Uma desmistificação cáustica do nacionalismo romântico, mostrando o caboclo real como um vegetal empobrecido e esquecido.",
            "b": "Uma apologia nostálgica aos cavaleiros medievais que combatiam em torneios com lanças e espadas.",
            "c": "O elogio inconteste à superioridade do caipira do interior paulista sobre os médicos formados na capital.",
            "d": "A defesa apaixonada da restauração da monarquia parlamentar como única forma de enriquecer os lavradores.",
            "e": "Uma homenagem solene aos fazendeiros cafeicultores que construíam casas de alvenaria com saneamento para os colonos."
        },
        "gabarito": "a",
        "resolucao": "Lobato atacou o ufanismo romântico: enquanto Alencar pintara o índio Peri como cavaleiro sublime, a realidade nua do interior paulista revelava o Jeca Tatu como um ser esquálido acocorado na lama, 'o urupê'."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O folheto 'Jeca Tatu: A Ressurreição' (1919) teve enorme impacto histórico no Brasil da Primeira República por impulsionar:",
        "alternativas": {
            "a": "A campanha nacional de saneamento rural e higiene pública, conscientizando a sociedade de que a preguiça era sintoma de doença.",
            "b": "A censura obrigatória de todos os livros infantis que mencionassem animais do folclore nativo.",
            "c": "A proibição de calçados de couro nas cidades do litoral para evitar o esgotamento dos curtumes.",
            "d": "A deportação em massa de todos os agricultores do Vale do Paraíba para as ilhas do litoral de Santos.",
            "e": "O fechamento imediato das fábricas de medicamentos e vacinas do Instituto Oswaldo Cruz no Rio."
        },
        "gabarito": "a",
        "resolucao": "Ao aliar literatura e ciência médica, o texto de Lobato tornou-se um manifesto sanitário: provou que o caboclo precisava de botas e tratamento de verminoses, estimulando políticas de saúde pública no interior."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A tensão estética que torna a poética de Augusto dos Anjos uma das mais originais da literatura brasileira decorre do contraste entre:",
        "alternativas": {
            "a": "A forma métrica impecável do soneto decassílabo herdada do Parnasianismo e o vocabulário chocante da decomposição e da biologia.",
            "b": "O uso de rimas fáceis infantis em versos livres sem estrofes e a exaltação da vida aristocrática dos reis franceses.",
            "c": "A ausência de preocupação com a métrica clássica e a cópia servil de orações em latim recitadas em mosteiros.",
            "d": "A defesa fanática do materialismo positivista e o desprezo total por qualquer reflexão de ordem metafísica ou cósmica.",
            "e": "A celebração ufanista da bandeira republicana em marchas militares e o silêncio perante as dores do sofrimento humano."
        },
        "gabarito": "a",
        "resolucao": "Augusto dos Anjos produz um curto-circuito genial: utiliza a arquitetura estrófica perfeitamente esculpida do soneto clássico para abranger palavras como 'escarro', 'monorquidia', 'vermes' e 'podridão'."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "No soneto 'Versos Íntimos', a advertência 'O Homem, que, nesta terra miserável, / Mora, entre feras, sente inevitável / Necessidade de também ser fera' expressa:",
        "alternativas": {
            "a": "O niilismo e a visão desiludida sobre a sobrevivência humana em um mundo regido pelo egoísmo e pela predação instintiva.",
            "b": "O entusiasmo infantil com a criação de animais silvestres em zoológicos urbanos de capitais europeias.",
            "c": "A certeza iluminista de que a civilização moderna extinguiu todos os traços de violência no coração dos cidadãos.",
            "d": "Um apelo piedoso aos governantes para que distribuam pão e caridade aos mendigos da corte imperial.",
            "e": "Uma sátira bem-humorada sobre as travessuras de caçadores de onças nas matas do interior da Paraíba."
        },
        "gabarito": "a",
        "resolucao": "Augusto dos Anjos expõe a crueza da condição humana: em uma sociedade perversa, o indivíduo é compelido a abandonar ilusões de bondade e adotar a agressividade animal como mecanismo de autodefesa."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Em 'Os Sertões', a descrição minuciosa da geologia calcinada e dos rios intermitentes do semiárido cumpre a função de demonstrar que:",
        "alternativas": {
            "a": "A terra agreste e castigada pelo clima opera como uma força determinante que forja o corpo e o espírito endurecido do sertanejo.",
            "b": "O solo nordestino é impróprio para qualquer assentamento humano e deveria ser esvaziado pelo governo federal.",
            "c": "As secas periódicas constituíam um boato inventado por coronéis do café para obter empréstimos em bancos da corte.",
            "d": "A vegetação nativa da Caatinga precisava ser substituída compulsoriamente por pinheiros de clima temperado europeu.",
            "e": "O relevo montanhoso da serra do mar facilitava o comércio de açúcar entre o porto de Santos e a Bahia."
        },
        "gabarito": "a",
        "resolucao": "Euclides aplica a premissa de Taine ('o Meio'): a Caatinga pétrea, seca e impiedosa não é mero pano de fundo, mas a matriz física e ecológica que moldou o jagunço em sua resistência e sobriedade."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A denúncia da degola sistemática de prisioneiros jagunços pelas tropas do Exército ao final de Canudos coloca 'Os Sertões' na posição de:",
        "alternativas": {
            "a": "Um documento acusatório histórico que desmascarou a violência desmedida do Estado contra populações marginalizadas.",
            "b": "Um manual de instrução bélica adotado pelas academias militares para justificar a repressão de motins operários.",
            "c": "Um romance de aventuras ligeiro destinado ao divertimento despretensioso das famílias burguesas da capital.",
            "d": "Uma narrativa de ficção inverossímil que desmentia os fatos ocorridos na campanha militar da Bahia.",
            "e": "Um tratado formal de diplomacia mercantil para a pacificação de fronteiras na Bacia do Prata."
        },
        "gabarito": "a",
        "resolucao": "Euclides da Cunha não silenciou diante da barbárie: denunciou com detalhes a degola de cativos indefesos, expondo perante a história a covardia e o arbítrio sanguinário das forças armadas da República."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Na crítica social de Monteiro Lobato, a conduta dos governos oligárquicos da República Velha perante os caboclos do campo caracterizava-se por:",
        "alternativas": {
            "a": "Cobrar impostos escorchantes e exigir o alistamento de soldados sem oferecer escolas, médicos, remédios ou saneamento.",
            "b": "Distribuir sementes selecionadas e tratores modernos gratuitamente a todos os lavradores do interior.",
            "c": "Incentivar a alfabetização de adultos com a fundação de universidades rurais autônomas nas fazendas.",
            "d": "Defender os direitos trabalhistas dos camponeses contra os abusos dos grandes coronéis latifundiários.",
            "e": "Construir redes de água encanada e hospitais climatizados em todos os distritos municipais do país."
        },
        "gabarito": "a",
        "resolucao": "Lobato atacou o cinismo do poder público: o Estado lembrava-se do caboclo apenas na hora de cobrar tributos ou arregimentar recrutas para o exército, mantendo-o abandonado à doença e ao atraso."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "No pensamento poético de Augusto dos Anjos, a dissolução do corpo humano na sepultura é encarada filosoficamente como:",
        "alternativas": {
            "a": "A reintegração inevitável dos elementos químicos da matéria ao ciclo cego e infinito da natureza cósmica.",
            "b": "A ascensão da alma imortal aos palácios de ouro habitados por anjos celestiais da teologia católica.",
            "c": "Um pesadelo passageiro que será desfeito pelo progresso científico e pela vacinação obrigatória moderna.",
            "d": "Uma punição divina lançada exclusivamente contra aqueles que deixaram de praticar a caridade nos templos.",
            "e": "O retorno da consciência individual à vida terrena na forma de heróis de guerras de cavalaria."
        },
        "gabarito": "a",
        "resolucao": "Augusto dos Anjos adota o monismo materialista: o ser humano é carbono, fósforo e amoníaco; a morte não conduz ao paraíso transcendental, mas à reciclagem química da matéria no ventre da terra podre."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A linguagem de Euclides da Cunha em 'Os Sertões' distingue-se na prosa da época por combinar de forma extraordinária:",
        "alternativas": {
            "a": "O rigor conceitual do vocabulário científico e geológico com a grandiloquência oratória, antitética e barroca da prosa épica.",
            "b": "A linguagem coloquial despojada e as gírias de rua típicas das crônicas jornalísticas contemporâneas.",
            "c": "O verso alexandrino com rimas emparelhadas para compor uma epopeia clássica camoniana em oitava rima.",
            "d": "A sintaxe telegráfica concisa dos comunicados de tráfego de trens das empresas de ferrovia da corte.",
            "e": "Diálogos cômicos ligeiros com trocadilhos populares adaptados de espetáculos do teatro de revista."
        },
        "gabarito": "a",
        "resolucao": "O estilo euclidiano é hiperbólico, culto e grandíloquo: funde a exatidão da engenharia e da botânica com o ritmo solene de uma tragédia clássica, erguendo frases de majestosa densidade expressiva."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A descrição da precariedade das casas de pau-a-pique com frestas de barro no interior do Brasil relacionava-se na época à propagação de:",
        "alternativas": {
            "a": "O inseto barbeiro transmissor do parasita causador da doença de Chagas nas populações camponesas desamparadas.",
            "b": "Epidemias virais transmitidas pelo consumo de vinhos e azeites importados de portos mediterrâneos.",
            "c": "Infecções pulmonares provocadas pela proximidade de motores a vapor industriais de fábricas fabris.",
            "d": "Contaminações radioativas decorrentes da exploração de urânio em jazidas profundas das serras mineiras.",
            "e": "Doenças respiratórias causadas pela poeira de bibliotecas públicas e arquivos de cartórios da corte."
        },
        "gabarito": "a",
        "resolucao": "Carlos Chagas demonstrou que o vetor do mal de Chagas (o barbeiro) proliferava nas paredes de barro rachado das choupanas miseráveis do interior, conferindo urgência sanitária à campanha de Lobato."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Além de escritor de contos e ensaios, Monteiro Lobato desempenhou papel pioneiro e revolucionário na cultura brasileira ao:",
        "alternativas": {
            "a": "Fundar a primeira editora nacional de grande porte (a Companhia Editora Nacional), democratizando a circulação do livro no país.",
            "b": "Liderar a comissão militar encarregada de desenhar o traçado das fronteiras territoriais com os países vizinhos.",
            "c": "Proibir a comercialização de jornais diários que contivessem ilustrações ou charges satíricas políticas.",
            "d": "Organizar companhias de aviação comercial para transporte exclusivo de senadores e embaixadores estrangeiros.",
            "e": "Defender o monopólio estatal perpétuo da importação de máquinas tipográficas da Europa ocidental."
        },
        "gabarito": "a",
        "resolucao": "Lobato revolucionou a indústria do livro: fundou a Editora Monteiro Lobato (depois Nacional), criou redes de distribuição em farmácias e vendas do interior e profissionalizou o mercado editorial brasileiro."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A poética de Augusto dos Anjos revela afinidade filosófica com o pessimismo de Arthur Schopenhauer na medida em que:",
        "alternativas": {
            "a": "Enxerga o nascimento e a existência humana como uma condenação dolorosa à decadência biológica e ao sofrimento insolúvel.",
            "b": "Acredita que o progresso das ciências e da eletrificação urbana extinguirá a velhice e a morte nos hospitais.",
            "c": "Exalta o casamento monogâmico burguês como o acontecimento mais virtuoso e alegre da história da humanidade.",
            "d": "Prega a submissão inconteste de todos os homens às decisões do parlamento republicano da cidade do Rio.",
            "e": "Defende o retorno à poesia indígena tupi como caminho infalível para a felicidade espiritual do indivíduo."
        },
        "gabarito": "a",
        "resolucao": "Augusto dos Anjos expressa um pessimismo radical: o ser é concebido na dor, vive acossado pela matéria degenerativa e pela falsidade alheia, sendo a sepultura o único repouso definitivo do espírito atormentado."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A quebra da ilusão da 'Belle Époque' brasileira operada por 'Os Sertões' provocou na consciência dos intelectuais litorâneos:",
        "alternativas": {
            "a": "O choque traumático de descobrir que por trás das fachadas afrancesadas da corte existia um país arcaico, faminto e massacrado.",
            "b": "O entusiasmo ufanista com o aumento das receitas aduaneiras e com a vitória das tropas da cavalaria nacional.",
            "c": "A decisão unânime de proibir a publicação de livros que retratassem temas ocorridos fora da capital federal.",
            "d": "A expulsão de todos os imigrantes europeus que trabalhavam no comércio varejista do centro da cidade.",
            "e": "A celebração cívica do Exército como a corporação mais pacífica e misericordiosa de toda a América do Sul."
        },
        "gabarito": "a",
        "resolucao": "A publicação de 'Os Sertões' rasgou o véu da propaganda oficial: o Brasil descobriu com horror que a República civilizada da capital massacrava com canhões modernos seus próprios irmãos do interior profundo."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A disparidade tecnológica na Guerra de Canudos — canhões Krupp e rifles de repetição contra trabucos velhos e foices — expõe em 'Os Sertões':",
        "alternativas": {
            "a": "O absurdo desproporcional de uma máquina de guerra estatal moderna mobilizada para aniquilar um povo descalço e desnutrido.",
            "b": "A superioridade militar dos sertanejos que possuíam armas automáticas compradas de governos estrangeiros.",
            "c": "O desinteresse dos generais da infantaria em vencer a batalha para prolongar as diárias de campanha militar.",
            "d": "A intenção premeditada de Canudos de invadir a cidade de Salvador e proclamar a independência do nordeste.",
            "e": "A concordância de ambas as partes em decidir a posse das terras através de partidas de xadrez na igreja."
        },
        "gabarito": "a",
        "resolucao": "Euclides registra o contraste estarrecedor: a moderna artilharia pesada alemã disparando contra casebres de barro e sertanejos esfarrapados, tornando a vitória do Exército uma vergonha moral indesculpável."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A trajetória intelectual de Monteiro Lobato em relação ao caboclo caipira evoluiu historicamente do:",
        "alternativas": {
            "a": "Desprezo inicial pelo caboclo considerado preguiçoso para a compreensão solidária do homem doente abandonado pelo poder público.",
            "b": "Elogio poético ufanista romântico para a defesa da destruição compulsória de todas as matas do interior paulista.",
            "c": "Compromisso com o socialismo operário para a defesa da restauração imediata do feudalismo agrário medieval.",
            "d": "Apoio irrestrito aos coronéis cafeicultores para a exigência de deportação de todos os meeiros da província.",
            "e": "Culto à poesia simbolista francesa para a criação de tratados burocráticos de direito bancário da corte."
        },
        "gabarito": "a",
        "resolucao": "Lobato partiu da revolta patronal contra as queimadas do caboclo ('Uma Velha Praga', 1914), mas ao descobrir as endemias rurais, converteu-se no mais ferrenho defensor sanitarista do homem do campo brasileiro."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "No poema 'Psicologia de um Vencido', de Augusto dos Anjos, o eu lírico define a si mesmo logo na abertura como:",
        "alternativas": {
            "a": "'Eu, filho do carbono e do amoníaco, / Monstro de escuridão e rutilância...'",
            "b": "'Eu sou o rei das matas verdejantes / Onde passeiam tigres sibilantes...'",
            "c": "'Eu canto a glória das hostes armadas / Que marcham vitoriosas pelas estradas...'",
            "d": "'Eu sou a virgem pura e delicada / Que reza no silêncio da alvorada...'",
            "e": "'Eu parto sem saudades desta vida / Pois já cumpri a missão prometida...'"
        },
        "gabarito": "a",
        "resolucao": "A abertura de 'Psicologia de um Vencido' é emblemática: o homem é despido de origem divina e apresentado como produto biológico de elementos químicos ('carbono e amoníaco'), dividido entre treva e luz."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Ao preparar o terreno para a revolução modernista de 1922, a produção dos autores pré-modernistas contribuiu decisivamente para:",
        "alternativas": {
            "a": "Derrubar a alienação aristocrática da literatura e abrir espaço para a representação crítica do Brasil autêntico e de seus dilemas sociais.",
            "b": "Restaurar o prestígio inquestionável do soneto alexandrino parnasiano em todos os jornais da capital federal.",
            "c": "Proibir o uso da língua portuguesa nos romances nacionais e adotar o idioma castelhano em livros didáticos.",
            "d": "Fechar todas as editoras privadas e concentrar as publicações em órgãos burocráticos do Ministério da Marinha.",
            "e": "Restringir os temas de ficção exclusivamente às batalhas das Cruzadas cristãs do século doze na Palestina."
        },
        "gabarito": "a",
        "resolucao": "Sem o choque de consciência provocado por Euclides, Lobato, Augusto dos Anjos e Lima Barreto, o Modernismo de 1922 não teria encontrado o terreno arado para sua proposta de redescoberta do Brasil real."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Foco: Análise crítica aprofundada, situações-problema e resoluções em duas etapas lógicas.
    # Padrão: '- **Etapa 1:** ... \n- **Etapa 2:** ...'
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Analise a célebre passagem sobre os quatro últimos defensores de Canudos em 'Os Sertões'. Avalie o alcance ético e estético em duas etapas:",
        "alternativas": {
            "a": "A resistência silenciosa dos últimos combatentes maltrapilhos transforma a derrota bélica em triunfo moral sublime e condenação histórica do Exército.",
            "b": "O relato celebra o poder destrutivo da artilharia militar moderna como prova inquestionável do progresso republicano nos trópicos.",
            "c": "A cena comprova que os combatentes de Canudos receberam munições de última geração enviadas por potências imperialistas europeias.",
            "d": "O narrador ironiza a fraqueza física das forças de segurança que demoraram para desalojar os guerrilheiros da igreja de Santo Antônio.",
            "e": "O episódio é uma paráfrase farsesca destinada a divertir os leitores de folhetins cômicos publicados na imprensa do litoral."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o sublime trágico na cena: Euclides constrói um dos quadros mais pungentes da história literária: diante de cinco mil soldados enfurecidos, resistem até a morte apenas quatro figuras humanas desvalidas (um velho, dois homens feitos e uma criança), recusando a rendição e expirando em silêncio digno.\n- **Etapa 2:** Reconhecer a inversão moral da narrativa: ao transformar os 'fanáticos rebeldes' em mártires de bravura sobre-humana e expor o Exército como força cega e brutal, Euclides desconstrói a narrativa triunfalista do governo e imortaliza a vitória moral dos oprimidos."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O choque entre as teorias raciais europeias de Taine e Gumplowicz e a bravura real dos sertanejos mestiços em 'Os Sertões' é examinado em duas etapas:",
        "alternativas": {
            "a": "A teoria afirmava que o mestiço era degenerado e fraco, mas a realidade empírica revelou uma resistência sobre-humana que desmentiu os manuais racistas.",
            "b": "O autor confirmou integralmente os dogmas científicos europeus, concluindo que o sertanejo nordestino era naturalmente covarde e submisso.",
            "c": "As pesquisas de Euclides comprovaram que a população de Canudos descendia de aristocratas guerreiros da corte medieval germânica.",
            "d": "A análise concluiu que a ausência de médicos no sertão fortaleceu a imunidade genética de todos os moradores contra balas de canhão.",
            "e": "O escritor defendeu a teoria de que o clima tropical transforma todos os povos em navegadores pacíficos e avessos ao combate físico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a armadilha teórica inicial: formado no positivismo militar, Euclides partiu para o sertão acreditando nas teorias raciais europeias de sua época, que consideravam os povos mestiços como biologicamente inferiores, instáveis e fadados à degeneração física.\n- **Etapa 2:** Evidenciar o colapso do preconceito diante dos fatos: ao presenciar a fibra inacreditável do jagunço sob a fome, a sede e o bombardeio, o autor deparou-se com a antítese viva da teoria ('o sertanejo é um forte'), explodindo o dogmatismo pseudocientífico perante a grandeza épica do homem real."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A virada de postura de Monteiro Lobato entre 'Uma Velha Praga' (1914) e 'Jeca Tatu: A Ressurreição' (1919) demanda análise em duas etapas críticas:",
        "alternativas": {
            "a": "O autor migrou do preconceito patronal elitista que culpava o caboclo pela preguiça para a denúncia patriótica do abandono sanitário do homem rural.",
            "b": "O escritor abandonou as causas políticas para dedicar sua carreira exclusivamente a romances policiais traduzidos da literatura inglesa.",
            "c": "A obra inicial defendia a revolução armada camponesa, enquanto o folheto final propôs a privatização de todas as pequenas propriedades rurais.",
            "d": "O autor renegou a medicina sanitarista moderna para adotar simpatias e curandeirismos tradicionais das benzedeiras do sertão.",
            "e": "A mudança de posição visava unicamente atender a pedidos de governadores de províncias vizinhas interessados em aumentar taxas aduaneiras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a visão estigmatizante inicial: no artigo 'Uma Velha Praga', Lobato expressou o rancor do fazendeiro prejudicado pelas queimadas, descrevendo o Jeca Tatu como um parasita inerte, 'o urupê' que degradava o solo do interior paulista.\n- **Etapa 2:** Compreender a redenção cívica do autor: iluminado pelo contato com sanitaristas como Arthur Neiva e Carlos Chagas, Lobato compreendeu que a preguiça do caipira era sintoma da ancilostomíase (amarelão); ao publicar 'Jeca Tatu: A Ressurreição', o autor assumiu a responsabilidade de exigir sapatos, saneamento e saúde para o homem esquecido do campo."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "No soneto 'Versos Íntimos' de Augusto dos Anjos, examine a tensão entre forma clássica e choque vocabular dividida em duas etapas:",
        "alternativas": {
            "a": "O poeta mobiliza o soneto decassílabo de estrita disciplina métrica para desferir imagens viscerais de escarro e ingratidão contra a hipocrisia humana.",
            "b": "O texto adota a métrica livre e o verso branco sem rimas para expressar a espontaneidade ingênua de sentimentos juvenis puros.",
            "c": "A poesia compõe-se de cantigas medievais de amigo voltadas à exaltação da fidelidade eterna entre nobres fidalgos da corte.",
            "d": "O autor utiliza o soneto clássico exclusivamente para louvar a generosidade e a virtude moral dos governantes de sua terra natal.",
            "e": "Os versos foram compostos em dialeto arcaico para atender a exigências formais de concursos de declamação em conservatórios de música."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Demonstrar a maestria formal: Augusto dos Anjos não faz verso descuidado; constrói um soneto alexandrino/decassílabo rigoroso, com rimas ricas e difíceis (fito/infinito; quimera/pantera; cigarro/escarro), revelando domínio perfeito do artesanato parnasiano.\n- **Etapa 2:** Analisar o impacto da matéria anti-lírica: no interior dessa estrutura aristocrática nobre, o poeta cospe a verdade nua da podridão das relações humanas ('Apedreja essa mão vil que te afaga / Escarra nessa boca que te beija!'), provocando um choque estético expressionista sem paralelo na literatura de língua portuguesa."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A Caatinga como aliada militar dos sertanejos na Parte I e Parte III de 'Os Sertões' é examinada em duas etapas estratégicas:",
        "alternativas": {
            "a": "A vegetação espinhosa e labiríntica desorientava as tropas fardadas do Exército e favorecia a guerra de emboscadas dos jagunços protegidos por couro.",
            "b": "A floresta fornecia frutas adocicadas abundantes e água mineral constante que sustentavam os soldados da infantaria em suas marchas.",
            "c": "O relevo plano facilitava o avanço veloz de carruagens militares britânicas transportando munições para as tropas da corte.",
            "d": "As árvores da região serviam como torres de observação climatizadas de onde generais governamentais traçavam mapas de batalha.",
            "e": "O bioma foi completamente destruído no primeiro dia de combates por queimadas espontâneas que extinguiram a resistência local."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o meio como fortaleza natural: a Caatinga acinzentada, impenetrável e espinhenta constituía um terreno inóspito para soldados do litoral vestidos com fardas pesadas e sapatos desajeitados, tornando as marchas militares um calvário extenuante.\n- **Etapa 2:** Evidenciar a adaptação simbiótica do sertanejo: vestido com sua armadura de couro grosso que rasga as juremas sem sangrar, o jagunço conhecia cada trilha e cada esconderijo na pedra, transformando a caatinga em uma trincheira natural intransponível que abateu sucessivas expedições do Exército."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A abordagem sociológica do messianismo de Antônio Conselheiro por Euclides da Cunha desdobra-se em duas etapas interpretativas:",
        "alternativas": {
            "a": "O líder canalizou os anseios de justiça e fraternidade de uma população desamparada, construindo uma alternativa comunitária que ameaçava o poder dos coronéis.",
            "b": "O beato agiu como espião secreto a serviço de marinheiros franceses encarregados de saquear as jazidas de diamantes do interior baiano.",
            "c": "A comunidade de Canudos tinha como meta restaurar o absolutismo feudal medieval europeu em todo o território da América do Sul.",
            "d": "A pregação religiosa de Conselheiro visava convencer os sertanejos a abandonarem o campo para trabalhar em tecelagens inglesas do litoral.",
            "e": "O movimento messiânico decorreu exclusivamente do delírio coletivo gerado por secas sazonais sem causas sociais ou econômicas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a função aglutinadora da religiosidade: em uma região sem hospitais, sem escolas e sem justiça, Antônio Conselheiro ofereceu aos desvalidos abrigo material, trabalho compartilhado, acolhimento espiritual e esperança de salvação eterna na comunidade de Belo Monte.\n- **Etapa 2:** Identificar a ameaça à ordem oligárquica: a autonomia do arraial — onde o sertanejo não pagava dízimos à Igreja oficial nem trabalhava de graça para os fazendeiros — desestruturou a autoridade secular dos coronéis locais, que exigiram a destruição violenta daquela sociedade autônoma."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A correlação entre o massacre de Canudos (1897) e a Revolta da Vacina (1904) no horizonte pré-modernista articula duas etapas de crítica histórica:",
        "alternativas": {
            "a": "Ambos os episódios expõem o autoritarismo de uma República oligárquica que impunha suas reformas pela violência e pela força das armas contra o povo.",
            "b": "Os dois conflitos foram causados por disputas comerciais de câmbio monetário entre banqueiros alemães e negociantes de açúcar do nordeste.",
            "c": "A Revolta da Vacina foi uma revolta armada liderada por soldados veteranos que apoiavam a canonização imediata de Antônio Conselheiro.",
            "d": "Ambos os eventos comprovaram a eficiência exemplar do diálogo democrático pacífico entre o presidente e os cidadãos da periferia.",
            "e": "Os dois episódios resultaram na extinção imediata de todos os partidos políticos conservadores da Primeira República."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a raiz comum do autoritarismo republicano: tanto no interior da Bahia (Canudos) quanto nas ruas da capital federal (Vacina), o Estado operou com base na imposição violenta de cima para baixo, sem diálogo, sem escuta e sem respeito às tradições populares.\n- **Etapa 2:** Reconhecer a fratura da cidadania: os escritores pré-modernistas demonstraram que a República recém-nascida não era uma democracia de cidadãos livres, mas um pacto de generais e coronéis que reprimia com baionetas e canhões qualquer insatisfação das massas marginalizadas."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O conceito do monismo materialista na poética de Augusto dos Anjos é interpretado criticamente em duas etapas filosóficas:",
        "alternativas": {
            "a": "O ser humano é matéria química perecível e o pensamento é produto fisiológico da carne, dissolvendo a crença na imortalidade da alma individual.",
            "b": "A consciência individual sobrevive intacta após a morte e governa reinos espirituais nas profundezas do oceano Atlântico.",
            "c": "O universo foi construído por matemáticos renascentistas italianos que programaram todas as reações atômicas das estrelas.",
            "d": "A salvação espiritual do indivíduo decorre da leitura diária de sonetos parnasianos de concurso acadêmico.",
            "e": "A matéria corporal humana não sofre decomposição biológica caso o falecido tenha acumulado grandes heranças monetárias."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a física biológica da existência: Augusto dos Anjos encara o homem sob o prisma da ciência materialista: somos aglomerados de células, átomos de carbono e amoníaco submetidos às leis implacáveis da entropia e da química orgânica.\n- **Etapa 2:** Desmistificar a metafísica tradicional: o poeta recusa a consolação religiosa clássica de uma alma imortal celestial; para ele, a morte é o triunfo biológico da terra e dos vermes, convertendo a carne em matéria cósmica indiferente e anônima."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A atuação da imprensa brasileira na cobertura da Guerra de Canudos e o papel desempenhado pelo livro de Euclides são avaliados em duas etapas:",
        "alternativas": {
            "a": "Os jornais do litoral alimentaram a histeria patriótica militarista contra os sertanejos, enquanto o livro de Euclides restabeleceu a verdade histórica.",
            "b": "A imprensa exigiu desde o início a retirada pacífica das tropas do exército e a nomeação de Antônio Conselheiro como governador da Bahia.",
            "c": "Os periódicos diários proibiram a publicação de notícias de combate militar para não alarmar investidores da bolsa de valores de Londres.",
            "d": "O livro de Euclides confirmou que os jagunços eram agentes pagos por ministros de Napoleão Bonaparte na Europa.",
            "e": "Os correspondentes de imprensa recusaram-se a acompanhar as tropas e redigiram seus relatos a partir de lendas de navegadores portugueses."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmascarar o sensacionalismo da grande imprensa da época: os jornais da capital propagavam que Canudos era uma ameaça iminente à República e incitavam a opinião pública ao ódio cego contra os 'fanáticos e monarquistas armados'.\n- **Etapa 2:** Compreender a grandeza da reparação euclidiana: ao transformar seus despachos de jornal em um tratado épico de autocrítica nacional, Euclides da Cunha desmantelou a mentira oficial e registrou para a posteridade a verdade trágica de uma guerra fratricida e criminosa."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A descoberta do ciclo biológico da doença de Chagas e a campanha sanitarista de Monteiro Lobato articulam duas etapas históricas:",
        "alternativas": {
            "a": "A ciência médica forneceu a base empírica e a literatura funcionou como veículo de conscientização cívica contra o abandono sanitário rural.",
            "b": "Os médicos recusaram qualquer diálogo com a literatura por considerarem os romances regionalistas obras de superstição popular.",
            "c": "A campanha sanitarista visava proibir o trabalho agrícola no interior para forçar a migração de todos os camponeses para os portos.",
            "d": "A descoberta do parasita comprovou que o caboclo era biologicamente incapaz de aprender noções de higiene pessoal.",
            "e": "O governo republicano extinguiu o Instituto Oswaldo Cruz para evitar gastos financeiros com hospitais no interior do país."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o triunfo da pesquisa médica de ponta: as investigações pioneiras de Carlos Chagas em Lassance (MG) desvendaram o mecanismo de transmissão do barbeiro nas choupanas de barro, comprovando a existência de endemias rurais devastadoras no coração do país.\n- **Etapa 2:** Valorizar a amplificação literária e política: Monteiro Lobato utilizou a popularidade monumental de seus personagens para traduzir a ciência médica em clamor popular ('O Jeca não é assim: ele está assim!'), forçando o Estado a reconhecer a saúde pública rural como prioridade de segurança nacional."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A arquitetura de estilo em 'Os Sertões' é definida pela crítica como um 'barroco científico'. Avalie essa síntese em duas etapas estéticas:",
        "alternativas": {
            "a": "O texto funde a exatidão minuciosa dos termos técnicos de geologia e medicina com a dramaticidade grandiloquente e as antíteses solenes da tragédia.",
            "b": "A narrativa adota versos decassílabos cantados em coro por marinheiros nas docas do cais do porto do Rio de Janeiro.",
            "c": "O livro limita-se a transcrever tabelas numéricas de despesas de munição militar sem utilizar adjetivos ou figuras de linguagem.",
            "d": "O autor escreve em prosa coloquial despojada e ligeira, antecipando as crônicas de costumes bem-humoradas dos modernistas de São Paulo.",
            "e": "A obra é redigida inteiramente em latim eclesiástico medieval para cumprir mandamentos das congregações religiosas tridentinas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar a precisão do vocabulário técnico: Euclides não escreve com termos vagos; ele mobiliza a botânica, a orografia, a mineralogia e a psiquiatria ('estratigrafia', 'caatinga hiperxerófila', 'teratologia', 'antropofagia moral') com rigor de engenheiro.\n- **Etapa 2:** Evidenciar a grandiloquência trágica: ao mesmo tempo, suas frases são estruturadas por antíteses monumentais, inversões sintáticas solenes e ritmo oratório épico ('o sertanejo é um forte', 'a terra é o algoz do homem'), criando uma catedral estilística única e inconfundível."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "No soneto 'Psicologia de um Vencido', de Augusto dos Anjos, o desfecho 'A podridão me serve de aguilhão! / Anda, Estrume da Terra, para a cova!' articula em duas etapas:",
        "alternativas": {
            "a": "A consciência lúcida da finitude biológica e a aceitação trágica da sepultura como destino inescapável de toda matéria vivente.",
            "b": "A promessa de que o espírito do poeta reencarnará em templos budistas nas montanhas sagradas do Himalaia.",
            "c": "O lamento desesperado de um fidalgo que perdeu seus títulos de nobreza nos cassinos da corte de Petrópolis.",
            "d": "A esperança ingênua de que a vacinação moderna tornará o corpo imune à ação dos microrganismos decompositores do solo.",
            "e": "Uma sátira cômica destinada a divertir os frequentadores dos saraus líricos da Academia Brasileira de Letras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Despir a existência de vaidades ilusórias: Augusto dos Anjos recusa a presunção aristocrática humana; ao denominar a si mesmo e a seus semelhantes como 'Estrume da Terra', ele expõe a identidade do homem como matéria orgânica transitória destinada ao solo.\n- **Etapa 2:** Confrontar a morte sem hipocrisia: em vez de se lamentar com choros piegas, o eu lírico assume a podridão como impulso e estímulo ('aguilhão') para caminhar com lucidez e coragem em direção ao sepulcro, atingindo o ápice do niilismo metafísico."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "Na Parte II de 'Os Sertões', a relação simbiótica entre a terra inóspita e a formação do sertanejo é examinada em duas etapas antropogeográficas:",
        "alternativas": {
            "a": "A Caatinga agreste selecionou os indivíduos mais adaptados e resistentes, forjando uma têmpera rústica capaz de suportar privações extremas.",
            "b": "O clima ameno das serras transformou os habitantes do sertão em artistas refinados dedicados exclusivamente à pintura de aquarelas.",
            "c": "A fertilidade natural do solo produzia colheitas abundantes que dispensavam o trabalho manual e estimulavam o ócio festivo dos moradores.",
            "d": "O ambiente semiárido provocou a degeneração biológica definitiva de todas as famílias que habitavam o leito dos rios baianos.",
            "e": "A terra árida levou os sertanejos a abandonarem as vestimentas de couro e a adotarem tecidos finos de seda importados de Paris."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a seleção natural pelo ambiente: no sertão semiárido, quem não possuísse extraordinária resistência física, sobriedade alimentar e agilidade perante a seca sucumbia precocemente; o meio operou como um filtro rigoroso de sobrevivência.\n- **Etapa 2:** Identificar a forja do caráter sertanejo: moldado pela aspereza da pedra e pela perseguição da seca, o homem do sertão desenvolveu uma musculatura rija, capacidade de andar dias sem beber água e coragem inabalável, transformando o meio hostil na matriz de sua identidade de guerreiro autêntico."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "No comovente conto 'Negrinha', de Monteiro Lobato, a denúncia das marcas do cativeiro na sociedade republicana desdobra-se em duas etapas:",
        "alternativas": {
            "a": "A narrativa expõe a crueldade sádica e racista da patroa beata contra a menina órfã negra, desmascarando a hipocrisia da moralidade burguesa pós-abolição.",
            "b": "O conto narra a trajetória vitoriosa de uma jovem negra que herda a fazenda de seus antigos senhores e enriquece no comércio de café.",
            "c": "A obra elogia a piedade cristã das damas aristocráticas do interior paulista que acolhiam órfãos com generosidade maternal.",
            "d": "A história descreve jogos infantis de bonecas em uma fazenda modelo sem nenhuma menção a preconceitos de classe ou etnia.",
            "e": "O texto comprova a superação imediata de todas as formas de violência doméstica contra crianças após a promulgação da Lei Áurea."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desnudar a violência cotidiana herdada da escravidão: através da figura da beata Dona Inácia — que reza missas mas fustiga a pequena órfã negra Negrinha com castigos cruéis e queimaduras —, Lobato denuncia que a abolição formal de 1888 não erradicou o ódio e o sadismo senhorial dos lares patriarcais.\n- **Etapa 2:** Evidenciar a tragédia da exclusão afetiva: ao conhecer pela primeira vez o carinho e o brinquedo de uma boneca trazida pelas meninas brancas da capital, Negrinha descobre que existe um mundo de ternura que lhe fora roubado; a dor de ter de devolver o brinquedo apaga a chama frágil de sua vida, consagrando o conto como libelo contra a desumanização infantil."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A posição inclassificável de Augusto dos Anjos no cruzamento de escolas literárias do início do século XX é explicada em duas etapas historiográficas:",
        "alternativas": {
            "a": "Ele preserva a métrica e a disciplina parnasiana, assimila a angústia cósmica simbolista e antecipa a violência expressionista modernista.",
            "b": "Ele pertence exclusivamente ao Arcadismo mineiro por utilizar pseudônimos pastoris latinos e celebrar o bucolismo campestre.",
            "c": "Sua poesia adota integralmente o romantismo ufanista da primeira geração de Gonçalves Dias, cantando palmeiras e guerreiros indígenas.",
            "d": "Sua obra é um tratado de prosa experimental zoliana sem nenhuma utilização de versos rimados ou estrofes líricas.",
            "e": "O poeta dedicou-se unicamente a traduzir cantigas medievais de escárnio e maldizer para a imprensa operária de São Paulo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear as heranças estéticas sincréticas: Augusto dos Anjos não cabe em gavetas rígidas; possui o rigor do soneto e das rimas ricas do Parnasianismo, e ao mesmo tempo vibra com a música, a sinestesia e a angústia metafísica do Simbolismo.\n- **Etapa 2:** Reconhecer a antecipação expressionista: ao injetar na poesia a matéria repugnante, o jargão científico, o grito da carne ferida e a denúncia da crueldade cósmica, o poeta solitário do 'Eu' realizou a ponte mais radical e moderna rumo à renovação das vanguardas do século XX."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A dimensão política da expressão 'um crime de Estado', utilizada por Euclides da Cunha para qualificar Canudos, articula duas etapas de julgamento histórico:",
        "alternativas": {
            "a": "O governo republicano agiu com covardia militar ao empregar canhões contra cidadãos desarmados, quando seu dever era levar escolas e cidadania aos sertões.",
            "b": "O tribunal de Haia condenou o Brasil ao pagamento de indenizações financeiras perpétuas a empresas de armamento britânicas.",
            "c": "O presidente da República foi destituído imediatamente por generais do exército após a leitura pública dos capítulos de 'Os Sertões'.",
            "d": "A frase significava apenas que houve atraso burocrático no pagamento dos soldos dos soldados de infantaria da expedição.",
            "e": "O autor acusava os habitantes de Canudos de terem cometido alta traição ao imprimirem cédulas falsas de moeda imperial."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Fixar a responsabilidade das instituições republicanas: Euclides recusa a desculpa fácil de excesso de zelo militar isolado; demonstra que o governo civil e o Exército planejaram e executaram o extermínio de uma comunidade nacional inteira para salvar o orgulho ferido das fardas.\n- **Etapa 2:** Formular a denúncia cidadã soberana: ao apontar que o Estado brasileiro cometeu um crime contra seu próprio povo, o autor transformou o relato de guerra em um tribunal ético indelével, alertando para sempre que a civilização não pode ser imposta pela degola e pelo terror."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A repercussão prática da campanha sanitarista de Monteiro Lobato com o folheto do Jeca Tatu desdobra-se em duas etapas de história social:",
        "alternativas": {
            "a": "A literatura atuou como catalisador de políticas públicas de saúde e distribuição de calçados e vermífugos, mudando a percepção da população rural.",
            "b": "Os governos oligárquicos proibiram a circulação de medicamentos e vacinas no interior para manter a dependência eleitoral dos coronéis.",
            "c": "O folheto provocou a demolição voluntária de todas as fazendas cafeeiras do interior paulista pelos próprios proprietários rurais.",
            "d": "A campanha levou à prisão de todos os médicos que trabalhavam em sanatórios do litoral acusados de curandeirismo ilegal.",
            "e": "Os agricultores do interior recusaram o uso de calçados de couro por considerarem que sapatos impediam o contato sagrado com a terra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Transformar o estigma em solidariedade: ao demonstrar que o caipira acocorado não era preguiçoso, mas vítima de verminoses debilitantes, Lobato despertou a opinião pública urbana para a urgência de olhar para o Brasil doente e esquecido.\n- **Etapa 2:** Produzir transformações concretas no país: o Jeca Tatu tornou-se símbolo de campanhas de vacinação, distribuição de sapatos e tratamento de parasitas em postos rurais de saúde, comprovando a potência transformadora e cidadã da literatura quando comprometida com a realidade."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "A inserção de vocabulário da biologia e da anatomia patológica na lírica de Augusto dos Anjos produz duas etapas de ruptura estética:",
        "alternativas": {
            "a": "Desmistifica a solenidade parnasiana tradicional e institui uma lírica visceral e moderna, na qual a ciência serve para expressar a angústia existencial.",
            "b": "Exclui a dimensão afetiva e filosófica dos poemas, transformando o livro em um catálogo farmacêutico burocrático de remédios.",
            "c": "Obriga os leitores de sonetos a se matricularem compulsoriamente em cursos superiores de cirurgia e medicina legal.",
            "d": "Comprova que o autor utilizava termos científicos apenas para rimar com palavras terminadas em redondilha menor medievais.",
            "e": "Proíbe a leitura de seus versos em colégios secundários em razão de decretos de censura sanitária expedidos pela polícia médica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desafiar o bom gosto parnasiano acadêmico: poetas oficiais como Olavo Bilac consideravam que a poesia devia se limitar a deuses gregos, vasos e joias; Augusto dos Anjos quebrou essa redoma aristocrática ao incluir palavras como 'célula', 'escarro' e 'gangrena' no templo sagrado do soneto.\n- **Etapa 2:** Elevar o cientificismo à voltagem cósmica: longe de ser um exercício frio de laboratório, a biologia em Augusto dos Anjos é a linguagem desesperada da alma diante do mistério da carne, antecipando a poética expressionista e a liberdade vocabular do Modernismo de 1922."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "O contraste entre o lema republicano positivista 'Ordem e Progresso' e a realidade de Canudos descrita por Euclides da Cunha expressa em duas etapas:",
        "alternativas": {
            "a": "A contradição trágica de uma República que pregava a civilização científica, mas operou o extermínio bárbaro e medieval de sertanejos pobres.",
            "b": "O sucesso exemplar da política de conciliação nacional implementada pelos marechais no governo federal provisório.",
            "c": "A intenção de Antônio Conselheiro de comprar canhões Krupp para auxiliar o Exército na pacificação de fronteiras nacionais.",
            "d": "A confirmação de que o positivismo comteano defendia a destruição de hospitais públicos em todas as cidades da Bahia.",
            "e": "A celebração cívica da união definitiva entre a Igreja Católica metropolitana e as comunidades messiânicas rurais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a promessa retórica da República: sob a bandeira de Comte ('O Amor por princípio, a Ordem por base e o Progresso por fim'), o novo regime monarquista proclamava trazer a ciência, o progresso e a modernidade civilizada para o Brasil.\n- **Etapa 2:** Evidenciar o abismo da prática histórica: em Canudos, a resposta do regime à miséria sertaneja não foi escola ou progresso, mas a degola de cativos, a destruição de casas e o bombardeio fratricida, expondo perante o mundo a face violenta e intolerante da ordem oligárquica."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "pre-modernismo-euclides-cunha-sertoes-augusto",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio, o estudo das vozes do Pré-Modernismo I (Euclides, Lobato e Augusto dos Anjos) desenvolve duas etapas de cidadania crítica:",
        "alternativas": {
            "a": "Confrontar as ilusões da história oficial, reconhecer a fratura das desigualdades regionais e valorizar a literatura como denúncia e instrumento de justiça social.",
            "b": "Memorizar o calibre exato dos projéteis de canhão utilizados na quarta expedição militar contra o arraial de Canudos.",
            "c": "Exigir que todos os estudantes do ensino médio adotem o vestuário de couro de vaqueiro durante os exames escolares formais.",
            "d": "Proibir a leitura de textos poéticos que abordem temas de decomposição biológica ou sofrimento humano nas salas de aula.",
            "e": "Defender o fechamento de postos rurais de saúde para priorizar investimentos exclusivos em monumentos cívicos de mármore na capital."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desenvolver o senso crítico sobre o Brasil profundo: ao estudar Euclides e Lobato, o jovem educando compreende as origens históricas da desigualdade regional, do coronelismo e da exclusão sanitária, imune aos discursos triunfalistas e ufanistas da propaganda oficial.\n- **Etapa 2:** Promover a empatia e o compromisso ético: ao entrar em contato com a denúncia do 'crime de Estado', com a dor dos sertanejos e com o pessimismo compassivo de Augusto dos Anjos, o estudante aprende que a literatura é um patrimônio vivo de resistência humana, que desafia o esquecimento e educa para a solidariedade e para os direitos humanos inalienáveis."
    }
]

# Matriz determinística padrão 20 para balanceamento perfeito (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def aplicar_balanceamento(questoes):
    assert len(GABARITO_ALVO) == 60
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 49: {dict(contagem)}")
    
    questoes_balanceadas = []
    for i, q in enumerate(questoes):
        nova_q = dict(q)
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"]
        
        if alvo != orig:
            novas_alt = dict(q["alternativas"])
            texto_correto = q["alternativas"][orig]
            texto_alvo = q["alternativas"][alvo]
            
            novas_alt[alvo] = texto_correto
            novas_alt[orig] = texto_alvo
            
            nova_q["alternativas"] = novas_alt
            nova_q["gabarito"] = alvo
        else:
            nova_q["alternativas"] = dict(q["alternativas"])
            nova_q["gabarito"] = orig
            
        questoes_balanceadas.append(nova_q)
        
    return questoes_balanceadas

def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "O Pré-Modernismo I: Euclides da Cunha, a Fratura dos Sertões, Monteiro Lobato e a Poética de Augusto dos Anjos"')
    md.append('ebook_fonte: "em-lp-c49-obj1-pre-modernismo-euclides-cunha-sertoes-augusto.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Pré-Modernismo I: Euclides da Cunha, a Fratura dos Sertões, Monteiro Lobato e a Poética de Augusto dos Anjos")
    md.append("")
    
    for i, q in enumerate(questoes, 1):
        if i == 1:
            md.append("## Nível Básico (Questões 1-20)")
            md.append("")
        elif i == 21:
            md.append("## Nível Intermediário (Questões 21-40)")
            md.append("")
        elif i == 41:
            md.append("## Nível Difícil (Questões 41-60)")
            md.append("")
            
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"### Questão {i}")
        md.append("")
        md.append(q["enunciado"])
        md.append("")
        for opt in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt}) {q['alternativas'][opt]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            md.append(f"**Resolução Detalhada:**")
            md.append(q["resolucao"])
        else:
            md.append(f"**Resolução:** {q['resolucao']}")
        md.append("")
        
    md.append("## Referências")
    md.append("")
    md.append("- ANJOS, Augusto dos. *Eu e Outras Poesias*. Edição crítica de Alexei Bueno. Rio de Janeiro: Nova Aguilar, 1994.")
    md.append("- BOSI, Alfredo. *História Concisa da Literatura Brasileira*. 50. ed. São Paulo: Cultrix, 2015.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *Formação da Literatura Brasileira: Momentos Decisivos*. 14. ed. Rio de Janeiro: Ouro sobre Azul, 2014.")
    md.append("- CUNHA, Euclides da. *Os Sertões: Campanha de Canudos*. Edição crítica de Walnice Nogueira Galvão. São Paulo: Ática, 2001.")
    md.append("- LOBATO, Monteiro. *Urupês*. Edição comemorativa. São Paulo: Globo, 2008.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = aplicar_balanceamento(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # 1. Checagem preventiva contra R$
    if "R$" in conteudo_md:
        raise ValueError("ERRO: Detectada menção a R$ no conteúdo!")
        
    # 2. Checagem preventiva contra Blacklist
    blacklist = [
        r'\bsupracitad\w*\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se que a assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno tocante a\b', r'\batinente\b',
        r'\bconcernente\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind[ií]ve\w*\b', r'\binexor[aá]ve\w*\b',
        r'\bidiossincrasi\w*\b', r'\ban[aá]tema\b', r'\bprerrogativ\w*\b',
        r'\bcorrobor\w*\b', r'\bintr[ií]nsec\w*\b', r'\bextr[ií]nsec\w*\b',
        r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\bef[eê]mer\w*\b',
        r'\bmitig\w*\b', r'\bfoment\w*\b', r'\bhegem[oô]nic\w*\b',
        r'\bepistemol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b', r'\baxiol[oó]gic\w*\b',
        r'\bteleol[oó]gic\w*\b', r'\bhermen[eê]utic\w*\b', r'\bproped[eê]utic\w*\b',
        r'\bvern[aá]cul\w*\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b', r'\baqueloutro\b'
    ]
    for termo in blacklist:
        matches = re.findall(termo, conteudo_md, re.IGNORECASE)
        if matches:
            raise ValueError(f"ERRO: Detectado termo proibido da Blacklist: '{matches[0]}'")
            
    # 3. Checagem preventiva de diversidade de modelos
    prefixes = []
    for q in questoes:
        words = q["enunciado"].strip().split()
        prefix = " ".join(words[:3]).lower()
        prefixes.append(prefix)
    counts = Counter(prefixes)
    for p, c in counts.items():
        if c > 6:
            raise ValueError(f"ERRO: Falta de diversidade! Prefixo '{p}' repetiu-se {c} vezes (máximo permitido é 6).")
            
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c49.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-49-pre-modernismo-brasil-sertoes/ebooks/em-lp-c49-obj1-pre-modernismo-euclides-cunha-sertoes-augusto-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 49 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

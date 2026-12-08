# -*- coding: utf-8 -*-
"""
Script de Geração e Validação das 60 Questões de Língua Portuguesa - Ensino Médio
Capítulo 54: A Segunda Fase do Modernismo: O Romance de 30 no Sul e Sudeste, Urbanização e Sociedade
Objeto: em-lp-c54-obj1-romance-de-30-erico-verissimo-dionisio
"""

import os
import re
import subprocess
import collections

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

QUESTOES_RAW = [
    # ==========================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # ==========================================
    {
        "id": "q01",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "No contexto da Segunda Fase do Modernismo brasileiro, a ficção produzida no Sul e Sudeste distinguiu-se por:",
        "alternativas": {
            "a": "Focalizar a urbanização, a ascensão da classe média assalariada, a neurose das dívidas e a epopeia histórica regional.",
            "b": "Retratar exclusivamente a retirada sertaneja provocada pelas estiagens cíclicas do semiárido cearense.",
            "c": "Compor odes em versos alexandrinos para homenagear os generais monarquistas do império português.",
            "d": "Exaltar os costumes pastoris de pastores árcades que viviam isolados nas margens do Rio Tejo.",
            "e": "Restringir suas narrativas a fábulas infantis protagonizadas por animais falantes da mata atlântica."
        },
        "gabarito": "a",
        "resolucao": "Paralelamente ao ciclo nordestino da seca e da cana, o Romance de 30 no Centro-Sul investigou as contradições das metrópoles modernas em cidades como Porto Alegre e Rio de Janeiro."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O escritor gaúcho Érico Veríssimo (1905–1975) consolidou sua trajetória literária atuando com destaque em duas grandes vertentes:",
        "alternativas": {
            "a": "O romance urbano de costumes éticos contemporâneos e a trilogia épica histórica de formação do Sul.",
            "b": "O tratado eclesiástico canônico e a poesia simbolista em versos decassílabos clássicos.",
            "c": "A crônica policial sensacionalista e a tradução de sagas mitológicas da Escandinávia medieval.",
            "d": "O panfleto anarquista de fábrica e os sermões barrocos inspirados na oratória sagrada.",
            "e": "O relato botânico de plantas medicinais e manuais jurídicos de direito administrativo."
        },
        "gabarito": "a",
        "resolucao": "Érico Veríssimo transitou com maestria pelo romance urbano de Porto Alegre ('Caminhos Cruzados', 'Olhai os Lírios do Campo') e pela saga monumental de 'O Tempo e o Vento'."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "No romance 'Caminhos Cruzados' (1935), Érico Veríssimo inovou na técnica narrativa brasileira ao utilizar:",
        "alternativas": {
            "a": "A técnica do contraponto, justapondo dezenas de vidas simultâneas de diferentes classes sociais em Porto Alegre.",
            "b": "O monólogo dramático medieval cantado em redondilhas por jograis em feiras públicas.",
            "c": "A linguagem estritamente telegráfica sem uso de verbos de ligação ou orações coordenadas.",
            "d": "A transcrição literal de certidões de nascimento e autos de penhora judicial da corte.",
            "e": "O formato de carta aberta dirigida exclusivamente aos cônsules e embaixadores estrangeiros."
        },
        "gabarito": "a",
        "resolucao": "Inspirado em Aldous Huxley, Érico empregou o contraponto em 'Caminhos Cruzados', cruzando os destinos de ricos, remediados e miseráveis na capital gaúcha ao longo de cinco dias."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "No romance 'Olhai os Lírios do Campo' (1938), a trajetória moral do protagonista Eugênio Fontes é marcada por:",
        "alternativas": {
            "a": "Abandonar o amor autêntico de Olívia por um casamento de conveniência financeira com uma herdeira rica.",
            "b": "Recusar o diploma de medicina para trabalhar como marinheiro clandestino em navios ingleses.",
            "c": "Fundar uma fábrica automobilística com capitais obtidos em loterias da capital federal.",
            "d": "Comandar batalhões de voluntários armados durante as campanhas militares da Revolução Farroupilha.",
            "e": "Isolar-se em fazendas de gado no sertão do Chaco para traduzir textos sagrados em latim."
        },
        "gabarito": "a",
        "resolucao": "Eugênio vende sua paz ao casar-se por interesse com Eunice; a redenção moral só ocorre após a morte de Olívia, cujas cartas o ensinam a redescobrir a compaixão e o valor da vida simples."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "As cartas póstumas deixadas pela médica Olívia em 'Olhai os Lírios do Campo' inspiram-se espiritualmente em:",
        "alternativas": {
            "a": "A passagem bíblica do Sermão da Montanha sobre a beleza desinteressada dos lírios da natureza.",
            "b": "Os artigos censórios publicados pelos delegados de polícia do Departamento de Imprensa e Propaganda.",
            "c": "As regras de etiqueta aristocrática ensinadas nas academias militares da corte imperial russa.",
            "d": "Os manifestos científicos positivistas que defendiam a supremacia da indústria mecânica pesada.",
            "e": "Os decretos alfandegários que regulavam as tarifas de importação de seda no porto de Santos."
        },
        "gabarito": "a",
        "resolucao": "As cartas resgatam a advertência de Cristo contra o acúmulo cego de riquezas materiais: os lírios do campo não trabalham nem fiam, mas possuem a beleza que o dinheiro jamais compra."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A monumental trilogia histórica 'O Tempo e o Vento', de Érico Veríssimo, é composta pelos seguintes volumes:",
        "alternativas": {
            "a": "'O Continente', 'O Retrato' e 'O Arquipélago'.",
            "b": "'Vidas Secas', 'São Bernardo' e 'Angústia'.",
            "c": "'Clarissa', 'Música ao Longe' e 'Caminhos Cruzados'.",
            "d": "'Menino de Engenho', 'Doidinho' e 'Fogo Morto'.",
            "e": "'Terras do Sem-Fim', 'Cacau' e 'Capitães da Areia'."
        },
        "gabarito": "a",
        "resolucao": "'O Tempo e o Vento' abrange dois séculos da história sulina divididos nos três volumes canônicos: 'O Continente' (1949), 'O Retrato' (1951) e 'O Arquipélago' (1962)."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "Em 'O Continente', primeiro volume da trilogia 'O Tempo e o Vento', a matriarca indômita que finca raízes na terra é:",
        "alternativas": {
            "a": "Ana Terra.",
            "b": "Sinhá Vitória.",
            "c": "Dona Engrácia.",
            "d": "Conceição.",
            "e": "Leniza Mayer."
        },
        "gabarito": "a",
        "resolucao": "Ana Terra é o arquétipo da mulher fundadora do Sul: sobrevivendo à violência das invasões castelhanas e ao luto, cria sua prole e funda o povoado de Santa Fé com bravura inabalável."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O emblemático herói dionisíaco e turbulento que se casa com Bibiana Terra e morre em combate com a divisa 'Buenas e me espalho!' é:",
        "alternativas": {
            "a": "Capitão Rodrigo Cambará.",
            "b": "Coronel Horácio da Silveira.",
            "c": "Major Policarpo Quaresma.",
            "d": "Chico Bento.",
            "e": "Naziazeno Barbosa."
        },
        "gabarito": "a",
        "resolucao": "O Capitão Rodrigo Cambará é uma das figuras mais amadas da ficção nacional: valente, passional, rebelde e generoso, encarna a bravura lendária da linhagem dos Terra-Cambará."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O romance 'Os Ratos' (1935), obra-prima da ficção expressionista e psicológica brasileira, foi escrito pelo psiquiatra gaúcho:",
        "alternativas": {
            "a": "Dionélio Machado.",
            "b": "Marques Rebelo.",
            "c": "José Lins do Rego.",
            "d": "Monteiro Lobato.",
            "e": "Jorge Amado."
        },
        "gabarito": "a",
        "resolucao": "Dionélio Machado conquistou o Prêmio Machado de Assis da ABL com 'Os Ratos', romance magistral sobre o tormento financeiro e a humilhação do pequeno funcionário assalariado."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A trama de 'Os Ratos' destaca-se por sua concentração espacial e temporal, narrando em vinte e quatro horas a odisseia de:",
        "alternativas": {
            "a": "Naziazeno Barbosa em busca de 53 mil-réis para pagar a dívida do leiteiro e alimentar seu filho.",
            "b": "Um marinheiro monarquista tentando explodir as fortalezas da Baía de Guanabara durante a noite.",
            "c": "Um fazendeiro de cacau planejando a invasão armada da mata do Sequeiro Grande em Ilhéus.",
            "d": "Um seleiro revoltado tentando assassinar o delegado de polícia da feira da comarca de Pilar.",
            "e": "Dois estudantes de medicina participando de um sarau poético no Theatro Municipal paulista."
        },
        "gabarito": "a",
        "resolucao": "O drama central é o desespero de Naziazeno para conseguir o dinheiro até as quatro horas da tarde, evitando que o leiteiro corte o alimento indispensável para a sua criança."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "No pesadelo final de Naziazeno em 'Os Ratos', a imagem alucinatória que encerra a narrativa representa:",
        "alternativas": {
            "a": "Hordas asquerosas de ratos devorando as notas de dinheiro duramente conseguidas sobre a mesa.",
            "b": "Anjos celestiais descendo do firmamento com moedas de ouro para indenizar as famílias pobres.",
            "c": "Uma esquadra militar disparando tiros de canhão festivos para comemorar a vitória nas urnas.",
            "d": "A transformação pacífica de Porto Alegre em uma estância campestre onde ninguém precisava trabalhar.",
            "e": "O casamento suntuoso do protagonista com a filha do comissário geral da fazenda estadual."
        },
        "gabarito": "a",
        "resolucao": "O sonho com os ratos comendo o dinheiro é o clímax da angústia: mesmo após conseguir pagar a dívida imediata, a engrenagem predatória da miséria continuará roendo sua vida dia após dia."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "No Rio de Janeiro da década de 1930, o escritor que se destacou como cronista irônico da vida suburbana foi:",
        "alternativas": {
            "a": "Marques Rebelo.",
            "b": "Érico Veríssimo.",
            "c": "Dionélio Machado.",
            "d": "Graciliano Ramos.",
            "e": "Jorge de Lima."
        },
        "gabarito": "a",
        "resolucao": "Marques Rebelo (pseudônimo de Eddy Dias da Cruz) capturou com agilidade cinematográfica e ironia melancólica o cotidiano dos subúrbios cariocas em obras como 'A Estrela Sobe'."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "No romance 'A Estrela Sobe' (1939), de Marques Rebelo, a protagonista Leniza Mayer almeja alcançar a fama como:",
        "alternativas": {
            "a": "Cantora do rádio durante a era de ouro da música popular brasileira.",
            "b": "Professora primária em escolas agrícolas do sertão nordestino.",
            "c": "Diplomata encarregada de negociações comerciais na embaixada de Paris.",
            "d": "Enfermeira voluntária em postos de socorro nas frentes da Segunda Guerra.",
            "e": "Pintora expressionista de naturezas-mortas em galerias de arte da corte."
        },
        "gabarito": "a",
        "resolucao": "Leniza Mayer sonha com os aplausos e com o dinheiro do rádio, mas precisa enfrentar o assédio moral e fazer dolorosas concessões éticas no submundo da indústria cultural carioca."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A saga histórica de 'O Tempo e o Vento' reconstrói a formação da sociedade sulina a partir da rivalidade entre as famílias:",
        "alternativas": {
            "a": "Os Terra-Cambará e os Amaral.",
            "b": "Os Silveira e os Badaró.",
            "c": "Os Quaresma e os Jones.",
            "d": "Os Caminha e os Bittencourt.",
            "e": "Os Fontes e os Magalhães."
        },
        "gabarito": "a",
        "resolucao": "A dialética da história gaúcha é narrada pelo choque entre os Terra-Cambará (rebeldes, apaixonados, telúricos) e os Amaral (conservadores, legalistas, ligados ao poder oligárquico)."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "Na narrativa de 'Os Ratos', a recusa fria e burocrática do diretor da repartição ao pedido de empréstimo de Naziazeno é metaforizada por:",
        "alternativas": {
            "a": "A cara do homem que se fechou 'como uma gaveta de ferro'.",
            "b": "O desabrochar primaveril de botões de rosa no jardim do ministério.",
            "c": "O sorriso afetuoso de um pai que acolhe o filho pródigo com um abraço.",
            "d": "A declamação de sonetos líricos dedicados aos deuses gregos do Olimpo.",
            "e": "A distribuição voluntária de moedas de prata a todos os funcionários do balcão."
        },
        "gabarito": "a",
        "resolucao": "A metáfora mecânica da 'gaveta de ferro' sintetiza o desumanizador fechamento burocrático e a indiferença das classes dominantes diante da agonia do trabalhador comum."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O romance 'O Resto É Silêncio' (1943), de Érico Veríssimo, utiliza como detonador narrativo da análise moral da cidade:",
        "alternativas": {
            "a": "O suicídio de uma mulher desconhecida que se atira do décimo andar de um edifício no centro de Porto Alegre.",
            "b": "A invasão da capital por tropas rebeldes da Revolução Federalista que sitiam o palácio do governo.",
            "c": "A queima em praça pública de exemplares de romances modernistas por ordem do comissário da polícia.",
            "d": "O naufrágio de um paquete a vapor comercial na barra da lagoa dos Patos durante a noite.",
            "e": "A descoberta de poços de petróleo submarinos na costa marítima da província gaúcha."
        },
        "gabarito": "a",
        "resolucao": "A queda da jovem do alto do arranha-céu funciona como raio-X da sociedade: Érico acompanha as reações das testemunhas do fato, desnudando a hipocrisia de diferentes tipos humanos."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "Em 'O Continente', a personagem Bibiana Terra-Cambará atinge a velhice centenária desempenhando o papel de:",
        "alternativas": {
            "a": "Guardiã da memória viva da comunidade, transmitindo a história das lutas dos antepassados às novas gerações.",
            "b": "Líder militar encarregada de comandar os esquadrões de lanceiros durante o cerco de Santa Fé.",
            "c": "Advogada pública que defendia os interesses das companhias ferroviárias inglesas no estado.",
            "d": "Delegada especial de polícia nomeada pelo governo federal para reprimir o movimento tenentista.",
            "e": "Comerciante enriquecida que vendeu as estâncias da família para banqueiros industriais paulistas."
        },
        "gabarito": "a",
        "resolucao": "Dona Bibiana é o coração memorialístico da saga: lúcida, sentada à janela do sobrado em Santa Fé, ela une o passado guerreiro de lanças e sangue ao presente político moderno."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A originalidade da prosa de Dionélio Machado em 'Os Ratos' deve-se principalmente a:",
        "alternativas": {
            "a": "Sua formação médica como psiquiatra, permitindo registrar com precisão científica a somatização da angústia e o delírio da dívida.",
            "b": "Sua vivência como almirante de esquadra durante os combates navais da Primeira Guerra Mundial.",
            "c": "Seu empenho em compor exclusivamente romances pastoris ambientados nas colinas da Suíça.",
            "d": "Sua decisão de traduzir cantigas medievais provençais para dialetos indígenas amazônicos.",
            "e": "Sua atuação como empresário do ramo açucareiro na Zona da Mata do estado de Pernambuco."
        },
        "gabarito": "a",
        "resolucao": "Como psiquiatra experiente, Dionélio soube traduzir a humilhação monetária em reações fisiológicas do corpo (sudorese, cefaleia, sensação de sufocamento e delírio noturno)."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O cenário dos subúrbios cariocas (Tijuca, Vila Isabel e Estácio) presente nos romances de Marques Rebelo é retratado como:",
        "alternativas": {
            "a": "O espaço vivo da pequena burguesia remediada, dos dramas cotidianos, da malandragem e da busca por sobrevivência.",
            "b": "Um balneário aristocrático isolado reservado exclusivamente a príncipes imperiais em férias.",
            "c": "Uma colônia de pescadores artesanais que viviam sem conhecimento do uso da moeda corrente.",
            "d": "Uma fortaleza militar inexpugnável governada com mãos de ferro por generais de infantaria.",
            "e": "Um convento religioso silencioso onde as famílias passavam os dias dedicadas à oração contemplativa."
        },
        "gabarito": "a",
        "resolucao": "Marques Rebelo retrata o Rio de Janeiro real: a pensão humilde, o bonde lotado, as conversas nos botequins, os namoros vigiados e a luta dos suburbanos para manter a pose de respeitabilidade."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A afirmação de que a ficção de 1930 consolidou a maturidade da prosa brasileira apoia-se no fato de que:",
        "alternativas": {
            "a": "Articulou a representação crítica dos conflitos sociopolíticos da nação a inovações estéticas modernas e densidade psicológica.",
            "b": "Extinguiu todos os livros de autores estrangeiros das bibliotecas públicas para valorizar apenas o folclore.",
            "c": "Proibiu que os escritores publicassem crônicas sobre as cidades para manter o foco exclusivo no campo.",
            "d": "Restabeleceu as normas métricas de Coimbra e a obrigatoriedade da mesóclise em todos os gêneros textuais.",
            "e": "Sustentou que a boa literatura não deve expressar posições éticas para agradar a regimes autoritários."
        },
        "gabarito": "a",
        "resolucao": "A prosa de 30 aliou a ousadia técnica ocidental (contraponto, fluxo de consciência, realismo cru) à responsabilidade ética de revelar as fraturas estruturais da sociedade brasileira."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # ==========================================
    {
        "id": "q21",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A apreensão policial do romance 'Caminhos Cruzados' (1935), de Érico Veríssimo, pela ditadura do Estado Novo demonstrou que:",
        "alternativas": {
            "a": "A denúncia realista da desigualdade de classes e da miséria operária era tratada pelo regime como ameaça e subversão política.",
            "b": "O livro trazia manuscritos militares confidenciais sobre a movimentação de tropas na fronteira com o Uruguai.",
            "c": "O autor cometeu fraudes tipográficas ao utilizar tintas importadas proibidas pelos decretos alfandegários.",
            "d": "Os leitores exigiram a censura da obra em virtude de sua adesão irrestrita aos ideais monarquistas do império.",
            "e": "A narrativa violava tratados internacionais de patentes industriais de máquinas a vapor fabris."
        },
        "gabarito": "a",
        "resolucao": "O regime autoritário incomodou-se com o espelho incômodo de 'Caminhos Cruzados', que colocava lado a lado a opulência dos parasitas do dinheiro e a agonia dos trabalhadores famintos de Porto Alegre."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "Em 'Olhai os Lírios do Campo', a redenção de Eugênio Fontes após a leitura das cartas de Olívia concretiza-se na decisão de:",
        "alternativas": {
            "a": "Romper com a vida burguesa frívola e dedicar seu ofício médico ao atendimento comunitário de trabalhadores humildes nas periferias.",
            "b": "Comprar títulos de nobreza imperial nos leilões judiciais para concorrer a cargos diplomáticos na Europa.",
            "c": "Transferir sua residência para balneários aristocráticos do litoral fluminense com os lucros da herança da esposa.",
            "d": "Abandonar a medicina para se associar a agiotas da praça comercial no empréstimo de dinheiro a juros altos.",
            "e": "Exigir a internação compulsória da própria filha em orfanatos estatais para preservar seu prestígio social."
        },
        "gabarito": "a",
        "resolucao": "Eugênio abandona o cinismo das consultas caras para milionários hipócritas; sua transformação ética é a vitória do humanismo sobre o fetichismo do dinheiro."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A frase fundadora de Ana Terra em 'O Continente' ('O chão é nosso') ganha significado épico e sociológico porque:",
        "alternativas": {
            "a": "Afirma o direito sagrado à terra conquistado pelo sofrimento e pelo trabalho do colonizador contra a violência dos homens sem lei.",
            "b": "Exige a devolução compulsória de todas as pastagens sulinas às cortes da coroa real de Madri.",
            "c": "Comprova a posse legal da propriedade mediante escrituras cartorárias adquiridas na corte do Rio de Janeiro.",
            "d": "Defende a expulsão armada de todos os agricultores familiares para instalar fábricas de cerveja no vale.",
            "e": "Demonstra o conformismo passivo de uma mulher que aceitava pacificamente a dominação de bandos invasores."
        },
        "gabarito": "a",
        "resolucao": "Ana Terra crava as unhas na terra ensopada de sangue de seus familiares: ela não tem papéis de cartório, mas tem o suor, as lágrimas e o trabalho de quem ali pariu seus filhos, legitimando a posse moral do chão."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A caminhada de Naziazeno Barbosa em 'Os Ratos' pelas ruas de Porto Alegre assemelha-se estruturalmente a:",
        "alternativas": {
            "a": "Uma via-crúcis moderna e degradante em que o homem assalariado é humilhado em cada esquina pela falta de crédito financeiro.",
            "b": "Uma marcha triunfal de generais vitoriosos que recebem condecorações públicas nas sacadas da prefeitura.",
            "c": "Um passeio turístico relaxante em parques municipais para contemplar a flora exótica da primavera gaúcha.",
            "d": "Uma expedição cartográfica científica organizada pela academia militar para mapear as altitudes da serra.",
            "e": "Um cortejo religioso festivo entoando hinos sacros em comemoração ao dia da padroeira metropolitana."
        },
        "gabarito": "a",
        "resolucao": "Cada visita a um conhecido ou agiota é uma estação de calvário: Naziazeno é obrigado a gaguejar, fingir sorrisos amarelos e engolir desdéns para tentar obter uma quantia ridícula que a cidade opulenta lhe nega."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A representação da cidade em 'Os Ratos' afasta-se da visão monumental da Belle Époque ao retratar Porto Alegre como:",
        "alternativas": {
            "a": "Um espaço hostil, sufocante, marcado pelo asfalto mole de calor, ruídos mecânicos opressivos e indiferença burguesa.",
            "b": "Uma aldeia colonial idílica onde os moradores dividiam pacificamente os alimentos em mesas comunitárias.",
            "c": "Um porto marítimo tropical cercado por palmeiras imperiais e praias de areias douradas desérticas.",
            "d": "Um castelo neogótico murado habitado exclusivamente por cavaleiros medievais devotados à honra.",
            "e": "Um centro financeiro onde todas as famílias assalariadas gozavam de fartura e estabilidade bancária plena."
        },
        "gabarito": "a",
        "resolucao": "Porto Alegre em Dionélio é um monstro urbano estafante: o calor derrete o asfalto, os bondes passam barulhentos e os relógios correm impassíveis, enquanto o homem endividado caminha com a sola dos sapatos furada."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "No romance 'A Estrela Sobe', de Marques Rebelo, as concessões morais feitas por Leniza Mayer evidenciam que:",
        "alternativas": {
            "a": "Na indústria cultural nascente, o talento vocal da mulher pobre era explorado pelo cinismo mercantil patriarcal.",
            "b": "O rádio da época era administrado com total isenção ética e distribuía cachês milionários a todas as estreantes.",
            "c": "A jovem suburbana conquistou a consagração artística mantendo a pureza romântica idealizada das donzelas árcades.",
            "d": "Os diretores de emissoras de rádio pertenciam a ordens de caridade e renunciavam a lucros comerciais nas transmissões.",
            "e": "O público ouvinte exigia que as cantoras de samba residissem em mosteiros de clausura para manter a respeitabilidade."
        },
        "gabarito": "a",
        "resolucao": "Marques Rebelo desmascara o glamour do rádio nos anos 1930: para brilhar nas ondas sonoras, a jovem de classe baixa é forçada a deitar-se com locutores e empresários e a abortar o filho indesejado na clandestinidade."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A rivalidade histórica entre os Terra-Cambará e os Amaral em 'O Tempo e o Vento' simboliza politicamente:",
        "alternativas": {
            "a": "A contradição histórica entre o impulso republicano popular libertário e a dominação conservadora das oligarquias estancieiras.",
            "b": "A disputa de fronteiras territoriais entre navegadores espanhóis e piratas holandeses no Oceano Índico.",
            "c": "O conflito esportivo entre dois clubes náuticos da cidade de Porto Alegre pela posse de taças de prata.",
            "d": "A divergência teológica entre congregações jesuítas e franciscanas sobre a tradução de sermões em latim.",
            "e": "A harmonia perfeita estabelecida entre fazendeiros cafeicultores e os sindicatos fabris de operários têxteis."
        },
        "gabarito": "a",
        "resolucao": "Os Terra-Cambará são a paixão da terra, os rebeldes da Farroupilha e os combatentes da liberdade; os Amaral personificam o poder oligárquico de gabinete, as fraudes eleitorais e o mandonismo dos chefes da estância."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "Em 'Olhai os Lírios do Campo', o contraste entre o consultório elegante no centro e o hospital de periferia espelha:",
        "alternativas": {
            "a": "A cisão entre a medicina burguesa como negócio lucrativo para ricos e a prática médica como sacerdócio ético humanitário.",
            "b": "O sucesso de planos estatais de saúde que erradicaram todas as patologias pulmonares das famílias assalariadas.",
            "c": "A superioridade das instalações hospitalares do subúrbio sobre os consultórios particulares da alta burguesia.",
            "d": "A exigência dos sindicatos de que os médicos recebessem seus honorários exclusivamente em títulos de terras rurais.",
            "e": "O desinteresse dos médicos humanitários pela sorte dos doentes desvalidos que procuravam assistência gratuita."
        },
        "gabarito": "a",
        "resolucao": "Érico Veríssimo coloca a ética profissional no centro da narrativa: o consultório do centro é o templo da hipocrisia e das futilidades dos ricos; o hospital pobre de Olívia é onde a dor humana exige compaixão e coragem real."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O elemento expressionista presente na narrativa de 'Os Ratos' manifesta-se prioritariamente através de:",
        "alternativas": {
            "a": "A deformação subjetiva da realidade material sob a ótica febril e aterrorizada da mente de Naziazeno Barbosa.",
            "b": "A descrição minuciosa e desapaixonada de reações químicas celulares observadas em microscópios de laboratório.",
            "c": "A cópia fotográfica de documentos cartorários e comprovantes fiscais emitidos pelas secretarias de receita pública.",
            "d": "O emprego de poesias líricas cantadas em versos decassílabos heroicos pelos funcionários de balcões comerciais.",
            "e": "A representação da cidade de Porto Alegre como uma pintura renascentista de formas perfeitamente harmônicas."
        },
        "gabarito": "a",
        "resolucao": "O Expressionismo deita suas raízes na mente do protagonista: o medo e a vergonha distorcem os rostos dos transeuntes, aceleram o tique-taque dos relógios e convertem as sombras dos quartos em monstros ameaçadores."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A linguagem literária praticada por Marques Rebelo em seus contos e romances suburbanos destaca-se pela:",
        "alternativas": {
            "a": "Agilidade rítmica cinematográfica, cortes rápidos, diálogos coloquiais autênticos e uma ironia lúcida e despojada.",
            "b": "Sintaxe rebuscada com hipérbatos camonianos e citações obrigatórias de filósofos gregos em cada parágrafo.",
            "c": "Prolixidade monótona que descrevia em dezenas de páginas o mobiliário estático de pensões familiares.",
            "d": "Adoção compulsória de dialetos italianos arcaicos em todas as falas emitidas por comerciantes cariocas.",
            "e": "Recusa em reproduzir as gírias de rua para manter a integridade da norma culta prescritiva de Lisboa."
        },
        "gabarito": "a",
        "resolucao": "Marques Rebelo revolucionou a prosa carioca: suas frases são cortantes como cenas de cinema, os diálogos têm o balanço do falar do povo de Vila Isabel e a ironia afasta qualquer pieguice melodramática."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "Em 'O Continente', o cerco ao casarão dos Terra-Cambará pelas tropas sitiantes em Santa Fé simboliza:",
        "alternativas": {
            "a": "O ponto culminante da resistência heróica da família perante o cerco violento das forças oligárquicas autoritárias.",
            "b": "Uma manobra pacífica de treinamento militar organizada em conjunto pelas duas forças combatentes da província.",
            "c": "A celebração cívica do aniversário da proclamação da independência com desfiles de cavaleiros armados.",
            "d": "A rendição voluntária e imediata de todos os defensores da casa em troca de passagens de navio para o exterior.",
            "e": "O desinteresse dos habitantes de Santa Fé pelos conflitos políticos e militares da Revolução Federalista de 1893."
        },
        "gabarito": "a",
        "resolucao": "O episódio do Sobrado sitiado em 1895 é um dos maiores momentos da literatura brasileira: a família passa fome, bebe água choca e resiste até o limite humano contra o cerco maragato, defendendo sua honra histórica."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O drama de Eugênio Fontes em 'Olhai os Lírios do Campo' reflete o conflito ético do jovem moderno que:",
        "alternativas": {
            "a": "Sente vergonha de suas origens humildes e vende a própria dignidade moral para ser aceito na alta sociedade burguesa.",
            "b": "Lidera greves revolucionárias clandestinas contra as diretorias das companhias elétricas estaduais.",
            "c": "Dedica seus rendimentos financeiros exclusivamente à compra de manuscritos bíblicos do século doze.",
            "d": "Renuncia à herança milionária de seus antepassados para ingressar em ordens monásticas contemplativas.",
            "e": "Exige a deportação compulsória de todos os trabalhadores rurais que migravam para a capital gaúcha."
        },
        "gabarito": "a",
        "resolucao": "Eugênio sofre do mal da ascensão desumanizada: filho de alfaiate pobre, tem vergonha da casa do pai e prefere o casamento de fachada com a filha de um ricaço a construir uma vida simples com Olívia."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A humilhação social vivida por Naziazeno em 'Os Ratos' atinge o paroxismo na cena em que ele:",
        "alternativas": {
            "a": "Penhora o próprio anel de formatura em uma casa de penhores para conseguir completar o valor exigido pelo leiteiro.",
            "b": "Assalta a mão armada uma agência bancária multinacional no centro financeiro da cidade de Porto Alegre.",
            "c": "Falsifica a assinatura do ministro da fazenda para obter adiantamentos salariais no tesouro estadual.",
            "d": "Recebe uma herança milionária de um parente distante que residia nos Estados Unidos da América.",
            "e": "Desafia o leiteiro para um duelo de armas de fogo na praça da matriz da comarca metropolitana."
        },
        "gabarito": "a",
        "resolucao": "Desesperado e sem alternativas, o homem de classe média desfaz-se do último símbolo de sua dignidade pessoal — o anel de estimação —, entregando-o ao prego por uma quantia irrisória para alimentar a família."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O título 'Os Ratos' adquire na obra de Dionélio Machado uma dimensão polissêmica porque alude tanto a:",
        "alternativas": {
            "a": "Os roedores asquerosos do pesadelo final quanto aos parasitas da usura e à condição degradada do homem na urbe capitalista.",
            "b": "Os animais de estimação premiados em exposições agropecuárias municipais na serra gaúcha.",
            "c": "As cobaias científicas utilizadas exclusivamente em pesquisas de botânica da faculdade de agronomia.",
            "d": "Os pequenos animais silvestres capturados por caçadores clandestinos nas matas de coníferas sulinas.",
            "e": "Os mascotes oficiais adotados pelas academias militares durante os desfiles comemorativos da República."
        },
        "gabarito": "a",
        "resolucao": "Os ratos são a metáfora da podridão do sistema: são os agiotas sem escrúpulos, os juros escorchantes, a vergonha que rói a alma por dentro e o destino do operariado reduzido a bicho pela carência material."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A abordagem de Marques Rebelo em 'A Estrela Sobe' distancia-se de um moralismo conservador hipócrita ao:",
        "alternativas": {
            "a": "Mostrar que a conduta de Leniza Mayer resulta do desamparo econômico e da falta de alternativas da juventude periférica.",
            "b": "Exigir a condenação penal e o apedrejamento público de todas as mulheres que decidiam cantar profissionalmente.",
            "c": "Defender que as jovens de classe média deviam permanecer em clausura doméstica até o casamento arranjado.",
            "d": "Afirmar que a pobreza urbana decorria da preguiça congênita e da falta de interesse das famílias em trabalhar.",
            "e": "Comprovar a superioridade moral dos donos de emissoras de rádio sobre os compositores e artistas suburbanos."
        },
        "gabarito": "a",
        "resolucao": "Rebelo não atira pedras na protagonista: ele compreende com agudeza sociológica que Leniza é vítima da engrenagem do rádio e da miséria suburbana, onde as escolhas éticas são sufocadas pela necessidade de não passar fome."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "Em 'O Tempo e o Vento', a passagem da violência das lanças e adagas para a retórica dos discursos nos parlamentos marca:",
        "alternativas": {
            "a": "A transição do caudilhismo guerreiro arcaico para o jogo político oligárquico moderno da República Velha e Era Vargas.",
            "b": "O desaparecimento definitivo de todos os conflitos ideológicos e disputas partidárias no território gaúcho.",
            "c": "A restauração do absolutismo feudal imperial com a devolução das terras às ordens monásticas jesuíticas.",
            "d": "O fechamento de todas as faculdades de direito para impor o serviço militar obrigatório perpétuo.",
            "e": "A vitória incondicional dos povos indígenas sobre os fazendeiros e a recuperação de todas as missões."
        },
        "gabarito": "a",
        "resolucao": "Nos volumes 'O Retrato' e 'O Arquipélago', Érico mostra que os descendentes dos guerreiros já não andam a cavalo com espada na cinta: usam ternos, estudam no Rio e manipulam eleições em gabinetes ministeriais."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A figura de Maximiliano em 'Caminhos Cruzados' sintetiza o drama social do:",
        "alternativas": {
            "a": "Professor e intelectual desempregado que passa fome enquanto contempla o luxo indecente da burguesia especuladora.",
            "b": "Banqueiro milionário que utilizava recursos públicos para financiar viagens de diplomatas à Suíça.",
            "c": "Oficial do Exército encarregado de executar ordens de deportação sumária contra imigrantes italianos.",
            "d": "Comissário de polícia responsável pela censura de livros didáticos nas escolas primárias da capital.",
            "e": "Jovem monarquista que pretendia restaurar a ordem imperial mediante conspirações clandestinas."
        },
        "gabarito": "a",
        "resolucao": "Maximiliano representa o desamparo da inteligência em uma sociedade mercantilista: enquanto o especulador Teófilo engorda em mansões, o professor letrado não tem dinheiro para o café e vê sua família na miséria."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "No romance 'Os Ratos', a percepção do tempo por Naziazeno adquire caráter patológico e angustiante porque:",
        "alternativas": {
            "a": "Cada hora que passa aproxima o prazo fatal do corte do leite, transformando os relógios em instrumentos de tortura psíquica.",
            "b": "Ele sofria de uma amnésia profunda que o impedia de recordar seu próprio endereço residencial.",
            "c": "O protagonista aguardava ansiosamente a chegada do feriado bancário para viajar a estações de repouso.",
            "d": "Os relógios públicos de Porto Alegre haviam sido danificados por sabotagens anarquistas de operários.",
            "e": "O horário de verão estipulado pelo governo federal obrigou os funcionários a dobrar as jornadas de trabalho."
        },
        "gabarito": "a",
        "resolucao": "O tempo em 'Os Ratos' é o carrasco invisível: o prazo das quatro horas da tarde paira como uma guilhotina sobre a cabeça de Naziazeno, fazendo cada minuto soar com a violência de um golpe de machado."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A conexão entre a obra de Marques Rebelo e a tradição machadiana manifesta-se prioritariamente no uso de:",
        "alternativas": {
            "a": "Ironia fina, olhar cético sobre as máscaras sociais da pequena burguesia e cortes narrativos repletos de elipses.",
            "b": "Descrições ufanistas das vitórias militares da corte portuguesa nas campanhas navais da Ásia.",
            "c": "Tratados enciclopédicos sobre a classificação botânica das árvores da floresta da Tijuca.",
            "d": "Monólogos teológicos sobre a existência do purgatório redigidos segundo a escolástica medieval.",
            "e": "Sermões eclesiásticos proferidos por oradores sagrados nas escadarias da igreja da Candelária."
        },
        "gabarito": "a",
        "resolucao": "Rebelo é o continuador moderno de Machado no subúrbio: a mesma desconfiança lúcida das aparências virtuosas, a mesma ironia cortante e a arte de dizer muito através do silêncio e dos não-ditos dos diálogos."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A leitura comparativa entre o Romance de 30 nordestino e a prosa do Sul e Sudeste revela que ambos:",
        "alternativas": {
            "a": "Partilhavam o compromisso ético de desmascarar a fratura social da nação, adaptando a crítica às especificidades de cada espaço geográfico.",
            "b": "Defendiam a preservação irrestrita das estruturas agrárias tradicionais e o poder ilimitado dos chefes oligárquicos.",
            "c": "Recusavam qualquer diálogo com a linguagem coloquial para prestigiar unicamente os manuais gramaticais de Lisboa.",
            "d": "Afirmavam que a literatura brasileira atingira seu ápice definitivo com a publicação dos poemas parnasianos de Olavo Bilac.",
            "e": "Sustentavam que os escritores deviam abster-se de retratar conflitos sociais para evitar perturbações na paz pública."
        },
        "gabarito": "a",
        "resolucao": "A unidade do Romance de 30 reside em sua coragem cívica: seja no sol abrasador de Graciliano e Rachel, seja no asfalto quente de Dionélio e Marques Rebelo, a ficção nacional colocou o dedo nas feridas reais do Brasil."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # ==========================================
    {
        "id": "q41",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A análise da somatização da crise econômica em 'Os Ratos' (Dionélio Machado) estrutura-se em duas etapas de interpretação expressionista:",
        "alternativas": {
            "a": "Demonstra como a humilhação do endividamento traduz-se em sintomas corporais e aflições sensoriais reais e expõe a coisificação do indivíduo pelo poder alienador da moeda.",
            "b": "Afirma que o protagonista sofria de infecções causadas pelo consumo involuntário de águas contaminadas nos poços públicos da capital.",
            "c": "Comprova que o funcionário fingia fraqueza física perante os credores para obter a anistia judicial de suas dívidas bancárias.",
            "d": "Revela que os sintomas clínicos decorriam exclusivamente de distúrbios genéticos hereditários incuráveis segundo a medicina da época.",
            "e": "Sustenta que as alucinações de Naziazeno foram provocadas pela ingestão acidental de produtos químicos em oficinas tipográficas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o corpo como receptáculo da opressão: Dionélio descreve o calor nas solas gastas, o peso de chumbo na nuca, o martelar nas têmporas e a boca repuxada em sorriso amarelo; a falta do dinheiro não é cálculo abstrato, é sofrimento físico e dor biológica concreta.\n- **Etapa 2:** Desvelar a alienação monetária: Naziazeno vale apenas o que tem no bolso; sem os 53 mil-réis, ele é menos que um homem, é um mendigo trêmulo cuja dignidade é aniquilada pela frieza das gavetas de ferro do funcionalismo e dos agiotas da cidade burguesa."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A dimensão humanista e anticapitalista das cartas de Olívia em 'Olhai os Lírios do Campo' desdobra-se em duas etapas de crítica moral:",
        "alternativas": {
            "a": "Desmascara a ilusão burguesa de que a acumulação de honrarias materiais preenche o vazio existencial e convoca a medicina e a vida ao dever da solidariedade com os deserdados.",
            "b": "Elogia o crescimento vertiginoso dos lucros de empresas privadas de seguros de vida e previdência complementar.",
            "c": "Exige que os médicos recusem o atendimento a doentes que não comprovem rendas patrimoniais registradas em cartórios.",
            "d": "Comprova que a felicidade humana depende exclusivamente da compra compulsória de imóveis de luxo no litoral.",
            "e": "Propõe a interdição das atividades de caridade pública para forçar os trabalhadores a jornadas extras de trabalho fabril."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmontar o fetiche do sucesso burguês: Olívia mostra a Eugênio que ele 'ganhou o mundo inteiro, mas perdeu a si mesmo'; ao trocar o amor e a compaixão por posições sociais fúteis e dinheiro, tornou-se um homem cego, infeliz e endurecido.\n- **Etapa 2:** Resgatar a ética da existência: inspirando-se nos lírios do campo que vivem em plenitude sem acumular ouro, a carta ensina que o valor da vida reside em estender a mão aos que sofrem e viver simplesmente, fazendo da profissão um ato de amor fraterno."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O protagonismo fundador de Ana Terra em 'O Continente' (Érico Veríssimo) analisa-se em duas etapas de desconstrução historiográfica:",
        "alternativas": {
            "a": "Desloca o foco tradicional do heroísmo militar masculino dos caudilhos a cavalo e erige a mulher camponesa resistente e enlutada como a verdadeira viga-mestra da civilização do Sul.",
            "b": "Afirma a superioridade militar dos generais monarquistas sobre quaisquer manifestações de coragem civil de camponesas pobres.",
            "c": "Comprova que as mulheres sulinas viviam em perfeita harmonia pacífica sem sofrer ameaças de violência em tempos de guerra.",
            "d": "Demonstra que a ocupação do território gaúcho realizou-se sem conflitos através de doações filantrópicas de ordens religiosas.",
            "e": "Sustenta que as famílias pioneiras abandonaram o cultivo da terra para se dedicar exclusivamente à diplomacia internacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Superar o mito militarista: a historiografia oficial do Rio Grande do Sul costumava exaltar apenas os generais de espada em punho e as cargas de cavalaria; Érico Veríssimo mostra que por trás dos cavaleiros havia a mulher no chão de barro da choça sustentando a vida.\n- **Etapa 2:** Fincar a raiz da coragem telúrica: estuprada pelos invasores, com pai e irmão mortos, Ana Terra enterra os mortos, acolhe o filho bastardo no peito ferido e crava as unhas na terra; sua bravura é a bravura da sobrevivência que funda Santa Fé e inaugura a linhagem imortal dos Terra-Cambará."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A arquitetura do romance em contraponto em 'Caminhos Cruzados' articula-se em duas etapas de denúncia sociológica:",
        "alternativas": {
            "a": "Justapõe o cotidiano de múltiplos personagens de classes opostas em Porto Alegre e desnuda como a opulência dos especuladores convive com a miséria e a exclusão da maioria.",
            "b": "Limita o texto à narração linear dos triunfos esportivos de equipes náuticas em regatas de lagoas estaduais.",
            "c": "Proíbe qualquer referência aos dilemas éticos das figuras populares para concentrar a narrativa nas decisões ministeriais.",
            "d": "Comprova a tese de que a divisão de classes sociais em metrópoles industriais é uma ilusão inexistente no Brasil.",
            "e": "Demonstra que os operários das tecelagens gaúchas recebiam salários suficientes para adquirir palacetes burgueses."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Montar o painel polifônico: Érico Veríssimo corta a narrativa entre dezenas de casas em um mesmo dia — a mansão de Teófilo, o casebre de Maximiliano, a pensão humilde, a rua da prostituição —, criando um ritmo simultâneo e cinematográfico.\n- **Etapa 2:** Revelar a crueldade da assimetria social: o leitor percebe o escândalo ético: enquanto o especulador corrupto joga dinheiro fora e dorme em lençóis de seda, o professor culto não tem um tostão para alimentar o filho doente, desmascarando a brutalidade do capitalismo periférico."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A eficácia alegórica do pesadelo dos ratos ao final de 'Os Ratos' desdobra-se em duas etapas de sentido existencial e político:",
        "alternativas": {
            "a": "Desmistifica a conquista momentânea do dinheiro ao demonstrar que a dívida diária é um monstro insaciável que continuará devorando a paz do proletário sob o capitalismo.",
            "b": "Celebra a eliminação pacífica de pragas agrícolas nos galpões de trigo do interior da província gaúcha.",
            "c": "Comprova que o protagonista sofria de sonambulismo crônico provocado pelo consumo excessivo de café nos balcões urbanos.",
            "d": "Demonstra a decisão do Estado Novo de erradicar as notas de papel para substituí-las por pagamentos em barras de ouro puro.",
            "e": "Afirma a vitória definitiva de Naziazeno sobre todas as pressões econômicas através da aposentadoria integral compulsória."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desbaratar a ilusão do alívio: Naziazeno conseguiu os 53 mil-réis e dormiu exausto; contudo, seu inconsciente sabe a terrível verdade: amanhã o leiteiro voltará, haverá o aluguel, o açougue, a farmácia, e a tortura recomeçará do zero.\n- **Etapa 2:** Consagrar os ratos como símbolo da usura: a horda de roedores que rói as cédulas na mesa é a própria engrenagem da exploração capitalista e do subdesenvolvimento que não dá trégua ao trabalhador assalariado, transformando sua vida em uma corrida humilhante contra a fome."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A trajetória de Leniza Mayer em 'A Estrela Sobe' (Marques Rebelo) analisa-se em duas etapas de crítica à indústria cultural emergente:",
        "alternativas": {
            "a": "Revela como a mercantilização da arte do rádio exige concessões corporais e morais degradantes da mulher pobre e desmistifica o mito do sucesso fácil e meritocrático.",
            "b": "Comprova que o rádio brasileiro nos anos 1930 operava como um santuário de virtudes cívicas e preservação dos costumes tradicionais.",
            "c": "Demonstra que a ascensão dos cantores populares dependia exclusivamente do domínio técnico do canto lírico italiano clássico.",
            "d": "Evidencia a generosidade das emissoras de rádio que distribuíam lucros comerciais para as comunidades suburbanas cariocas.",
            "e": "Afirma que o mundo artístico da capital federal era imune a preconceitos de classe ou assédios machistas sobre as mulheres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Expor os bastidores venais da fama: Leniza tem talento e uma voz de ouro, mas no rádio burguês do Rio isso não basta; os diretores de programação, os locutores e os mecenas exigem seu corpo em troca de espaço na grade de transmissão.\n- **Etapa 2:** Desvelar o custo da subida: para 'a estrela subir', ela precisa passar pelo aborto clandestino, pela mentira e pela solidão dos quartos de fundos; Marques Rebelo destrona a ilusão folhetinesca da ascensão virtuosa, mostrando o preço de sangue que a sociedade cobra da mulher suburbana."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A caracterização do Capitão Rodrigo Cambará em 'O Continente' estrutura-se em duas etapas de complexidade trágica:",
        "alternativas": {
            "a": "Encarna a força dionisíaca, generosa e indômita que desafia a rigidez aristocrática e, ao mesmo tempo, sofre as contradições do herói que não se adapta à ordem pacificada da paz burguesa.",
            "b": "Representa a figura burocrática de um bacharel em direito que passava os dias assinando decretos de desapropriação de terras.",
            "c": "Demonstra a subserviência pacífica de colonos que aceitavam pacificamente as ordens de despejo emitidas pela corte imperial.",
            "d": "Comprova a adesão do protagonista aos princípios do vegetarianismo e da não-violência absoluta em tempos de guerra.",
            "e": "Evidencia o desejo do guerreiro de abandonar o Rio Grande do Sul para se dedicar ao cultivo de vinhedos na Itália."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Celebrar a vitalidade dionisíaca: Rodrigo chega a Santa Fé rompendo a monotonia provinciana; bebe, ama, toca violão, desafia o coronel Amaral, casa-se com Bibiana e luta nas coxilhas com bravura desinteressada, encarnando o calor do sangue e da liberdade popular.\n- **Etapa 2:** O desfecho trágico do guerreiro: Rodrigo é um homem das armas e do vento; não consegue prender-se à rotina doméstica ou ao cálculo burocrático; sua morte heróica nas trincheiras de Santa Fé é o destino inescapável de quem nasceu para o fogo e não para a calmaria burguesa."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A tensão dialética entre o espaço público indiferente e a agonia privada em 'Os Ratos' desdobra-se em duas etapas:",
        "alternativas": {
            "a": "Confronta a solidão asfixiante do sujeito que necessita de cinquenta e três mil-réis com o vaivém risonho e impessoal dos cafés e avenidas e expõe a incomunicabilidade na grande metrópole.",
            "b": "Demonstra que os moradores de Porto Alegre reuniam-se solidariamente para saldar as dívidas de todos os servidores da fazenda.",
            "c": "Comprova que o comércio varejista da capital fornecia alimentos de graça a qualquer família que apresentasse laudos médicos.",
            "d": "Revela a total cooperação entre os comissários de polícia e os devedores para anistiar títulos protestados em cartório.",
            "e": "Afirma a superioridade dos cafés do centro histórico como templos de meditação filosófica desinteressada de dinheiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O contraste dilacerante: Naziazeno caminha pelas ruas com a morte no peito, enquanto os homens de negócios ao seu redor riem alto nos cafés de mármore, batem colheres nas xícaras e discutem política com tranquilidade burguesa.\n- **Etapa 2:** O diagnóstico da modernidade: a metrópole capitalista transforma o semelhante em estranho; ninguém quer saber da dor do outro; o homem endividado está tão solitário no meio da multidão quanto se estivesse abandonado no centro de um deserto causticante."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O impacto da técnica do contraponto na desmistificação da ordem social em 'Caminhos Cruzados' analisa-se em duas etapas:",
        "alternativas": {
            "a": "Rompe com a ilusão de destinos individuais isolados e revela que a riqueza dos poderosos e a miséria dos deserdados são engrenagens interdependentes do mesmo organismo urbano.",
            "b": "Exige que os leitores memorizem os nomes de todas as ruas de Porto Alegre para resolver problemas matemáticos de topografia.",
            "c": "Comprova que as classes sociais viviam em mundos estanques sem qualquer ponto de atrito, contato ou influência mútua.",
            "d": "Demonstra a decisão do autor de abandonar a crítica social para compor exclusivamente crônicas de casamentos aristocráticos.",
            "e": "Afirma que a literatura de ficção deve evitar o retrato da prostituição para preservar a moral das bibliotecas escolares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Cruzar as trajetórias urbanas: na técnica de contraponto, o dinheiro ganho ilegalmente por Teófilo Magalhães em uma ponta da cidade é o mesmo que falta na mesa de Maximiliano ou que empurra Chinita para o bordel na outra ponta.\n- **Etapa 2:** Desvelar a responsabilidade coletiva: Érico Veríssimo prova ao leitor que não existem vidas 'inocentes' ou isoladas: a miséria do tuberculoso e o desespero do operário são produtos diretos do egoísmo e da corrupção dos que comandam o capital na metrópole."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O desenlace existencial em 'O Resto É Silêncio' (Érico Veríssimo) articula-se em duas etapas de análise reflexiva:",
        "alternativas": {
            "a": "Utiliza o impacto do corpo estatelado na calçada para arrancar as testemunhas de suas hipocrisias cotidianas e provoca em cada uma uma revisão dolorosa do sentido de suas próprias vidas.",
            "b": "Limita o caso à abertura de inquéritos policiais sumários que concluem pela culpabilidade de operários das obras viárias.",
            "c": "Comprova que o suicídio resultou exclusivamente de alucinações provocadas por febres tropicais sazonais na capital gaúcha.",
            "d": "Demonstra a comemoração pública dos transeuntes que aplaudiram a eficiência dos serviços municipais de limpeza urbana.",
            "e": "Afirma que a literatura dramática deve calar-se perante a morte para não desestimular o consumo comercial nas lojas de departamento."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O choque desestabilizador: uma mulher desconhecida salta para a morte em pleno centro de Porto Alegre; aquele corpo esmagado na calçada quebra a rotina mecânica de quem passava apressado para o trabalho ou para o café.\n- **Etapa 2:** A autópsia das consciências: o magistrado percebe a falsidade de seu casamento, o escritor vê a mediocridade de suas páginas, o funcionário encara seu vazio; a tragédia da desconhecida funciona como espelho que obriga a cidade inteira a fitar sua própria morte moral."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A abordagem da decadência caudilhesca em 'O Retrato' e 'O Arquipélago' (Érico Veríssimo) analisa-se em duas etapas críticas:",
        "alternativas": {
            "a": "Desmistifica a bravura romântica do gaúcho ao expor o machismo arcaico, a corrupção eleitoral e a cumplicidade da oligarquia estancieira com o autoritarismo varguista.",
            "b": "Celebra a restauração perpétua do poder das lanças e a eliminação de todas as leis constitucionais republicanas do país.",
            "c": "Comprova que os coronéis do Rio Grande do Sul governaram as províncias com respeito irrestrito aos direitos das minorias.",
            "d": "Demonstra que as disputas políticas da comarca de Santa Fé eram resolvidas através de torneios pacíficos de xadrez.",
            "e": "Afirma a superioridade das monarquias europeias sobre quaisquer tentativas de organização republicana na América do Sul."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desarmar o ufanismo gauchesco: Érico não poupa seus conterrâneos; o Dr. Rodrigo neto é um político charmoso e sedutor, mas oportunista, adúltero e conivente com fraudes e conchavos que traem o idealismo dos antepassados.\n- **Etapa 2:** Diagnosticar a agonia do patriarcado: no volume 'O Arquipélago', os velhos clãs estão falidos, as lanças viraram peças decorativas de parede e o poder mudou-se para a burocracia do Estado Novo, encerrando o ciclo dos caudilhos com uma autópsia lúcida e impiedosa da história do Sul."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A representação da usura e do mercado financeiro informal em 'Os Ratos' (Dionélio Machado) desdobra-se em duas etapas:",
        "alternativas": {
            "a": "Expõe como os agiotas e intermediários lucram com o desespero e a humilhação do trabalhador pobre e denuncia as taxas extorsivas como mecanismo cruel de escravidão pelo endividamento.",
            "b": "Elogia o papel caritativo dos credores particulares que emprestavam dinheiro sem cobrança de juros aos necessitados.",
            "c": "Comprova que o sistema financeiro oficial de Porto Alegre supria com farto crédito barato as demandas de todas as famílias.",
            "d": "Demonstra a intervenção militar imediata para confiscar os livros contábeis de todos os comerciantes do centro da cidade.",
            "e": "Afirma a necessidade de proibir o uso de moedas metálicas para restabelecer o sistema de trocas diretas de mercadorias no porto."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Descrever o submundo dos agiotas: para conseguir 53 mil-réis, Naziazeno tem de assinar papéis que cobram o dobro de volta, aceitar prazos impossíveis e engolir a arrogância de especuladores que vivem de sangrar quem não tem o que comer.\n- **Etapa 2:** Analisar a servidão moderna: Dionélio demonstra que a usura é um polvo invisível; quem entra na roda do endividamento para cobrir despesas básicas de subsistência perde a liberdade e a saúde, trabalhando eternamente apenas para engordar os ratos do capital financeiro."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A poética do despojamento suburbano em Marques Rebelo dialoga com a literatura moderna em duas etapas de realização formal:",
        "alternativas": {
            "a": "Eleva as falas cotidianas, as pequenas fraquezas e a precariedade dos bairros populares à condição de grande arte literária e recusa o artificialismo da prosa acadêmica grandiloquente.",
            "b": "Exige o retorno das regras gramaticais arcaicas do português medieval quinhentista em todas as obras de ficção moderna.",
            "c": "Defende a substituição de contos e crônicas por relatórios de engenharia sobre a pavimentação de avenidas do cais do porto.",
            "d": "Comprova que a literatura de costumes carioca deve retratar unicamente banquetes e cerimônias de investidura diplomática.",
            "e": "Sustenta que as gírias e expressões da malandragem urbana devem ser punidas com prisão pelos tribunais correcionais da capital."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Resgatar a verdade da vida comum: Marques Rebelo ensina que a grande literatura não precisa de reis, castelos ou grandes heróis; a poesia está na moça da pensão, no caixeiro do armazém, na serenata na esquina de Vila Isabel e nas pequenas dores do dia a dia.\n- **Etapa 2:** Revolucionar a linguagem urbana: com frases curtas, elipses ágeis e ritmo falado, o autor limpou a prosa das flores de plástico parnasianas, consolidando uma dicção moderna, coloquial e profundamente humana que marcou a literatura dos anos 1930."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A relação entre a formação do indivíduo e as pressões da pequena burguesia em 'Clarissa' e 'Música ao Longe' (Érico Veríssimo) analisa-se em duas etapas:",
        "alternativas": {
            "a": "Acompanha o choque sutil entre o frescor lírico da juventude provinciana e as regras hipócritas da pensão e da cidade e desenha a perda dolorosa da inocência perante o mundo adulto.",
            "b": "Comprova a tese de que a adolescência feminina deve ser disciplinada mediante internamento em colégios militares da corte.",
            "c": "Demonstra o enriquecimento veloz de jovens órfãs que investiam heranças rurais no mercado de títulos do café santista.",
            "d": "Afirma a superioridade da rotina dos cartórios públicos sobre quaisquer manifestações de sensibilidade musical ou lírica.",
            "e": "Mostra a conversão voluntária de professoras primárias a doutrinas religiosas que proibiam o contato com instrumentos musicais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O olhar puro da juventude: Clarissa chega do campo cheia de vida, curiosidade e sensibilidade musical, observando os hóspedes da modesta pensão de Porto Alegre com olhos poéticos e desarmados.\n- **Etapa 2:** O confronto com a mediocridade: aos poucos, as fofocas, os pequenos ódios, as frustrações sexuais e a decadência financeira dos adultos ao redor mancham o horizonte; a entrada na vida adulta impõe a perda da poesia mágica da infância, tema trabalhado por Érico com imensa ternura."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A memória como instrumento de soberania e identidade em 'O Continente' através de Bibiana Terra-Cambará desdobra-se em duas etapas:",
        "alternativas": {
            "a": "A personagem centenária tece a crônica oral da linhagem familiar em contraponto às versões oficiais dos governantes e consagra a sabedoria dos sobreviventes sobre a violência cega das batalhas.",
            "b": "A anciã defende que todos os documentos históricos sobre a formação do Rio Grande do Sul deveriam ser queimados.",
            "c": "Bibiana exige que seus netos abandonem a língua portuguesa para se comunicarem unicamente em espanhol platino.",
            "d": "A matriarca afirma a superioridade militar dos exércitos estrangeiros sobre os voluntários da Revolução Farroupilha.",
            "e": "A personagem confessa que sua família foi inventada por cronistas coloniais para iludir os cobradores de impostos da corte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A resistência da narrativa popular: sentada ao lado do braseiro com sua cuia de chimarrão, Dona Bibiana conta aos netos a verdade que os livros de história dos generais escondem: as lágrimas de Ana Terra, as fraquezas de Rodrigo e o preço de sangue de cada palmo de terra conquistado.\n- **Etapa 2:** A vitória da vida sobre a morte: as espadas enferrujam, os canhões calam-se e os generais morrem; o que permanece vivo e soberano através dos séculos é a palavra da matriarca, que mantém acesa a chama da identidade de um povo."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A técnica de concentração das ações em vinte e quatro horas em 'Os Ratos' (Dionélio Machado) potencializa esteticamente a obra ao:",
        "alternativas": {
            "a": "Impedir qualquer dispersão temática e prender o leitor ao ritmo sufocante da contagem regressiva da angústia humana na urbe moderna.",
            "b": "Obrigar o autor a suprimir qualquer reflexão psicológica das personagens para registrar unicamente horários de trens.",
            "c": "Comprovar a tese médica de que os transtornos mentais duram rigorosamente um único dia na vida dos indivíduos assalariados.",
            "d": "Demonstrar a impossibilidade de retratar a vida de funcionários públicos em narrativas que ultrapassem uma semana de duração.",
            "e": "Atender a determinações censórias do Departamento de Imprensa e Propaganda que limitavam o tamanho dos romances publicados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Construir a armadilha do tempo: ao fechar o romance entre uma manhã e a manhã seguinte, Dionélio não permite escapatórias; o leitor caminha colado a Naziazeno sob o mesmo sol sufocante, sentindo a mesma pressa e a mesma vergonha a cada relógio que avança.\n- **Etapa 2:** Elevar o banal ao trágico clássico: a concentração temporal dá à prosa a tensão das tragédias gregas; não há tempo para respirar, o destino do homem está em jogo em uma moeda de 53 mil-réis e a angústia torna-se uma experiência estética quase insuportável."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A representação da decadência social e do compadrio burocrático na ficção urbana de 1930 revela que:",
        "alternativas": {
            "a": "O aparelho estatal nas capitais funcionava como um labirinto de favorecimentos, humilhações e salários aviltantes que mantinha o servidor na indigência.",
            "b": "O serviço público no Brasil era regido por rigorosos concursos de mérito que asseguravam enriquecimento imediato a todos os aprovados.",
            "c": "Os diretores de repartições sacrificavam seus próprios patrimônios particulares para financiar a educação dos filhos dos escreventes.",
            "d": "As repartições públicas haviam sido desativadas pelo governo de Vargas para transferir o atendimento civil para as igrejas.",
            "e": "Os funcionários modestos tinham poder de veto sobre as decisões orçamentárias emitidas pelos ministros de Estado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmascarar o mito da segurança pública: tanto em Naziazeno ('Os Ratos') quanto em Luís da Silva ('Angústia') e Maximiliano ('Caminhos Cruzados'), o funcionalismo modesto é o purgatório da classe média: ganha-se uma miséria, depende-se do favor do chefe e vive-se com a corda no pescoço.\n- **Etapa 2:** Denunciar o compadrio estrutural: quem não tem padrinho influente, carta de recomendação de coronel ou subserviência rasteira é tratado como lixo; a burocracia estatal aparece na ficção de 30 como uma engrenagem fria que humilha quem trabalha e premia os parasitas do poder."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "O conflito ético central de 'Olhai os Lírios do Campo' permanece contemporâneo porque interpela o leitor sobre:",
        "alternativas": {
            "a": "A escolha fundamental entre viver a plenitude do afeto e da solidariedade humana ou submeter a própria existência à corrida cega pelo consumo e pelo status burguês.",
            "b": "A necessidade de escolher quais raças de gado leiteiro devem ser importadas para aumentar a produção pecuária no interior.",
            "c": "A conveniência de contrair matrimônios arranjados exclusivamente entre famílias de diplomatas internacionais.",
            "d": "A obrigação legal de os médicos cobrarem honorários antecipados antes de realizar qualquer procedimento emergencial.",
            "e": "O dever moral de banir a leitura de romances reflexivos para priorizar manuais de contabilidade de empresas financeiras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O dilema eterno do homem moderno: Eugênio Fontes é o espelho de quem se mata de trabalhar para ter o carro do ano, a roupa da moda e os elogios dos ricos, descobrindo tarde demais que trocou o amor verdadeiro e o riso da filha por quinquilharias materiais.\n- **Etapa 2:** O chamado à humanização: as palavras de Olívia continuam ecoando com força: a vida é breve e o dinheiro não compra a paz da consciência; a verdadeira grandeza humana reside em amar, estender a mão a quem precisa e saber contemplar a beleza dos lírios sem se deixar envenenar pela ganância."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A singularidade da obra de Érico Veríssimo no panorama da literatura brasileira reside em sua capacidade de:",
        "alternativas": {
            "a": "Unir a fluência narrativa envolvente e acessível ao grande público ao rigor formal inovador e a um compromisso inegociável com a liberdade contra todas as formas de tirania.",
            "b": "Compor exclusivamente poemas herméticos em latim arcaico destinados a círculos fechados de filólogos acadêmicos.",
            "c": "Defender a censura prévia de livros e manifestos artísticos como política essencial de estabilidade governamental.",
            "d": "Subordinar sua criação ficcional às diretrizes partidárias emitidas pela ditadura do Estado Novo varguista.",
            "e": "Recusar a observação da sociedade brasileira para se dedicar à cópia literal de novelas de cavalaria ibéricas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A virtude do contador de histórias: Érico tinha o dom supremo da narrativa: sabia prender o leitor da primeira à última página com personagens inesquecíveis, sem jamais cair no hermetismo pedante que afasta o leitor comum dos livros.\n- **Etapa 2:** A firmeza da bússola moral: sua acessibilidade nunca significou fraqueza estética ou política; Érico peitou a censura de Vargas, enfrentou a ditadura militar de 1964 com coragem destemida e legou obras capitais onde a dignidade, a empatia e a liberdade humana resplandecem acima de tudo."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-erico-verissimo-dionisio",
        "enunciado": "A integração do Romance de 30 do Sul e Sudeste ao patrimônio cultural brasileiro consolida a percepção de que a nação:",
        "alternativas": {
            "a": "É um mosaico complexo de identidades regionais cujas fraturas urbanas e históricas foram retratadas por uma literatura madura, desmistificadora e solidária.",
            "b": "Possui uma cultura homogênea e pacificada onde inexistem conflitos de classe ou contradições regionais estruturais.",
            "c": "Deveria abolir a literatura de ficção regional para adotar exclusivamente romances traduzidos de metrópoles europeias.",
            "d": "Superou todos os dilemas de desigualdade social e neurose financeira com a modernização industrial da década de 1930.",
            "e": "Limita sua memória cultural aos acontecimentos militares ocorridos na corte do Rio de Janeiro durante o império."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a visão unívoca do país: o Brasil não é apenas o sertão das secas ou o litoral das praias; é também o pampa das lutas fundadoras, a metrópole da neurose assalariada em Porto Alegre e o subúrbio malandro e sofrido do Rio de Janeiro.\n- **Etapa 2:** Consagrar a maturidade da ficção: ao abarcar a totalidade das dores e contradições do povo brasileiro — do vaqueiro ao funcionário público endividado —, a Geração de 30 do Centro-Sul completou a radiografia do país real, entregando à literatura uma força de consciência e cidadania que permanece viva e atuante."
    }
]

def balancear_questoes():
    distribuicao = collections.Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 54: {dict(distribuicao)}")
    
    questoes_finais = []
    letras = ['a', 'b', 'c', 'd', 'e']
    
    for i, q in enumerate(QUESTOES_RAW):
        alvo = GABARITO_ALVO[i]
        alt_original = q["alternativas"]
        correta_texto = alt_original[q["gabarito"]]
        
        incorretas = [alt_original[k] for k in letras if k != q["gabarito"]]
        
        novas_alts = {}
        idx_incorretas = 0
        for l in letras:
            if l == alvo:
                novas_alts[l] = correta_texto
            else:
                novas_alts[l] = incorretas[idx_incorretas]
                idx_incorretas += 1
                
        nova_q = {
            "id": q["id"],
            "habilidade": q["habilidade"],
            "dificuldade": q["dificuldade"],
            "objeto": q["objeto"],
            "enunciado": q["enunciado"],
            "alternativas": novas_alts,
            "gabarito": alvo,
            "resolucao": q["resolucao"]
        }
        questoes_finais.append(nova_q)
        
    return questoes_finais

def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "O Romance de 30 no Sul e Sudeste (Érico Veríssimo, Dionélio Machado, Marques Rebelo e a Prosa Urbana)"')
    md.append('ebook_fonte: "em-lp-c54-obj1-romance-de-30-erico-verissimo-dionisio.md"')
    md.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    md.append('total_exercicios: 60')
    md.append('distribuicao:')
    md.append('  basico: 20')
    md.append('  intermediario: 20')
    md.append('  dificil: 20')
    md.append("---\n")
    
    md.append("# Exercícios: O Romance de 30 no Sul e Sudeste: Urbanização e Sociedade\n")
    
    # Bloco Básico
    md.append("## Nível Básico (Questões 1-20)\n")
    for q in questoes[:20]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Bloco Intermediário
    md.append("## Nível Intermediário (Questões 21-40)\n")
    for q in questoes[20:40]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Bloco Difícil
    md.append("## Nível Difícil (Questões 41-60)\n")
    for q in questoes[40:]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:**\n{q['resolucao']}\n")
        
    md.append("## Referências Bibliográficas\n")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *A passagem do dois ao três: sobre O Tempo e o Vento*. In: *Vários escritos*. 4. ed. São Paulo: Duas Cidades, 2004.")
    md.append("- MACHADO, Dionélio. *Os ratos*. Rio de Janeiro: Editora Guanabara, 1935. Edição crítica: São Paulo: Companhia das Letras, 2004.")
    md.append("- REBELO, Marques. *A estrela sobe*. Rio de Janeiro: José Olympio, 1939. Edição comemorativa: São Paulo: Global, 2017.")
    md.append("- VERÍSSIMO, Érico. *Caminhos cruzados*. Porto Alegre: Editora Globo, 1935. Edição de bolso: São Paulo: Companhia das Letras, 2005.")
    md.append("- VERÍSSIMO, Érico. *Olhai os lírios do campo*. Porto Alegre: Editora Globo, 1938. Edição comentada: São Paulo: Companhia das Letras, 2005.")
    md.append("- VERÍSSIMO, Érico. *O tempo e o vento: O continente*. Porto Alegre: Editora Globo, 1949. Edição crítica: São Paulo: Companhia das Letras, 2004.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = balancear_questoes()
    conteudo = gerar_markdown(questoes)
    
    # 1. Filtro Preventivo de Blacklist
    blacklist = [
        r'\bsupracitad\w*\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se que a assertiva\b',
        r'\bassertiva\w*\b', r'\bmormente\b', r'\bno tocante a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind[ií]ve\w*\b', r'\binexor[aá]ve\w*\b',
        r'\bidiossincrasia\w*\b', r'\ban[aá]tema\w*\b', r'\bprerrogativa\w*\b',
        r'\bcorrobor\w*\b', r'\bintr[ií]nsec\w*\b', r'\bextr[ií]nsec\w*\b',
        r'\bdicotomia\w*\b', r'\bsubjacente\w*\b', r'\bef[eê]mer\w*\b',
        r'\bmitigar\w*\b', r'\bfomentar\w*\b', r'\bhegem[oô]nic\w*\b',
        r'\bepistemol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b', r'\baxiol[oó]gic\w*\b',
        r'\bteleol[oó]gic\w*\b', r'\bhermen[eê]utic\w*\b', r'\bproped[eê]utic\w*\b',
        r'\bvern[aá]cul\w*\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b', r'\baqueloutro\w*\b'
    ]
    for termo in blacklist:
        matches = re.findall(termo, conteudo, re.IGNORECASE)
        if matches:
            raise ValueError(f"ERRO: Detectado termo proibido da Blacklist: '{matches[0]}'")
            
    # 2. Filtro de Cifrão R$
    if "R$" in conteudo:
        raise ValueError("ERRO: Detectada menção proibida a 'R$'. Use 'reais' ou 'centavos'.")
        
    # 3. Filtro de Diversidade de Abertura de Enunciados
    prefixos = []
    for q in questoes:
        words = q["enunciado"].strip().split()
        prefixo = " ".join(words[:3]).lower()
        prefixos.append(prefixo)
    contagem_prefixos = collections.Counter(prefixos)
    for pref, count in contagem_prefixos.items():
        if count > 6:
            raise ValueError(f"ERRO: Prefixo de enunciado '{pref}' repete-se {count} vezes (limite máximo é 6)!")

    # 4. Salvar Rascunho Temporário
    draft_path = "temp_draft_lp_em_c54.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # 5. Executar o Validador Oficial da Educamob
    target_path = "content/medio/volume-unico/lingua-portuguesa/cap-54-modernismo-2-fase-romance-30-sul-sudeste/ebooks/em-lp-c54-obj1-romance-de-30-erico-verissimo-dionisio-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:\n", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 54 validado e salvo com sucesso em {target_path}!")

if __name__ == "__main__":
    validar_e_gerar()

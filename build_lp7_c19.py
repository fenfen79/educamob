# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 19: A Crônica Literária, Humorística e Lírica (7º Ano - Língua Portuguesa)
Habilidades: EF67LP28, EF69LP46, EF69LP49
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis com resoluções em duas etapas)
Gabarito equilibrado: 12 A, 12 B, 12 C, 12 D, 12 E
"""

import sys
import difflib

# Gabaritos equilibrados (12 A, 12 B, 12 C, 12 D, 12 E)
gabaritos = [
    # Q01 - Q20 (Básicas): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    # Q21 - Q40 (Intermediárias): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    # Q41 - Q60 (Difíceis): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E"
]

raw_questions = [
    # =============================================================
    # BÁSICO (Q01 - Q20)
    # =============================================================
    # Q01 (A)
    (
        "Qual autor brasileiro é amplamente consagrado pela crítica como o maior mestre da crônica lírica nacional?",
        [
            "Rubem Braga, autor de clássicos como 200 Crônicas Escolhidas.",
            "William Shakespeare, com peças teatrais de tragédia barroca.",
            "Júlio Verne, conhecido por romances de viagens pelo espaço sideral.",
            "Homero, compositor dos poemas épicos da Grécia clássica antiga.",
            "Isaac Newton, pesquisador das leis mecânicas da gravitação universal."
        ],
        "Rubem Braga elevou a crônica à mais alta poesia em prosa da literatura brasileira."
    ),
    # Q02 (B)
    (
        "O que significa a expressão 'literatura ao rés-do-chão' cunhada por Antonio Candido para definir a crônica?",
        [
            "Um texto que trata de batalhas espaciais em planetas distantes.",
            "A literatura voltada aos fatos banais e miudezas do cotidiano na calçada.",
            "Uma obra técnica de geologia que analisa camadas profundas de rochas.",
            "Um conjunto de instruções de limpeza para pisos de cerâmica e madeira.",
            "Uma compilação de leis sobre o valor de impostos de terrenos urbanos."
        ],
        "A crônica trata da vida no nível da calçada (rés-do-chão), das miudezas que os grandes tratados ignoram."
    ),
    # Q03 (C)
    (
        "Por que a crônica é considerada um gênero textual híbrido na tradição comunicativa?",
        [
            "Porque é redigida em dois idiomas estrangeiros ao mesmo tempo.",
            "Porque mistura tabelas financeiras com ilustrações de histórias em quadrinhos.",
            "Porque transita entre o suporte jornalístico imediato e a sensibilidade literária.",
            "Porque exige a assinatura conjunta de dois autores de partidos políticos opostos.",
            "Porque é impressa simultaneamente em papel vegetal e tecido de algodão."
        ],
        "A crônica une o gancho temporal do jornalismo ao trabalho estético e poético da literatura."
    ),
    # Q04 (D)
    (
        "Qual é a matéria-prima temática predominante utilizada pelos cronistas para construir seus textos?",
        [
            "Grandes guerras nucleares travadas entre superpotências mundiais.",
            "Fórmulas matemáticas complexas para o cálculo de órbitas de foguetes.",
            "Decisões diplomáticas tomadas em assembleias das Nações Unidas.",
            "Acontecimentos simples e rotineiros do dia a dia, como conversas e passeios.",
            "Descobertas arqueológicas de fósseis de dinossauros em desertos remotos."
        ],
        "O cronista parte do detalhe comum (um café, um ônibus perdido, uma flor na calçada) para refletir sobre a vida."
    ),
    # Q05 (E)
    (
        "Como se caracteriza o tom de voz do narrador na maioria das crônicas literárias modernas?",
        [
            "Distante, agressivo e ameaçador, com o objetivo de assustar o leitor.",
            "Burocrático e frio, com enumeração de números de leis e decretos oficiais.",
            "Comandante militar com ordens ríspidas de cumprimento obrigatório de tarefas.",
            "Enigmático e sombrio, recusando qualquer contato amistoso com a turma.",
            "Confidencial e cúmplice, conversando em primeira pessoa como quem senta à mesa de café."
        ],
        "A crônica estabelece um pacto de amizade íntima e confidencialidade afetiva com o leitor."
    ),
    # Q06 (A)
    (
        "Qual tipo de crônica narra uma pequena história com personagens rápidos, diálogo ágil e desfecho espirituoso?",
        [
            "Crônica narrativa, estruturada em torno de uma ação curta cotidiana.",
            "Crônica científica pura, composta exclusivamente por gráficos de laboratório.",
            "Crônica histórica medieval, relatando a coroação de monarcas antigos.",
            "Crônica legislativa, que reproduz o texto de portarias de prefeituras.",
            "Crônica meteorológica, que informa apenas os índices de umidade do ar."
        ],
        "A crônica narrativa apoia-se em um pequeno enredo do cotidiano com início, meio e desfecho rápido."
    ),
    # Q07 (B)
    (
        "Em que modalidade de crônica predominam a nostalgia, a poesia das coisas simples e as memórias afetivas?",
        [
            "Crônica esportiva de campeonatos de velocidade em autódromos.",
            "Crônica lírica, focada na emoção íntima e na musicalidade da prosa.",
            "Crônica policial, que apura furtos em agências bancárias da metrópole.",
            "Crônica parlamentar, que anota discursos de oradores em assembleias.",
            "Crônica contábil, destinada à auditoria de despesas de escritórios."
        ],
        "A crônica lírica aproxima a prosa da poesia, explorando a contemplação, a beleza e a saudade."
    ),
    # Q08 (C)
    (
        "Como atua a ironia na crônica humorística clássica de costumes (como nos textos de Luis Fernando Verissimo)?",
        [
            "Ofendendo de forma agressiva e desrespeitosa as minorias comunitárias.",
            "Substituindo as palavras do texto por termos científicos em língua latina.",
            "Satirizando com afeto e bom humor as manias, contradições e fraquezas humanas.",
            "Cancelando a narrativa para apresentar um tratado sobre técnicas de pintura a óleo.",
            "Obrigando que a audiência decore o nome de todos os presidentes do país."
        ],
        "A ironia afetuosa faz o leitor rir de suas próprias manias e contradições do dia a dia."
    ),
    # Q09 (D)
    (
        "No século XIX, qual era o espaço original ocupado pelas crônicas nas primeiras páginas dos jornais diários?",
        [
            "O obituário destinado aos avisos de falecimento de famílias nobres.",
            "A página de classificados com anúncios de venda de imóveis rurais.",
            "O caderno de esportes dedicado aos resultados de regatas marítimas.",
            "O folhetim de rodapé, texto leve publicado na parte inferior da primeira folha.",
            "A capa de ilustrações técnicas com diagramas de máquinas a vapor."
        ],
        "O folhetim de rodapé comentava a vida social da cidade com charme e leveza estilística."
    ),
    # Q10 (E)
    (
        "O que o cronista busca despertar no leitor ao transformar um fato corriqueiro em matéria literária?",
        [
            "O desejo de comprar imediatamente novos produtos anunciados na televisão.",
            "A vontade de abandonar os livros escolares para viver em isolamento em florestas.",
            "O impulso de memorizar regras gramaticais sem compreender o sentido das frases.",
            "A desconfiança rancorosa contra todas as pessoas que transitam pelas ruas.",
            "O encantamento com a vida simples e a capacidade de enxergar beleza nas pequenas coisas."
        ],
        "A crônica convida a pausar o ritmo acelerado e valorizar a poesia viva das coisas simples."
    ),
    # Q11 (A)
    (
        "Qual é a diferença básica de objetivo comunicativo entre uma notícia de jornal e uma crônica?",
        [
            "A notícia foca na informação objetiva de fatos; a crônica foca na reflexão e na sensibilidade.",
            "A notícia é redigida em versos poéticos rimados e a crônica usa apenas números cardinais.",
            "A notícia circula exclusivamente em livros caros e a crônica em panfletos de feiras.",
            "A notícia expressa as emoções confessionais do autor e a crônica é sempre impessoal.",
            "A notícia proíbe o uso de verbos de ação e a crônica dispensa adjetivos qualificadores."
        ],
        "A notícia informa com imparcialidade; a crônica recria o acontecimento pelo olhar subjetivo e literário."
    ),
    # Q12 (B)
    (
        "Como a crônica dissertativa ou filosófica costuma se estruturar a partir de uma cena do cotidiano?",
        [
            "Descrevendo detalhadamente as peças de motores automotivos em oficinas mecânicas.",
            "Partindo de um detalhe corriqueiro para propor uma reflexão existencial sobre a sociedade.",
            "Narrando uma aventura espacial de tripulantes que viajam para galáxias vizinhas.",
            "Apresentando o balanço patrimonial de empresas que atuam no comércio exterior.",
            "Listando nomes botânicos de árvores frutíferas cultivadas em pomares do interior."
        ],
        "A crônica dissertativa utiliza a faísca do fato banal para formular indagações sobre a condição humana."
    ),
    # Q13 (C)
    (
        "Em um conto ou crônica, o que caracteriza a interpelação direta ao leitor ('leitor amigo, você já reparou...')?",
        [
            "Uma agressão verbal com o propósito de humilhar quem comprou o exemplar.",
            "Um erro tipográfico cometido pelos diagramadores na hora da paginação digital.",
            "Um recurso estilístico de diálogo que estabelece cumplicidade e intimidade na leitura.",
            "Uma exigência judicial para que a plateia assine um documento de concordância.",
            "Uma tentativa de interromper a história para que o público troque de livro."
        ],
        "Chamar o leitor para o diálogo cria laço fraterno e reforça a conversa confidencial da crônica."
    ),
    # Q14 (D)
    (
        "Quem assina a consagrada obra 'O Menino no Espelho', marcando a literatura nacional com memórias afetivas da meninice?",
        [
            "O escritor modernista paulista Oswald de Andrade em seus manifestos artísticos.",
            "O contista norte-americano Edgar Allan Poe em suas narrativas de terror gótico.",
            "O romancista britânico Arthur Conan Doyle com os enigmas do detetive de Londres.",
            "O escritor mineiro Fernando Sabino, mestre do humor afetuoso e das memórias familiares.",
            "O poeta romântico Castro Alves em suas obras de denúncia contra o tráfico negreiro."
        ],
        "Fernando Sabino celebrou a infância e o cotidiano urbano com crônicas leves, elegantes e nostálgicas."
    ),
    # Q15 (E)
    (
        "Por qual motivo a crônica literária é frequentemente classificada como um texto de 'fôlego curto'?",
        [
            "Porque os cronistas sofrem de problemas respiratórios comprovados por laudos médicos.",
            "Porque o regulamento de trânsito proíbe que textos jornalísticos passem de dez palavras.",
            "Porque os leitores de jornais leem as páginas enquanto correm em maratonas esportivas.",
            "Porque a editora cobra taxas financeiras por cada frase adicionada nos parágrafos.",
            "Porque se concentra em um único instante, cena ou memória breve, sem a complexidade de um romance."
        ],
        "O fôlego curto traduz a concisão da crônica: captura um instante fugaz em poucas páginas."
    ),
    # Q16 (A)
    (
        "O que a linguagem conotativa e metafórica acrescenta ao relato de uma cena simples na crônica?",
        [
            "Camadas poéticas de sentido, transformando a observação comum em experiência estética.",
            "Dificuldade de leitura que afasta os estudantes das bibliotecas das escolas públicas.",
            "Excesso de erudição jurídica que impede o entendimento dos fatos narrados pelo autor.",
            "A necessidade de consultar balanços financeiros de empresas de transporte rodoviário.",
            "A anulação das emoções humanas para privilegiar dados numéricos de laboratório."
        ],
        "A metáfora enriquece o olhar, permitindo ver no cotidiano dimensões profundas e poéticas."
    ),
    # Q17 (B)
    (
        "Qual é o papel da autoironia na voz do cronista em narrativas humorísticas cotidianas?",
        [
            "Demonstrar superioridade moral e intelectual em relação a todos os seus vizinhos.",
            "Rir de si mesmo e de seus próprios tropeços, desarmando a arrogância e aproximando o leitor.",
            "Fazer o público acreditar que o autor é um cientista infalível em todas as matérias.",
            "Pedir desculpas aos leitores por não saber escrever romances de grande extensão.",
            "Tentar enganar a fiscalização de tributos da secretaria de fazenda do município."
        ],
        "Rir das próprias fraquezas humaniza o cronista e estabelece conexão empática imediata com o leitor."
    ),
    # Q18 (C)
    (
        "Em crônicas urbanas, a cidade onde o autor reside costuma aparecer configurada como:",
        [
            "Um mapa geográfico abstrato com apenas coordenadas de latitude e longitude sem pessoas.",
            "Uma floresta selvagem sem nenhuma construção civil ou sistema de iluminação pública.",
            "Um organismo vivo, cenário pulsante onde se cruzam destinos anônimos e sentimentos comuns.",
            "Um território fechado onde é proibido caminhar nas calçadas durante a luz do sol.",
            "Um conjunto de indústrias pesadas que funcionam sem a presença de operários humanos."
        ],
        "A cidade na crônica é palco caloroso de encontros, esquinas pitorescas e histórias de pessoas simples."
    ),
    # Q19 (D)
    (
        "Ao finalizar uma crônica com um desfecho reflexivo, o que o escritor costuma proporcionar ao leitor?",
        [
            "A obrigação de decorar todas as datas citadas nos parágrafos da narrativa escolar.",
            "A ordem expressa de que o leitor mude de profissão antes do amanhecer do dia seguinte.",
            "A certeza de que a literatura é uma atividade puramente comercial sem valor humano.",
            "Um momento de pausa e meditação, ampliando a compreensão sobre a própria existência.",
            "A necessidade de comprar novos dicionários para decifrar gírias regionais antigas."
        ],
        "O fecho reflexivo ilumina o pequeno fato narrado, conectando-o a sentimentos e verdades universais."
    ),
    # Q20 (E)
    (
        "Qual é a importância pedagógica de ler e produzir crônicas nas turmas de 7º ano do Ensino Fundamental?",
        [
            "Aprender a redigir contratos complexos de locação imobiliária com cláusulas de multa.",
            "Substituir o estudo da ciência por relatos puramente humorísticos sem compromisso.",
            "Decorar nomes de autores clássicos para responder perguntas rápidas em programas de rádio.",
            "Eliminar a necessidade de consultar manuais de pontuação sintática e ortografia oficial.",
            "Sensibilizar o olhar para o mundo cotidiano, valorizar a própria voz e aprimorar a escrita empática."
        ],
        "A crônica educa a sensibilidade, apura a observação das pessoas e encoraja a autoria autêntica e afetuosa."
    ),

    # =============================================================
    # INTERMEDIÁRIO (Q21 - Q40)
    # =============================================================
    # Q21 (A)
    (
        "Considere: 'A notícia dizia que a chuva caiu com intensidade de 20 mm. Mas para mim a chuva foi o perfume da terra molhada trazendo de volta a infância'. O trecho ilustra:",
        [
            "A transfiguração do fato jornalístico objetivo em matéria lírica de memória afetiva.",
            "Uma contradição meteorológica grave que anula a validade das previsões do tempo.",
            "A incapacidade do cronista de compreender números e unidades de medidas físicas.",
            "Um erro de informação jornalística passível de retificação na edição seguinte.",
            "Uma tentativa de vender guarda-chuvas para pedestres que caminhavam na avenida."
        ],
        "O autor toma o dado factual frio e o recria através da memória sensorial e lírica da infância."
    ),
    # Q22 (B)
    (
        "Um cronista relata o diálogo com um taxista sobre o trânsito da cidade e conclui rindo de sua própria impaciência. Essa crônica combina:",
        [
            "Linguagem teatral clássica em verso alexandrino com figuras de mitologia grega.",
            "Elemento narrativo do cotidiano urbano, diálogo coloquial ágil e humor com autoironia.",
            "Relatório técnico de engenharia de tráfego com propostas de instalação de viadutos.",
            "Crítica virulenta contra motoristas profissionais com exigência de cancelamento de licenças.",
            "Discurso normativo imperativo próprio de textos de decretos do poder executivo."
        ],
        "A cena urbana corriqueira ganha leveza através da conversa natural e do riso franco das próprias falhas."
    ),
    # Q23 (C)
    (
        "Analise: 'O homem entrou na cafeteria moderna e pediu um simples pingado, sendo recebido com um discurso sobre grãos aerados a vapor'. O humor nasce:",
        [
            "Da superioridade demonstrada pelos clientes que conhecem termos da língua inglesa.",
            "Do fato de a cafeteria estar localizada em um aeroporto internacional sem clientes.",
            "Do choque entre a sofisticação pretensiosa do cardápio e a simplicidade tradicional do pedido.",
            "Da falta de xícaras de porcelana para servir bebidas quentes durante a manhã.",
            "Da ordem governamental que proíbe o consumo de cafeína em centros urbanos."
        ],
        "O cômico surge do descompasso entre a afetação artificial da moda e o desejo genuíno e simples da pessoa."
    ),
    # Q24 (D)
    (
        "Em uma crônica lírica de Rubem Braga, a contemplação de um passarinho pousado no parapeito do terraço simboliza:",
        [
            "O desespero dos habitantes da metrópole que sofrem com a falta de produtos agrícolas.",
            "Uma infração às normas ambientais sobre a criação de aves silvestres em apartamentos.",
            "A necessidade imediata de dedetização das fachadas de prédios de bairros litorâneos.",
            "A resistência da beleza e da liberdade da natureza em meio ao concreto das cidades cinzentas.",
            "A certeza de que as construções urbanas modernas impedem o voo de animais alados."
        ],
        "A ave no parapeito encarna a ternura, o alívio poético e a vida natural desafiando a frieza do cimento."
    ),
    # Q25 (E)
    (
        "Qual é o efeito do emprego de frases curtas e ritmo fluido na estrutura sintática da crônica?",
        [
            "Dificultar a leitura por estudantes que não possuem dicionários de sinônimos à mão.",
            "Fazer o texto parecer um manual de instruções mecânicas para montagem de armários.",
            "Obrigar que os professores de língua portuguesa façam análises sintáticas complexas.",
            "Demonstrar que o autor desconhecia as regras de subordinação oracional composta.",
            "Imprimir leveza, oralidade culta e musicalidade, favorecendo a sensação de conversa espontânea."
        ],
        "A sintaxe enxuta e ritmada simula a fluidez de um bate-papo elegante entre velhos conhecidos."
    ),
    # Q26 (A)
    (
        "Um estudante redige: 'Ontem vi uma senhora ajudando um cachorrinho manco a atravessar a rua. Pensei em como a bondade resiste em silêncio'. Esse texto é:",
        [
            "Uma crônica lírico-reflexiva que extrai uma lição de humanidade de um gesto corriqueiro.",
            "Uma reportagem investigativa sobre o abandono de animais domésticos no município.",
            "Um boletim de ocorrência lavrado na delegacia de proteção ao meio ambiente local.",
            "Um conto de ficção científica ambientado em metrópoles do próximo milênio.",
            "Um comunicado comercial de produtos veterinários para animais de pequeno porte."
        ],
        "O flagrante breve na rua serve como ponto de partida para meditar sobre a empatia silenciosa no mundo."
    ),
    # Q27 (B)
    (
        "Por qual razão o cronista costuma evitar julgamentos arrogantes ou sermões moralistas em seus textos?",
        [
            "Porque os estatutos de jornais proíbem que escritores opinem sobre condutas humanas.",
            "Porque o sermão quebra a empatia e a cumplicidade afetiva que sustentam o pacto do gênero.",
            "Porque os leitores preferem textos que contenham tabelas com dados percentuais claros.",
            "Porque o cronista tem a obrigação de defender sempre as atitudes dos infratores de trânsito.",
            "Porque as crônicas são avaliadas unicamente por juízes de varas cíveis da capital."
        ],
        "A crônica sugere e partilha reflexões fraternas; a pregação autoritária afasta o leitor e mata a leveza."
    ),
    # Q28 (C)
    (
        "Analise o início de uma crônica: 'Amigo leitor, peço licença para contar uma bobagem que me aconteceu no elevador'. A função desse início é:",
        [
            "Desculpar-se formalmente perante os acionistas da empresa proprietária do jornal.",
            "Avisar ao público que o texto foi escrito sem nenhum rigor de revisão gramatical.",
            "Estabelecer contato direto e acolhedor, desarmando o leitor com afeto e simplicidade.",
            "Solicitar autorização da prefeitura para publicar histórias ocorridas em prédios.",
            "Informar que os elevadores do condomínio precisavam de manutenção mecânica urgente."
        ],
        "A modéstia da abertura aproxima o interlocutor, convidando-o a partilhar uma confissão bem-humorada."
    ),
    # Q29 (D)
    (
        "Em crônicas de Luis Fernando Verissimo, personagens comuns em situações embaraçosas provocam o riso porque:",
        [
            "Utilizam trajes medievais para caminhar pelas avenidas centrais das capitais.",
            "Recitam equações matemáticas avançadas enquanto compram pães na padaria.",
            "Apresentam poderes mágicos extraordinários que desafiam as leis da física moderna.",
            "O leitor reconhece naqueles tropeços as suas próprias fraquezas e dilemas da vida real.",
            "Os personagens falam línguas inventadas que ninguém consegue compreender."
        ],
        "O humor de costumes espelha o ridículo diário em que qualquer pessoa sensata já se viu envolvida."
    ),
    # Q30 (E)
    (
        "O cronista observa uma velha jaqueira resistindo entre dois prédios espelhados modernos. Esse contraste visual evoca:",
        [
            "O cálculo do preço do metro quadrado de terrenos residenciais da zona sul.",
            "A necessidade de construir passarelas suspensas para pedestres naquela via pública.",
            "O interesse de empresas em instalar painéis publicitários sobre a copa das árvores.",
            "A obrigação de a prefeitura plantar unicamente arbustos de pequeno porte em calçadas.",
            "O conflito entre a memória orgânica do passado e o avanço frio da modernização urbana."
        ],
        "A árvore centenária imprensada pelo cimento personifica a batalha silenciosa da memória contra o esquecimento."
    ),
    # Q31 (A)
    (
        "Como a crônica de costumes contribui para o registro histórico da vida social de uma época?",
        [
            "Capturando modos de falar, modismos, hábitos de convivência e dilemas cotidianos de uma geração.",
            "Publicando a íntegra de todos os decretos e leis orçamentárias sancionados no ano.",
            "Relatando de forma exata a quantidade de chuva que caiu em cada bairro no século anterior.",
            "Substituindo os livros didáticos de história por volumes com piadas e trocadilhos infantis.",
            "Informando o nome de todos os trabalhadores que participaram da construção de ferrovias."
        ],
        "A crônica documenta a intimidade dos costumes e o espírito do tempo (Zeitgeist) com calor humano."
    ),
    # Q32 (B)
    (
        "Analise: 'O garoto olhava a vitrine de brinquedos com os olhos de quem descobre um novo continente'. A comparação expressa:",
        [
            "Que o estudante pretendia prestar exames de admissão para a marinha mercante do país.",
            "A intensidade do deslumbramento e o poder encantatório da imaginação na infância.",
            "A localização geográfica de lojas de presentes em cidades portuárias do litoral.",
            "A falta de brinquedos de madeira nas salas de aula das escolas públicas da região.",
            "Que o garoto estudava mapas de navegação do século dezesseis durante as férias."
        ],
        "A metáfora da grande navegação traduz o espanto majestoso e a pureza do olhar infantil diante do mundo."
    ),
    # Q33 (C)
    (
        "Qual traço estilístico diferencia uma crônica literária autêntica de um mero relato pessoal de diário íntimo?",
        [
            "A crônica usa somente substantivos próprios e o diário usa substantivos comuns.",
            "A crônica é redigida por computador e o diário precisa ser escrito à mão com tinta azul.",
            "A crônica projeta a experiência individual em uma reflexão de alcance universal para o leitor.",
            "A crônica trata apenas de assuntos de culinária e o diário aborda temas da astronomia.",
            "A crônica é assinada por pseudônimos e o diário traz a certidão de nascimento do autor."
        ],
        "O diário é solilóquio privado; a crônica transforma a vivência pessoal em arte compartilhada com o outro."
    ),
    # Q34 (D)
    (
        "Em crônicas humorísticas, o mal-entendido verbal gerado pelo sentido duplo de uma palavra opera como:",
        [
            "Uma falha gramatical imperdoável que exige a demissão do revisor do periódico.",
            "Uma demonstração de que a língua portuguesa é pobre em vocabulário e recursos expressivos.",
            "Um comprovante de que os personagens precisam de aulas de alfabetização para adultos.",
            "Um motor cômico que impulsiona o diálogo e surpreende o leitor com respostas inesperadas.",
            "Uma ordem da direção do jornal para que os leitores comprem novos livros didáticos."
        ],
        "A polissemia e o equívoco de interpretação são molas propulsoras clássicas do humor ligeiro e inteligente."
    ),
    # Q35 (E)
    (
        "O cronista descreve a sensação de tomar café da manhã na casa da avó após dez anos de ausência. O texto aborda:",
        [
            "A relação de custos de alimentos em supermercados no período anterior à inflação.",
            "As propriedades bioquímicas da cafeína no sistema nervoso central de adultos.",
            "A legislação sobre direitos sucessórios de propriedades rurais em inventários judiciais.",
            "O cardápio ideal recomendado por nutricionistas esportivos para competidores de remo.",
            "O resgate da memória afetiva através de sabores e afetos que desafiam a passagem do tempo."
        ],
        "O aroma e o afeto da mesa familiar conectam o presente ao passado, revivendo raízes emocionais profundas."
    ),
    # Q36 (A)
    (
        "Por que a crônica é um dos gêneros mais adequados para o diálogo com a cultura digital contemporânea?",
        [
            "Porque sua brevidade, frescor temático e tom direto dialogam com a leitura ágil das redes.",
            "Porque o regimento da internet proíbe a publicação de textos que tenham mais de dez linhas.",
            "Porque as plataformas virtuais foram criadas exclusivamente para divulgar autores de crônicas.",
            "Porque as crônicas dispensam o uso de letras e podem ser transmitidas apenas por sinais sonoros.",
            "Porque os cronistas recebem prêmios em dinheiro das companhias internacionais de tecnologia."
        ],
        "O formato condensado e a proximidade afetiva da crônica adaptam-se perfeitamente aos suportes digitais."
    ),
    # Q37 (B)
    (
        "Analise: 'A cidade acordava devagar, espreguiçando suas pontes e bocejando buzinas roucas'. O recurso estilístico é:",
        [
            "Hipérbole com exagero numérico sobre o tamanho das avenidas centrais da capital.",
            "Personificação que empresta ações e sentimentos humanos ao despertar do espaço urbano.",
            "Eufemismo utilizado para esconder notícias trágicas veiculadas em programas policiais.",
            "Metonímia que troca o nome da capital pelo apelido de fundadores históricos antigos.",
            "Ironia que ridiculariza o trabalho dos operários que constroem viadutos e pontes."
        ],
        "Dar gestos vivos (espreguiçar, bocejar) à cidade transforma a paisagem de asfalto em personagem acolhedora."
    ),
    # Q38 (C)
    (
        "Quando um cronista trata de um tema grave (como a solidão urbana) utilizando uma linguagem lírica e suave, ele:",
        [
            "Demonstra que desconhece a gravidade dos problemas sociais enfrentados pelo município.",
            "Comete infração às convenções jornalísticas por não adotar tom de protesto agressivo.",
            "Suaviza o sofrimento sem apagar a dor, tornando a reflexão acessível, profunda e comovente.",
            "Desperta o desinteresse da audiência por utilizar palavras afetuosas em matérias sociais.",
            "Recebe advertência da comissão editorial por deixar de incluir fotos dramáticas de protestos."
        ],
        "A delicadeza estética aproxima o leitor de dilemas dolorosos sem brutalidade, despertando compaixão autêntica."
    ),
    # Q39 (D)
    (
        "Em um conto ou crônica de Rachel de Queiroz, o relato das memórias do sertão nordestino expressa:",
        [
            "O cálculo exato dos prejuízos causados pelas estiagens prolongadas na safra de algodão.",
            "A exigência de que os moradores da capital se mudem imediatamente para zonas rurais áridas.",
            "A condenação da modernização das redes de transporte ferroviário no interior do país.",
            "A valorização da força telúrica, da identidade cultural e da dignidade do povo sertanejo.",
            "A declaração de que a literatura deve ser restrita aos acadêmicos que vivem no litoral."
        ],
        "A prosa de Rachel de Queiroz humaniza a vivência sertaneja, combinando firmeza documental e ternura lírica."
    ),
    # Q40 (E)
    (
        "Ao ler uma crônica que o emociona profundamente, o estudante de 7º ano descobre que a literatura:",
        [
            "É uma matéria burocrática destinada exclusivamente à obtenção de notas para aprovação.",
            "Serve unicamente para memorizar listas de datas de nascimento de autores do passado.",
            "Deve ser deixada de lado para priorizar cursos práticos de mecânica de automóveis leves.",
            "Exige o isolamento do indivíduo em bibliotecas silenciosas sem nenhum contato social.",
            "É um espelho que ilumina sua própria vida, traduz sentimentos e amplia a solidariedade humana."
        ],
        "A literatura humaniza (como ensina Antonio Candido): ao ler o outro, o jovem compreende a si mesmo."
    ),

    # =============================================================
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # =============================================================
    # Q41 (A)
    (
        "Um cronista observa um trabalhador da construção civil comendo marmita na calçada enquanto carros importados passam em velocidade. O autor não faz discurso político inflamado; apenas descreve a poeira e o feijão com afeto. Avalie o procedimento.",
        [
            "O cronista opta pelo lirismo crítico social, onde a sensibilidade estética expõe a desigualdade com humanidade.",
            "O autor comete covardia ideológica por deixar de exigir a prisão imediata dos proprietários dos veículos.",
            "O texto é um exemplo de publicidade comercial destinada a incentivar a venda de alimentos caseiros.",
            "A crônica é tecnicamente falha por abordar pessoas comuns em vez de autoridades e líderes empresariais.",
            "O autor desconhece as regras de concordância sintática ao aproximar comida caseira de carros de luxo."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A força da crônica reside na contenção: em vez de panfletagem agressiva, o autor foca na dignidade silenciosa do trabalhador.\n>\n"
            "> - **Etapa 2:** O contraste lírico entre o feijão simples e a pressa do luxo comove o leitor e desperta consciência social pela via da empatia."
        )
    ),
    # Q42 (B)
    (
        "Considere: 'O cronista inicia falando da chave de casa que quebrou na fechadura e termina refletindo sobre como os seres humanos constroem trincos para trancar o coração'. Analise essa trajetória temática.",
        [
            "Houve um desvio de assunto inadmissível que exige a anulação da crônica pelos editores do periódico.",
            "O autor realizou a expansão metafórica clássica da crônica, saltando do fato banal para a meditação existencial.",
            "O texto apresenta um laudo técnico sobre a resistência mecânica de ligas de latão em portas residenciais.",
            "O cronista demonstrou despreparo gramatical ao comparar ferragens mecânicas com sentimentos íntimos.",
            "O trabalho deve ser classificado como publicidade disfarçada de serviços de chaveiros da vizinhança."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O gancho material inicial (a chave partida na fechadura) atua como faísca concreta que desperta a atenção do leitor.\n>\n"
            "> - **Etapa 2:** O salto poético para o fechamento emocional do ser humano universaliza o texto, transformando o imprevisto em arte reflexiva."
        )
    ),
    # Q43 (C)
    (
        "Em uma crônica de Luis Fernando Verissimo, um marido tenta comprar um simples botão e se perde na linguagem rebuscada da vendedora de armarinhos. Essa cena critica com humor:",
        [
            "A falta de fábricas de tecidos de algodão no território dos estados da região sul do país.",
            "A necessidade de as lojas de comércio tradicional fecharem as portas nos finais de semana.",
            "A proliferação de jargões pedantes e modismos vazios que complicam os atos mais simples da vida diária.",
            "O comportamento dos homens que se recusam a aprender noções de costura e alfaiataria em casa.",
            "A cobrança de tributos municipais sobre mercadorias vendidas em balcões de lojas do centro."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A comédia de costumes apoia-se no exagero satírico do vocabulário gourmetizado e pretensioso do comércio moderno.\n>\n"
            "> - **Etapa 2:** Ao contrapor a simplicidade da necessidade real (um botão comum) à afetação linguística, o autor expõe o ridículo das modas sociais."
        )
    ),
    # Q44 (D)
    (
        "Analise: 'Puxei a linha da pipa e o céu inteiro veio nas minhas mãos; tive medo de que Deus me visse roubando um pedaço do azul'. Que efeito de sentido se constrói?",
        [
            "A narrativa descreve um crime contra o patrimônio celestial com sanções penais imediatas.",
            "O texto relata um acidente aeronáutico ocorrido com papagaios de papel em zonas de aeroporto.",
            "O autor comete erro de meteorologia por supor que o firmamento atmosférico tem consistência sólida.",
            "A metáfora lírica expressa a vertigem de onipotência e o temor sagrado vivenciados pela criança que empina a pipa.",
            "O trecho serve de alerta para que os pais proíbam o uso de brinquedos voadores em dias claros."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A linguagem poética hiperbólica ('o céu inteiro veio') capta a intensidade emocional da experiência lúdica da infância.\n>\n"
            "> - **Etapa 2:** O temor afetuoso de 'roubar o azul' traduz o sentimento de assombro perante a imensidão da vida, marca do lirismo de Rubem Braga."
        )
    ),
    # Q45 (E)
    (
        "Um escritor redige uma crônica sobre a solidão dos idosos que jogam damas na praça central. Para evitar pieguice sentimentalista barata, ele deve:",
        [
            "Inserir piadas agressivas que ridicularizem os movimentos lentos e os óculos dos aposentados.",
            "Transformar o texto em um relatório médico com tabelas sobre doenças ortopédicas de terceira idade.",
            "Substituir os idosos por personagens jovens e atléticos que praticam exercícios em academias.",
            "Afirmar que a solidão na velhice é um problema inexistente na sociedade moderna contemporânea.",
            "Apostar na sobriedade descritiva, na dignidade dos silêncios e na delicadeza afetuosa dos detalhes."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A pieguice nasce da adjetivação chorosa e forçada que manipula as emoções do leitor com sentimentalismo artificial.\n>\n"
            "> - **Etapa 2:** A verdadeira comoção literária brota da observação contida, respeitosa e sóbria que valoriza a dignidade humana das personagens."
        )
    ),
    # Q46 (A)
    (
        "Considere: 'O cronista começa rindo de ter esquecido o guarda-chuva no ônibus e fecha o texto meditando sobre as coisas e pessoas que deixamos pelo caminho da vida'. Essa estrutura demonstra:",
        [
            "A habilidade do cronista em conectar um esquecimento trivial a uma meditação sobre perdas e tempo.",
            "A incapacidade do autor em manter a coerência temática exigida em redações de vestibulares oficiais.",
            "Uma estratégia comercial para incentivar os passageiros a utilizarem transporte público coletivo.",
            "Um comprovante de que o esquecimento de pertences gera penalidades administrativas para os usuários.",
            "Que o texto deve ser catalogado na biblioteca como um manual de trânsito urbano municipal."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O cronista utiliza o fato cômico inicial (o guarda-chuva perdido) como trampolim para a interioridade reflexiva.\n>\n"
            "> - **Etapa 2:** A passagem da perda material para a perda existencial confere densidade filosófica ao texto, preservando a leveza do tom."
        )
    ),
    # Q47 (B)
    (
        "Em um conto ou crônica de Machado de Assis publicada em jornal, o narrador elogia fingidamente a vaidade de um político medíocre da corte. Esse recurso chama-se:",
        [
            "Sarcasmo vulgar desprovido de qualquer valor artístico perante a crítica especializada.",
            "Ironia fina machadiana, onde o elogio aparente desmascara e ridiculariza a pequenez moral da figura.",
            "Metáfora lírica que busca aproximar o homem público da beleza dos astros do sistema solar.",
            "Apelo emocional que comove os leitores comovidos pela trajetória dos governantes do país.",
            "Paráfrase ética que reproduz fielmente as palavras ditas pelo parlamentar no plenário."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A ironia machadiana opera por dissimulação inteligente: diz o contrário do que pensa com elegância cortês impecável.\n>\n"
            "> - **Etapa 2:** Ao tecer louvores exagerados a um ato ridículo, o cronista força o leitor a enxergar a vacuidade moral do bajulado."
        )
    ),
    # Q48 (C)
    (
        "Analise: 'No domingo de tarde, o silêncio da rua tinha o peso do dever de casa esquecido para a última hora'. Que relação psicológica e sensorial se constrói?",
        [
            "Uma descrição matemática sobre o peso físico das mochilas escolares dos alunos da turma.",
            "Uma crítica aos professores que passam tarefas de ciências durante os períodos de feriado.",
            "A sinestesia poética que funde a sensação auditiva do silêncio ao sentimento de culpa e angústia estudantil.",
            "Um alerta meteorológico sobre as correntes de ar que entram pelas frestas dos quartos de dormir.",
            "Um comprovante de que as tarefas de matemática devem ser resolvidas nas primeiras horas do sábado."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O autor materializa o silêncio do domingo atribuindo-lhe 'peso', fundindo sensações de som e tato (sinestesia).\n>\n"
            "> - **Etapa 2:** Conecta essa atmosfera à experiência universal da procrastinação juvenil, gerando reconhecimento imediato no leitor."
        )
    ),
    # Q49 (D)
    (
        "Um cronista contemporâneo relata o almoço de uma família em que todos os membros permanecem calados olhando para as telas de seus celulares. O objetivo da crônica é:",
        [
            "Fazer propaganda de aparelhos portáteis modernos com baterias de alta durabilidade de carga.",
            "Comprovar que o uso de redes sociais melhora a velocidade de leitura dos jovens no ambiente escolar.",
            "Defender que as refeições familiares devem ser abolidas em favor de pedidos de lanches individuais.",
            "Satirizar a desconexão afetiva e a solidão hiperconectada da vida familiar contemporânea.",
            "Parabenizar as companhias de telecomunicações pela cobertura de sinal de dados em restaurantes."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O cronista registra o paradoxo moderno da presença física combinada à ausência afetiva e conversacional.\n>\n"
            "> - **Etapa 2:** O flagrante irônico convida a família a despertar da alienação digital e resgatar o calor da palavra partilhada."
        )
    ),
    # Q50 (E)
    (
        "Considere: 'A crônica não pretende resolver os enigmas do cosmos; ela apenas limpa o pó da janela para que possamos enxergar o vizinho'. Essa imagem metaforiza:",
        [
            "A necessidade de contratar empresas de limpeza predial para edifícios de apartamentos altos.",
            "A superioridade dos estudos astronômicos sobre a produção de textos em prosa literária nacional.",
            "A proibição do uso de vidros transparentes em janelas que dão de frente para ruas movimentadas.",
            "O dever de todos os estudantes aprenderem técnicas de marcenaria e conserto de esquadrias.",
            "A vocação humanizadora da crônica, que afasta a indiferença e nos conecta ao próximo com empatia."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** 'Limpar o pó da janela' é metáfora do desanuviamento do olhar viciado pela pressa e pelo individualismo urbano.\n>\n"
            "> - **Etapa 2:** 'Enxergar o vizinho' expressa a missão ética do gênero: despertar o interesse fraterno pela humanidade comum que nos cerca."
        )
    ),
    # Q51 (A)
    (
        "Analise: 'A mulher abriu a bolsa à procura da moeda e de lá saíram recibos de 1998, um botão azul, meio biscoito e a lembrança de um amor antigo'. O recurso estilístico é:",
        [
            "A enumeração caótica que mistura objetos concretos a sentimentos imateriais com graça lírica.",
            "Um inventário fiscal exigido pelos auditores da receita federal na conferência de bagagens.",
            "Um comprovante de que bolsas femininas devem ser fabricadas com menor quantidade de bolsos.",
            "Uma demonstração de descuido doméstico incompatível com a ordem regimental de instituições.",
            "Um conto policial em que a moeda perdida funciona como a chave para abrir um cofre secreto."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A listagem aproxima coisas díspares (recibos velhos, biscoito, amor antigo), quebrando a linearidade lógica convencional.\n>\n"
            "> - **Etapa 2:** A inserção súbita do elemento abstrato afetivo ('lembrança') no meio de quinquilharias gera efeito poético enternecedor."
        )
    ),
    # Q52 (B)
    (
        "Em uma crônica sobre a chuva, o autor escreve: 'Choveu como se o céu quisesse lavar a pressa de todos nós'. A expressividade dessa frase reside em:",
        [
            "Fornecer a medição precisa da precipitação pluviométrica em litros por metro quadrado de solo.",
            "Atribuir à água uma função regeneradora e purificadora da ansiedade e da correria dos cidadãos.",
            "Explicar aos moradores da capital a necessidade de fechar as torneiras para evitar desperdícios.",
            "Criticar a infraestrutura de bueiros da cidade que entopem com facilidade durante as enchentes.",
            "Avisar aos motoristas de aplicativos que o tráfego de automóveis ficará lento nas pistas centrais."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A conotação ultrapassa o fenômeno meteorológico e alcança a dimensão psicológica do estresse coletivo.\n>\n"
            "> - **Etapa 2:** A chuva personificada atua como bálsamo ético que convida a cidade a desacelerar a pressa e respirar com calma."
        )
    ),
    # Q53 (C)
    (
        "Um cronista narra a conversa entre duas crianças em um banco de praça que inventavam nomes novos para as nuvens. O texto celebra:",
        [
            "A necessidade de atualizar os compêndios internacionais de meteorologia da aeronáutica.",
            "A proibição do uso de nomes populares para designar fenômenos da física atmosférica moderna.",
            "O poder criador e lúdico da infância, que reinventa a realidade sem amarras funcionais.",
            "A superioridade das crianças em relação aos astrônomos de instituições universitárias federais.",
            "O dever de os colégios realizarem provas de vocabulário durante os intervalos dos recreios."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O diálogo infantil rompe a camisa de força do utilitarismo adulto, onde tudo precisa ter rótulo rígido e função prática.\n>\n"
            "> - **Etapa 2:** O autor homenageia a poesia pura da imaginação livre, que enxerga bichos e mundos fantásticos onde os outros veem vapor."
        )
    ),
    # Q54 (D)
    (
        "Ao relatar a perda de um animal de estimação muito querido, o cronista evita gritos de desespero e foca nas pequenas marcas deixadas: a tigela vazia, a coleira na gaveta. Essa opção estilística:",
        [
            "Demonstra que o autor não sentia afeto verdadeiro pelo bicho que faleceu na fazenda.",
            "Comete erro de proporcionalidade por deixar de incluir laudos de veterinários da capital.",
            "Tem como propósito fazer o leitor acreditar que o animal foi doado para vizinhos do bairro.",
            "Traduz a dor pela contenção e pelos detalhes silenciosos, tornando a saudade mais densa e comovente.",
            "Informa que a família pretende comprar um novo animal de raça em lojas especializadas."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A arte da crônica sabe que a dor genuína é mais profunda quando dita em voz baixa, sem histeria ou melodrama.\n>\n"
            "> - **Etapa 2:** Os objetos vazios operam como monumentos íntimos da ausência, mobilizando a empatia do leitor com delicadeza e verdade."
        )
    ),
    # Q55 (E)
    (
        "Em um conto ou crônica urbana, o autor descreve a dança dos guarda-chuvas coloridos vistos do alto de um viaduto. O olhar do cronista opera como:",
        [
            "Uma lente pericial de segurança pública destinada a identificar suspeitos procurados pela polícia.",
            "Um sensor térmico que monitora a temperatura corporal de pedestres em dias de inverno rigoroso.",
            "Um equipamento de tráfego que calcula o tempo de travessia nas faixas de pedestres da avenida.",
            "Uma ferramenta de cobrança fiscal de vendedores ambulantes que comercializam capas de chuva.",
            "O olhar poético que transforma a rotina cinzenta de uma multidão apressada em uma pintura viva."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O distanciamento físico no viaduto permite uma perspectiva estética panorâmica da metrópole em movimento.\n>\n"
            "> - **Etapa 2:** A multidão cinzenta é ressignificada como coreografia harmoniosa de cores, revelando beleza plástica onde só havia pressa."
        )
    ),
    # Q56 (A)
    (
        "Analise: 'O velho professor aposentado guardava no bolso um pedaço de giz branco, como um soldado que guarda sua última medalha'. A comparação expressa:",
        [
            "O orgulho da vocação do magistério e o giz como emblema sagrado de uma vida dedicada a ensinar.",
            "Que o professor pretendia vandalizar as paredes das estações de trem do município com desenhos.",
            "A falta de materiais escolares de qualidade nos depósitos da secretaria de educação do estado.",
            "Que o docente participou de conflitos armados no exterior antes de ingressar no serviço público.",
            "A necessidade de os educadores comprarem gizes coloridos para presentear seus netos em casa."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O giz banal é elevado à condição de condecoração de honra pela analogia com a insígnia militar de heroísmo.\n>\n"
            "> - **Etapa 2:** A crônica homenageia o heroísmo anônimo e transformador dos mestres, que lutam pela emancipação das mentes com a palavra."
        )
    ),
    # Q57 (B)
    (
        "Um cronista escuta duas pessoas discutindo calorosamente no ônibus sobre quem deveria sentar no banco preferencial e intervém com uma piada que faz todos rirem. Essa intervenção ilustra:",
        [
            "A infração às normas de silêncio obrigatório estabelecidas pelas empresas de transporte urbano.",
            "O humor como instrumento civilizatório de pacificação social e desmanche de agressividades inúteis.",
            "Uma estratégia para conseguir que o motorista pare o veículo fora do ponto regulamentar da via.",
            "O descaso do cronista com os direitos das pessoas idosas garantidos pela legislação federal.",
            "A vontade de aparecer perante os passageiros para divulgar a venda de seus livros de poesias."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O riso inteligente atua como despressurizador de tensões desproporcionais do convívio na metrópole estressada.\n>\n"
            "> - **Etapa 2:** Ao rir da situação, os contendores desarmam a vaidade e restabelecem a fraternidade comunitária de forma espontânea."
        )
    ),
    # Q58 (C)
    (
        "Considere: 'A crônica não mente, mas inventa a verdade que a pressa do dia a dia não nos deixa ver'. Essa afirmação de Clarice Lispector significa que:",
        [
            "Os jornais devem substituir todas as matérias informativas por contos de fadas ficcionais.",
            "A crônica comete crimes contra a verdade dos fatos e deve ser proibida nos meios de comunicação.",
            "A arte literária recria o real com imaginação para revelar sentidos profundos que a rotina cega oculta.",
            "Os jornalistas estão dispensados de checar a veracidade de notícias sobre economia e saúde pública.",
            "Os leitores preferem mentiras bem contadas a revelações verdadeiras sobre a história do país."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A 'verdade inventada' não é falsidade perversa, mas iluminação conotativa e simbólica da realidade humana.\n>\n"
            "> - **Etapa 2:** A ficção do cronista funciona como lente de aumento ética, permitindo enxergar a essência invisível dos laços afetivos."
        )
    ),
    # Q59 (D)
    (
        "Em um conto ou crônica sobre a passagem do tempo, o autor descreve a sensação de encontrar um bilhete de cinema antigo esquecido no bolso de um casaco de inverno. O bilhete opera como:",
        [
            "Um comprovante fiscal que exige a devolução de valores pela bilheteria do estabelecimento.",
            "Uma prova pericial de que o autor frequentava salas de projeção de obras cinematográficas raras.",
            "Um elemento que atesta a falta de cuidados com a higienização de roupas guardadas no armário.",
            "Um portal memorialístico que reativa instantaneamente lembranças, afetos e o tempo que passou.",
            "Um comprovante de meia-entrada estudantil que perdeu a validade após o término do ano letivo."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O objeto material insignificante (o bilhete amassado) atua como disparador proustiano de memória involuntária.\n>\n"
            "> - **Etapa 2:** Traz de volta à tona a pessoa com quem se foi ao cinema, a conversa daquela tarde e a constatação da marcha implacável do tempo."
        )
    ),
    # Q60 (E)
    (
        "Ao finalizar o estudo da crônica no 7º ano, qual síntese reflete a atitude cidadã e estética esperada do estudante?",
        [
            "Aprender a ignorar as pessoas que caminham pelas calçadas para focar exclusivamente nos próprios interesses.",
            "Considerar que a literatura de valor deve tratar apenas de imperadores romanos e deuses mitológicos antigos.",
            "Desprezar a leitura de jornais diários por entender que a vida urbana moderna não possui relevância artística.",
            "Acreditar que o riso e a leveza são incompatíveis com o estudo sério e rigoroso da língua portuguesa.",
            "Olhar para o cotidiano com ternura, cultivar a escuta atenta do outro e valorizar a poesia viva das miudezas da vida."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O estudo da crônica emancipa a sensibilidade: ensina que o material da grande literatura está na vida viva ao rés-do-chão.\n>\n"
            "> - **Etapa 2:** Desenvolve a empatia, o afeto pela própria comunidade e a capacidade de encontrar luz e dignidade na rotina de todos nós."
        )
    )
]

def validar_regras():
    print(f"Total de questões: {len(raw_questions)}")
    assert len(raw_questions) == 60, f"Esperava 60 questões, obteve {len(raw_questions)}"
    
    # 1. Contagem do gabarito
    cont = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    for g in gabaritos:
        cont[g] += 1
    print("Contagem do gabarito:", cont)
    for letra, qtd in cont.items():
        assert qtd == 12, f"Erro no gabarito: {letra} possui {qtd} ocorrências!"

    # 2. Comprimento e termos proibidos
    termos_proibidos = [
        "consubstancia", "prerrogativa", "prescinde", "inexorável", "efêmera",
        "estamental", "macroeconômico", "deixis", "dêitico", "oração reduzida",
        "mesóclise", "dicotomia", "assertiva", "elucubração", "ensejando", "R$"
    ]
    for idx, (enunc, alts, res) in enumerate(raw_questions):
        q_num = idx + 1
        assert len(enunc) <= 420, f"Q{q_num}: Enunciado com {len(enunc)} chars (> 420)"
        for a_idx, alt in enumerate(alts):
            assert len(alt) <= 210, f"Q{q_num} alt {chr(97+a_idx)}: {len(alt)} chars (> 210)"
        
        texto_completo = enunc + " " + " ".join(alts) + " " + (res if isinstance(res, str) else "")
        for t in termos_proibidos:
            assert t.lower() not in texto_completo.lower(), f"Q{q_num}: termo proibido '{t}' detectado!"

    # 3. Similaridade cruzada (< 55%)
    enunciados = [q[0] for q in raw_questions]
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            r = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            assert r < 0.55, f"Q{i+1} e Q{j+1} similares ({r*100:.1f}%): '{enunciados[i][:40]}' vs '{enunciados[j][:40]}'"

    # 4. Prefixo de 3 palavras (<= 6)
    prefixos = {}
    for enunc in enunciados:
        palavras = enunc.strip().split()
        if len(palavras) >= 3:
            pfx = " ".join(palavras[:3]).lower()
            prefixos[pfx] = prefixos.get(pfx, 0) + 1
    max_pfx = max(prefixos.values())
    print(f"Máximo de repetição de prefixo de 3 palavras: {max_pfx}")
    assert max_pfx <= 6, f"Prefixo excedeu limite de 6 repetições: {prefixos}"

def gerar_markdown():
    header = """---
série: "7º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Artístico-Literário"
objeto_de_conhecimento: "A Crônica Literária, Humorística e Lírica: O Olhar sobre o Cotidiano, a Hibridez Jornalístico-Literária e a Ironia Afetuosa"
habilidades: "EF67LP28, EF69LP46, EF69LP49"
ebook_fonte: "ef67lp28-ef69lp46-cronica-literaria-humor.md"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
distribuicao_gabarito: "12 A, 12 B, 12 C, 12 D, 12 E"
tempo_estimado_resolucao: "120-150 minutos"
status_de_revisao: "Homologado"
fonte_bibliografica: "BOSI, Alfredo. História Concisa da Literatura Brasileira. 50. ed. São Paulo: Cultrix, 2017; BRAGA, Rubem. 200 Crônicas Escolhidas. 31. ed. Rio de Janeiro: Record, 2011; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CANDIDO, Antonio et al. A Crônica: O Gênero, sua Fixação e suas Transformações no Brasil. Campinas: Editora da Unicamp, 1992; SABINO, Fernando. O Menino no Espelho. 85. ed. Rio de Janeiro: Record, 2014; VERISSIMO, Luis Fernando. As Mentiras que os Homens Contam. Rio de Janeiro: Objetiva, 2000."
---

# Banco de Exercícios: A Crônica Literária, Humorística e Lírica

"""

    body = []
    for idx, (enunc, alts, res) in enumerate(raw_questions):
        q_num = idx + 1
        gab = gabaritos[idx]
        
        if q_num == 1:
            body.append("## Nível Básico (Questões 01 a 20)\n\n")
        elif q_num == 21:
            body.append("## Nível Intermediário (Questões 21 a 40)\n\n")
        elif q_num == 41:
            body.append("## Nível Difícil (Questões 41 a 60)\n\n")
            
        dif = "basico" if q_num <= 20 else ("intermediario" if q_num <= 40 else "dificil")
        tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP28, EF69LP46, EF69LP49 | dificuldade: {dif} | objeto: cronica-literaria-humor-lirismo -->\n"
        body.append(tag)
        body.append(f"### Questão {q_num:02d}\n\n")
        body.append(f"{enunc}\n\n")
        
        for alt_letter, alt_text in zip("abcde", alts):
            body.append(f"{alt_letter}) {alt_text}\n")
        body.append("\n")
        
        body.append(f"> **Gabarito:** ({gab})\n>\n")
        if q_num <= 40:
            body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
        else:
            body.append(f"> **Resolução:** {res}\n\n")

    footer = """## Referências Bibliográficas

1. BOSI, Alfredo. **História Concisa da Literatura Brasileira**. 50. ed. São Paulo: Cultrix, 2017.
2. BRAGA, Rubem. **200 Crônicas Escolhidas**. 31. ed. Rio de Janeiro: Record, 2011.
3. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
4. CANDIDO, Antonio et al. **A Crônica: O Gênero, sua Fixação e suas Transformações no Brasil**. Campinas: Editora da Unicamp, 1992.
5. SABINO, Fernando. **O Menino no Espelho**. 85. ed. Rio de Janeiro: Record, 2014.
6. VERISSIMO, Luis Fernando. **As Mentiras que os Homens Contam**. Rio de Janeiro: Objetiva, 2000.
"""

    return header + "".join(body) + footer

if __name__ == "__main__":
    validar_regras()
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 19!")

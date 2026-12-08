# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 20: O Texto Teatral e Dramático (7º Ano - Língua Portuguesa)
Habilidades: EF67LP29, EF67LP30, EF69LP52, EF69LP53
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
        "Como se denominam no roteiro teatral as instruções do autor sobre gestos, cenários e movimentação dos atores?",
        [
            "Rubricas cênicas ou didascálias, que não são pronunciadas pelos atores em cena.",
            "Ementas legislativas que resumem as leis aprovadas pelo parlamento da cidade.",
            "Paráfrases conceituais utilizadas para substituir a leitura de livros didáticos.",
            "Clímax de tensão máxima em que todos os personagens se calam no palco.",
            "Monólogos interiores que expressam apenas memórias de infância dos artistas."
        ],
        "As rubricas (ou didascálias) orientam a encenação e atuação, diferenciando-se das falas ditas no palco."
    ),
    # Q02 (B)
    (
        "Qual é a principal diferença estrutural entre um conto tradicional e um texto dramático teatral?",
        [
            "O conto é sempre encenado com atores e o texto dramático circula apenas em revistas.",
            "No texto dramático inexiste narrador intermediário: a ação ocorre pela fala direta dos atores.",
            "O conto proíbe o uso de diálogos e o texto dramático é composto exclusivamente por versos rimados.",
            "O texto dramático tem caráter estritamente científico e o conto aborda matérias jurídicas.",
            "No texto dramático os personagens não possuem nomes e no conto todos são identificados."
        ],
        "No teatro não há um narrador contando o passado; as personagens corporificam a ação no tempo presente."
    ),
    # Q03 (C)
    (
        "Como se classifica a fala teatral em que uma personagem se encontra sozinha no palco pensando em voz alta?",
        [
            "Diálogo rápido entre opositores políticos de bancadas rivais.",
            "Aparte cômico direcionado exclusivamente aos músicos da orquestra.",
            "Solilóquio, momento de intimidade em que a personagem expõe seus dilemas íntimos.",
            "Leitura em coro realizada por todos os integrantes do auditório escolar.",
            "Entrevista jornalística pautada por perguntas previamente agendadas."
        ],
        "No solilóquio a personagem desacompanhada verbaliza seus pensamentos e conflitos para a plateia."
    ),
    # Q04 (D)
    (
        "Qual autor brasileiro escreveu o célebre texto teatral 'Auto da Compadecida', imortalizando João Grilo e Chicó?",
        [
            "O contista norte-americano Edgar Allan Poe em suas obras de terror gótico.",
            "O poeta modernista Carlos Drummond de Andrade com suas crônicas mineiras.",
            "O escritor de aventuras policiais Arthur Conan Doyle em romances ingleses.",
            "O dramaturgo paraibano Ariano Suassuna, mestre do teatro popular nordestino.",
            "O crítico literário Antonio Candido em seus estudos de teoria da literatura."
        ],
        "Ariano Suassuna criou o Auto da Compadecida, unindo teatro medieval e a verve do cordel nordestino."
    ),
    # Q05 (E)
    (
        "Em uma peça de teatro, o que define tradicionalmente a mudança de uma cena para a cena seguinte?",
        [
            "O desligamento definitivo de todos os refletores de iluminação do prédio.",
            "O início do intervalo comercial com venda de lanches na porta do teatro.",
            "O anúncio sonoro feito pelo diretor com o uso de megafones de alta potência.",
            "A troca completa da mobília da sala por mesas e cadeiras de escritórios modernos.",
            "A entrada ou a saída de uma ou mais personagens do espaço cênico do palco."
        ],
        "Na convenção teatral clássica, a cena se altera toda vez que uma personagem entra ou sai de cena."
    ),
    # Q06 (A)
    (
        "Como o roteiro teatral identifica graficamente a personagem que irá pronunciar a fala seguinte?",
        [
            "Destacando o nome da personagem em letras maiúsculas (caixa alta) antes da fala.",
            "Colocando fotografias coloridas do rosto do artista no início de cada frase.",
            "Escrevendo o nome da personagem em notas de rodapé no final de cada folha.",
            "Utilizando algarismos romanos para substituir os nomes dos atores envolvidos.",
            "Omitindo qualquer identificação para que os atores adivinhem quem deve falar."
        ],
        "O nome em caixa alta antes da réplica garante clareza visual indispensável aos atores e diretor."
    ),
    # Q07 (B)
    (
        "Qual é a modalidade de fala em que a personagem se dirige rapidamente à plateia sem que os outros atores ouçam?",
        [
            "Monólogo dissertativo extenso proferido na abertura do primeiro ato.",
            "Aparte, recurso cúmplice que estabelece uma ponte bem-humorada com o público.",
            "Solilóquio solitário realizado no escuro completo do fundo do palco.",
            "Diálogo tenso de confronto direto entre o vilão e o herói da narrativa.",
            "Recitação de poemas épicos medievais com acompanhamento de violinos."
        ],
        "O aparte é um comentário que quebra a ilusão cênica, criando cumplicidade direta com a plateia."
    ),
    # Q08 (C)
    (
        "Como as rubricas cênicas costumam ser destacadas visualmente no texto impresso de uma peça teatral?",
        [
            "Em letras de tamanho gigante com tinta vermelha em toda a página.",
            "Em versos rimados com desenhos infantis nas margens laterais do papel.",
            "Em fonte itálica e geralmente envolvidas por parênteses ou colchetes.",
            "Com códigos de barras eletrônicos destinados à leitura ótica de computadores.",
            "Por meio de carimbos oficiais expedidos por cartórios de notas municipais."
        ],
        "O itálico e os parênteses distinguem visualmente o texto secundário (rubricas) das falas dos atores."
    ),
    # Q09 (D)
    (
        "Qual elemento não verbal compõe a cenografia de um espetáculo teatral no espaço físico do palco?",
        [
            "A entonação de voz e os gritos entusiasmados proferidos pelos artistas.",
            "O texto escrito do roteiro impresso nas apostilas dos estudantes do colégio.",
            "Os aplausos espontâneos emitidos pelos espectadores ao término da sessão.",
            "A disposição dos móveis, paredes, janelas e objetos que formam o ambiente da ação.",
            "Os diálogos gravados em áudio e transmitidos por estações de rádio locais."
        ],
        "A cenografia engloba a arquitetura visual do palco, compondo a atmosfera material do espetáculo."
    ),
    # Q10 (E)
    (
        "Qual é o papel do diretor teatral durante o processo de montagem de uma peça teatral?",
        [
            "Vender ingressos na bilheteria da entrada principal durante as apresentações.",
            "Substituir todos os atores no palco sempre que um artista cometer um erro oral.",
            "Costurar manualmente os uniformes e roupas dos figurantes nos camarins.",
            "Impedir que a plateia manifeste reações de riso ou choro durante os atos.",
            "Harmonizar a atuação dos atores, a cenografia, a luz, o som e o ritmo do espetáculo."
        ],
        "O diretor atua como regente da montagem, integrando os múltiplos sistemas semióticos no palco."
    ),
    # Q11 (A)
    (
        "Na peça Auto da Compadecida, de que forma as personagens João Grilo e Chicó enfrentam as adversidades da vida?",
        [
            "Utilizando a esperteza, a agilidade verbal e a inteligência viva dos desvalidos.",
            "Contratando advogados internacionais caros para representá-los perante juízes.",
            "Comprando fazendas e rebanhos de gado com moedas de ouro herdadas de nobres.",
            "Recorrendo à força física violenta e armas de fogo para assaltar os poderosos.",
            "Abandonando o sertão para viver em palácios luxuosos de capitais estrangeiras."
        ],
        "A esperteza popular de João Grilo simboliza a resistência criativa e bem-humorada do homem oprimido."
    ),
    # Q12 (B)
    (
        "Na teoria dramatúrgica, de que maneira o 'conflito dramático' se manifesta na relação entre as personagens?",
        [
            "A assinatura de contratos de compra e venda de produtos agrícolas no cartório.",
            "O choque de vontades e interesses opostos que movimenta a ação e prende a atenção da plateia.",
            "A realização de caminhadas silenciosas pelo bosque da cidade em manhãs de sol.",
            "A repetição exata das mesmas palavras por todos os integrantes do elenco teatral.",
            "O momento em que os artistas fazem uma pausa coletiva para o café da tarde."
        ],
        "O conflito dramático é o cerne do teatro: a oposição de forças e desejos que impulsiona o enredo."
    ),
    # Q13 (C)
    (
        "Qual função a sonoplastia desempenha na construção do clima emocional de um espetáculo cênico?",
        [
            "Impedir que os espectadores escutem a voz das personagens que discursam no palco.",
            "Substituir a necessidade de os atores decorarem as falas do roteiro original.",
            "Criar efeitos auditivos (passos, trovões, sinos) e trilhas que reforçam o sentido da cena.",
            "Desligar os aparelhos elétricos do prédio para reduzir o consumo de energia da rede.",
            "Informar o horário das partidas de trens e ônibus metropolitanos para a vizinhança."
        ],
        "A sonoplastia enriquece a cena com sons e ambientações sonoras que amplificam a dramaticidade."
    ),
    # Q14 (D)
    (
        "Como se denomina o conjunto inicial de uma peça teatral que lista os personagens e seus papéis sociais?",
        [
            "Ementa legislativa federal com os números dos decretos governamentais.",
            "Lista de referências bibliográficas organizadas segundo as normas da ABNT.",
            "Ata notarial com carimbos emitidos por tabelionatos de protestos civis.",
            "Dramatis personae ou elenco de personagens, posicionado na abertura do texto.",
            "Índice onomástico que relaciona os nomes de todas as livrarias da capital."
        ],
        "O dramatis personae apresenta as personagens, suas relações e status antes do início do primeiro ato."
    ),
    # Q15 (E)
    (
        "O que caracteriza a fala contínua e extensa de uma personagem diante de outros ouvintes que permanecem calados?",
        [
            "O aparte rápido em que o ator sussurra segredos aos colegas da primeira fila.",
            "O diálogo cruzado com interrupções frequentes de ambas as partes em cena.",
            "A sonoplastia com gravações de ventos fortes e tempestades tropicais no teto.",
            "A rubrica de movimentação que orienta o ator a ajoelhar-se perante o público.",
            "O monólogo, onde uma única voz sustenta uma longa explanação perante a cena."
        ],
        "No monólogo uma personagem discursa extensamente enquanto as demais personagens ouvem em silêncio."
    ),
    # Q16 (A)
    (
        "Qual é a função do figurino na caracterização das personagens em uma encenação dramática?",
        [
            "Informar visualmente a época, a condição social, a profissão e traços da personalidade da figura.",
            "Obrigar que todos os artistas utilizem roupas idênticas para padronizar o visual do elenco.",
            "Substituir a necessidade de os atores movimentarem o corpo durante a apresentação teatral.",
            "Permitir que os patrocinadores comerciais coloquem logotipos gigantescos nos paletós.",
            "Proteger os artistas contra correntes de ar frio que circulam no interior dos camarins."
        ],
        "O figurino revela visualmente o estrato social, o contexto histórico e a identidade psicológica da personagem."
    ),
    # Q17 (B)
    (
        "No teatro de Ariano Suassuna, a figura do palhaço que abre a peça no Auto da Compadecida atua como:",
        [
            "O vilão trapaceiro que pretende roubar os bens do padeiro e do padre do vilarejo.",
            "O apresentador cênico que dialoga com o público e introduz a moralidade do espetáculo popular.",
            "Um fiscal de trânsito que proíbe o estacionamento de carroças nos arredores da igreja.",
            "Um médico perito que apresenta laudos sanitários sobre a saúde das personagens rurais.",
            "O juiz togado que condena todos os moradores à prisão perpétua no primeiro ato da peça."
        ],
        "O palhaço herda a tradição do jogral e do circo, convidando a plateia a rir e refletir sobre a condição humana."
    ),
    # Q18 (C)
    (
        "Qual recurso de pontuação sintática é frequentemente utilizado no texto dramático para indicar interrupção de fala?",
        [
            "O ponto final firme que encerra parágrafos de forma categórica e definitiva.",
            "O ponto de exclamação duplo que indica ordens imperativas de oficiais do exército.",
            "As reticências ou o travessão de quebra, marcando hesitações ou cortes abruptos de diálogo.",
            "O ponto e vírgula que separa incisos e alíneas em diplomas de leis federais.",
            "Os parênteses curvos que envolvem termos explicativos de tratados de medicina."
        ],
        "Reticências e travessões expressam hesitações, pausas dramáticas e interrupções nas réplicas teatrais."
    ),
    # Q19 (D)
    (
        "Por qual razão o teatro é considerado uma arte essencialmente coletiva e comunitária?",
        [
            "Porque os ingressos de teatro precisam ser sempre pagos em moedas antigas de prata.",
            "Porque os atores são proibidos de conversar entre si antes do início dos ensaios gerais.",
            "Porque todas as peças teatrais devem ser encenadas exclusivamente em praças desérticas.",
            "Porque nasce da cooperação entre autor, diretor, atores, técnicos e a presença viva da plateia.",
            "Porque a legislação federal proíbe que espetáculos teatrais tenham apenas um único ator."
        ],
        "O teatro é encontro sinérgico de múltiplos saberes e linguagens culminando no diálogo presencial com o público."
    ),
    # Q20 (E)
    (
        "Qual é a importância formativa de encenar e ler peças teatrais nas aulas de Língua Portuguesa no 7º ano?",
        [
            "Decorar frases robóticas para perder a capacidade de improvisar diante de situações reais.",
            "Eliminar o estudo da gramática e da redação formal para brincar de fantasias no recreio.",
            "Obrigar os jovens a seguirem a carreira profissional de atores de telenovelas comerciais.",
            "Aprender a enganar as pessoas utilizando disfarces e roupas de época nas ruas da cidade.",
            "Desenvolver a oralidade expressiva, a empatia com o outro, a consciência corporal e o espírito crítico."
        ],
        "O teatro educa o corpo, a voz e a mente, desenvolvendo cooperação, autoconfiança e discernimento ético."
    ),

    # =============================================================
    # INTERMEDIÁRIO (Q21 - Q40)
    # =============================================================
    # Q21 (A)
    (
        "Analise: 'JOÃO GRILO (baixo, para Chicó): — Fica quieto, Chicó, que o homem é bravo mas é besta!'. A indicação entre parênteses é:",
        [
            "Uma rubrica de interpretação e aparte direcionando o tom de voz e a cumplicidade cênica.",
            "Uma emenda constitucional que altera o código de processo civil sobre testemunhas.",
            "Um erro tipográfico cometido pelo autor que esqueceu de apagar as anotações do rascunho.",
            "Uma frase dita em voz alta para que todas as pessoas da cidade ouçam no megafone.",
            "Uma citação direta longa formatada segundo as normas da Associação Brasileira de Normas Técnicas."
        ],
        "A rubrica '(baixo, para Chicó)' orienta o ator a modular a voz para criar o efeito cômico do segredo cúmplice."
    ),
    # Q22 (B)
    (
        "Em uma comédia de costumes, uma personagem gasta dez minutos discursando sobre honestidade enquanto esconde moedas no bolso. O efeito é:",
        [
            "Um exemplo de discurso didático exemplar que deve ser imitado por todos os cidadãos de bem.",
            "A ironia cênica entre a hipocrisia do discurso verbal e a desonestidade revelada pela ação corporal.",
            "Uma prova de que a personagem sofria de perda involuntária de memória durante a cena teatral.",
            "Um erro da direção que esqueceu de retirar as moedas do figurino antes da abertura da cortina.",
            "Uma demonstração de que a contabilidade financeira deve ser auditada por fiscais do estado."
        ],
        "A contradição flagrante entre a palavra santificada e a prática escusa é mola propulsora da comédia crítica."
    ),
    # Q23 (C)
    (
        "Considere: 'CHICÓ: — Não sei, só sei que foi assim!'. Essa célebre réplica do Auto da Compadecida caracteriza a personagem como:",
        [
            "Um cientista rigoroso que apresenta dados estatísticos para comprovar suas afirmações.",
            "Um magistrado inflexível que julga os crimes da paróquia com base em artigos de códigos.",
            "Um mentiroso ingênuo e contador de causos fantásticos que se recusa a justificar seus absurdos.",
            "Um soldado profissional que participou de conflitos armados no exterior no século passado.",
            "Um comerciante ganancioso que tenta cobrar juros abusivos de trabalhadores rurais pobres."
        ],
        "A clássica tirada de Chicó resume sua índole fantasiosa: inventa histórias inacreditáveis e desvia da lógica com graça."
    ),
    # Q24 (D)
    (
        "Em uma montagem teatral, o refletor ilumina em tom azul frio apenas o rosto do protagonista solitário na escuridão. O light design cria:",
        [
            "Uma atmosfera de calor e entusiasmo festivo própria de carnavais de rua em dias ensolarados.",
            "A indicação de que o prédio do teatro sofreu um curto-circuito na rede de alta tensão elétrica.",
            "Um aviso luminoso para que os espectadores desliguem seus telefones celulares no recinto.",
            "A atmosfera de isolamento, tristeza e introspecção profunda, reforçando o solilóquio dramático.",
            "Uma homenagem visual às cores de bandeiras de agremiações esportivas internacionais."
        ],
        "A luz azul focada acentua a solidão existencial, modulando a percepção emocional da plateia sobre a dor do herói."
    ),
    # Q25 (E)
    (
        "Qual é a função do 'Julgamento Final' na estrutura dramática do Auto da Compadecida de Ariano Suassuna?",
        [
            "Anular todas as falas das personagens para que o público assista a uma apresentação de dança.",
            "Cobrar dívidas financeiras dos atores com o pagamento de taxas de estacionamento.",
            "Eleger o melhor ator da temporada por meio de cédulas de votação distribuídas na entrada.",
            "Determinar que a igreja do sertão seja transformada em um banco comercial internacional.",
            "Constituir o clímax moral e espiritual, confrontando o Diabo e a Misericórdia Divina pelas almas dos pobres."
        ],
        "O tribunal celestial sintetiza os dilemas morais da peça, onde a Compadecida intercede pelos fracos contra o rigor da Lei."
    ),
    # Q26 (A)
    (
        "Por que as rubricas de movimentação ('sai pela direita', 'recua aterrorizado') são essenciais para o ator durante a leitura do roteiro?",
        [
            "Porque organizam a ocupação geométrica do palco e expressam a psicologia da personagem pelo movimento corporal.",
            "Porque obrigam o artista a memorizar os nomes dos fabricantes dos sapatos utilizados na cena.",
            "Porque impedem que os atores olhem para a plateia durante as apresentações em auditórios.",
            "Porque autorizam que os artistas modifiquem as falas escritas pelo dramaturgo a qualquer momento.",
            "Porque servem para preencher o tempo de descanso dos técnicos de som e de iluminação predial."
        ],
        "O deslocamento no palco expressa poder, medo, aproximação ou rejeição, materializando a emoção no espaço físico."
    ),
    # Q27 (B)
    (
        "Em O Auto da Compadecida, a disputa em torno do enterro do cachorro da mulher do padeiro em latim satiriza:",
        [
            "O zelo dos veterinários pelo cuidado com a saúde de animais domésticos de estimação.",
            "A hipocrisia e a ganância das autoridades eclesiásticas que cedem ao dinheiro dos poderosos.",
            "A qualidade do pão comercializado pelos estabelecimentos comerciais do sertão paraibano.",
            "As dificuldades dos professores de latim em lecionar gramática clássica para jovens.",
            "A necessidade de as famílias rurais comprarem terrenos cemiteriais em capitais litorâneas."
        ],
        "A comédia desmascara o padre e o bispo que recusam o enterro ao cão do pobre, mas aceitam mediante o suborno do rico."
    ),
    # Q28 (C)
    (
        "Analise: 'SEVERINO (apontando a espingarda para o Bispo): — Pois então reze a sua última oração!'. Que função dramática essa fala cumpre?",
        [
            "Encerra a peça de forma pacífica com a celebração de um banquete comunitário no pátio.",
            "Demonstra que Severino pretendia convidar o sacerdote para participar de uma romaria religiosa.",
            "Instaura a crise máxima e o clímax da ação terrestre, precipitando o confronto fatal das personagens.",
            "Informa que a arma de fogo utilizada era apenas um brinquedo artesanal esculpido em madeira.",
            "Desvia o foco da narrativa para apresentar dados históricos sobre a colonização do semiárido."
        ],
        "A fala de Severino atinge o ápice da tensão terrena, desencadeando as mortes que transferirão a trama ao tribunal divino."
    ),
    # Q29 (D)
    (
        "No teatro de Augusto Boal (Teatro do Oprimido), qual é a inovação que transforma a relação entre o ator e a plateia?",
        [
            "A proibição do uso de iluminação elétrica em palcos construídos em praças públicas.",
            "A exigência de que os espectadores permaneçam vendados durante os três atos do espetáculo.",
            "O sorteio de prêmios em dinheiro para quem acertar o nome do assassino da trama teatral.",
            "A transformação do espectador passivo em 'espect-ator' ativo, que sobe ao palco para propor soluções cívicas.",
            "A cobrança de ingressos diferenciados conforme a classe social e o nível de escolaridade do público."
        ],
        "Boal rompe a quarta parede e convida a plateia a intervir na cena, ensaiando ações reais de libertação social."
    ),
    # Q30 (E)
    (
        "Em um diálogo teatral, quando duas personagens falam ao mesmo tempo em réplicas entrecortadas, o efeito sonoro traduz:",
        [
            "A disciplina impecável de oradores que aguardam pacientemente a sua vez de discursar.",
            "Um erro gravíssimo de ensaio que exige a devolução do dinheiro dos ingressos aos pagantes.",
            "A necessidade de os atores tomarem medicamentos para aprimorar a respiração pulmonar.",
            "A recusa do elenco em cumprir as diretrizes de pontuação estabelecidas pelo dramaturgo.",
            "A exaltação emocional, o desentendimento caótico e o nervosismo da discussão no clímax do conflito."
        ],
        "A sobreposição de vozes quebra o ritmo polido, mimetizando a agressividade e o calor de uma disputa real."
    ),
    # Q31 (A)
    (
        "Qual é o significado da 'quarta parede' na convenção da arquitetura e da ilusão teatral clássica?",
        [
            "A parede invisível imaginária que separa o espaço cênico dos atores do auditório onde fica a plateia.",
            "O muro de tijolos de concreto construído no fundo do palco para sustentar o teto do prédio.",
            "A cortina de veludo vermelho que se fecha no final da apresentação para receber os aplausos.",
            "A divisória de madeira que separa os camarins dos atores principais das salas de maquiagem.",
            "O tablado elevado onde os músicos da sonoplastia posicionam seus instrumentos de percussão."
        ],
        "A quarta parede é a convenção que permite aos atores agirem como se não estivessem sendo assistidos por ninguém."
    ),
    # Q32 (B)
    (
        "Analise: 'PADEIRO: — Mulher, esse cachorro come melhor que nós dois! MULHER: — Cala a boca, traste, que o bichinho tem sentimentos!'. A cena explora:",
        [
            "O estudo de cardápios saudáveis recomendados por médicos veterinários do sertão nordestino.",
            "O humor crítico que ridiculariza o apego fútil aos animais em detrimento da miséria dos empregados famintos.",
            "Uma defesa incondicional dos direitos dos animais de estimação perante a legislação sanitária municipal.",
            "Um desacordo financeiro sobre o preço de compra de sacos de trigo nas cooperativas da região.",
            "A demonstração de afeto conjugal harmonioso entre duas personagens da alta burguesia litorânea."
        ],
        "Suassuna satiriza a burguesia interiorana que esbanja mimos com o cão enquanto explora e nega comida a João Grilo."
    ),
    # Q33 (C)
    (
        "O que caracteriza a encenação de um 'auto' na tradição teatral que remonta à Idade Média ibérica?",
        [
            "Uma peça extensa de ficção científica com tripulantes que viajam em naves estelares.",
            "Um monólogo contemporâneo apresentado em auditórios universitários para bancas examinadoras.",
            "Uma peça curta de fundo moral ou religioso, onde personificações do bem e do mal disputam a alma humana.",
            "Uma audiência judicial transmitida por canais de televisão abertos para julgamento de crimes comuns.",
            "Um manual de instruções de trânsito rodoviário com ilustrações sobre placas de velocidade."
        ],
        "O auto é gênero poético-teatral alegórico onde figuras morais e espirituais debatem o destino da alma humana."
    ),
    # Q34 (D)
    (
        "Durante a leitura de um roteiro, a rubrica indica: '(com um sorriso forçado que não chega aos olhos)'. O ator deve:",
        [
            "Gargalhar ruidosamente pulando de joelhos pelo chão de madeira da sala de ensaios.",
            "Fechar os olhos e permanecer imóvel durante cinco minutos sem pronunciar nenhuma palavra.",
            "Comprar óculos escuros na ótica do bairro para ocultar a expressão de seus olhos em cena.",
            "Expressar no rosto a duplicidade da personagem, que finge simpatia enquanto guarda segundas intenções.",
            "Pedir desculpas à plateia e afirmar que não sabe realizar expressões faciais de sorriso."
        ],
        "A rubrica psicológica exige sutileza interpretativa: a máscara externa de cordialidade traída pela frieza do olhar."
    ),
    # Q35 (E)
    (
        "No Auto da Compadecida, a intervenção de Nossa Senhora em favor de João Grilo baseia-se no argumento de que:",
        [
            "João Grilo possuía terras férteis e pagava o dízimo da paróquia com pontualidade exemplar.",
            "Os crimes de João Grilo foram cometidos por engano tipográfico de redatores da polícia.",
            "As regras do Juízo Final exigem que todos os homens inteligentes sejam salvos da condenação eterna.",
            "O Diabo desistiu da acusação por considerar João Grilo uma pessoa de grande prestígio político.",
            "A fraqueza da carne e as agruras da miséria que ele sofreu no sertão atenuam suas faltas perante Deus."
        ],
        "A Compadecida advoga pela misericórdia: julga o pecador não pela rigidez da letra da lei, mas pela dor e fome de sua vida terrena."
    ),
    # Q36 (A)
    (
        "Em um seminário sobre dramaturgia, um aluno afirma que o teatro grego clássico utilizava máscaras (personas). A função primordial da máscara era:",
        [
            "Amplificar a projeção da voz do ator e definir visualmente a emoção e o tipo da personagem para a grande arena.",
            "Proteger os artistas contra a poeira e o calor do sol durante as celebrações religiosas da primavera.",
            "Impedir que os cidadãos atenienses reconhecessem os nomes dos filhos de governantes no palco.",
            "Substituir o figurino dos atores para baratear os custos de produção dos espetáculos populares.",
            "Garantir o anonimato de quem proferia críticas severas contra os comandantes militares da frota."
        ],
        "A máscara teatral grega possuía abertura acústica que projetava a fala e estampava a fisionomia trágica ou cômica."
    ),
    # Q37 (B)
    (
        "Analise: 'A luz do palco escurece lentamente (fade out) enquanto o som de um sino distante ecoa na sala'. Essa transição cênica indica:",
        [
            "Um defeito técnico na chave geral de energia elétrica do teatro municipal da capital.",
            "A conclusão simbólica de um ato ou cena, provocando uma pausa meditativa na plateia antes da mudança de quadro.",
            "O momento exato em que os espectadores devem acender as lanternas de seus aparelhos portáteis.",
            "A ordem expressa de evacuação imediata do prédio por motivo de segurança patrimonial contra incêndios.",
            "Que a apresentação foi cancelada e que os artistas se reunirão na calçada para receber sugestões."
        ],
        "O escurecimento progressivo (fade out) sela a carga emotiva do bloco e prepara a transição temporal e espacial."
    ),
    # Q38 (C)
    (
        "Em uma peça de teatro épico (como as de Bertolt Brecht), o distanciamento crítico é buscado pelo dramaturgo para:",
        [
            "Fazer o público chorar descontroladamente sem pensar nos problemas sociais do país.",
            "Obrigar que os atores utilizem unicamente roupas de época confeccionadas em tecidos de seda pura.",
            "Impedir a ilusão hipnótica e provocar a reflexão racional da plateia sobre a realidade social e política.",
            "Transformar os espetáculos teatrais em competições esportivas com entrega de troféus e medalhas.",
            "Exigir que os espectadores paguem mensalidades escolares para assistir às apresentações."
        ],
        "O efeito de estranhamento brechtiano combate a passividade emocional, instigando o público a transformar a sociedade."
    ),
    # Q39 (D)
    (
        "Quando um roteiro teatral indica a presença de um 'coro' na cena, qual é o papel histórico dessa voz coletiva?",
        [
            "Substituir a orquestra musical com canções de dança popular para entreter as crianças do bairro.",
            "Vender programas impressos e panfletos de propaganda durante o intervalo dos três atos.",
            "Atuar como juiz togado que aplica multas financeiras às personagens que descumprirem as leis.",
            "Comentar as ações dos protagonistas, representar a consciência coletiva e advertir sobre os desígnios morais.",
            "Interromper a fala das personagens para anunciar promoções comerciais de empresas parceiras."
        ],
        "Herdeiro da tragédia grega, o coro corporifica a voz da comunidade, comentando o destino trágico das personagens."
    ),
    # Q40 (E)
    (
        "Ao finalizar a leitura e o debate sobre o texto teatral no 7º ano, o estudante conclui que o roteiro dramático é:",
        [
            "Um documento burocrático sem valor artístico que deve ser decorado para a realização de provas.",
            "Uma compilação de piadas soltas desprovidas de qualquer compromisso com a reflexão cidadã e ética.",
            "Uma fórmula matemática rigorosa utilizada exclusivamente por arquitetos de edifícios urbanos.",
            "Um gênero obsoleto e ultrapassado que não tem nenhuma conexão com as artes visuais contemporâneas.",
            "Uma partitura poética viva que se realiza plenamente no corpo do ator, na voz da cena e no encontro com o público."
        ],
        "O texto dramático atinge seu ápice na corporificação cênica, quando a palavra literária ganha vida no palco."
    ),

    # =============================================================
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # =============================================================
    # Q41 (A)
    (
        "Em uma cena dramática, o protagonista declara amor eterno à noiva, mas a rubrica indica: '(olha furtivamente para a gaveta onde guarda o passaporte falso e as passagens de fuga)'. Como o diretor deve trabalhar essa duplicidade?",
        [
            "Harmonizar a voz apaixonada com o olhar inquieto, evidenciando à plateia a mentira e a traição premeditada.",
            "Orientar o ator a gritar com raiva no microfone para que a noiva descubra o plano na mesma hora.",
            "Retirar a gaveta do palco para que a cena se torne puramente romântica sem nenhum conflito ético.",
            "Fazer o ator rir da noiva perante o público, quebrando a seriedade do drama com trocadilhos vulgares.",
            "Substituir o passaporte por uma carta de amor verdadeira para evitar sentimentos ruins na plateia."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A dramaturgia apoia-se no contraste entre a fala verbal (declaração de afeto) e a ação gestual da rubrica (o passaporte de fuga).\n>\n"
            "> - **Etapa 2:** O trabalho de direção constrói a ironia dramática: o espectador torna-se cúmplice do segredo que a outra personagem ignora."
        )
    ),
    # Q42 (B)
    (
        "Considere o diálogo: 'PERSONAGEM A: — Você prometeu me ajudar! PERSONAGEM B (em silêncio, vira as costas e acende um cigarro)'. Qual é o peso dramático do silêncio de B?",
        [
            "Demonstra que o ator que interpreta B esqueceu o texto e precisa de auxílio do ponto no palco.",
            "O silêncio opera como ação cênica deliberada de desprezo e ruptura, comunicando mais que palavras.",
            "Comprova que a personagem B sofre de problemas auditivos e não compreendeu a exigência feita.",
            "Constitui uma falha de sonoplastia que deveria ter disparado um efeito sonoro de explosão na sala.",
            "Indica que o diálogo terminou e que os dois atores devem abandonar o palco imediatamente."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** No teatro, o silêncio e o gesto físico são signos dramáticos tão expressivos quanto a fala articulada.\n>\n"
            "> - **Etapa 2:** Dar as costas e acender o cigarro em silêncio materializa a indiferença calculada e a consumação da traição afetiva."
        )
    ),
    # Q43 (C)
    (
        "Em Auto da Compadecida, João Grilo engana o Encourado (o Diabo) reivindicando ser julgado não pela justiça fria, mas pela misericórdia. Sob o prisma ético e social, essa estratégia representa:",
        [
            "A tentativa covarde de um criminoso rico de escapar de penalidades financeiras na terra.",
            "Uma infração aos regulamentos de debates regimentais estabelecidos por câmaras de vereadores.",
            "A afirmação do pobre que sabe que a lei formal dos poderosos sempre o condenou, restando-lhe a graça divina.",
            "Uma defesa incondicional dos privilégios hereditários da nobreza feudal do sertão brasileiro.",
            "O desconhecimento de João Grilo sobre os princípios básicos de cidadania e convivência democrática."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Na experiência histórica do sertanejo vulnerável, a justiça dos homens sempre foi sinônimo de perseguição e opressão de classe.\n>\n"
            "> - **Etapa 2:** Apelar para a Misericórdia (A Compadecida) subverte o tribunal impiedoso: coloca a empatia e a fome acima do legalismo estéril."
        )
    ),
    # Q44 (D)
    (
        "Analise: 'O autor indica que no meio do monólogo do rei a coroa de ouro escorrega de sua cabeça e rola no chão empoeirado'. A rubrica contém valor simbólico de:",
        [
            "Um defeito na confecção do figurino encomendado pela equipe de produção da peça.",
            "Um comprovante de que as coroas metálicas devem ser fixadas com grampos de aço no cabelo.",
            "Uma sugestão para que a plateia suba ao palco e devolva o objeto de ouro aos atores.",
            "A queda iminente do poder tirânico e a fragilidade humana perante a marcha da história.",
            "Um aviso comercial sobre leilões de joias antigas realizados em galerias de arte da cidade."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A coroa no pó é metáfora visual da perda da autoridade sagrada e da decadência política do soberano.\n>\n"
            "> - **Etapa 2:** O objeto cênico antecipa o desfecho trágico da personagem, materializando a perda de sustentação de seu reinado."
        )
    ),
    # Q45 (E)
    (
        "Em uma encenação do Teatro do Oprimido de Augusto Boal, o espetáculo é interrompido no clímax do conflito trabalhista e o curinga pergunta: 'O que você faria se estivesse no lugar dele?'. O objetivo é:",
        [
            "Descobrir se os espectadores possuem diplomas de nível superior em direito constitucional.",
            "Fazer o público votar na compra de novos instrumentos de iluminação para o auditório.",
            "Apressar o encerramento da peça para que os funcionários do teatro possam voltar para casa.",
            "Pedir desculpas aos convidados pela incapacidade dos atores de terminarem o roteiro escrito.",
            "Romper a passividade e transformar o espectador em sujeito de ação política reflexiva no mundo real."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O Teatro Fórum de Boal desconstrói a barreira entre palco e plateia, tornando o teatro um ensaio para a revolução cotidiana.\n>\n"
            "> - **Etapa 2:** Ao convidar o espectador a subir e atuar, a dramaturgia mobiliza a inteligência coletiva para transformar a injustiça social."
        )
    ),
    # Q46 (A)
    (
        "Considere: 'CHICÓ: — Eu não me acho com coragem de morrer, João! JOÃO GRILO: — Deixa de besteira, Chicó! Para morrer, basta estar vivo!'. Essa réplica condensa com genialidade:",
        [
            "A filosofia popular sertaneja que encara a finitude com realismo lúcido, desassombro e humor.",
            "O desespero covarde de dois fugitivos da justiça que não possuem formação moral adequada.",
            "Um conselho médico científico sobre a necessidade de vacinação preventiva de doenças tropicais.",
            "Uma infração às normas de civilidade que exigem tratamento respeitoso entre empregados e patrões.",
            "Um estudo demográfico sobre a expectativa média de vida nas regiões periféricas do país."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A frase axiomática de João Grilo traduz a sabedoria trágica e bem-humorada do homem comum perante o destino universal.\n>\n"
            "> - **Etapa 2:** O riso desdramatiza o terror da morte, transformando a fragilidade da existência em motivo de cumplicidade e coragem."
        )
    ),
    # Q47 (B)
    (
        "Em um roteiro, a cena 4 termina com uma personagem gritando socorro na escuridão. A cena 5 inicia no dia seguinte em uma sala de café com risos e conversas fúteis. O contraste entre as cenas provoca:",
        [
            "Um erro cronológico imperdoável que deve ser corrigido pelo dramaturgo antes da publicação.",
            "Um choque de montagem (ironia dramática) que expõe a indiferença do mundo perante a dor do outro.",
            "A certeza de que a personagem que gritava socorro foi resgatada por vizinhos de madrugada.",
            "Um incentivo para que a plateia aprenda a preparar cafés da manhã requintados em suas casas.",
            "Uma demonstração de que cenas teatrais devem ser sempre organizadas em ordem alfabética."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A justaposição abrupta de planos emocionais opostos (angústia extrema versus futilidade burguesa) produz tensão ética.\n>\n"
            "> - **Etapa 2:** O leitor/espectador confronta-se com a frieza social: enquanto alguém perece no abandono, a rotina alheia prossegue indiferente."
        )
    ),
    # Q48 (C)
    (
        "Um dramaturgo compõe uma peça em que os atores usam roupas contemporâneas (jeans e tênis), mas falam em versos rimados de cordel do século dezenove. Essa escolha artística visa:",
        [
            "Demonstrar que a equipe não possuía verba suficiente para alugar roupas de época em brechós.",
            "Comprovar que roupas modernas facilitam a movimentação corporal em coreografias de dança.",
            "Promover o anacronismo poético consciente, mostrando a atualidade permanente das matrizes populares.",
            "Obrigar que as famílias comprem ingressos antecipados para garantir assentos na primeira fileira.",
            "Cumprir exigências regimentais de censura cênica vigentes no município onde se localiza o teatro."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A fusão entre o visual contemporâneo e a forma poética tradicional quebra o engessamento folclórico da cena.\n>\n"
            "> - **Etapa 2:** O diálogo entre tempos históricos atesta a força atemporal do romanceiro popular, que continua vivo para criticar o presente."
        )
    ),
    # Q49 (D)
    (
        "Analise: 'O vilão ajoelha-se no chão fingindo rezar fervorosamente enquanto pisca o olho esquerdo para seu cúmplice na plateia'. Esse jogo cênico exige do ator:",
        [
            "A interrupção imediata da encenação para pedir desculpas aos fiéis presentes no auditório.",
            "O uso de lentes de contato coloridas para que a piscadela seja visualizada em câmeras digitais.",
            "A leitura em voz alta de todas as orações tradicionais contidas em manuais de catecismo.",
            "O domínio da duplicidade cênica, mantendo a máscara de piedade no corpo e a malícia na quebra com o cúmplice.",
            "A renúncia ao papel principal para atuar apenas como técnico de sonoplastia nos bastidores."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A cena exige atuação em dois níveis de recepção: a farsa perante as personagens e a verdade perante a plateia.\n>\n"
            "> - **Etapa 2:** A habilidade corporal do ator sustenta a cumplicidade do aparte sem palavras, garantindo a eficácia do efeito cômico."
        )
    ),
    # Q50 (E)
    (
        "No Auto da Compadecida, a figura de Jesus Cristo é apresentada como um homem negro (Manuel). Essa caracterização subverte com coragem poética:",
        [
            "As regras da gramática normativa que proíbem o uso de nomes próprios em textos de teatro.",
            "A legislação do Ministério da Educação sobre a padronização de uniformes em escolas públicas.",
            "Os tratados de arquitetura renascentista que desenhavam templos religiosos na Europa clássica.",
            "A obrigação de que todas as peças teatrais sobre religião sejam escritas exclusivamente em latim.",
            "A iconografia eurocêntrica tradicional, identificando o Salvador com o povo pobre, marginalizado e oprimido."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Historicamente, a arte colonial retratou as divindades com traços nórdicos e distantes da população brasileira miscigenada.\n>\n"
            "> - **Etapa 2:** Ao corporificar Jesus como Manuel, preto e carpinteiro, Suassuna alia teologia da libertação, afeto popular e dignidade antirracista."
        )
    ),
    # Q51 (A)
    (
        "Analise o roteiro: 'LADY MACBETH (esfregando febrilmente as mãos): — Sai, mancha maldita! Quem diria que o velho tinha tanto sangue em si?'. O gesto das mãos simboliza:",
        [
            "A tentativa desesperada e inútil da mente perturbada de lavar a culpa indelével de um assassinato.",
            "Um problema dermatológico crônico causado pelo uso de produtos químicos de limpeza doméstica.",
            "A falta de toalhas de banho limpas nos aposentos reais do castelo medieval escocês.",
            "O hábito de nobres lavarem as mãos antes de participarem de cerimônias solenes de coroação.",
            "Uma recomendação de higiene sanitária transmitida por médicos da corte durante a peste negra."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O gesto obsessivo da personagem shakespeariana atua como somatização física do remorso e da podridão moral.\n>\n"
            "> - **Etapa 2:** A água imaginária não apaga o sangue do crime, demonstrando que a consciência é o juiz implacável de nossas ações."
        )
    ),
    # Q52 (B)
    (
        "Em um espetáculo de rua, os atores utilizam caixotes de madeira que se transformam sucessivamente em trono, altar, barco e caixão. Essa versatilidade cenográfica expressa:",
        [
            "A incapacidade da equipe de planejar uma cenografia realista de acordo com as normas da ABNT.",
            "O poder da convenção teatral e da imaginação poética, onde o signo simples ganha múltiplos sentidos pela ação.",
            "A obrigação de a prefeitura municipal recolher todos os caixotes de feira após o meio-dia.",
            "A falta de respeito com o público pagante por não apresentar móveis caros e estofados de veludo.",
            "Uma tentativa de vender madeiras usadas para marcenarias que funcionam nos arredores da praça."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O teatro despojado aposta no princípio da polissemia do objeto: a matéria física transmuta-se pelo gesto e pela convenção.\n>\n"
            "> - **Etapa 2:** O espectador participa ativamente da ilusão cênica, completando com sua imaginação a nobreza do trono ou o abismo do caixão."
        )
    ),
    # Q53 (C)
    (
        "Considere: Um dramaturgo redige uma cena em que duas personagens discutem sobre o amor, mas a sonoplastia insere ao fundo o som de tambores de guerra marchando. O contraste sonoro visa:",
        [
            "Avisar que a banda musical do município está ensaiando para o desfile cívico de independência.",
            "Ocultar as falas dos atores porque o texto romântico continha erros gramaticais de colocação pronominal.",
            "Criar uma contradição dramática que antecipa a tragédia histórica que esmagará os sonhos dos amantes.",
            "Incentivar o público a se alistar nas forças armadas do país para combater em frentes de batalha.",
            "Testar a qualidade dos alto-falantes instalados nas paredes laterais do teatro comunitário."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A sonoplastia opera como contraponto crítico (ironia sonora): a doçura íntima da palavra é cercada pela violência da marcha bélica.\n>\n"
            "> - **Etapa 2:** A dissonância avisa a plateia de que o destino dos amantes está irremediavelmente condenado pelas forças opressivas da guerra."
        )
    ),
    # Q54 (D)
    (
        "No Auto da Compadecida, João Grilo usa a gaita que supostamente ressuscita os mortos para enganar Severino e o Padeiro. Esse recurso dramatúrgico herda da farsa popular:",
        [
            "O uso de instrumentos musicais caros importados de grandes fábricas de instrumentos acústicos.",
            "A obrigação de todos os atores estudarem técnicas de canto lírico em conservatórios estaduais.",
            "A proibição do uso de armas de fogo em peças teatrais encenadas em auditórios de colégios.",
            "O motivo do embuste engenhoso (a trapaça cômica), em que o pícaro explora a crendice alheia para salvar a própria pele.",
            "A necessidade de as paróquias organizarem festivais de sanfona e zabumba durante as noites de São João."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A gaita mágica remonta à tradição do picarismo ibérico e da commedia dell'arte: o servo astuto usa a ilusão contra a força bruta.\n>\n"
            "> - **Etapa 2:** O riso nasce do triunfo da inteligência desarmada sobre a ganância e a violência dos poderosos, celebrando a vitória do fraco."
        )
    ),
    # Q55 (E)
    (
        "Analise: 'A atriz permanece imóvel no centro do palco. Uma gota de água cai lentamente em um balde de lata: ploc... ploc... ploc... A luz diminui até a escuridão total'. O efeito cênico construído é:",
        [
            "A constatação de que o telhado do teatro precisa de obras urgentes de impermeabilização contra chuvas.",
            "O desespero dos técnicos de som por não conseguirem desligar os aparelhos acústicos do palco.",
            "A cobrança de tarifas de água pelo departamento municipal de saneamento básico e esgotos.",
            "A recomendação para que os estudantes levem guarda-chuvas para as aulas práticas de teatro.",
            "A fusão minimalista de som, luz e silêncio que materializa a passagem lenta do tempo e a angústia da espera."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A contenção de recursos sensoriais (a gota isolada e a luz esvanecendo) concentra a atenção da plateia no essencial.\n>\n"
            "> - **Etapa 2:** A cena atinge densidade poética suprema: o tempo transforma-se em matéria palpável e a espera torna-se silêncio dramático compartilhado."
        )
    ),
    # Q56 (A)
    (
        "Em um roteiro teatral, o personagem pronuncia um monólogo de quatro páginas sobre a velhice. Para que a apresentação não se torne estática e cansativa, a encenação deve:",
        [
            "Modular as nuances de voz, explorar pausas dramáticas e articular microações corporais com os objetos do espaço.",
            "Substituir o ator principal por um robô eletrônico que leia as páginas com velocidade acelerada.",
            "Distribuir cópias impressas do texto para que os espectadores leiam sozinhos em seus assentos.",
            "Aumentar o volume da música de fundo até que a fala do ator seja totalmente abafada.",
            "Interromper o monólogo a cada trinta segundos para exibir anúncios comerciais de patrocinadores."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O monólogo extenso exige riqueza na partitura física do ator: a imobilidade total monótona mata a teatralidade da cena.\n>\n"
            "> - **Etapa 2:** A variação de ritmo, as quebras de entonação e a relação sensível com os móveis e a luz conferem vida e humanidade ao discurso."
        )
    ),
    # Q57 (B)
    (
        "Considere: 'CHICÓ: — João, se nós morrermos agora, quem vai contar a história? JOÃO GRILO: — Deixa de ser frouxo, Chicó! O teatro existe para isso mesmo!'. A quebra da ilusão cênica (metateatro) serve para:",
        [
            "Avisar que o espetáculo foi cancelado e que os atores retornarão aos camarins da companhia.",
            "Lembrar com inteligência que estamos diante de uma representação artística, celebrando o poder imortal do teatro.",
            "Comprovar que Chicó e João Grilo eram os verdadeiros autores dos textos de dramaturgia brasileira.",
            "Exigir que os espectadores assinem uma lista de presença para entrega na secretaria do colégio.",
            "Proibir que as crianças do auditório façam perguntas aos atores durante a apresentação da peça."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O metateatro é a cena que fala de si própria: a personagem reconhece que habita um palco e dialoga com a ficção.\n>\n"
            "> - **Etapa 2:** A tirada consagra a missão da arte dramática: os homens passam e morrem, mas suas histórias permanecem imortais na memória da cena."
        )
    ),
    # Q58 (C)
    (
        "Um dramaturgo indica que durante o diálogo trágico dos amantes uma cortina de gaze fina desce entre o palco e a plateia com projeção de sombras borradas. O dispositivo cênico provoca:",
        [
            "O cancelamento do espetáculo por problemas de visibilidade nos assentos da plateia.",
            "A indignação dos espectadores que compraram ingressos caros para assistir aos rostos nítidos.",
            "O distanciamento estético que transforma a cena em memória onírica, como se espiássemos um sonho distante.",
            "A obrigatoriedade de acender as luzes da sala para que os atores consigam enxergar o chão.",
            "Uma homenagem à indústria têxtil nacional que fabrica tecidos de algodão de alta qualidade."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A tela translúcida (filtro de gaze) esfuma as linhas dos corpos e dissipa a nitidez crua da realidade imediata.\n>\n"
            "> - **Etapa 2:** A cena ganha dimensão de lembrança espectral ou devaneio poético, acentuando a sensação de perda irreparável e melancolia lírica."
        )
    ),
    # Q59 (D)
    (
        "No desfecho do Auto da Compadecida, João Grilo volta à vida na terra e decide cumprir a promessa de entregar todo o dinheiro de Severino a Nossa Senhora. Essa atitude encerra a peça com:",
        [
            "A vitória do egoísmo individual e a comprovação de que o dinheiro deve ser acumulado a qualquer custo.",
            "A declaração de falência da paróquia sertaneja e a demissão sumária de todos os seus sacerdotes.",
            "O desrespeito à vontade do cangaceiro que desejava a compra de novas armas de fogo para o bando.",
            "A consagração da honra, da gratidão sincera e da libertação espiritual da ganância pela fé popular.",
            "A ordem de prisão imediata contra João Grilo expedida pelas autoridades judiciais da capital."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** João Grilo, que usou de todas as artimanhas para sobreviver à miséria, curva-se espontaneamente perante a gratidão à Compadecida.\n>\n"
            "> - **Etapa 2:** Desapegar-se do ouro sela sua redenção ética: prova que a esperteza do sertanejo não é ambição vil, mas defesa digna da vida."
        )
    ),
    # Q60 (E)
    (
        "Ao concluir o percurso completo de 20 capítulos de Língua Portuguesa do 7º ano com o estudo do texto dramático, qual horizonte formativo o estudante atinge?",
        [
            "A capacidade de memorizar regras gramaticais frias para preencher formulários burocráticos sem sentido.",
            "A ilusão de que a linguagem deve ser rebuscada e distante das pessoas comuns para demonstrar erudição.",
            "A convicção de que o texto literário e as artes cênicas não possuem nenhuma utilidade na vida contemporânea.",
            "A dependência de manuais rígidos que proíbem o exercício da criatividade e da autoria de textos jovens.",
            "O domínio integral da palavra falada e escrita, a sensibilidade estética e a emancipação cidadã, crítica e solidária."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A jornada do 7º ano articulou gramática viva, jornalismo ético, legislação cidadã, métodos de pesquisa e patrimônio literário.\n>\n"
            "> - **Etapa 2:** O estudante consolida sua autonomia leitora e expressiva, pronto para atuar no mundo como sujeito ético, sensível e transformador."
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
objeto_de_conhecimento: "O Texto Teatral e Dramático: Estrutura do Roteiro Cênico, Diálogos, Monólogos, Apartes, Rubricas (Didascálias) e Performance"
habilidades: "EF67LP29, EF67LP30, EF69LP52, EF69LP53"
ebook_fonte: "ef67lp29-ef69lp52-texto-dramatico-teatro.md"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
distribuicao_gabarito: "12 A, 12 B, 12 C, 12 D, 12 E"
tempo_estimado_resolucao: "120-150 minutos"
status_de_revisao: "Homologado"
fonte_bibliografica: "ARISTÓTELES. Poética. Tradução de Ana Maria Valente. 4. ed. Lisboa: Fundação Calouste Gulbenkian, 2011; BOAL, Augusto. Teatro do Oprimido e Outras Poéticas Políticas. São Paulo: Cosac Naify, 2013; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; MAGALDI, Sábato. Panorama do Teatro Brasileiro. 6. ed. São Paulo: Global, 2004; PALLOTTINI, Renata. Dramaturgia: A Construção do Personagem. São Paulo: Ática, 2005; SUASSUNA, Ariano. Auto da Compadecida. 37. ed. Rio de Janeiro: Agir, 2014."
---

# Banco de Exercícios: O Texto Teatral e Dramático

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
        tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP29, EF67LP30, EF69LP52, EF69LP53 | dificuldade: {dif} | objeto: texto-teatral-dramatico-roteiro -->\n"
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

1. ARISTÓTELES. **Poética**. Tradução de Ana Maria Valente. 4. ed. Lisboa: Fundação Calouste Gulbenkian, 2011.
2. BOAL, Augusto. **Teatro do Oprimido e Outras Poéticas Políticas**. São Paulo: Cosac Naify, 2013.
3. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
4. MAGALDI, Sábato. **Panorama do Teatro Brasileiro**. 6. ed. São Paulo: Global, 2004.
5. PALLOTTINI, Renata. **Dramaturgia: A Construção do Personagem**. São Paulo: Ática, 2005.
6. SUASSUNA, Ariano. **Auto da Compadecida**. 37. ed. Rio de Janeiro: Agir, 2014.
"""

    return header + "".join(body) + footer

if __name__ == "__main__":
    validar_regras()
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 20!")

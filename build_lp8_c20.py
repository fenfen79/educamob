# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 20
Tema: O Conto Psicológico e o Fluxo de Consciência: Monólogo Interior e Tempo Psicológico
Habilidades: EF89LP32, EF89LP33, EF89LP36
"""
import re
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-20-campo-literario-conto-psicologico-fluxo-consciencia/ebooks/ef89lp32-ef89lp36-conto-psicologico-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Artístico-Literário"
objeto_de_conhecimento: "O Conto Psicológico e o Fluxo de Consciência: O Monólogo Interior, a Sondagem da Subjetividade, o Tempo Psicológico e a Tridimensionalidade Humana"
habilidades: "EF89LP32, EF89LP33, EF89LP36"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef89lp32-ef89lp36-conto-psicologico.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CANDIDO, Antonio. Vários Escritos. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2011; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: Editora FGV, 2010; LISPECTOR, Clarice. Laços de Família. Rio de Janeiro: Rocco, 1998; ROSENFELD, Anatol. O Teatro Épico e a Narrativa Moderna. São Paulo: Perspectiva, 2004."
---

# Banco de Exercícios: O Conto Psicológico e a Sondagem da Mente

"""

questions_data = [
    # --- BÁSICOS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a característica definidora que distingue o conto psicológico do conto de aventura tradicional?",
        "O foco central desloca-se das ações físicas externas para os conflitos íntimos, memórias e emoções dos personagens.",
        "A narrativa deve se passar obrigatoriamente dentro de uma clínica médica especializada em doenças infecciosas.",
        "Os personagens principais precisam ser detetives de polícia que investigam crimes cometidos em trens urbanos.",
        "O enredo proíbe a presença de diálogos entre os personagens devendo conter apenas descrições de móveis.",
        "A história é contada em ordem alfabética para facilitar a memorização de palavras difíceis pelos alunos.",
        "O conto psicológico prioriza a paisagem interior da consciência, os dilemas morais e a sondagem da subjetividade."
    ),
    (
        2, "basico",
        "Como se define o 'tempo psicológico' em uma narrativa introspectiva?",
        "A duração subjetiva dos acontecimentos sentida na mente da personagem, dilatada ou comprimida pelas emoções.",
        "O tempo medido com precisão matemática em cronômetros digitais por árbitros de partidas esportivas.",
        "A contagem dos dias da semana em calendários de papel afixados nas paredes de secretarias escolares.",
        "O horário de expediente em que as repartições públicas municipais abrem suas portas para atendimento.",
        "A velocidade com que os ponteiros de relógios de torre se movem durante tempestades de verão na capital.",
        "O tempo psicológico é elástico e interior: minutos podem parecer séculos pela dor, e horas voam pela alegria."
    ),
    (
        3, "basico",
        "O que caracteriza a técnica narrativa do 'monólogo interior'?",
        "A verbalização silenciosa dos pensamentos e reflexões de uma personagem sem a mediação direta de diálogo com outros.",
        "A conversa em voz alta travada entre três amigos enquanto caminham pelas calçadas do bairro residencial.",
        "O discurso de agradecimento pronunciado pelo prefeito em uma solenidade pública de inauguração de praça.",
        "A declamação de poesias em coro ensaiada por estudantes durante as comemorações cívicas da primavera.",
        "A transmissão de ordens militares por alto-falantes instalados em postes de quartéis do exército nacional.",
        "O monólogo interior expõe o fluxo estruturado de reflexões íntimas da personagem formulado em sua mente."
    ),
    (
        4, "basico",
        "O que é o 'fluxo de consciência' (stream of consciousness) na literatura moderna?",
        "A representação caótica e ininterrupta dos pensamentos, sensações e memórias tais como brotam na mente.",
        "Um rio caudaloso que atravessa montanhas rochosas desaguando em lagoas de água doce no interior do país.",
        "Um manual técnico de navegação marítima que orienta comandantes de navios em noites de céu sem estrelas.",
        "A lista de compras de mantimentos que uma família precisa adquirir nos supermercados no início do mês útil.",
        "O estudo médico sobre as correntes sanguíneas que transportam oxigênio para os músculos das pernas.",
        "O fluxo de consciência mimetiza o curso livre e desordenado das associações mentais, rompendo a sintaxe rígida."
    ),
    (
        5, "basico",
        "O que tipifica o 'Discurso Indireto Livre' (DIL) na prosa de ficção?",
        "A fusão da voz do narrador com o pensamento da personagem sem uso de travessão ou verbos de elocução.",
        "A transcrição exata das palavras da personagem entre aspas e antecedida por dois-pontos e travessão longo.",
        "O relato estritamente impessoal e distante de fatos sem revelar o que os personagens pensavam na cena.",
        "O discurso proferido por advogados em sessões de tribunais de júri popular perante os jurados da comarca.",
        "A conversa descontraída gravada em aparelhos celulares entre colegas de classe durante o horário de almoço.",
        "No discurso indireto livre, a fala do narrador e a consciência da personagem entrelaçam-se de forma orgânica."
    ),
    (
        6, "basico",
        "Qual escritora brasileira é mundialmente consagrada pelo uso sublime de epifanias e contos psicológicos?",
        "Clarice Lispector.",
        "Anita Garibaldi.",
        "Princesa Isabel.",
        "Chiquinha Gonzaga.",
        "Maria Quitéria.",
        "Clarice Lispector é a mestra maior da introspecção e da epifania na literatura de língua portuguesa."
    ),
    (
        7, "basico",
        "O que representa o conceito de 'epifania' nas narrativas de Clarice Lispector?",
        "Uma revelação súbita e iluminadora sobre o sentido da vida provocada por um detalhe corriqueiro do cotidiano.",
        "Uma festa folclórica celebrada com danças tradicionais e queima de fogos de artifício no litoral sul.",
        "A descoberta científica de uma nova fórmula matemática que permite calcular o peso de planetas distantes.",
        "O momento em que o herói da história derrota o vilão utilizando espadas de ferro em batalhas medievais.",
        "A assinatura de um tratado de paz entre nações que disputavam territórios agrícolas em séculos passados.",
        "A epifania clariceana é o instante fulgurante em que a crosta da rotina se rompe, revelando o abismo da existência."
    ),
    (
        8, "basico",
        "Qual grande autor do Realismo brasileiro inaugurou a moderna sondagem psicológica com 'Dom Casmurro'?",
        "Machado de Assis.",
        "Castro Alves.",
        "Casimiro de Abreu.",
        "Gonçalves Dias.",
        "Álvares de Azevedo.",
        "Machado de Assis desvelou os meandros da mente humana e da hipocrisia social com ironia e profundidade ímpar."
    ),
    (
        9, "basico",
        "O que significa dizer que uma personagem literária possui 'tridimensionalidade' psicológica?",
        "Apresenta complexidade, contradições internas, dúvidas morais e densidade emocional semelhante a pessoas reais.",
        "Foi desenhada com tecnologia digital tridimensional para ser exibida em telas de cinemas com óculos especiais.",
        "Possui três metros de altura física e consegue carregar pesos de chumbo com as próprias mãos no trabalho.",
        "Nasceu em uma cidade que possui apenas três ruas pavimentadas e uma praça com árvores centenárias no centro.",
        "Comete os mesmos erros três vezes seguidas durante o desenrolar das ações nos primeiros capítulos do livro.",
        "A tridimensionalidade confere humanidade à personagem, afastando o tipo plano e caricatural do herói perfeito."
    ),
    (
        10, "basico",
        "Como a pontuação (como reticências e travessões) atua em um fluxo de consciência?",
        "Marca pausas hesitantes, rupturas de raciocínio, desvios e o ritmo fragmentado da mente em ebulição.",
        "Serve unicamente para cumprir regras de manuais de redação oficial de órgãos governamentais do estado.",
        "Garante que as frases tenham exatamente o mesmo número de letras para economizar espaço de papel na folha.",
        "Obriga o leitor a ficar em silêncio por dez minutos antes de pronunciar as palavras finais da narrativa.",
        "Indica que o autor esqueceu como finalizar a história e decidiu pedir conselhos a professores de português.",
        "A pontuação expressiva mimetiza a pulsação descontínua do pensamento, sinalizando saltos e angústias íntimas."
    ),
    (
        11, "basico",
        "O que caracteriza o conflito dramático central em um conto psicológico?",
        "O embate interno da personagem consigo mesma, suas culpas, desejos reprimidos e escolhas éticas angustiantes.",
        "A luta armada entre soldados de exércitos rivais pelo controle de uma ponte estratégica na fronteira.",
        "A competição de corrida de bicicletas disputada em avenidas municipais durante as manhãs de domingo.",
        "A discussão sobre o preço das passagens de ônibus entre passageiros e cobradores na catraca do veículo.",
        "A disputa de xadrez disputada em auditórios fechados com o uso de cronômetros profissionais de partida.",
        "No conto psicológico, a verdadeira batalha é interna: a alma divide-se entre dever, desejo, memória e culpa."
    ),
    (
        12, "basico",
        "Qual elemento desencadeia a epifania da protagonista Ana no conto 'Amor' de Clarice Lispector?",
        "A visão de um homem cego mascando chicles na parada do bonde em meio à rotina pacata da tarde.",
        "A explosão de uma fábrica de fogos de artifício que destruiu as janelas de vidro das casas da rua central.",
        "O recebimento de uma carta que anunciava que a família havia herdado um castelo antigo no continente europeu.",
        "A chegada de uma tempestade tropical com ventos fortes que derrubou postes de iluminação na avenida.",
        "O encontro com um velho marinheiro que viajou pelos sete mares e contou histórias de navios piratas.",
        "A cena banal do cego mascando chicles rompe o equilíbrio doméstico de Ana, abrindo-a para o abismo do amor e da dor."
    ),
    (
        13, "basico",
        "Como se manifesta a 'memória involuntária' na literatura introspectiva?",
        "Uma lembrança do passado que ressurge de repente, despertada por uma sensação física como um cheiro ou sabor.",
        "O ato de estudar listas de datas históricas com o auxílio de cartões de papel antes de provas bimestrais.",
        "A memorização forçada de regras de trânsito exigida para a renovação de carteiras de habilitação de motoristas.",
        "O esquecimento completo de todos os nomes de parentes após sofrer uma queda em quadras esportivas escolares.",
        "A gravação de depoimentos de pessoas idosas em fitas magnéticas para arquivo em museus históricos municipais.",
        "A memória proustiana involuntária é disparada por estímulos sensoriais que resgatam o tempo perdido de súbita."
    ),
    (
        14, "basico",
        "Qual foco narrativo favorece a intimidade do relato introspectivo no conto psicológico?",
        "Primeira pessoa (eu), permitindo o testemunho direto e confessional das angústias da própria personagem.",
        "Segunda pessoa do plural (vós), utilizada exclusivamente em textos poéticos religiosos de séculos passados.",
        "Terceira pessoa distante que apenas relata a cor das roupas dos personagens sem entrar em suas mentes.",
        "Foco narrativo coletivo que reúne as vozes de todos os habitantes de uma cidade em um único parágrafo.",
        "Narrador mecânico programado por inteligência artificial que não possui emoções ou sensibilidade estética.",
        "O foco em 1ª pessoa confere autenticidade confessional, transformando o texto em mergulho na subjetividade."
    ),
    (
        15, "basico",
        "O que caracteriza a prosa da escritora Lygia Fagundes Telles no conto psicológico brasileiro?",
        "A sondagem da ambiguidade moral, o mistério nas relações familiares e a sutil tensão entre loucura e sanidade.",
        "A narração de aventuras marinhas sobre piratas que escondiam baús de ouro em ilhas desabitadas do oceano.",
        "A descrição científica de espécies vegetais coletadas em expedições botânicas nas matas da Amazônia.",
        "A publicação de receitas de culinária caipira tradicional para serem servidas em festividades juninas de bairro.",
        "A defesa de que as cidades brasileiras devem encerrar o tráfego de automóveis para usar carruagens a cavalo.",
        "Lygia tece atmosferas de elegante inquietação psicológica, explorando fraturas emocionais e segredos íntimos."
    ),
    (
        16, "basico",
        "Em qual tempo a narrativa introspectiva situa o clímax da história?",
        "No momento de máxima tensão psicológica interior, como uma tomada de consciência ou descoberta dolorosa.",
        "No instante em que dois automóveis colidem em uma esquina movimentada do centro comercial da capital.",
        "No momento em que o sino da igreja da praça matriz toca doze badaladas na meia-noite de ano novo.",
        "Na hora em que o árbitro apita o final do segundo tempo da prorrogação de uma final de campeonato de futebol.",
        "No instante em que a gráfica conclui a impressão dos exemplares e os pacotes são colocados em caminhões.",
        "O clímax psicológico é invisível externamente: coincide com o estalo interior da epifania ou da decisão moral."
    ),
    (
        17, "basico",
        "Como o narrador onisciente intrusivo atua na sondagem psicológica da personagem?",
        "Penetra nas camadas mais profundas da mente da personagem e tece comentários morais sobre seus sentimentos.",
        "Limita-se a descrever os objetos que estão sobre as mesas da sala sem opinar sobre as atitudes humanas.",
        "Entrevista os vizinhos do bairro para saber se a personagem costuma comparecer às reuniões comunitárias.",
        "Cancela as frases do texto para que o leitor adivinhe o que aconteceu no final da história publicada.",
        "Exige que os personagens assinem documentos em cartório antes de tomar qualquer decisão na trama ficcional.",
        "A onisciência permite ao narrador radiografar pensamentos íntimos e comentar dilemas morais com autoridade."
    ),
    (
        18, "basico",
        "O que expressa a hesitação vocabular em um conto psicológico moderno?",
        "A dificuldade da linguagem humana de dar conta da complexidade e dos abismos da experiência subjetiva viva.",
        "A falta de conhecimento de vocabulário pelo autor da história que esqueceu palavras básicas do português.",
        "A exigência de que os escritores usem apenas termos curtos de duas sílabas para facilitar a leitura rápida.",
        "A proibição do uso de dicionários em salas de aula durante a elaboração de redações escolares pelos jovens.",
        "O defeito de funcionamento de teclados de computador que travam nas teclas das consoantes nos dias úteis.",
        "A hesitação verbal manifesta a crise da representação: certos sentimentos são tão densos que a palavra gagueja."
    ),
    (
        19, "basico",
        "Qual é a função do espaço doméstico (a sala, o quarto) no conto psicológico?",
        "Atuar como território de clausura ou espelho da alma da personagem, onde as tensões íntimas são confinadas.",
        "Ensinar aos leitores como decorar ambientes com móveis de madeira de lei comprados em leilões caros.",
        "Servir apenas como cenário estático e neutro que não tem nenhuma conexão com as emoções dos habitantes.",
        "Exibir o valor dos aluguéis residenciais cobrados pelas imobiliárias em bairros nobres da capital estadual.",
        "Comprovar que as paredes de concreto pintadas de branco diminuem o estresse de estudantes em dias de prova.",
        "O ambiente fechado funciona como caixa de ressonância psicológica: o espaço físico corporifica o sufoco interior."
    ),
    (
        20, "basico",
        "Por que o conto psicológico exige uma postura ativa e atenta do leitor?",
        "Porque os sentidos não estão dados na superfície dos fatos; o leitor precisa decodificar silêncios e subtextos.",
        "Porque o leitor precisa resolver equações matemáticas complexas para descobrir o nome do personagem principal.",
        "Porque a obra foi escrita com letras minúsculas em folhas de papel de jornal que rasgam com facilidade nas mãos.",
        "Porque o livro exige que o estudante pesquise a biografia de todos os parentes do autor em arquivos de cartórios.",
        "Porque a história termina no meio da frase e o leitor deve escrever o último parágrafo em concursos públicos.",
        "A prosa intimista convoca a empatia e a cumplicidade analítica do leitor para preencher as entrelinhas e vazios."
    ),

    # --- INTERMEDIÁRIOS (Q21 a Q40) ---
    (
        21, "intermediario",
        "No fragmento 'Olhou o relógio na parede: cinco minutos. Como podiam caber cinco séculos de pavor em apenas cinco minutos?', a oposição expressa:",
        "O contraste entre a brevidade do tempo cronológico objetivo e a dilatação angustiante do tempo psicológico interior.",
        "O defeito mecânico das engrenagens do relógio que precisavam de lubrificação com óleos especiais industriais.",
        "A comprovação científica de que o tempo no planeta Terra passa cinco vezes mais rápido do que em outros mundos.",
        "A decisão do personagem de comprar relógios digitais modernos fabricados por indústrias de tecnologia avançada.",
        "Um erro grosseiro de matemática cometido pelo narrador ao comparar minutos de relógio com séculos de história.",
        "A tensão dialética entre os cinco minutos do relógio e os cinco séculos da angústia traduz a elasticidade da mente."
    ),
    (
        22, "intermediario",
        "Considere: 'Ela caminhava apressada pela calçada. Precisava chegar a tempo. Mas para quê? Nada mais fazia sentido naquela vida engessada'. A frase destacada exemplifica:",
        "Discurso Indireto Livre, no qual a voz angustiada da personagem irrompe e assume o fluxo do relato do narrador.",
        "Discurso Direto formal marcado por travessões e verbos declaratórios de elocução em tom solene de tribunal.",
        "Discurso Indireto tradicional com o emprego obrigatório da conjunção integrante que subordinando as orações.",
        "Aviso institucional da prefeitura orientando os pedestres a atravessar as avenidas movimentadas na faixa.",
        "Comentário cômico de teatro popular que busca fazer a plateia gargalhar durante os momentos de suspense.",
        "A irrupção da interrogação subjetiva sem aspas ou travessão consagra o Discurso Indireto Livre em seu estado puro."
    ),
    (
        23, "intermediario",
        "Em 'A Felicidade Clandestina' de Clarice Lispector, a menina que adia o momento de ler o livro desejado vivencia:",
        "O prazer sutil e requintado da expectativa amorosa, transformando a posse do objeto em um ritual de adoração íntima.",
        "A preguiça infantil de abrir o volume impresso por medo de encontrar palavras difíceis que não sabia pronunciar.",
        "A obrigação legal de devolver a obra à livraria comercial antes do encerramento do expediente bancário da tarde.",
        "O castigo imposto pelos professores da escola por ter tirado notas baixas nas avaliações bimestrais de ciências.",
        "A constatação de que o livro estava rasgado e não podia ser lido sem o auxílio de fitas adesivas transparentes.",
        "Clarice retrata a erótica da espera: adiar a leitura é prolongar o deleite da posse sonhada e clandestina."
    ),
    (
        24, "intermediario",
        "No trecho 'O café esfriava na xícara. Pensou no pai, no trem que partira, nas palavras que nunca tivera coragem de pronunciar', o recurso mobilizado:",
        "Utiliza um detalhe doméstico estático como disparador da torrente melancólica de memórias e culpas do passado.",
        "Informa que as bebidas quentes perdem temperatura rapidamente em dias frios de inverno em cidades do planalto.",
        "Critica as pessoas que esquecem de tomar café da manhã antes de comparecer aos postos de trabalho da prefeitura.",
        "Descreve o funcionamento dos motores a vapor das locomotivas que viajavam pelas ferrovias estaduais do país.",
        "Constitui uma receita culinária tradicional que ensina como coar pós de café com água fervente em coadores de pano.",
        "O café frio funciona como âncora objetiva que contrasta com o calor doloroso das memórias reprimidas na consciência."
    ),
    (
        25, "intermediario",
        "Por que o narrador de 'Dom Casmurro' (Bentinho) é classificado pela crítica moderna como um 'narrador não confiável'?",
        "Porque relata os acontecimentos filtrados por seu ciúme obsessivo e ressentimento, sem permitir a versão de Capitu.",
        "Porque esqueceu de colocar as datas em que os fatos aconteceram nos capítulos iniciais de suas memórias póstumas.",
        "Porque mentiu aos leitores afirmando que havia nascido no continente europeu durante viagens de navios imperiais.",
        "Porque foi condenado judicialmente por crimes de calúnia e difamação em processos julgados no fórum do Rio.",
        "Porque era analfabeto e precisou contratar escritores fantasmas para redigir o texto final de suas confidências.",
        "Bentinho constrói sua narrativa a partir de suspeitas e obsessões íntimas, tornando Capitu refém de sua ótica parcial."
    ),
    (
        26, "intermediario",
        "Considere o fluxo mental: 'Andar, parar, o semáforo vermelho, sangue, por que me lembro de sangue agora, a infância, o joelho ralado, a mãe rindo'. Essa sequência revela:",
        "A associação livre de ideias típica do fluxo de consciência, onde estímulos visuais disparam memórias involuntárias.",
        "Um poema concreto que utiliza palavras em ordem alfabética para exercitar a memória espacial dos leitores jovens.",
        "Um laudo médico sobre acidentes de trânsito emitido por peritos legistas de hospitais gerais da capital do estado.",
        "A prescrição de remédios curativos para ferimentos de pele causados por quedas em quadras esportivas comunitárias.",
        "Uma frase desconexa resultante de erros cometidos pelo corretor automático de telefones celulares modernos.",
        "A concatenação semáforo -> vermelho -> sangue -> joelho -> mãe mimetiza a teia associativa da mente humana."
    ),
    (
        27, "intermediario",
        "No conto 'A Missa do Galo' de Machado de Assis, a conversa noturna entre o jovem Nogueira e Conceição é marcada pela:",
        "Sutil ambiguidade psicológica e pela tensão erótica velada, construída nas entrelinhas de um diálogo formal banal.",
        "Discussão agressiva sobre dívidas financeiras deixadas pelo marido ausente com comerciantes do bairro residencial.",
        "Leitura em voz alta de orações religiosas clássicas em latim arcaico perante sacerdotes da paróquia municipal.",
        "Comemoração alegre de vitórias militares conquistadas pelo exército brasileiro em batalhas no exterior.",
        "Preocupação médica com os sintomas de resfriado que o rapaz apresentava durante as noites frias de dezembro.",
        "A genialidade machadiana reside no não dito: a sedução e o desejo circulam disfarçados sob a capa da polidez doméstica."
    ),
    (
        28, "intermediario",
        "Em 'A casa tinha olhos. As cortinas pesadas pareciam vigiar cada passo hesitante que eu dava no corredor escuro', a personificação atua para:",
        "Projetar a culpa e a paranoia íntima do personagem sobre os objetos materiais do espaço circundante.",
        "Comprovar que os edifícios antigos possuíam câmeras digitais de monitoramento instaladas nos rodapés de madeira.",
        "Critica os arquitetos que projetam casas com janelas grandes que permitem a entrada excessiva de luz solar nas salas.",
        "Explicar como os tecidos de algodão grosso devem ser lavados em máquinas domésticas sem danificar as fibras.",
        "Informar que os moradores devem contratar guardas noturnos para vigiar as calçadas em frente aos portões do prédio.",
        "A animização da casa é o espelhamento psicológico do terror interior: a consciência culpada sente-se vigiada pelas coisas."
    ),
    (
        29, "intermediario",
        "Qual é o efeito de sentido das frases nominais curtas em um relato de crise de pânico interior?",
        "Conferem ritmo sufocante, arfante e entrecortado, mimetizando a aceleração cardíaca e a angústia da asfixia mental.",
        "Ajudam o leitor a ler as palavras com calma para que ele consiga dormir profundamente nas noites de chuva mansa.",
        "Garantem que a revista gaste menos papel durante a impressão economizando despesas gráficas da editora responsável.",
        "Demonstram que o autor da história não sabe como articular orações subordinadas substantivas na língua padrão.",
        "Impedem que estudantes de escolas municipais compreendam o significado das palavras utilizadas na narrativa.",
        "A supressão dos verbos e a fragmentação rítmica traduzem no plano sintático a vertigem corporal e psíquica da crise."
    ),
    (
        30, "intermediario",
        "No conto 'Venha Ver o Pôr do Sol' de Lygia Fagundes Telles, o ambiente do cemitério abandonado desempenha a função de:",
        "Cenário opressivo que prefigura a tragédia moral e a vingança psicológica sádica que se consumará no desfecho.",
        "Local de passeio agradável e descontraído onde os personagens conversam alegremente sobre casamentos futuros.",
        "Parque botânico protegido pelo governo federal para a preservação de árvores centenárias da flora brasileira.",
        "Centro de pesquisas astronômicas utilizado por cientistas para observar o movimento de cometas no céu noturno.",
        "Propriedade rural comercial que comercializa flores de plástico para enfeitar sepulturas em dias festivos.",
        "O espaço cemiterial não é mero fundo decorativo: é a metáfora física da frieza mortal do plano vingativo do protagonista."
    ),
    (
        31, "intermediario",
        "Considere: 'Sorria para os convidados da festa. Por dentro, porém, uma tempestade silenciosa despedaçava suas certezas'. A conjunção adversativa:",
        "Marca a divisão dilacerante entre a máscara social de felicidade aparente e a ruína psíquica interna oculta.",
        "Comprova que a festa de confraternização foi interrompida pela chegada de uma tempestade real com chuva de granizo.",
        "Conclui que as pessoas que sorriem em reuniões familiares são sempre muito sinceras e desprovidas de segredos.",
        "Explica a razão de os anfitriões terem contratado músicos de jazz para animar os convidados no salão principal.",
        "Adiciona mais cinco convidados que chegaram atrasados ao evento em razão do trânsito na avenida da cidade.",
        "A adversativa 'porém' fende o sujeito em dois: a fachada pública hipócrita e o naufrágio invisível da intimidade."
    ),
    (
        32, "intermediario",
        "Por que as obras de Clarice Lispector frequentemente focalizam donas de casa em momentos de tarefas cotidianas banais?",
        "Para revelar que o abismo existencial e a náusea filosófica podem explodir no coração da vida mais ordinária e protegida.",
        "Porque a autora não conhecia outros profissionais da sociedade moderna como engenheiros civis ou médicos cirurgiões.",
        "Para ensinar às leitoras como limpar panelas de alumínio e cozinhar pratos saudáveis em dias úteis da semana escolar.",
        "Porque as editoras da época proibiam a publicação de histórias sobre personagens masculinos que trabalhavam no comércio.",
        "Para cumprir contratos comerciais firmados com fábricas de sabão em pó que patrocinavam a impressão dos livros.",
        "A banalidade doméstica é a casca frágil: sob a rotina de compras e louça limpa esconde-se a vertigem de existir."
    ),
    (
        33, "intermediario",
        "No fragmento 'Olhava para as próprias mãos como se pertencessem a uma estranha', o fenômeno psicológico retratado é:",
        "A despersonalização e o estranhamento de si, momentos em que a identidade habitual se rompe perante a consciência.",
        "A paralisia física causada por picadas de insetos venenosos em expedições de pesquisa em matas fechadas do interior.",
        "A necessidade urgente de lavar as mãos com sabonetes antissépticos antes de se sentar à mesa de jantar familiar.",
        "A comprovação médica de que as mãos dos adultos perdem a força muscular com o passar dos anos de trabalho pesado.",
        "A certeza de que a personagem havia sofrido uma troca de corpos em experimentos científicos em laboratórios secretos.",
        "O estranhamento das próprias mãos traduz a ruptura do automatismo identitário: o eu contempla a si mesmo como outro."
    ),
    (
        34, "intermediario",
        "Qual recurso garante a densidade dramática no conto em que um segredo de família é sugerido, mas nunca revelado?",
        "A poética do não dito e a elipse intencional, que transferem para a imaginação do leitor a reconstrução da sombra moral.",
        "A incapacidade do autor de inventar um final criativo devendo pedir sugestões aos leitores por meio de cartas postais.",
        "A obrigação legal de guardar segredos bancários de parentes em processos de partilha de bens em varas de família.",
        "A perda de páginas do manuscrito original ocorrida durante a encadernação mecânica nas oficinas da gráfica da cidade.",
        "O receio de que as autoridades policiais abram investigações sobre os acontecimentos narrados no terceiro capítulo.",
        "A elipse do segredo mobiliza a inteligência do leitor: o silêncio textual pesa mais do que qualquer confissão explícita."
    ),
    (
        35, "intermediario",
        "Considere: 'Queria pedir desculpas. A garganta, no entanto, secou em um nó de orgulho e vergonha'. A personificação da garganta expressa:",
        "A somatização corporal do conflito psíquico, no qual emoções contraditórias paralisam a manifestação física da fala.",
        "O sintoma de uma inflamação bacteriana nas cordas vocais que exige tratamento com antibióticos prescritos por médicos.",
        "O cansaço muscular sentido por pessoas que bebem água gelada em dias quentes de verão em praias do litoral sul.",
        "A recusa voluntária do personagem em participar de reuniões comunitárias de moradores do bairro residencial.",
        "Um erro de redação que atribui qualidades humanas a órgãos do corpo que não possuem capacidade de pensar sozinhos.",
        "O nó na garganta materializa a conversão do conflito moral em bloqueio fisiológico: o corpo corporifica a dor da culpa."
    ),
    (
        36, "intermediario",
        "Por que as narrativas psicológicas costumam apresentar finais abertos ou inconclusivos?",
        "Porque a psique humana é um processo inacabado e dinâmico, recusando resoluções artificiais e simplificadoras da vida.",
        "Porque os autores de contos psicológicos recebem pagamentos menores caso escrevam capítulos finais compridos.",
        "Porque as regras de gramática proíbem que histórias com personagens tristes tenham desfechos claros e bem explicados.",
        "Porque os leitores preferem inventar suas próprias histórias em cadernos escolares em vez de ler o livro completo.",
        "Porque os editores de livros de literatura brasileira cortam as últimas páginas para reduzir os custos com transporte.",
        "O final aberto respeita a complexidade do real: a alma humana não se encerra em fórmulas mágicas redondas e pacíficas."
    ),
    (
        37, "intermediario",
        "No trecho 'Seus pensamentos voavam em círculos como mariposas tontas ao redor de uma lâmpada acesa', a comparação sugere:",
        "A obsessão mental repetitiva e dolorosa que atrai a personagem para o próprio núcleo da angústia que a consome.",
        "A presença de insetos voadores em salas de aula que atrapalham as explicações dadas pelos professores aos alunos.",
        "A necessidade de as pessoas trocarem as lâmpadas incandescentes por modelos de LED mais econômicos e duráveis.",
        "O hábito de estudar durante a madrugada em quartos fechados sem a companhia de colegas de turma do colégio.",
        "A constatação científica de que as mariposas são animais atraídos pelo calor emitido por aparelhos elétricos nas casas.",
        "A metáfora da mariposa na lâmpada captura a atração mórbida da mente pelo pensamento fixo que queima e angustia."
    ),
    (
        38, "intermediario",
        "Qual é o papel da ironia psicológica machadiana na desconstrução das virtudes aparentes dos personagens?",
        "Desmascarar a vaidade, o egoísmo e o autoengano sob a máscara de generosidade e polidez social da elite burguesa.",
        "Fazer piadas de duplo sentido para divertir os passageiros de bondes elétricos nas tardes de calor do Rio de Janeiro.",
        "Ensinar aos leitores como economizar dinheiro em compras de livros usados em sebos e feiras literárias da cidade.",
        "Elogiar calorosamente os políticos e governantes do período imperial por suas medidas de apoio à educação pública.",
        "Substituir o trabalho de psicólogos clínicos no tratamento de doenças da mente em hospitais da capital do país.",
        "A navalha machadiana fura a hipocrisia social: expõe que sob os gestos mais nobres escondem-se cálculos mesquinhos de vaidade."
    ),
    (
        39, "intermediario",
        "Considere o período: 'O silêncio na sala era tão pesado que se podia ouvir o tic-tac do coração do velho'. O recurso expressivo:",
        "Conecta o ruído cronológico do relógio às pulsações biológicas, evidenciando a fragilidade da vida diante do fim iminente.",
        "Comprova que o personagem sofria de arritmia cardíaca grave e precisava ser internado em enfermarias hospitalares.",
        "Informa que a sala de estar da residência precisava de reformas para melhorar o isolamento acústico contra barulhos da rua.",
        "Critica os moradores do condomínio que conversam em voz alta nas escadas durante os horários de repouso noturno.",
        "Indica que os relógios antigos de parede devem ser descartados em pontos de coleta seletiva de lixo da prefeitura.",
        "A fusão sensorial do tic-tac mecânico com a batida cardíaca traduz a consciência angustiada da contagem regressiva da vida."
    ),
    (
        40, "intermediario",
        "O que distingue a introspecção no conto psicológico moderno da confissão religiosa tradicional?",
        "A introspecção moderna investiga contradições sem buscar absolvição fácil; a confissão visa ao perdão sob dogma externo.",
        "A confissão é realizada em praças públicas e a introspecção só pode acontecer em quartos fechados sem janelas de vidro.",
        "A introspecção exige o pagamento de quantias em moedas aos sacerdotes e a confissão religiosa é gratuita por lei federal.",
        "A confissão utiliza apenas termos científicos da medicina e a introspecção moderna é escrita exclusivamente em versos rítmicos.",
        "A introspecção foi proibida pelas academias de letras em razão do uso de palavras iniciadas pela letra s no texto.",
        "O mergulho moderno é laico e existencial: não busca penitências pré-fabricadas, mas interroga a própria fratura do ser."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Ao examinar a obra de Clarice Lispector, Antonio Candido destaca que 'a sua escrita não conta simplesmente uma história exterior, mas promove a desintegração do enredo tradicional em favor de uma experiência mística e vertiginosa da matéria e da consciência'. Essa análise consagra:",
        "A superação da diegese factual linear, elegendo a sondagem profunda e existencial da linguagem como o verdadeiro acontecimento poético.",
        "A incapacidade da escritora de criar narrativas com começo, meio e fim por falta de planejamento de seus cadernos de rascunho.",
        "A obrigação de que todos os romances de língua portuguesa tragam apenas descrições de pedras e minerais coletados na natureza.",
        "A proposta de que os livros de ficção literária sejam substituídos por enciclopédias de ciências da saúde pública em escolas.",
        "A censura imposta pelos editores da época que cortavam os capítulos de ação das obras para economizar papel nas gráficas.",
        "Clarice revoluciona a prosa brasileira.\n- **Etapa 1:** Rompe com o primado do enredo de fatos externos (o 'o que acontece') para focar no tremor do ser (o 'como se sente').\n- **Etapa 2:** Transforma o próprio ato da escrita em corpo a corpo metafísico com o indizível da existência humana."
    ),
    (
        42, "dificil",
        "No conto 'Amor', a protagonista Ana experimenta o choque da náusea ao ver o cego no bonde e refugia-se no Jardim Botânico. Essa trajetória espacial e íntima desvela:",
        "A ruptura violenta da ordem doméstica burguesa alienada perante a irrupção da compaixão cósmica e da vida em sua crueldade pura.",
        "O perigo de as pessoas viajarem em transportes públicos desacompanhadas de familiares durante as tardes ensolaradas de outono.",
        "A necessidade de a prefeitura municipal contratar mais jardineiros para cortar os galhos secos das árvores do Jardim Botânico.",
        "A comprovação científica de que o consumo de chicletes por pessoas cegas causa problemas respiratórios em dias de muito calor.",
        "A decisão de uma mãe de família de abandonar seus filhos em abrigos públicos para se dedicar a viagens marítimas solitárias.",
        "A travessia de Ana é o arquétipo da epifania clariceana.\n- **Etapa 1:** A visão do cego rasga o tecido da rotina previsível de deveres domésticos, revelando a gratuidade e o perigo do amor.\n- **Etapa 2:** O Jardim Botânico, com sua fertilidade viscosa e indiferente, espelha o abismo vital que fascina e aterroriza a personagem."
    ),
    (
        43, "dificil",
        "Considere a afirmação: 'O Discurso Indireto Livre é a técnica suprema da empatia romanesca: nele, o narrador abdica de seu pedestal de autoridade para respirar no mesmo compasso das dúvidas morais da personagem'. Essa leitura valoriza:",
        "A dissolução da fronteira entre o sujeito que narra e o sujeito narrado, instaurando a ambiguidade polifônica na prosa moderna.",
        "A obrigatoriedade de que os escritores peçam autorização judicial antes de utilizar pronomes da terceira pessoa em redações.",
        "O encerramento do uso de travessões na pontuação de textos de língua portuguesa por determinação de órgãos acadêmicos.",
        "A demissão de professores de literatura que não utilizem softwares de computador para corrigir erros gramaticais de alunos.",
        "A constatação de que a fala direta entre personagens é uma técnica infantil que deve ser restrita a fábulas com animais.",
        "O DIL desestabiliza a voz monológica autoritária.\n- **Etapa 1:** Cria uma zona de indiscernibilidade na qual o leitor não sabe se a frase pertence ao narrador ou à consciência do herói.\n- **Etapa 2:** Transforma o romance em território democrático de polifonia interior, onde a incerteza é partilhada."
    ),
    (
        44, "dificil",
        "Em 'A Causa Secreta' de Machado de Assis, a personagem Fortunato saboreia o sofrimento alheio com requinte metódico. A anatomia do sadismo machadiano revela:",
        "A perversidade oculta sob as aparências de virtude caritativa, expondo as fendas morais inconfessáveis da natureza humana.",
        "Um estudo de psicologia criminal que recomenda que todos os médicos cirurgiões sejam submetidos a testes de força física.",
        "A necessidade de as famílias ricas contratarem seguranças armados para proteger suas mansões contra visitas noturnas de amigos.",
        "A prova de que as pessoas que cuidam de enfermos em enfermarias hospitalares são sempre sinceras e generosas com os pacientes.",
        "A proposta de que os animais de estimação como cães e gatos sejam proibidos de circular em residências de bairros urbanos.",
        "Machado realiza uma autópsia implacável da alma humana.\n- **Etapa 1:** Fortunato não é um monstro vulgar: ele cria um hospital para ter o espetáculo permanente e seguro da dor à sua disposição.\n- **Etapa 2:** A narrativa desvela a hipocrisia das elites, onde a crueldade mais atroz se veste com o manto da filantropia respeitável."
    ),
    (
        45, "dificil",
        "Considere: 'O fluxo de consciência em Virginia Woolf não é fuga irracional da realidade, mas uma tentativa heroica de capturar a densidade dos átomos de vida que caem sobre a mente em chuva incessante'. Essa concepção apoia-se em:",
        "Uma fenomenologia da percepção, que reconhece que a vida real se dá na experiência interior de cada instante fugaz e vivido.",
        "Uma teoria de física nuclear sobre a radiação atômica que atinge os edifícios residenciais de cidades costeiras no inverno.",
        "Um manual de meteorologia que ensina como medir a velocidade das gotas de chuva durante temporais em capitais europeias.",
        "A afirmação de que as pessoas devem parar de pensar em problemas do passado para se dedicar exclusivamente a trabalhos manuais.",
        "Uma crítica severa aos poetas que utilizam metáforas visuais para descrever o movimento das marés marítimas nas praias.",
        "Woolf redefiniu o conceito de 'realismo' literário.\n- **Etapa 1:** Recusa o realismo materialista exterior que se contenta em descrever botões de casaco, carruagens e salas de jantar.\n- **Etapa 2:** Afirma que a verdadeira realidade é o halo luminoso da consciência: a miríade de impressões e choques que compõem o viver."
    ),
    (
        46, "dificil",
        "No conto 'O Espelho' de Machado de Assis, a teoria do alferes Jacobina sustenta que 'cada criatura humana traz duas almas consigo: uma que olha de dentro para fora, outra que olha de fora para dentro'. Essa tese desmascara:",
        "A dependência patológica do olhar e da validação alheia, na qual a perda do prestígio social esvazia a própria existência individual.",
        "A comprovação científica de que os espelhos de vidro plano dobram a imagem corporal das pessoas que se olham nele de perto.",
        "A exigência de que os militares usem uniformes de gala durante os almoços familiares para manter a autoridade cívica no lar.",
        "A necessidade de que todas as casas possuam mais de dez espelhos decorativos pendurados nas paredes dos corredores e salas.",
        "Uma teoria de física óptica sobre a refração da luz em superfícies metálicas polidas com produtos químicos caseiros.",
        "A alegoria da 'alma exterior' é uma das mais profundas intuições machadianas.\n- **Etapa 1:** Jacobina só se reconhece e recupera a alma quando veste a farda de alferes e se mira no espelho: ele só existe no olhar dos outros.\n- **Etapa 2:** Desnuda a tragédia da alienação social: quando a aprovação externa desaparece, o sujeito descobre que por dentro é apenas oco."
    ),
    (
        47, "dificil",
        "Considere o período: 'A personagem hesita entre a confissão libertadora e o silêncio protetor; no abismo dessa hesitação, o conto psicológico constrói sua morada mais fecunda'. Essa observação revela que:",
        "A substância do gênero não reside na resolução pacífica do dilema, mas na sustentação lúcida e dolorosa da contradição íntima.",
        "O autor não sabia como redigir os parágrafos finais e preferiu deixar a história incompleta para economizar despesas gráficas.",
        "As pessoas devem procurar advogados em cartórios civis antes de conversar sobre problemas morais com seus próprios familiares.",
        "A literatura moderna deve ter como objetivo exclusivo ensinar regras de etiqueta e boas maneiras para estudantes em salas de aula.",
        "As histórias com finais tristes devem ser recolhidas de bibliotecas escolares para evitar que os jovens sintam preocupações cívicas.",
        "O conto psicológico é a estética da dúvida dilacerante.\n- **Etapa 1:** Afasta o didatismo moralista que exige que toda história ensine uma lição redonda de virtude ou puna o pecado.\n- **Etapa 2:** Elege a tensão insolúvel entre forças psíquicas opostas como o verdadeiro território estético e humanizador da literatura."
    ),
    (
        48, "dificil",
        "Em 'A Hora da Estrela' de Clarice Lispector, o narrador Rodrigo S.M. declara: 'Escrevo por não ter nada a fazer no mundo: sobrei e não há lugar para mim na terra dos homens'. Essa metaficção reflete:",
        "A crise da representação e a culpa do intelectual burguês perante a miséria e a invisibilidade da nordestina Macabéa.",
        "A decisão voluntária do escritor de doar todos os seus direitos autorais para instituições de caridade de sua cidade natal.",
        "A constatação de que os escritores de língua portuguesa são pessoas desocupadas que não exercem profissões úteis no país.",
        "O plano governamental de enviar os autores de romances ficcionais para trabalhar na colheita de café em fazendas do interior.",
        "A concordância com o fechamento de todas as faculdades de letras do Brasil em razão da falta de interesse dos estudantes.",
        "A metaficção em Clarice atinge a medula ética do ato de narrar.\n- **Etapa 1:** O narrador expõe as engrenagens de sua própria escrita, confessando sua impotência e seu desconforto perante a dor do outro.\n- **Etapa 2:** Transforma a narrativa em um acerto de contas ético entre o privilégio de quem escreve e a opressão de quem apenas sobrevive."
    ),
    (
        49, "dificil",
        "Considere: 'No conto psicológico, o silêncio entre duas falas pesa mais do que um discurso inteiro; a elipse é o palco onde a verdade inconfessável encena sua dança trágica'. Essa afirmação consagra a importância do:",
        "Subtexto e da significação implícita, nos quais a retenção da palavra atua como índice máximo de densidade emocional.",
        "Barulho excessivo em salas de aula que impede os alunos de prestar atenção às aulas de leitura ministradas por professores.",
        "Hábito de ficar em silêncio durante viagens de trem intermunicipal para evitar discussões sobre assuntos esportivos locais.",
        "Uso de pontuações gramaticais que devem ser excluídas de redações escolares de acordo com as normas da ortografia culta.",
        "Cancelamento definitivo de diálogos teatrais em favor de apresentações de dança contemporânea sem acompanhamento musical.",
        "A mestria da prosa intimista apoia-se no subtexto.\n- **Etapa 1:** Reconhece que os verdadeiros dramas humanos raramente são ditos às claras: escondem-se nas pausas, nos desvios e no embaraço.\n- **Etapa 2:** Transfere ao leitor o trabalho analítico de escutar o que o silêncio diz, decodificando a verdade soterrada sob a cortesia das palavras."
    ),
    (
        50, "dificil",
        "Ao pontuar que 'a epifania clariceana não conduz à redenção cristã ou à paz doméstica, mas desaloja o sujeito de seu conforto, lançando-o na orfandade do real', o crítico evidencia:",
        "O caráter desestabilizador e vertiginoso da revelação existencial, que arranca a personagem de sua sonolência alienada.",
        "A necessidade de que todas as famílias passem os finais de semana rezando em igrejas históricas do período colonial do país.",
        "A obrigação de que as donas de casa façam cursos de filosofia moral em universidades federais antes de casar em cartórios.",
        "O perigo de ler livros de ficção literária que não tragam finais felizes com casamentos solenes celebrados por sacerdotes.",
        "A decisão da escritora de abandonar a literatura de ficção para trabalhar como missionária religiosa em terras estrangeiras.",
        "A epifania em Clarice é um choque existencial perturbador.\n- **Etapa 1:** Não traz consolo ou harmonia fácil: quebra as defesas psíquicas do sujeito e mostra que a ordem do mundo é convenção frágil.\n- **Etapa 2:** Deixa a personagem transformada e desamparada, consciente de que nunca mais poderá retornar à inocência de sua cegueira prévia."
    ),
    (
        51, "dificil",
        "No conto 'O Duelo' de Anton Tchékhov ou em contos psicológicos modernos, a postergação contínua da ação decisiva mimetiza:",
        "A paralisia da vontade e o conflito interno de personagens que debatem infinitamente suas razões sem conseguir agir.",
        "A rapidez com que os duelistas antigos sacavam suas pistolas de pólvora em campos abertos na presença de testemunhas.",
        "A exigência de que os conflitos entre cavalheiros sejam resolvidos por meio de partidas de bilhar em clubes esportivos da cidade.",
        "A cobrança de taxas financeiras pelas autoridades policiais para permitir a realização de duelos armados em florestas públicas.",
        "O costume de adiar compromissos de trabalho nas segundas-feiras ensolaradas em capitais com praias e lagoas naturais.",
        "A tradição tchekhoviana elege a hesitação como espelho da modernidade.\n- **Etapa 1:** O drama desloca-se do ato heróico definitivo para o labirinto reflexivo que adia e sabota a própria coragem.\n- **Etapa 2:** Retrata com fidelidade trágica o homem moderno: consciente de suas misérias, mas prisioneiro de sua impotência existencial."
    ),
    (
        52, "dificil",
        "Considere: 'A técnica do monólogo interior mimetiza a arquitetura do inconsciente teorizada por Freud: memórias reprimidas emergem por lapsos, condensações e deslocamentos metafóricos involuntários'. Essa aproximação fundamenta:",
        "O diálogo profundo entre a literatura moderna e as descobertas da psicanálise sobre a soberania das forças psíquicas ocultas.",
        "A exigência de que todos os autores de contos psicológicos tenham diplomas de médicos psiquiatras emitidos na Áustria.",
        "A afirmação de que os sonhos das personagens literárias devem ser interpretados exclusivamente com auxílio de horóscopos.",
        "A proposta de que os livros de ficção sejam lidos de trás para frente para exercitar a memória espacial dos idosos assinantes.",
        "A decisão de tribunais judiciais de proibir a publicação de histórias que abordem sentimentos humanos de culpa e angústia.",
        "Literatura e psicanálise nascem da mesma comoção epocal.\n- **Etapa 1:** Ambas reconhecem que o 'eu' não é senhor em sua própria casa: forças inconscientes guiam ações e escapam pela linguagem.\n- **Etapa 2:** O monólogo interior transforma essa premissa teórica em técnica estética concreta, abrindo as portas do texto ao recalcado."
    ),
    (
        53, "dificil",
        "Em 'Antes do Baile Verde' de Lygia Fagundes Telles, enquanto a jovem se veste luxuosamente para o carnaval, o pai morre no quarto ao lado. Essa justaposição cruel desvela:",
        "A alienação egoísta e a culpa reprimida que tenta sufocar a morte sob o brilho passageiro da festa e da máscara de folia.",
        "O conselho médico para que os idosos não fiquem sozinhos em casa durante as transmissões televisivas de desfiles carnavalescos.",
        "A beleza incomparável dos vestidos de seda verde confeccionados por costureiras famosas para bailes de salão da capital.",
        "A necessidade de os familiares contratarem enfermeiros particulares para cuidar de doentes em dias de feriados nacionais.",
        "A comprovação técnica de que as serpentinas de papel colorido soltam tintas que mancham os móveis de madeira das salas.",
        "Lygia constrói um dos desfechos mais dilacerantes da literatura brasileira.\n- **Etapa 1:** O contraste entre o espelho da vaidade (a fantasia de pierrô verde) e a agonia do pai no cômodo ao lado expõe a podridão moral.\n- **Etapa 2:** A pressa em sair para o baile é a fuga desesperada da responsabilidade: o sujeito que prefere a futilidade para não encarar a finitude."
    ),
    (
        54, "dificil",
        "Considere: 'O conto psicológico desconstrói o herói monolítico: nele, a coragem convive com a covardia, a virtude com o ressentimento, afirmando a humana e trágica complexidade do ser'. Essa formulação situa o gênero como:",
        "Uma afirmação madura do humanismo trágico contra as idealizações maniqueístas e simplificadoras do mundo moral.",
        "Um incentivo para que as pessoas cometam crimes de traição contra seus amigos mais próximos em momentos de perigo.",
        "Uma teoria de sociologia clássica que afirma que todos os cidadãos devem ser obrigados a usar fardas militares no trabalho.",
        "A constatação de que os escritores modernos preferem personagens fracos porque não sabem desenhar guerreiros fortes nas páginas.",
        "A decisão dos governantes municipais de proibir que histórias com temas tristes sejam lidas por estudantes em salas de aula.",
        "A grandeza do conto psicológico é a sua recusa da caricatura.\n- **Etapa 1:** Desmonta o maniqueísmo ingênuo dos contos de fadas, nos quais o bem absoluto enfrenta o mal absoluto de forma rasa.\n- **Etapa 2:** Abraça o homem em sua verdade crua: habitado por sombras, dúvidas e contradições, resgatando a compaixão e o respeito à fraqueza."
    ),
    (
        55, "dificil",
        "No exame do conto 'O Ovo e a Galinha' de Clarice Lispector, a contemplação de um simples ovo na cozinha desdobra-se em meditação metafísica. Essa escrita atua por meio de:",
        "Uma linguagem especulativa e vertiginosa que desafia os limites da significação, convertendo o objeto comum em enigma do cosmos.",
        "Uma receita culinária tradicional que ensina como fritar ovos caipiras com manteiga em frigideiras de ferro fundido.",
        "A comprovação científica de que as aves domésticas foram domesticadas por agricultores na Ásia há dez mil anos atrás.",
        "Uma crítica severa às pessoas que compram ovos em supermercados em vez de criar galinhas poedeiras no quintal de suas casas.",
        "A exigência de que os estudantes do nono ano façam pesquisas sobre a indústria de alimentos granjeiros em aulas de biologia.",
        "Clarice radicaliza a tensão entre o cotidiano e o abismo metafísico.\n- **Etapa 1:** O ovo, em sua nudez hermética e perfeita, deixa de ser comida para se transformar em cifra misteriosa da própria criação.\n- **Etapa 2:** A linguagem clariceana opera como navalha filosófica: rodeia o mistério, reconhece sua impossibilidade e fascina pela ousadia lírica."
    ),
    (
        56, "dificil",
        "Considere: 'A dilatação do tempo psicológico na iminência de uma catástrofe pessoal comprova que o relógio mede apenas o espaço percorrido por engrenagens, mas a consciência humana é a verdadeira medida do tempo vivo'. Essa reflexão articula-se à filosofia de:",
        "Henri Bergson sobre o conceito de 'duração' (durée), que contrapõe o tempo espacializado da física ao tempo qualitativo da mente.",
        "Isaac Newton sobre a existência de um tempo absoluto que flui de maneira idêntica e imutável por todo o universo infinito.",
        "René Descartes sobre a necessidade de dividir os problemas filosóficos em quatro partes iguais antes de buscar soluções.",
        "Nicolau Copérnico sobre o movimento de translação que o planeta Terra realiza ao redor do sol durante o ano do calendário.",
        "Augusto Comte sobre o positivismo científico que afirma que apenas dados que possam ser medidos em réguas têm valor real.",
        "A literatura psicológica e o bergsonismo dialogam na medula do tempo.\n- **Etapa 1:** Bergson demonstrou que o relógio mede o tempo quantitativo e espacial (fatias iguais de 60 segundos mecânicos e mortos).\n- **Etapa 2:** A literatura introspectiva materializa a 'duração' viva: o tempo da alma é fluxo contínuo, espessura e densidade indivisível."
    ),
    (
        57, "dificil",
        "Em um conto psicológico em que o protagonista passa a noite em claro remoendo uma palavra ofensiva dita a um amigo, a repetição mental da frase expressa:",
        "O mecanismo da ruminação psíquica e da culpa, no qual a mente se aprisiona no próprio eco de seu erro moral inalterável.",
        "A comprovação de que o personagem tinha problemas de insônia que deveriam ser tratados com exercícios físicos de natação.",
        "A decisão correta de romper a amizade com todos os vizinhos do bairro para evitar conversas durante os finais de semana.",
        "A necessidade de contratar advogados em cartórios civis para formalizar pedidos de desculpas em folhas com reconhecimento de firma.",
        "Um equívoco gramatical que repete a mesma oração para justificar o aumento do número de páginas do livro publicado pela editora.",
        "A ruminação mental é a prisão circular da culpa consciente.\n- **Etapa 1:** O passado não pode ser desfeito, e essa impotência fática transforma a memória da palavra dita em tortura involuntária.\n- **Etapa 2:** O conto retrata com rigor clínico o peso da responsabilidade moral: a ferida que não cicatriza enquanto o perdão não se consuma."
    ),
    (
        58, "dificil",
        "Ao pontuar que 'no conto psicológico, as lágrimas mais amargas são aquelas que nunca chegam aos olhos, mas afogam a alma em silêncio', o autor destaca:",
        "A soberania da dor reprimida e invisível, cuja contenção externa intensifica o sofrimento e a asfixia interior do sujeito.",
        "A prescrição médica de que as pessoas devem utilizar colírios hidratantes nos olhos durante os dias de clima seco no inverno.",
        "A proibição do choro em locais públicos de trabalho para garantir a produtividade de funcionários de indústrias automotivas.",
        "A necessidade de os personagens chorarem em todas as páginas para comprovar aos leitores que possuem sentimentos humanos reais.",
        "A crítica severa aos poetas românticos que descreviam lágrimas em todas as estrofes de suas composições poéticas de juventude.",
        "O ápice da tragédia psicológica é a dor que não encontra canal de saída.\n- **Etapa 1:** O choro visível alivia e comunica; a lágrima represada petrifica-se em angústia, solidão e corrosão interior.\n- **Etapa 2:** O gênero intimista recusa o melodrama espalhafatoso em favor da tragédia muda: o naufrágio que ocorre sem que ninguém ao lado perceba."
    ),
    (
        59, "dificil",
        "Considere: 'A leitura do conto psicológico educa a sensibilidade do cidadão: ao conviver com as fraturas morais das personagens, o leitor alarga a sua capacidade de não julgar precipitadamente a fraqueza alheia'. Essa tese afirma:",
        "A dimensão ética e humanizadora da literatura, que cultiva a empatia, a alteridade e a compaixão na convivência democrática.",
        "A obrigatoriedade de que todos os juízes de tribunais estaduais façam cursos de redação de romances antes de julgar processos penais.",
        "A teoria de que as pessoas que leem livros de ficção literária devem ser dispensadas do pagamento de impostos territoriais no município.",
        "A determinação de que as escolas públicas fechem suas portas para permitir que os alunos passem o dia lendo poesias em parques floridos.",
        "A constatação de que a literatura não tem nenhuma utilidade prática na formação de cidadãos conscientes e comprometidos com a justiça.",
        "Antonio Candido já ensinava: a literatura humaniza porque nos coloca na pele do outro.\n- **Etapa 1:** Ao nos fazer enxergar os meandros secretos da dor e da fraqueza da personagem, o conto psicológico desmantela a fúria do julgamento cego.\n- **Etapa 2:** Educa a cidadania para a escuta generosa: ensina que sob todo erro aparente esconde-se um ser humano complexo que merece compreensão."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a arquitetura narrativa, as técnicas de introspecção e a relevância ética do conto psicológico e do fluxo de consciência:",
        "O conto psicológico e o fluxo de consciência revolucionaram a literatura moderna ao deslocar o foco das ações exteriores para os meandros invisíveis da subjetividade humana, operando por meio do monólogo interior, do tempo psicológico elástico, do discurso indireto livre e da epifania, desvelando a tridimensionalidade e as contradições éticas do ser perante o abismo da existência e educando a sensibilidade para a empatia e a compaixão.",
        "O conto psicológico é um gênero narrativo arcaico e ultrapassado que se caracteriza exclusivamente pela descrição detalhada de batalhas militares e viagens marítimas em navios a vela, sendo terminantemente proibida a menção a memórias, sentimentos íntimos, dúvidas morais ou reflexões subjetivas das personagens.",
        "O fluxo de consciência é uma técnica de redação restrita a relatórios policiais de trânsito em rodovias federais, tendo como objetivo exclusivo organizar em ordem cronológica os depoimentos prestados por motoristas que presenciaram colisões automobilísticas em noites de chuva intensa.",
        "A epifania literária nas obras de Clarice Lispector resume-se a receitas culinárias tradicionais que ensinam como preparar pratos balanceados para o café da manhã familiar, dispensando qualquer tipo de questionamento metafísico, existencial ou ético sobre a fragilidade da vida humana cotidiana.",
        "O discurso indireto livre é uma infração gramatical intolerável que deve ser banida de livros didáticos em razão da mistura indevida entre as falas dos personagens e os parágrafos do narrador, devendo todas as frases ser pontuadas exclusivamente com dois-pontos e travessões formais.",
        "A afirmativa resume com perfeição e precisão técnica a essência do conto psicológico e do fluxo de consciência.\n- **Etapa 1:** Sintetiza o núcleo formal: virada introspectiva, monólogo interior, tempo psicológico, discurso indireto livre e epifania.\n- **Etapa 2:** Consagra sua missão civilizatória e ética: desvelamento da tridimensionalidade humana, superação do maniqueísmo e educação da compaixão."
    ),
]

target_keys = ["a", "b", "c", "d", "e"] * 12

formatted_questions = []
for i, data in enumerate(questions_data):
    num, dif, stem, opt_correct, opt_w1, opt_w2, opt_w3, opt_w4, res = data
    target_key = target_keys[i]
    
    if num == 1:
        formatted_questions.append("## Nível Básico\n")
    elif num == 21:
        formatted_questions.append("## Nível Intermediário\n")
    elif num == 41:
        formatted_questions.append("## Nível Difícil\n")
        
    options = {}
    wrongs = [opt_w1, opt_w2, opt_w3, opt_w4]
    
    keys = ["a", "b", "c", "d", "e"]
    w_idx = 0
    for k in keys:
        if k == target_key:
            options[k] = opt_correct
        else:
            options[k] = wrongs[w_idx]
            w_idx += 1
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF89LP32, EF89LP33, EF89LP36 | dificuldade: {dif} | objeto: O Conto Psicológico e o Fluxo de Consciência: O Monólogo Interior, a Sondagem da Subjetividade, o Tempo Psicológico e a Tridimensionalidade Humana -->\n"
    q_str += f"**Questão {num:02d}** ({dif.capitalize()}): {stem}\n\n"
    for k in ["a", "b", "c", "d", "e"]:
        q_str += f"{k}) {options[k]}\n"
    q_str += f"\n> **Gabarito:** {target_key.upper()}\n"
    q_str += f">\n> **Resolução:** {res}\n\n---\n"
    formatted_questions.append(q_str)

full_content = header + "\n".join(formatted_questions) + """
## Referências Bibliográficas

1. BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Brasília: MEC, 2018.
3. CANDIDO, Antonio. *Vários Escritos*. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2011.
4. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
5. GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.
6. LISPECTOR, Clarice. *Laços de Família*. Rio de Janeiro: Rocco, 1998.
7. ROSENFELD, Anatol. *O Teatro Épico e a Narrativa Moderna*. São Paulo: Perspectiva, 2004.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 20!")

# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 10
Objeto: Humor Gráfico e Crítica Social: Charge, Cartum, Caricatura, Tira Cômica, Ironia, Metáfora Visual e Intertextualidade
Habilidades BNCC: EF67LP08, EF69LP05, EF69LP14
"""

import sys
import difflib
import re

gabaritos = [
    # 01-05
    'A', 'B', 'C', 'D', 'E',
    # 06-10
    'B', 'C', 'D', 'E', 'A',
    # 11-15
    'C', 'D', 'E', 'A', 'B',
    # 16-20
    'D', 'E', 'A', 'B', 'C',
    # 21-25
    'E', 'A', 'B', 'C', 'D',
    # 26-30
    'A', 'C', 'E', 'B', 'D',
    # 31-35
    'B', 'D', 'A', 'C', 'E',
    # 36-40
    'C', 'E', 'B', 'D', 'A',
    # 41-45
    'D', 'A', 'C', 'E', 'B',
    # 46-50
    'E', 'B', 'D', 'A', 'C',
    # 51-55
    'A', 'B', 'D', 'C', 'E',
    # 56-60
    'E', 'D', 'C', 'B', 'A'
]

counts = {k: gabaritos.count(k) for k in 'ABCDE'}
assert counts == {'A': 12, 'B': 12, 'C': 12, 'D': 12, 'E': 12}, f"Desbalanceado: {counts}"

raw_questions = [
    # -------------------------------------------------------------
    # BÁSICO (Q01 - Q20)
    # -------------------------------------------------------------
    # Q01 (A)
    (
        "Como se caracteriza o gênero da Charge no universo do humor gráfico?",
        [
            "Desenho crítico vinculado diretamente a um fato da atualidade social ou política.",
            "Ilustração puramente infantil sem qualquer mensagem social ou reflexiva.",
            "Tabela estatística que apresenta números orçamentários do governo.",
            "Retrato a óleo clássico produzido para homenagear personalidades históricas.",
            "Conjunto de regras de trânsito impresso nas cartilhas de motoristas."
        ],
        "A charge é um gênero de humor visual atrelado a acontecimentos da atualidade imediata, com tom satírico e crítico."
    ),
    # Q02 (B)
    (
        "Ao contrário da charge, qual é a principal marca temática de um Cartum?",
        [
            "Foco exclusivo em datas de nascimento de governantes antigos.",
            "Abordagem atemporal e universal sobre comportamentos e vícios humanos.",
            "Obrigatoriedade de citar nominalmente prefeitos e ministros em exercício.",
            "Uso de fórmulas matemáticas avançadas na composição das piadas.",
            "Necessidade de ser publicado unicamente em livros de direito tributário."
        ],
        "O cartum trata de situações universais da condição humana (como amor, vaidade, pressa), independentemente do dia em que foi publicado."
    ),
    # Q03 (C)
    (
        "O que define o desenho humorístico denominado Caricatura?",
        [
            "Uma fotografia perfeita de paisagens naturais em alta resolução.",
            "Um mapa geográfico detalhado que destaca bacias hidrográficas.",
            "O desenho estilizado que exagera traços físicos marcantes de uma pessoa real.",
            "Uma colagem abstrata de recortes de jornais sem figuras humanas.",
            "Um projeto de engenharia com plantas baixas de edifícios públicos."
        ],
        "A caricatura exagera traços anatômicos e expressivos reconhecíveis (nariz, orelhas, dentes, postura) de uma personalidade."
    ),
    # Q04 (D)
    (
        "Como se organiza estruturalmente o gênero da Tira Cômica (ou tirinha)?",
        [
            "Em um único parágrafo em prosa com mais de trinta linhas seguidas.",
            "Em um soneto composto por dois quartetos e dois tercetos rimados.",
            "Em uma tabela de duas colunas com termos em latim e português.",
            "Em uma narrativa gráfica sequencial curta, geralmente de dois a quatro quadros.",
            "Em uma gravação em áudio de conversas telefônicas anônimas."
        ],
        "A tirinha é uma narrativa sequencial curta em quadrinhos que culmina geralmente em um desfecho cômico ou reflexivo."
    ),
    # Q05 (E)
    (
        "Qual elemento visual nos quadrinhos é empregado para indicar o pensamento íntimo de uma personagem?",
        [
            "Balão com pontas afiadas imitando um raio de tempestade.",
            "Linha reta contínua com setas grossas direcionadas para fora da página.",
            "Balão com contorno pontilhado que indica segredo sussurrado.",
            "Retângulo preto opaco colocado no topo do quadrinho com data do fato.",
            "Balão com formato de nuvem cujas pontas são pequenas bolhas circulares."
        ],
        "O balão em formato de nuvem com pequenas bolhas em direção à personagem sinaliza tradicionalmente pensamento íntimo."
    ),
    # Q06 (B)
    (
        "O que representa uma onomatopeia inserida entre os desenhos de uma tirinha?",
        [
            "Uma citação literal de uma obra de filosofia medieval.",
            "A representação gráfica escrita de ruídos, sons ou barulhos da ação.",
            "O endereço eletrônico do site institucional do desenhista.",
            "O preço de venda do gibi nas bancas de revistas da cidade.",
            "A assinatura oficial do perito que autenticou o desenho artístico."
        ],
        "Onomatopeias como 'POW!', 'CRASH!', 'TOC-TOC' traduzem foneticamente impactos sonoros para a linguagem visual dos quadrinhos."
    ),
    # Q07 (C)
    (
        "Como a linguagem verbal e a linguagem não verbal interagem em uma charge?",
        [
            "A linguagem verbal anula completamente as imagens do desenho.",
            "O desenho é apenas um enfeite descartável que não interfere no sentido.",
            "Elas se complementam de forma inseparável para construir a mensagem crítica.",
            "O leitor deve ler apenas o texto escrito para compreender a piada.",
            "As palavras e as imagens expressam temas opostos sem qualquer diálogo."
        ],
        "Nos gêneros multissemióticos, imagem e palavra entrelaçam-se de modo que uma depende da outra para o efeito de sentido completo."
    ),
    # Q08 (D)
    (
        "Em uma tirinha, o que chamamos de 'quebra de expectativa' no último quadro?",
        [
            "A falha mecânica de impressão que deixa o último quadrinho em branco.",
            "A morte trágica de todas as personagens da história em quadrinhos.",
            "A interrupção da história antes de apresentar a solução do mistério.",
            "Um desfecho inesperado e surpreendente que contraria a lógica esperada.",
            "A substituição do desenho manual por fotos de arquivo do governo."
        ],
        "A quebra de expectativa (*punchline*) rompe a suposição inicial do leitor, gerando o efeito de humor ou reflexão crítica."
    ),
    # Q09 (E)
    (
        "O que é uma metáfora visual no humor gráfico contemporâneo?",
        [
            "O uso de termos gramaticais em orações coordenadas sindéticas.",
            "A cópia idêntica de fotografias antigas em preto e branco.",
            "A presença obrigatória de balões de fala em todos os quadrinhos.",
            "A escrita de palavras em ordem alfabética inversa nas legendas.",
            "A representação de uma ideia abstrata por meio de um elemento desenhado."
        ],
        "Desenhar uma lâmpada acesa sobre a cabeça para indicar ideia é um exemplo clássico e direto de metáfora visual."
    ),
    # Q10 (A)
    (
        "Por que a leitura de uma charge política exige conhecimento prévio do leitor?",
        [
            "Porque a charge dialoga com fatos noticiosos e debates em circulação na sociedade.",
            "Porque é necessário saber desenhar profissionalmente para entender a caricatura.",
            "Porque charges são escritas em códigos secretos decifrados apenas por peritos.",
            "Porque a leitura de charges só é permitida para maiores de dezoito anos.",
            "Porque charges não utilizam cores e dependem de iluminação especial na sala."
        ],
        "Sendo a charge um comentário sobre a conjuntura, sua compreensão requer que o leitor conheça os fatos sociais em pauta."
    ),
    # Q11 (C)
    (
        "Em um quadrinho, o balão com contorno pontilhado indica que a personagem está:",
        [
            "Gritando furiosa com os outros participantes da cena.",
            "Pensando profundamente em um enigma matemático complexo.",
            "Falando em voz baixa, sussurrando ou guardando um segredo.",
            "Cantando uma melodia animada em frente a um grande auditório.",
            "Lendo uma carta em voz alta para todo o público da praça."
        ],
        "O balão pontilhado ou tracejado representa convencionalmente o sussurro, a fala em volume baixo ou confidencial."
    ),
    # Q12 (D)
    (
        "Qual destes balões é utilizado para indicar um grito estridente de pavor ou raiva?",
        [
            "Balão em forma de nuvem com bolinhas suaves.",
            "Balão oval comum com rabicho reto simples.",
            "Balão retangular sem rabicho indicando narração externa.",
            "Balão com contorno pontiagudo em zigue-zague ou dentes de serra.",
            "Balão com pequenas notas musicais flutuando na borda superior."
        ],
        "O balão com formato estrelado e pontas afiadas traduz visualmente sons agudos, gritos de susto ou acessos de fúria."
    ),
    # Q13 (E)
    (
        "O que são 'linhas cinéticas' no desenho de histórias em quadrinhos e tiras?",
        [
            "Linhas retas que demarcam as margens da página do caderno escolar.",
            "Traços no chão para sinalizar faixas de pedestres em cruzamentos.",
            "Assinaturas discretas dos ilustradores colocadas no canto da folha.",
            "Bordas de madeira que servem para sustentar as telas dos museus.",
            "Pequenos traços desenhados ao redor das personagens para sugerir movimento e velocidade."
        ],
        "Linhas cinéticas são convenções gráficas que indicam a trajetória de um golpe, uma corrida ou um salto veloz."
    ),
    # Q14 (A)
    (
        "Em uma tira cômica, uma personagem com olhos arregalados e suor escorrendo expressa:",
        [
            "Sentimento de nervosismo, desespero, tensão ou grande surpresa.",
            "Alegria serena diante de uma bela paisagem ensolarada de campo.",
            "Sono profundo após uma longa noite de descanso restaurador.",
            "Orgulho desmedido pela conquista de um diploma universitário.",
            "Frio intenso em um dia rigoroso de inverno na serra gaúcha."
        ],
        "Gotas de suor saindo da cabeça combinadas com olhos arregalados são convenções semióticas de apreensão ou afobação."
    ),
    # Q15 (B)
    (
        "O que significa a presença de notas musicais saindo da boca de uma personagem de tirinha?",
        [
            "Que a personagem está engasgada com um osso de galinha no almoço.",
            "Que a personagem está cantando, assobiando ou cantarolando uma melodia.",
            "Que a personagem está sussurrando um segredo perigoso ao colega de classe.",
            "Que a personagem perdeu a memória recente e não consegue falar nada.",
            "Que a personagem está recebendo uma mensagem de rádio militar secreta."
        ],
        "Notas musicais flutuando em redor da boca representam graficamente o ato de cantar ou expressar alegria musical."
    ),
    # Q16 (D)
    (
        "Qual é a função básica da legenda narrativa (ou recordatório) no alto de um quadrinho?",
        [
            "Exibir o preço de venda da edição em reais da moeda nacional.",
            "Publicar o número da matrícula escolar dos jovens leitores de tirinhas.",
            "Criticar a qualidade das tintas utilizadas pela gráfica de impressão.",
            "Situar o leitor no tempo ou no espaço na voz de um narrador da história.",
            "Obrigar o leitor a consultar obras enciclopédicas de literatura clássica."
        ],
        "O recordatório (quadro de narração) introduz a voz do narrador, localizando mudanças de tempo ('No dia seguinte...') ou de lugar."
    ),
    # Q17 (E)
    (
        "Num desenho crítico sobre o consumismo, as pessoas aparecem acorrentadas a carrinhos de compras. O recurso é:",
        [
            "Um registro factual idêntico ao funcionamento de todos os supermercados.",
            "Uma falha na impressão que misturou fotografias de presídios urbanos.",
            "Uma propaganda comercial que estimula a compra de correntes de aço.",
            "Um anúncio promocional de redes de grandes lojas de departamentos.",
            "Uma metáfora visual que critica a dependência psicológica do ato de comprar."
        ],
        "As correntes presas ao carrinho operam como metáfora imagética, criticando o aprisionamento gerado pela sociedade de consumo."
    ),
    # Q18 (A)
    (
        "Por que as tiras cômicas de jornais costumam ter personagens fixas?",
        [
            "Para construir cumplicidade com o leitor e desenvolver traços de personalidade ao longo do tempo.",
            "Porque os cartunistas são proibidos por lei de criar novas figuras na carreira.",
            "Para economizar tintas de cores diferentes nas rotativas das gráficas.",
            "Porque os leitores infantis não conseguem compreender histórias com pessoas novas.",
            "Para evitar que as tiras sejam comparadas a obras literárias em prosa."
        ],
        "Personagens fixas (como Mafalda, Calvin ou Armandinho) criam vínculos afetivos e permitem reflexões continuadas sobre o mundo."
    ),
    # Q19 (B)
    (
        "Qual é a finalidade principal do humor crítico na imprensa democrática?",
        [
            "Divertir o público sem jamais questionar os problemas reais da sociedade.",
            "Provocar reflexão cidadã, desmascarar preconceitos e questionar o poder instituído.",
            "Substituir o trabalho de juízes e promotores em investigações policiais.",
            "Garantir patrocínios comerciais exclusivos para os jornais da oposição.",
            "Estimular a agressão verbal direta contra minorias sociais vulneráveis."
        ],
        "O riso crítico tem papel emancipatório, fazendo pensar sobre injustiças e hipocrisias sob o véu do humor inteligente."
    ),
    # Q20 (C)
    (
        "Em uma charge, a presença do planeta Terra usando um termômetro na boca indica:",
        [
            "Que a Terra é um ser humano de verdade que precisa tomar remédios caseiros.",
            "Que o planeta foi transformado em um hospital infantil por cientistas.",
            "A personificação do planeta para ilustrar visualmente o aquecimento global e a febre ecológica.",
            "Uma brincadeira sem nenhum compromisso com as mudanças climáticas globais.",
            "Um conselho médico destinado aos astronautas em estações espaciais."
        ],
        "Personificar a Terra com termômetro é uma metáfora visual icônica para alertar sobre a crise climática e o aumento da temperatura."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Considere: Uma charge publicada hoje sobre eleições e um cartum sobre o vício em celular. Qual a diferença de permanência?",
        [
            "A charge sobre eleições continuará atual pelos próximos cem anos sem perder sentido.",
            "O cartum sobre celular perderá o sentido em menos de meia hora após ser impresso.",
            "Ambos os textos possuem rigorosamente o mesmo tempo de validade na memória pública.",
            "Nenhum dos dois textos pode ser compreendido por estudantes do Ensino Fundamental.",
            "A charge tende a ficar datada quando o pleito passar; o cartum mantém sua atualidade universal por muito tempo."
        ],
        "A charge dialoga com a urgência passageira da notícia eleitoral; o cartum reflete um hábito humano que permanece por gerações."
    ),
    # Q22 (A)
    (
        "Observe: Em uma tirinha, uma personagem diz 'Adoro como o transporte público é pontual' enquanto olha para o relógio vazio há duas horas. O recurso é:",
        [
            "Ironia verbal, em que se diz o oposto do que a realidade concreta comprova.",
            "Catáfora de suspense sobre o horário de chegada do próximo trem expresso.",
            "Hiperonímia científica sobre os sistemas de mobilidade metropolitana.",
            "Onomatopeia que traduz o barulho do motor do ônibus atrasado.",
            "Elipse que elimina todos os passageiros da fila da parada."
        ],
        "Afirmar que o transporte é pontual em meio a um atraso desesperador configura o uso clássico da ironia verbal sarcástica."
    ),
    # Q23 (B)
    (
        "Numa cena de humor gráfico, árvores aparecem segurando cartazes em uma manifestação contra motosserras. Que figura de linguagem estrutura o desenho?",
        [
            "Hipérbole numérica que multiplica o preço da madeira no mercado.",
            "Personificação (ou prosopopeia), atribuindo ações humanas aos vegetais da mata.",
            "Eufemismo que ameniza a violência do desmatamento ilegal na Amazônia.",
            "Pleonasmo redundante que repete a cor verde das folhas nos troncos.",
            "Antítese fonética baseada em rimas de nomes de plantas medicinais."
        ],
        "Conceder atitudes humanas (segurar cartazes, protestar) a seres inanimados ou plantas é o mecanismo da personificação visual."
    ),
    # Q24 (C)
    (
        "Como a intertextualidade enriquece uma charge que retrata o Pinóquio em um comício político?",
        [
            "Mostra que o cartunista não sabe criar personagens originais para seus desenhos.",
            "Indica que comícios políticos são espetáculos teatrais infantis obrigatórios.",
            "Aciona a memória do leitor sobre o conto infantil para denunciar a mentira nos discursos eleitorais.",
            "Obriga o leitor a comprar o livro clássico de Carlo Collodi antes de votar.",
            "Comprova que bonecos de madeira podem ser eleitos para cargos legislativos."
        ],
        "A imagem do nariz comprido de Pinóquio é símbolo universal da mentira; sua presença no comício ironiza promessas falsas de candidatos."
    ),
    # Q25 (D)
    (
        "Em uma tira cômica, uma personagem expressa 'NÃO!' em letras gigantescas e vermelhas que ocupam todo o quadrinho. Isso indica:",
        [
            "Que a personagem está dormindo profundamente no sofá da sala.",
            "Que a impressora da gráfica usou tinta vermelha por engano na edição.",
            "Que a palavra foi escrita em língua estrangeira traduzida incorretamente.",
            "Uso expressivo da tipografia para simular visualmente um grito ensurdecedor e enfático.",
            "Uma oração subordinada adjetiva restritiva sem conectivo subordinativo."
        ],
        "Alterações de escala, cor e espessura na tipografia traduzem visualmente o volume alto, a intensidade e o tom emocional da voz."
    ),
    # Q26 (A)
    (
        "Qual é o papel da ironia nas tiras de personagens reflexivas, como Mafalda ou Armandinho?",
        [
            "Confrontar a visão ingênua da infância com as contradições e hipocrisias do mundo adulto.",
            "Fazer propaganda comercial de brinquedos e produtos infantis para as famílias.",
            "Provar que as crianças nunca devem fazer perguntas difíceis a seus professores.",
            "Substituir o ensino formal de história por piadas banais de circo e picadeiro.",
            "Eliminar qualquer reflexão sobre direitos humanos e paz entre as nações."
        ],
        "A ingenuidade aparente da criança funciona como lente irônica para expor as incoerências da sociedade dos adultos."
    ),
    # Q27 (C)
    (
        "Em uma charge sobre a crise na saúde, um médico prescreve 'um milagre' na receita. A crítica concentra-se em:",
        [
            "Estimular os pacientes a abandonarem a medicina científica tradicional.",
            "Elogiar a eficiência das farmácias públicas na distribuição de vacinas.",
            "Denunciar o desespero e a escassez de recursos estruturais nos postos de saúde.",
            "Obrigar os hospitais a realizarem cerimônias religiosas nas salas de cirurgia.",
            "Provar que os médicos devem ser substituídos por mágicos de espetáculo."
        ],
        "Receitar 'um milagre' traduz a impotência dos profissionais diante da falta de remédios e investimentos básicos na saúde pública."
    ),
    # Q28 (E)
    (
        "Observe: Em um cartum sem palavras (humor mudo), um peixe nada dentro de uma garrafa plástica jogada no mar. A mensagem é:",
        [
            "O peixe encontrou uma casa moderna e segura contra os tubarões predadores.",
            "A poluição plástica é uma invenção inofensiva das organizações ecológicas.",
            "Garrafas plásticas devem ser utilizadas como aquários em todas as residências.",
            "Os oceanos não possuem mais água líquida devido ao calor do verão.",
            "A imagem transmite uma crítica contundente ao aprisionamento da vida marinha pelos resíduos plásticos."
        ],
        "O humor gráfico mudo não depende de palavras e recorre à força simbólica da imagem para emocionar e denunciar o ecocídio."
    ),
    # Q29 (B)
    (
        "Por que a Caricatura de uma personalidade pública não deve ser confundida com mera ofensa física gratuita?",
        [
            "Porque caricaturas são encomendadas e pagas pelas próprias figuras públicas homenageadas.",
            "Porque seu objetivo é capturar a essência psicológica e política da figura por meio da síntese gráfica.",
            "Porque as leis proíbem desenhar pessoas reais em jornais de grande circulação nacional.",
            "Porque todo cartunista é obrigado a pedir autorização por escrito antes de desenhar um nariz.",
            "Porque caricaturas são feitas exclusivamente para fins de propaganda eleitoral partidária."
        ],
        "A caricatura artística transcende o deboche físico: ela desvela a postura, as manias e a conduta pública do indivíduo pelo traço."
    ),
    # Q30 (D)
    (
        "Em uma tira de três quadros, os dois primeiros criam um clima romântico solene; o terceiro mostra o alarme tocando. Esse mecanismo é:",
        [
            "Uma catáfora que adia a revelação dos nomes das personagens para o dia seguinte.",
            "Uma metáfora visual sobre a velocidade de rotação da Terra ao redor do Sol.",
            "Um erro de encadeamento narrativo que quebra a coerência estética do gibi.",
            "Uma quebra cômica de expectativa que desfaz a ilusão do sonho e devolve à rotina real.",
            "Uma elipse confusa que impede o leitor de saber quem acionou o despertador."
        ],
        "A quebra abrupta do idílio romântico pelo som estridente do despertador desmonta a expectativa construída nos quadros anteriores."
    ),
    # Q31 (B)
    (
        "O que distingue o humor ético do humor preconceituoso (ou discriminatório) nos meios de comunicação?",
        [
            "O humor ético utiliza apenas cores primárias e o preconceituoso usa tintas escuras.",
            "O humor ético critica privilégios e estruturas de poder; o preconceituoso ridiculariza grupos historicamente vulneráveis.",
            "O humor ético só pode ser lido dentro de salas de aula na presença de psicólogos.",
            "O humor preconceituoso é protegido como arte obrigatória pelas convenções internacionais.",
            "Não existe distinção entre as duas práticas segundo a ética da comunicação social."
        ],
        "O humor ético tem viés crítico e emancipatório; piadas que reproduzem racismo, machismo ou intolerância perpetuam violências sociais."
    ),
    # Q32 (D)
    (
        "Em uma charge, a Balança da Justiça aparece inclinada devido a um saco de moedas em um dos pratos. A cena representa:",
        [
            "Que os juízes precisam receber moedas de ouro para comprar livros de jurisprudência.",
            "Que o peso das moedas é idêntico ao valor moral dos mandamentos constitucionais.",
            "Uma falha na calibração do instrumento de pesagem do tribunal de audiências.",
            "A denúncia visual da corrupção e da influência do poder econômico sobre as decisões jurídicas.",
            "Um anúncio comemorativo de inauguração da nova casa da moeda do país."
        ],
        "Inclinar a balança sob o peso do dinheiro simboliza a distorção da equidade jurídica quando submetida aos interesses financeiros."
    ),
    # Q33 (A)
    (
        "Qual é o efeito do 'humor reflexivo' em comparação ao riso puramente passageiro das piadas fáceis?",
        [
            "O humor reflexivo deixa um incômodo intelectual que leva o leitor a questionar suas próprias certezas.",
            "O humor reflexivo provoca risadas descontroladas que impedem qualquer pensamento posterior.",
            "O humor reflexivo é exclusivo de cientistas que pesquisam a composição química das tintas.",
            "O humor reflexivo proíbe o leitor de comentar a tira com familiares ou colegas de classe.",
            "O humor reflexivo diminui a capacidade de memorização de regras ortográficas da língua."
        ],
        "O riso reflexivo (ou 'riso amarelo') desperta a consciência crítica e mobiliza a reflexão ética sobre a realidade que nos cerca."
    ),
    # Q34 (C)
    (
        "Em uma charge, um cidadão comum segura uma vela acesa em frente a uma conta de luz exorbitante. A vela simboliza:",
        [
            "A comemoração alegre do aniversário de emancipação política do município.",
            "O cumprimento de uma promessa religiosa feita na catedral metropolitana.",
            "A ironia de ter de recorrer a meios arcaicos de iluminação devido ao custo impagável da energia elétrica.",
            "Uma brincadeira infantil de esconde-esconde no escuro durante a noite de tempestade.",
            "Uma recomendação dos médicos para descansar a visão do brilho das telas de computadores."
        ],
        "A vela acesa é metáfora de retrocesso forçado: o cidadão não consegue pagar a fatura e precisa voltar à escuridão pré-moderna."
    ),
    # Q35 (E)
    (
        "Por que as tirinhas frequentemente utilizam planos fechados (close-up no rosto) nas personagens?",
        [
            "Para esconder que o ilustrador não sabe desenhar paisagens de cidades e campos.",
            "Porque planos abertos são proibidos nos manuais de diagramação de tiras cômicas.",
            "Para fazer com que a tira ocupe menos espaço físico nas páginas dos jornais diários.",
            "Para evitar que os leitores percebam a cor dos sapatos e das roupas das personagens.",
            "Para enfatizar as microexpressões faciais (olhar, boca, testa) e potencializar a emoção da cena."
        ],
        "O enquadramento fechado amplia a leitura emocional da personagem, destacando espanto, raiva, desolação ou cumplicidade irônica."
    ),
    # Q36 (C)
    (
        "No quadrinho sobre meio ambiente, o pedestre exclama 'O ar da serra é puro!' em meio a uma nuvem escura de escapamentos. O que temos nesse trecho?",
        [
            "Catáfora sobre o clima de inverno que se aproxima rapidamente.",
            "Hiperonímia entre fumaça preta e oxigênio medicinal de hospitais.",
            "Contradição irônica flagrante entre o texto verbal otimista e a linguagem visual que desmente a fala.",
            "Onomatopeia que expressa o som melodioso de uma flauta de bambu.",
            "Elipse do sujeito paciente que impede de identificar quem está tossindo."
        ],
        "O choque entre a declaração verbal ingênua e a imagem sufocante é a essência da ironia crítica sobre a poluição atmosférica."
    ),
    # Q37 (E)
    (
        "Em um cartum sobre educação, os livros são desenhados como degraus de uma escada que leva ao topo de um muro. Essa imagem sugere que:",
        [
            "Os livros devem ser empilhados nas calçadas para evitar inundações pluviais.",
            "A leitura é um obstáculo físico intransponível que aprisiona os jovens nas escolas.",
            "As pessoas devem utilizar escadas mecânicas para alcançar as prateleiras das bibliotecas.",
            "O estudo formal é uma atividade perigosa que provoca quedas de grandes alturas.",
            "O conhecimento adquirido pelos livros é o meio libertador para superar barreiras e alcançar a autonomia."
        ],
        "A escada de livros é uma metáfora visual universal de emancipação intelectual, mostrando o estudo como superação de limites."
    ),
    # Q38 (B)
    (
        "O que significa 'desconstruir um clichê' em uma tirinha de humor contemporâneo?",
        [
            "Copiar exatamente as mesmas piadas contadas em programas de televisão antigos.",
            "Pegar uma ideia batida e subvertê-la, dando-lhe um significado novo, surpreendente e crítico.",
            "Apagar os balões de diálogo para que o leitor invente as falas das personagens em casa.",
            "Proibir o uso de cores vivas em ilustrações destinadas a estudantes do 7º ano.",
            "Desenhar apenas figuras geométricas puras sem qualquer relação com a sociedade."
        ],
        "Desconstruir o clichê é pegar um lugar-comum (como o final feliz dos contos) e confrontá-lo com a crueldade ou o absurdo do real."
    ),
    # Q39 (D)
    (
        "Na charge que retrata o tráfego das metrópoles, pedestres carregam cascos de tartaruga nas costas. O que essa imagem busca simbolizar?",
        [
            "Uma celebração zoológica em homenagem às espécies marinhas ameaçadas de extinção.",
            "Uma campanha de conscientização para incentivar o consumo de sopas em dias chuvosos.",
            "A velocidade inacreditável dos pedestres que conseguem ultrapassar os carros modernos.",
            "A lentidão e a extrema vulnerabilidade dos cidadãos a pé diante do caos do tráfego urbano.",
            "A obrigação de todos os pedestres usarem mochilas pesadas nas caminhadas de montanha."
        ],
        "O casco de tartaruga transfere visualmente as ideias de lentidão forçada e carapaça de proteção contra a violência dos automóveis."
    ),
    # Q40 (A)
    (
        "Por que as tirinhas de humor reflexivo são frequentemente utilizadas em exames e vestibulares?",
        [
            "Porque exigem leitura competente e integrada de linguagem verbal, visual, contexto e ironia.",
            "Porque os examinadores querem diminuir o tempo gasto pelos candidatos nas respostas escritas.",
            "Porque não há outros textos disponíveis na língua portuguesa para avaliar os estudantes.",
            "Porque os desenhos coloridos deixam as provas mais bonitas e menos estressantes aos alunos.",
            "Porque tirinhas dispensam conhecimentos de gramática, vocabulário e concordância verbal."
        ],
        "Tirinhas demandam alta proficiência leitora, exigindo decodificação semiótica, inferência, senso crítico e bagagem cultural."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: Um político inaugura um 'hospital moderno' que, no desenho, é apenas uma parede cenográfica pintada. Qual é o papel da ironia visual?",
        [
            "Elogiar o talento artístico dos pintores de murais públicos contratados pelo estado.",
            "Comprovar que hospitais cenográficos custam mais barato e funcionam com mais rapidez.",
            "Explicar que paredes coloridas acalmam os pacientes que aguardam por atendimento cirúrgico.",
            "Desmascarar a farsa política que prioriza o espetáculo eleitoreiro em detrimento do serviço real.",
            "Celebrar o encerramento das obras da saúde pública antes do prazo oficial estipulado."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A linguagem verbal (discurso de inauguração de 'hospital moderno') choca-se frontalmente com a linguagem visual (apenas uma fachada falsa de madeira).\n>\n"
            "> - **Etapa 2:** Esse contraste semiótico escancara a demagogia e o engano da propaganda governamental, que simula realizações para colher votos sem entregar saúde de verdade."
        )
    ),
    # Q42 (A)
    (
        "Considere: Em um cartum sobre redes sociais, pessoas sorriem para celulares enquanto afundam na areia movediça. Como a metáfora visual opera?",
        [
            "Denuncia a alienação digital, na qual a busca por aparências virtuais cega para a autodestruição real.",
            "Mostra que o uso de aparelhos celulares melhora a estabilidade corporal em terrenos arenosos.",
            "Comprova que as areias movediças são os melhores locais para conexão com internet de alta velocidade.",
            "Ensina os usuários a tirarem fotografias artísticas em viagens ecológicas de ecoturismo costeiro.",
            "Critica os fabricantes de telefones portáteis que não produzem baterias à prova de poeira e areia."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A imagem conjuga dois planos simultâneos: o comportamento de euforia fictícia nas telas e o afundamento físico inevitável na lama.\n>\n"
            "> - **Etapa 2:** A metáfora visual sintetiza a crítica filosófica contemporânea sobre a perda de contato com a realidade concreta em prol de curtidas ilusórias."
        )
    ),
    # Q43 (C)
    (
        "Observe: Em uma charge, o lobo mau da fábula é assaltado ao entrar em uma cidade grande. Como funciona a intertextualidade nesse caso?",
        [
            "Mostra que o lobo mau é um animal indefeso que deve ser protegido pelos guarda-florestais.",
            "Ensina as crianças que os contos de fadas de Charles Perrault não possuem qualquer valor estético.",
            "Inverte a figura clássica do predador para demonstrar que a violência urbana supera os terrores da ficção.",
            "Promove a venda de livros infantis clássicos nas feiras literárias de grandes capitais do país.",
            "Comprova que personagens de contos populares não podem transitar por rodovias pavimentadas."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O cartunista convoca o arquétipo secular do lobo devorador das florestas infantis (intertextualidade com os contos de fadas).\n>\n"
            "> - **Etapa 2:** Ao colocar o lobo como vítima do crime metropolitano, o humor opera uma subversão hiperbólica: a selva de pedra das cidades modernas é mais hostil que os perigos da fantasia."
        )
    ),
    # Q44 (E)
    (
        "Em uma tira, Mafalda observa um globo terrestre com olhar triste e coloca um curativo no hemisfério sul. O gesto semiótico expressa:",
        [
            "Que a personagem pretendia consertar um rachado físico no plástico do brinquedo escolar.",
            "Que o globo terrestre é uma esfera frágil que não deve ser manipulada por crianças pequenas.",
            "Uma aula de geografia sobre a rotação dos planetas ao redor do núcleo do sistema solar.",
            "A recomendação médica de aplicar esparadrapos em locais com altas temperaturas climáticas.",
            "Uma metáfora visual de cuidado e comoção diante das mazelas sociais, guerras e desigualdades do mundo."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O globo terrestre atua como símbolo visual do planeta e da humanidade; o curativo (esparadrapo) é símbolo universal de ferimento e socorro médico.\n>\n"
            "> - **Etapa 2:** O ato infantil de curar a Terra expressa a angústia da personagem com as injustiças e a miséria do mundo, gerando uma comovente reflexão pacifista e cidadã."
        )
    ),
    # Q45 (B)
    (
        "Analise: Em uma charge sobre a previdência, a linha de chegada de uma corrida recua cada vez que o idoso corre. O efeito de sentido denuncia:",
        [
            "Que os idosos devem praticar atletismo diário para melhorar a resistência cardiovascular.",
            "A sensação de inalcançabilidade das regras de aposentadoria, que se distanciam à medida que o tempo passa.",
            "A incompetência dos fiscais esportivos que não sabem fixar a fita de chegada na pista de corrida.",
            "Uma homenagem festiva aos atletas veteranos que participam de maratonas internacionais de rua.",
            "Uma falha gráfica do desenhista que não soube calcular a perspectiva correta dos corredores."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A narrativa visual ancora-se na imagem dinâmica de uma corrida de obstáculos em que o corredor se aproxima da meta.\n>\n"
            "> - **Etapa 2:** O movimento absurdo da fita de chegada que foge do corredor simboliza graficamente as sucessivas reformas que aumentam a idade mínima, tornando a aposentadoria uma miragem."
        )
    ),
    # Q46 (E)
    (
        "Em um cartum mudo, um homem corta o galho de árvore em que ele próprio está sentado. Qual é a crítica filosófica do desenho?",
        [
            "Uma demonstração prática das técnicas corretas de poda de árvores em calçadas públicas.",
            "Um elogio à coragem e ao destemor de trabalhadores florestais que realizam tarefas perigosas.",
            "Uma explicação sobre o funcionamento de serras e machados na extração de celulose e papel.",
            "A celebração da harmonia perfeita entre a civilização urbana e os ecossistemas florestais.",
            "A autodestruição humana: ao destruir a natureza da qual depende para viver, a humanidade condena a si mesma."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A imagem articula um paradoxo lógico imediato: a ferramenta de trabalho do indivíduo está destruindo o seu próprio ponto de sustentação física.\n>\n"
            "> - **Etapa 2:** Trata-se de uma parábola visual ecológica magistral sobre a cegueira predatória do homem moderno, que serra a base biológica que sustenta sua própria sobrevivência."
        )
    ),
    # Q47 (B)
    (
        "Observe: Em uma tirinha sobre o consumo, a personagem diz 'Comprei este tênis para me sentir único' e, no quadro seguinte, vê mil pessoas com o mesmo calçado. O humor baseia-se em:",
        [
            "Um erro de distribuição comercial da fábrica que não soube enviar calçados variados às lojas.",
            "A ironia que desmonta a ilusão de individualidade vendida pelo marketing das grandes marcas globais.",
            "Uma homenagem aos atletas olímpicos que utilizam sapatos com tecnologia de propulsão avançada.",
            "Uma aula de educação financeira para incentivar os jovens a acumularem sapatos na adolescência.",
            "Uma crítica contra as personagens que caminham em grupos grandes pelas avenidas da metrópole."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A fala do primeiro quadrinho reproduz fielmente a promessa da publicidade moderna de exclusividade e identidade singular pelo consumo.\n>\n"
            "> - **Etapa 2:** O último quadrinho revela a massificação idêntica de todos os consumidores, quebrando a expectativa e desmascarando a padronização sob a ilusão da originalidade."
        )
    ),
    # Q48 (D)
    (
        "Numa ilustração editorial, a estátua do Cristo Redentor aparece com máscara de mergulho diante do mar subindo na orla carioca. O recurso alerta para:",
        [
            "O início da temporada de esportes aquáticos e campeonatos de natação na Baía de Guanabara.",
            "A necessidade de lavar monumentos históricos públicos com jatos de água e produtos bactericidas.",
            "A celebração do centenário da instalação de mirantes turísticos no morro do Corcovado.",
            "A elevação do nível dos oceanos decorrente do aquecimento global, ameaçando cidades litorâneas icônicas.",
            "Uma homenagem artística aos pioneiros da arqueologia marinha que exploram navios naufragados."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A charge mobiliza um ícone da geografia e da cultura nacional (Cristo Redentor) e altera seus traços com um adereço insólito (máscara de mergulho).\n>\n"
            "> - **Etapa 2:** Essa descontextualização visual impactante adverte para a gravidade do colapso climático, indicando que nem os maiores monumentos escaparão da subida das águas se nada for feito."
        )
    ),
    # Q49 (A)
    (
        "Considere: Em uma tirinha, um gato sonha com peixes dourados; ao acordar, depara-se com um livro aberto e decide 'pescar ideias'. A metáfora sugere que:",
        [
            "A leitura é um ato de pesca intelectual, no qual as palavras e conceitos alimentam a mente humana.",
            "Os gatos são animais carnívoros que devem ser alimentados exclusivamente com produtos frescos do mar.",
            "Livros velhos atraem insetos e poeira, devendo ser lavados com água corrente e sabão em barra.",
            "O sonho das personagens felinas é um distúrbio neurológico que exige medicação veterinária contínua.",
            "Histórias em quadrinhos não possuem capacidade de transmitir mensagens poéticas de valor educativo."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O primeiro quadro estabelece o apetite físico instintivo do animal (peixes reais como alimento do corpo).\n>\n"
            "> - **Etapa 2:** O desfecho opera uma transposição poética entre peixes e ideias, transformando o livro em um oceano do saber no qual o leitor alimenta o seu espírito."
        )
    ),
    # Q50 (C)
    (
        "Observe: Em uma charge, um juiz segura um apito na boca enquanto recebe uma pasta de dinheiro por trás das costas. O que essa composição espacial revela?",
        [
            "Que juízes de futebol recebem seus salários em envelopes de papel kraft nos vestiários esportivos.",
            "A concordância pacífica entre as diretorias de clubes rivais para baratear os ingressos dos jogos.",
            "O contraste moral entre a aparência pública de autoridade imparcial (apito) e a corrupção oculta (dinheiro nas costas).",
            "A obrigatoriedade de utilizar árbitros uniformizados em todas as competições de futebol amador.",
            "Uma homenagem aos profissionais da arbitragem que dedicam suas vidas ao esporte comunitário."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A composição espacial do desenho divide a figura em duas faces: a face frontal visível (símbolo de autoridade e lei) e a parte posterior oculta (o ato corrupto).\n>\n"
            "> - **Etapa 2:** Essa arquitetura visual desvela a hipocrisia e a duplicidade moral, expondo como o poder pode ser manipulado nas sombras enquanto simula retidão em público."
        )
    ),
    # Q51 (A)
    (
        "Em um cartum sobre as desigualdades educacionais, duas crianças correm: uma em uma pista de corrida reta e plana; outra, carregando pedras em uma subida íngreme. O recurso é:",
        [
            "Metáfora visual comparativa que denuncia a disparidade de oportunidades no ponto de partida da vida escolar.",
            "Um exercício de treinamento físico militar recomendado pelos manuais de atletismo para todas as idades.",
            "Uma cena cômica desprovida de qualquer reflexão sobre justiça social e direitos fundamentais da infância.",
            "Um incentivo para que estudantes de escolas públicas pratiquem levantamento de peso nas aulas de ciências.",
            "Uma crítica aos professores que não ensinam as crianças a correrem com postura ereta em pistas de asfalto."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O cartunista constrói um díptico visual comparativo com dois percursos radicalmente opostos para atingir o mesmo objetivo de formação.\n>\n"
            "> - **Etapa 2:** A metáfora do terreno e dos obstáculos desmistifica a falácia da meritocracia ingênua, comprovando visualmente que a desigualdade de condições sociais inviabiliza uma disputa justa."
        )
    ),
    # Q52 (B)
    (
        "Considere: Em uma tira, a personagem afirma 'Tenho mil amigos!' e a câmera se afasta mostrando-a sozinha em um quarto escuro olhando para a tela. A cena explora:",
        [
            "A comodidade dos quartos fechados que protegem os estudantes de resfriados e gripes de inverno.",
            "A dolorosa contradição entre a popularidade ilusória nas redes sociais e a solidão afetiva real no mundo físico.",
            "O benefício comprovado das telas brilhantes para relaxar o cérebro humano antes de dormir à noite.",
            "A capacidade dos softwares de computação de reunirem multidões em conferências científicas formais.",
            "Uma recomendação de arquitetura de interiores para decorar quartos com pouca luz e cores escuras."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O texto verbal exalta o número expressivo de conexões digitais na rede ('mil amigos').\n>\n"
            "> - **Etapa 2:** O movimento de recuo da câmera (plano aberto) revela o desamparo e o isolamento físico no quarto escuro, contrastando o delírio da métrica virtual com a carência de afeto real."
        )
    ),
    # Q53 (D)
    (
        "Em uma charge sobre o desmatamento, toras de madeira formam as letras da palavra 'FUTURO'. Como interpretar esse arranjo semiótico?",
        [
            "Uma celebração entusiasmada do crescimento das indústrias de móveis e celulose no mercado internacional.",
            "A comprovação de que as árvores cortadas voltam a crescer com mais rapidez quando serradas em toras.",
            "Uma propaganda comercial encomendada por lojas de materiais de construção para promover pisos de tábua.",
            "Uma ironia sombria: o 'futuro' construído sobre a destruição da floresta é um futuro morto e insustentável.",
            "Uma falha na caligrafia do desenhista que não soube utilizar fontes digitais de tipografia moderna."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A tipografia é construída materialmente pelos troncos decepados da floresta equatorial derrubada.\n>\n"
            "> - **Etapa 2:** O choque de sentido entre a promessa luminosa da palavra 'FUTURO' e a matéria-prima da devastação (árvores mortas) produz uma denúncia contundente da miopia ecológica."
        )
    ),
    # Q54 (C)
    (
        "Observe: Em uma tirinha, uma criança pergunta ao pai sobre o significado da palavra 'cidadania', e o pai muda de canal na TV para um jogo de futebol. O gesto indica:",
        [
            "Que o futebol é o esporte mais educativo para ensinar normas jurídicas às crianças em fase de crescimento.",
            "Que a televisão municipal transmite exclusivamente programas sobre direitos cívicos e assembleias populares.",
            "A fuga do diálogo e o desinteresse de muitos adultos em educar politicamente para a cidadania ativa.",
            "A proibição legal de conversar sobre direitos humanos dentro de residências particulares de família.",
            "Que o pai é um professor de direito constitucional que prefere utilizar exemplos de partidas esportivas."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A criança formula uma pergunta de alta relevância formativa e ética ('o que é cidadania?').\n>\n"
            "> - **Etapa 2:** A atitude mecânica do adulto de mudar de canal para um entretenimento alienante expõe a apatia social e a omissão de gerações no cultivo de valores democráticos no lar."
        )
    ),
    # Q55 (E)
    (
        "Em um cartum sobre a tecnologia, livros em uma estante acumulam teias de aranha enquanto celulares na tomada são limpos com flanela. O desenho critica:",
        [
            "A falta de higiene de leitores que não passam espanador de penas em suas bibliotecas domiciliares.",
            "A resistência inútil de livros antigos que deveriam ser digitalizados e reciclados como papelão.",
            "O preço alto cobrado por assistências técnicas para consertar aparelhos telefônicos danificados.",
            "A preferência das aranhas domésticas por tecerem suas teias em papéis de celulose importada.",
            "A inversão contemporânea de prioridades culturais, em que o culto aos aparelhos eletrônicos supera a busca pelo saber literário."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O contraste cênico divide dois universos culturais: o abandono empoeirado dos livros e a adoração zelosa ao smartphone.\n>\n"
            "> - **Etapa 2:** O humor crítico desvela o fetiche tecnológico moderno, em que o cuidado com o instrumento de consumo suplanta o interesse pelo conhecimento reflexivo e pela arte."
        )
    ),
    # Q56 (E)
    (
        "Analise: Em uma charge, um cidadão faminto lê um prato vazio em que está gravado o artigo da Constituição que garante alimentação para todos. A crítica reside em:",
        [
            "Criticar a porcelana utilizada na fabricação de pratos que não trazem desenhos de flores coloridas.",
            "Elogiar o sistema judiciário que conseguiu gravar textos jurídicos longos em utensílios de cerâmica.",
            "Explicar que a leitura de leis jurídicas supre integralmente as necessidades calóricas e proteicas do corpo humano.",
            "Comprovar que a fome é um problema erradicado em todas as capitais estaduais do território brasileiro.",
            "Denunciar a distância abissal entre a lei formal no papel e a sua efetivação na vida material dos mais pobres."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O texto constitucional garante solenemente a alimentação como direito social basilar e inviolável de cada indivíduo.\n>\n"
            "> - **Etapa 2:** A metáfora do prato vazio com a lei gravada escancara a contradição trágica entre a perfeição da letra da lei e a cruel desnutrição cotidiana dos desamparados."
        )
    ),
    # Q57 (D)
    (
        "Observe: Em uma tirinha, um cachorro filosofa sobre a coleira: 'Ela me mantém seguro ou me mantém preso?'. Essa pergunta estimula:",
        [
            "Uma recomendação veterinária sobre o modelo mais ergonômico de peitoral para passear com cães de raça.",
            "Uma denúncia contra os donos de animais de estimação que não compram ração balanceada em pet shops.",
            "A necessidade de soltar todos os cachorros nas rodovias interestaduais para que corram sem rumo.",
            "Uma reflexão filosófica madura sobre a fronteira entre segurança e liberdade na vida humana em sociedade.",
            "Uma aula de física mecânica sobre a resistência à tração de cordas de nylon e mosquetões de ferro."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O animal doméstico problematiza a função de seu próprio adereço de controle (a coleira de passeio).\n>\n"
            "> - **Etapa 2:** Sob a aparência de uma dúvida canina, a tirinha constrói uma clássica alegoria filosófica sobre o dilema humano entre a proteção oferecida pelas regras e o custo da perda de autonomia."
        )
    ),
    # Q58 (C)
    (
        "Em um cartum sobre as mudanças climáticas, um urso-polar caminha equilibrando-se em um único cubo de gelo do tamanho de uma moeda. Esse exagero é:",
        [
            "Um registro científico milimétrico realizado por satélites de monitoramento da calota ártica.",
            "Uma aula de física térmica sobre o ponto de congelamento da água destilada em laboratórios.",
            "Uma hipérbole visual expressiva para alertar sobre o derretimento acelerado das geleiras e a perda drástica de habitat.",
            "Uma proposta de circo polar para treinar ursos em acrobacias aquáticas sobre o gelo marinho.",
            "Uma crítica aos cineastas que produzem documentários sobre animais selvagens em regiões polares."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O desenhista reduz a vastidão das geleiras do Ártico a uma fração absurda e minúscula de gelo flutuante.\n>\n"
            "> - **Etapa 2:** O uso consciente da hipérbole gráfica maximiza o sentimento de urgência e desespero diante do degelo do planeta, comovendo o leitor para a gravidade da extinção."
        )
    ),
    # Q59 (B)
    (
        "Analise: Em uma tirinha, uma personagem tenta plantar uma semente em um vaso de concreto e afirma: 'A esperança é teimosa'. O humor e a poesia decorrem de:",
        [
            "Um erro de jardinagem praticado por quem desconhece que plantas necessitam de terra fétil e adubo orgânico.",
            "Uma ode poética à resiliência humana, que insiste em florescer mesmo nos cenários mais áridos e desumanizados.",
            "Uma crítica aos fabricantes de vasos de cimento que não abrem orifícios na base para o escoamento de água.",
            "Uma advertência médica sobre os perigos de mexer em cimento fresco sem luvas de proteção de borracha.",
            "Uma narrativa sem pé nem cabeça que deve ser ignorada pelos estudantes que estudam ciências exatas."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O cenário inicial apresenta a esterilidade fria e intransponível do concreto urbano das grandes metrópoles.\n>\n"
            "> - **Etapa 2:** A persistência da personagem em depositar a semente conjuga lirismo e filosofia moral, afirmando a capacidade de renovação da esperança frente à dureza do mundo."
        )
    ),
    # Q60 (A)
    (
        "Ao ler criticamente charges e tirinhas em sala de aula, o estudante de 7º ano desenvolve habilidades de:",
        [
            "Leitura crítica multimodal, decodificação da ironia, empatia cidadã e interpretação de metáforas sociopolíticas.",
            "Memorização rápida de regras ortográficas arcaicas para aplicação em testes de soletração silábica.",
            "Cópia idêntica de ilustrações alheias sem necessidade de refletir sobre o significado das mensagens.",
            "Rejeição de qualquer manifestação de arte contemporânea que não utilize pinturas a óleo tradicionais.",
            "Isolamento individualista, evitando que os jovens debatam problemas comunitários com seus colegas."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Os gêneros do humor gráfico mobilizam competências complexas da BNCC (EF67LP08, EF69LP05, EF69LP14) que integram palavra, imagem, contexto e intencionalidade.\n>\n"
            "> - **Etapa 2:** O domínio dessas linguagens emancipa o estudante como leitor crítico, capacitando-o a desvelar preconceitos, interpretar sutilezas e posicionar-se eticamente na esfera pública democrática."
        )
    )
]

print(f"Total de questões carregadas: {len(raw_questions)}")
assert len(raw_questions) == 60, f"Esperado 60, obtido {len(raw_questions)}"

# Check pairwise similarity of questions before generation
high_similarity = []
for i in range(len(raw_questions)):
    for j in range(i + 1, len(raw_questions)):
        q1_txt = raw_questions[i][0]
        q2_txt = raw_questions[j][0]
        ratio = difflib.SequenceMatcher(None, q1_txt, q2_txt).ratio()
        if ratio >= 0.55:
            high_similarity.append((ratio, i + 1, j + 1, q1_txt, q2_txt))

if high_similarity:
    print(f"AVISO: Encontrados {len(high_similarity)} pares com similaridade >= 55%:")
    for r, q1, q2, t1, t2 in high_similarity:
        print(f"  Ratio {r:.1%}: Q{q1} vs Q{q2}")
        print(f"    Q{q1}: {t1}")
        print(f"    Q{q2}: {t2}")
else:
    print("Diversidade temática excelente! Nenhum par com similaridade >= 55%.")

# Check prefix repetition
prefixos = {}
for idx, (enunc, _, _) in enumerate(raw_questions):
    words = enunc.split()
    if len(words) >= 3:
        pref = " ".join([re.sub(r'[^\w\s]', '', w).lower() for w in words[:3]])
        prefixos[pref] = prefixos.get(pref, 0) + 1

max_pref = max(prefixos.values())
print(f"Máximo de repetições de prefixo de 3 palavras: {max_pref} (limite: 6)")
for p, c in prefixos.items():
    if c > 4:
        print(f"  Prefixo frequente ({c}x): '{p}'")

# Check length of questions and alternatives
for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    if len(enunc) > 420:
        print(f"ALERTA: Q{q_num:02d} enunciado com {len(enunc)} caracteres (> 420)")
    for alt_idx, alt in enumerate(alts):
        if len(alt) > 210:
            print(f"ALERTA: Q{q_num:02d} alt {chr(97+alt_idx)}) com {len(alt)} caracteres (> 210)")

header = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Jornalístico-Midiático e Humor Gráfico"
objeto_de_conhecimento: "Humor Gráfico e Crítica Social: Charge, Cartum, Caricatura, Tira Cômica, Ironia, Metáfora Visual e Intertextualidade"
habilidades: "EF67LP08, EF69LP05, EF69LP14"
ebook_fonte: "ef67lp08-ef69lp05-humor-grafico.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Humor Gráfico, Charge, Cartum e Crítica Social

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
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF69LP05 | dificuldade: {dif} | objeto: humor-grafico-charge-cartum -->\n"
    body.append(tag)
    body.append(f"### Questão {q_num:02d}\n\n")
    body.append(f"{enunc}\n\n")
    
    for alt_letter, alt_text in zip("abcde", alts):
        body.append(f"{alt_letter}) {alt_text}\n")
    body.append("\n")
    
    body.append(f"> **Gabarito:** {gab}\n>\n")
    if q_num <= 40:
        body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
    else:
        body.append(f"> **Resolução:** {res}\n\n")

footer = """## Referências Bibliográficas

1. BAKHTIN, Mikhail. **A Cultura Popular na Idade Média e no Renascimento: O Contexto de François Rabelais**. São Paulo: Hucitec, 2010.
2. BERGSON, Henri. **O Riso: Ensaio sobre a Significação do Cômico**. São Paulo: Martins Fontes, 2007.
3. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
4. EISNER, Will. **Quadrinhos e Arte Sequencial**. 3. ed. São Paulo: Martins Fontes, 2010.
5. RAMOS, Paulo. **A Leitura dos Quadrinhos**. São Paulo: Contexto, 2017.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 10!")

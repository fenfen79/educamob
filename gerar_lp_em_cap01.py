# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 01
Objeto: Comunicação, Enunciação e Interação: Funções da Linguagem e Condições de Produção Discursiva
Habilidades: EM13LP01, EM13LGG101, EM13LGG104
Destino: content/medio/volume-unico/lingua-portuguesa/cap-01-comunicacao-enunciacao-interacao/ebooks/em-lp-c01-obj1-funcoes-linguagem-interacao-exercicios.md
"""

import os
import sys
import subprocess
import re

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-01-comunicacao-enunciacao-interacao\ebooks\em-lp-c01-obj1-funcoes-linguagem-interacao-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c01.md"
habilidade = "EM13LP01"
slug_objeto = "comunicacao-enunciacao-interacao"
ebook_fonte = "em-lp-c01-obj1-funcoes-linguagem-interacao.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "No esquema da comunicação proposto por Roman Jakobson, qual elemento corresponde ao assunto, realidade ou tema da mensagem?",
        [
            "O contexto ou referente da comunicação.",
            "O código linguístico formal adotado.",
            "O canal físico de transmissão da voz.",
            "O destinatário passivo do enunciado.",
            "O emissor individual que produz o texto."
        ],
        "A",
        "No modelo de Jakobson, o contexto (ou referente) é o assunto, a realidade extralinguística ou o tema sobre o qual se fala."
    ),
    # q02 - B
    (
        "Qual função da linguagem é centralizada no emissor e busca expor seus sentimentos e impressões subjetivas?",
        [
            "Função conativa ou apelativa.",
            "Função emotiva ou expressiva.",
            "Função metalinguística ou explicativa.",
            "Função referencial ou denotativa.",
            "Função fática ou de contato verbal."
        ],
        "B",
        "A função emotiva orienta-se para a primeira pessoa, manifestando a subjetividade, sentimentos e opiniões do emissor."
    ),
    # q03 - C
    (
        "Em qual das seguintes situações a função conativa (ou apelativa) se manifesta de modo dominante?",
        [
            "Em um verbete técnico de dicionário da língua.",
            "Em um diário íntimo guardado sob segredo.",
            "Em um anúncio publicitário com verbos imperativos.",
            "Em uma notícia jornalística sobre índices econômicos.",
            "Em uma saudação rotineira de elevador entre vizinhos."
        ],
        "C",
        "A função conativa foca no receptor para orientar sua conduta ou persuadi-lo, marca típica dos textos de publicidade."
    ),
    # q04 - D
    (
        "Quando dois falantes dizem 'Alô? Está me ouvindo bem?', qual função da linguagem predomina no diálogo?",
        [
            "Função poética, voltada ao ritmo dos sons.",
            "Função emotiva, expressando dor pessoal.",
            "Função referencial, transmitindo dados empíricos.",
            "Função fática, testando e mantendo o canal.",
            "Função metalinguística, conceituando termos."
        ],
        "D",
        "A função fática tem como objetivo testar, abrir, manter ou encerrar o canal de comunicação entre os interlocutores."
    ),
    # q05 - E
    (
        "Qual alternativa define com exatidão o propósito primordial da função metalinguística?",
        [
            "Emocionar o leitor por meio de figuras de som.",
            "Persuadir o público a comprar uma mercadoria.",
            "Informar dados factuais em terceira pessoa.",
            "Testar o funcionamento da conexão de internet.",
            "Usar o próprio código para explicar ou definir o código."
        ],
        "E",
        "A função metalinguística ocorre quando a linguagem volta-se sobre si mesma para esclarecer ou conceituar seus próprios signos."
    ),
    # q06 - B
    (
        "Um poema que explora o ritmo das sílabas, rimas e a disposição visual das estrofes tem como foco principal qual elemento?",
        [
            "O canal eletrônico de transmissão.",
            "A própria mensagem em sua tessitura formal.",
            "O receptor a ser convencido de uma tese.",
            "O contexto político imediato da publicação.",
            "O código binário de programação digital."
        ],
        "B",
        "A função poética polariza-se na mensagem, valorizando o trabalho estético com o ritmo, as palavras e a sonoridade."
    ),
    # q07 - C
    (
        "Notícias jornalísticas e relatórios científicos caracterizam-se pelo uso predominante de qual recurso discursivo?",
        [
            "Emprego sistemático de gírias e vocativos emotivos.",
            "Uso de rimas ricas e metáforas conceituais contínuas.",
            "Predomínio da linguagem denotativa e terceira pessoa.",
            "Apelos insistentes ao leitor por verbos imperativos.",
            "Fórmulas fáticas repetidas para testar a atenção."
        ],
        "C",
        "Textos referenciais priorizam a objetividade denotativa e a terceira pessoa gramatical para garantir clareza informativa."
    ),
    # q08 - D
    (
        "Qual fator da comunicação corresponde ao meio físico pelo qual a mensagem se propaga do emissor ao receptor?",
        [
            "O referente temático abstrato.",
            "O código gramatical compartilhado.",
            "A intenção persuasiva do locutor.",
            "O canal de contato comunicativo.",
            "A imagem recíproca dos debatedores."
        ],
        "D",
        "O canal (ou contato) é o suporte material ou físico (ar, fio telefônico, papel impresso, tela) que viabiliza o contato."
    ),
    # q09 - E
    (
        "O que diferencia fundamentalmente a concepção bakhtiniana de enunciação do modelo informacional mecânico de Shannon e Weaver?",
        [
            "A defesa de que a comunicação verbal dispensa o código.",
            "A redução da linguagem a impulsos elétricos sem sentido.",
            "A crença de que os interlocutores não possuem história.",
            "A proibição de misturar diferentes funções no mesmo texto.",
            "O reconhecimento de que a interação discursiva é social e dialógica."
        ],
        "E",
        "Para Bakhtin, o enunciado é uma prática social viva situada nas relações humanas, e não um mero envio mecânico de sinais."
    ),
    # q10 - A
    (
        "Em um livro didático, a frase 'O termo fotossíntese designa a síntese orgânica realizada pela luz' exerce qual função acessória?",
        [
            "Função metalinguística, definindo um vocábulo.",
            "Função emotiva, relatando admiração pela planta.",
            "Função conativa, ordenando o plantio de mudas.",
            "Função fática, checando se a página está aberta.",
            "Função poética, criando um enigma literário sonoro."
        ],
        "A",
        "Definir o significado de um termo científico usando a própria língua é a manifestação exata da função metalinguística."
    ),
    # q11 - C
    (
        "A presença marcante de interjeições como 'Nossa!' e 'Puxa!' em um depoimento pessoal aponta para o predomínio de qual função?",
        [
            "Função referencial de análise empírica.",
            "Função poética de métrica clássica.",
            "Função emotiva de exteriorização afetiva.",
            "Função metalinguística de análise léxica.",
            "Função fática de teste do microfone."
        ],
        "C",
        "Interjeições expressivas e pontuação afetiva são marcas morfológicas e prosódicas típicas da função emotiva."
    ),
    # q12 - D
    (
        "Ao redigir 'Vote consciente e transforme o seu município', o locutor estrutura o período em torno de qual polo da comunicação?",
        [
            "Do código linguístico estritamente arcaico.",
            "Do emissor que apenas chora suas dores íntimas.",
            "Do canal físico de papel de jornal.",
            "Do receptor, interpelado para agir e decidir.",
            "Da mensagem concebida como escultura rítmica."
        ],
        "D",
        "A oração é construída para convocar o interlocutor a uma conduta cívica, polarizando a função conativa no receptor."
    ),
    # q13 - E
    (
        "Provérbios como 'Água mole em pedra dura tanto bate até que fura' revelam a presença da função poética devido a qual aspecto?",
        [
            "Ao emprego de dados estatísticos medidos em laboratório.",
            "À transmissão de leis aprovadas pelo poder legislativo.",
            "À presença de vocativos que convocam o leitor nominalmente.",
            "Ao uso de termos técnicos de geologia e hidrografia moderna.",
            "Ao trabalho rítmico, paralelismo sintático e sonoridade marcante."
        ],
        "E",
        "Provérbios populares utilizam rimas, simetria sintática e ritmo marcante, recursos característicos da função poética."
    ),
    # q14 - A
    (
        "O que são as condições de produção de um discurso de acordo com os estudos contemporâneos da linguagem?",
        [
            "O conjunto de circunstâncias sociais, históricas e ideológicas da enunciação.",
            "Apenas o papel sulfite e a tinta gráfica utilizados no livro.",
            "O número exato de vocábulos dicionarizados presentes na frase.",
            "A quantidade de decibéis emitida pelo aparelho de som durante o ato.",
            "A lista de regras gramaticais antigas decoradas pelo falante."
        ],
        "A",
        "As condições de produção envolvem o lugar social dos sujeitos, o momento histórico, o suporte e as relações de poder."
    ),
    # q15 - B
    (
        "Em uma conversa cotidiana de elevador, expressões como 'Pois é...' e 'É verdade...' cumprem prioritariamente qual papel?",
        [
            "Definir termos da gramática escolar normativa.",
            "Confirmar a escuta mútua e manter o contato aberto.",
            "Convencer o ouvinte a assinar um contrato formal.",
            "Explicar teorias da física quântica contemporânea.",
            "Criar uma rima poética complexa de versos livres."
        ],
        "B",
        "Marcadores de concordância e confirmação de escuta em diálogos rápidos servem para manter ativo o vínculo fático."
    ),
    # q16 - D
    (
        "Qual é o foco da função referencial da linguagem em textos jornalísticos de grande circulação?",
        [
            "Expressar as dores existenciais do repórter de rua.",
            "Construir enigmas e trocadilhos visuais para entretenimento.",
            "Definir regras de concordância verbal para os leitores.",
            "Informar sobre acontecimentos e dados da realidade coletiva.",
            "Exigir que o leitor mude imediatamente seus hábitos diários."
        ],
        "D",
        "A função referencial busca retratar fatos, situações e dados da realidade com a máxima clareza e distanciamento subjetivo."
    ),
    # q17 - E
    (
        "Em um dicionário, ao ler que 'verbo é a classe de palavras que flexiona em tempo e pessoa', temos qual função dominante?",
        [
            "Função emotiva, focada nos sentimentos do autor do verbete.",
            "Função fática, checando se a página está legível ao leitor.",
            "Função conativa, ordenando o leitor a conjugar verbos.",
            "Função poética, criando sonoridades musicais inovadoras.",
            "Função metalinguística, usando palavras para explicar a própria palavra."
        ],
        "E",
        "Verbetes lexicográficos utilizam a língua para definir e categorizar os elementos da própria língua (metalinguagem)."
    ),
    # q18 - A
    (
        "Por que afirmamos que os textos reais raramente apresentam uma única função da linguagem de forma isolada?",
        [
            "Porque os discursos combinam diferentes propósitos sob uma função dominante.",
            "Porque a gramática normativa proíbe a pureza funcional nos textos.",
            "Porque os emissores não conhecem as regras estabelecidas por Jakobson.",
            "Porque o canal de comunicação sempre distorce o sentido da mensagem.",
            "Porque o receptor nunca consegue decodificar o código linguístico."
        ],
        "A",
        "Na prática social real, os textos combinam múltiplos fatores, havendo quase sempre uma função que hierarquiza as demais."
    ),
    # q19 - B
    (
        "Um cartaz de trânsito contendo a frase 'Pare e respeite a faixa de pedestres' orienta-se prioritariamente para qual elemento?",
        [
            "O emissor sentimental que expressa cansaço físico.",
            "O receptor motorista, induzido a frear o automóvel.",
            "O código formal latino de séculos passados.",
            "O canal de tinta e metal instalado no poste.",
            "A mensagem poética construída com rimas ricas."
        ],
        "B",
        "Sinais de alerta no trânsito buscam determinar o comportamento do condutor (receptor), exercendo função conativa."
    ),
    # q20 - C
    (
        "Quando um escritor produz um poema cujo tema central é a própria dificuldade de encontrar a palavra exata, combinam-se quais funções?",
        [
            "Função conativa e função referencial pura.",
            "Função fática e função apelativa direta.",
            "Função poética e função metalinguística.",
            "Função emotiva e função fática de canal.",
            "Função referencial e função conativa legal."
        ],
        "C",
        "A elaboração estética da forma (função poética) que tematiza o próprio fazer literário e a linguagem (metalinguagem) une ambas."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Considere o anúncio: 'Beba suco natural da fruta. Sua saúde agradece, e o seu bolso também'. Qual análise descreve sua arquitetura funcional?",
        [
            "O texto apresenta apenas função poética em virtude do ritmo métrico decassílabo.",
            "A mensagem é puramente referencial, apresentando tabelas com calorias do alimento.",
            "Trata-se de texto fático cujo único objetivo é verificar se o leitor está prestando atenção.",
            "O fragmento anula a função conativa para concentrar-se na metalinguagem botânica.",
            "A função conativa é predominante, apoiada em justificativas de caráter referencial."
        ],
        "E",
        "O anúncio estrutura-se pelo imperativo de apelo (função conativa) sustentado por argumentos de benefício prático (referencial)."
    ),
    # q22 - A
    (
        "Em um debate regrado, um participante inicia sua fala dizendo: 'Boa tarde a todos os presentes. O microfone está funcionando perfeitamente?'. Qual é a finalidade discursiva desse trecho inicial?",
        [
            "Assegurar a eficiência do canal e estabelecer o contato antes da tese substantiva.",
            "Defender argumentos econômicos contrários à proposta defendida pelo oponente.",
            "Definir termos jurídicos arcaicos para esclarecer o público sobre o regulamento.",
            "Comover a plateia narrando sofrimentos familiares ocorridos na infância do orador.",
            "Construir um poema improvisado para demonstrar erudição artística no evento."
        ],
        "A",
        "A fala inicial cumpre função fática, testando o suporte acústico e a atenção mútua antes de introduzir o conteúdo do debate."
    ),
    # q23 - B
    (
        "No célebre verso de Drummond 'Gastei uma hora pensando num verso / que a pena não quer escrever', verifica-se o entrelaçamento de quais recursos?",
        [
            "Função conativa apelativa e função referencial de notícia policial factual.",
            "Função emotiva que expõe a angústia criativa e função metalinguística sobre o ato da escrita.",
            "Função fática de conversa telefônica e função conativa de propaganda comercial.",
            "Função referencial sobre a produção fabril de penas e função fática de checagem.",
            "Função conativa que ordena o leitor a comprar livros e função metalinguística gramatical."
        ],
        "B",
        "O eu lírico expressa sua sensação íntima de cansaço (emotiva) ao mesmo tempo em que reflete sobre o ato de redigir versos (metalinguagem)."
    ),
    # q24 - C
    (
        "Um artigo assinado por um climatologista detalha as médias históricas de temperatura nos oceanos, citando relatórios internacionais. Como se explica o predomínio da função referencial?",
        [
            "Pelo apelo urgente para que os leitores votem em candidatos ecologistas na eleição.",
            "Pela descrição dos sentimentos de pavor que invadem o coração do pesquisador no laboratório.",
            "Pela centralidade do contexto empírico e compromisso com dados científicos objetivos.",
            "Pela presença de versos rimados que buscam sensibilizar o público leitor pela beleza estética.",
            "Pela discussão detalhada sobre a origem grega e latina de cada vocábulo utilizado."
        ],
        "C",
        "O texto concentra-se no tema factual e empírico, empregando terceira pessoa e dados verificáveis, marca da função referencial."
    ),
    # q25 - D
    (
        "Analise o cartaz de vacinação infantil: 'Proteja quem você ama. Vacinas salvam vidas. Procure o posto de saúde mais próximo'. Qual é o papel da frase 'Vacinas salvam vidas' no conjunto da peça?",
        [
            "Atuar como mero recurso poético ornamental sem relação com a campanha.",
            "Servir como fórmula fática que apenas testa a qualidade da impressão gráfica.",
            "Exercer função metalinguística explicando a etimologia da palavra vacina.",
            "Fornecer sustentação referencial objetiva para validar a ordem de vacinação.",
            "Manifestar as dores íntimas do profissional de enfermagem que assina a peça."
        ],
        "D",
        "A afirmação factual opera na função referencial, fornecendo o fundamento racional que justifica os apelos conativos da campanha."
    ),
    # q26 - A
    (
        "Em um romance moderno, o narrador interrompe a trama para comentar com o leitor: 'Este capítulo, caro leitor, é o mais difícil de narrar'. Quais funções da linguagem emergem simultaneamente nesse trecho?",
        [
            "Função conativa na interpelação ao leitor e função metalinguística no comentário sobre a narrativa.",
            "Função referencial sobre finanças e função poética de métrica clássica parnasiana.",
            "Função fática de abertura de chamada e função emotiva de descrição anatômica do cérebro.",
            "Função emotiva exclusiva, sem nenhum diálogo com o público ou com o código literário.",
            "Função conativa comercial que estimula a compra de novos exemplares da editora."
        ],
        "A",
        "O narrador interpela o destinatário com vocativo (conativa) e analisa o próprio processo de composição do livro (metalinguagem)."
    ),
    # q27 - B
    (
        "Sob a perspectiva das condições de produção do discurso, por que um memorando assinado por um diretor de hospital difere de uma mensagem de WhatsApp enviada pelo mesmo médico a um amigo?",
        [
            "Porque a língua portuguesa proíbe o uso de verbos no modo indicativo em ambientes hospitalares.",
            "Porque os lugares sociais, o grau de formalidade institucional e os gêneros discursivos são distintos.",
            "Porque o diretor do hospital é obrigado a utilizar versos poéticos rimados em documentos oficiais.",
            "Porque as mensagens de WhatsApp dispensam totalmente a existência de emissor e receptor reais.",
            "Porque os memorandos administrativos utilizam códigos cifrados que nenhum leitor compreende."
        ],
        "B",
        "As condições de produção (posição institucional, suporte, gênero e imagem dos interlocutores) modulam o registro e a forma do texto."
    ),
    # q28 - C
    (
        "Observe o slogan: 'Tomou doril, a dor sumiu'. Além da função conativa implícita de estímulo ao consumo, qual recurso da função poética é explorado com maestria?",
        [
            "A inserção de notas de rodapé com referências ABNT completas sobre o medicamento.",
            "O emprego de termos técnicos da farmacologia com fórmulas químicas complexas.",
            "A rima harmônica entre a marca e o verbo associada à concisão rítmica bimembre.",
            "A descrição detalhada dos efeitos colaterais em parágrafos de ordem indireta.",
            "O desabafo confessional em primeira pessoa do químico responsável pela fórmula."
        ],
        "C",
        "O slogan explora a função poética por meio da rima (doril/sumiu), paralelismo rítmico e métrica curta para fixação mnemônica."
    ),
    # q29 - D
    (
        "Em uma redação dissertativo-argumentativa do ENEM, o candidato que escreve 'Eu acho que as autoridades deveriam ter vergonha' comete qual deslize sob a ótica das funções da linguagem?",
        [
            "Usa função metalinguística em excesso, tornando o texto excessivamente técnico e formal.",
            "Aplica função poética por meio de rimas involuntárias que prejudicam a fluidez estética.",
            "Emprega função fática de conversa telefônica, fingindo que conversa com amigos íntimos.",
            "Adota a função emotiva e marcas de subjetividade incompatíveis com o distanciamento dissertativo.",
            "Recorre à função referencial de dados estatísticos sem citar a fonte governamental."
        ],
        "D",
        "O gênero dissertativo-argumentativo exige impessoalidade e fundamentação lógica, sendo penalizado o uso de marcas emotivas confessionais."
    ),
    # q30 - E
    (
        "Considere a seguinte interação em uma aula online: 'Professor, o slide travou na página dois. Pode reiniciar o compartilhamento?'. Qual é a análise adequada dos elementos em jogo?",
        [
            "O aluno produziu um texto poético com metáforas visuais sobre a lentidão da internet.",
            "A fala expressa a função emotiva de um jovem revoltado com as injustiças do sistema escolar.",
            "A mensagem é puramente metalinguística, ensinando a programação do software de vídeo.",
            "O estudante utilizou a função referencial para narrar a história da evolução dos computadores.",
            "O enunciado combina função fática sobre o canal tecnológico com apelo conativo de correção."
        ],
        "E",
        "O aluno diagnostica um ruído no canal de exibição (fática) e solicita uma ação prática do professor (conativa)."
    ),
    # q31 - B
    (
        "Um artigo de opinião publicado em jornal de circulação nacional combate a disseminação de notícias falsas. Para atingir seu objetivo, o autor constrói o texto combinando quais funções?",
        [
            "Função emotiva descontrolada e função fática de teste contínuo de som.",
            "Função referencial para expor dados factuais e função conativa para persuadir o leitor.",
            "Função metalinguística de dicionário e função poética com versos decassílabos.",
            "Função fática de saudação e função emotiva com lamentos sobre a velhice do autor.",
            "Função poética de trocadilhos infantis e função conativa de propaganda eleitoral."
        ],
        "B",
        "O artigo de opinião ancora-se em fatos da realidade (referencial) para fundamentar sua tese e convencer a sociedade (conativa)."
    ),
    # q32 - C
    (
        "Em uma peça de teatro, uma personagem diz para outra: 'Você nunca me ouve quando eu tento falar do meu cansaço!'. Qual fator da comunicação está em crise nesse diálogo dramático?",
        [
            "O código da língua portuguesa, que as duas personagens desconhecem.",
            "A mensagem física de papel, que se rasgou durante a cena do espetáculo.",
            "O canal de diálogo e a disposição mútua de escuta entre as personagens.",
            "O referente factual sobre índices de produção de trigo na lavoura.",
            "O contexto histórico que proíbe mulheres de falarem em público."
        ],
        "C",
        "A queixa diz respeito à falha no contato e na atenção mútua (polo do canal e da escuta recíproca), dimensão da função fática."
    ),
    # q33 - D
    (
        "Ao consultar uma gramática acadêmica que afirma 'O pronome cujo indica posse e concorda com o substantivo seguinte', qual função da linguagem o estudante mobiliza?",
        [
            "Função emotiva, admirando a genialidade do autor da obra consultada.",
            "Função poética, apreciando a musicalidade das regras de concordância.",
            "Função conativa, ordenando os pronomes a obedecerem às leis do Estado.",
            "Função metalinguística, compreendendo o uso de um signo da própria língua.",
            "Função fática, verificando se as páginas do compêndio estão coladas."
        ],
        "D",
        "A consulta gramatical mobiliza a metalinguagem, pois o código linguístico é empregado para explicar a mecânica de seus próprios elementos."
    ),
    # q34 - E
    (
        "Em um panfleto de sindicato distribuído na porta de uma fábrica, qual elemento das condições de produção é determinante para o tom combativo do texto?",
        [
            "A gramatura do papel reciclado utilizado na gráfica que imprimiu o material.",
            "A ausência de sinais de pontuação no sistema ortográfico da língua portuguesa.",
            "A cor da tinta da impressora, que impede a decodificação pelos operários.",
            "A métrica poética dos sonetos renascentistas lidos pelos operários na entrada.",
            "O lugar social de confronto trabalhista e os objetivos de mobilização coletiva dos operários."
        ],
        "E",
        "As condições de produção (lugar social de classe, contexto de conflito e finalidade de mobilização) determinam a escolha do tom e da linguagem."
    ),
    # q35 - A
    (
        "Analise o texto: 'A palavra empatia, de origem grega, designa a capacidade de se colocar no lugar do outro'. O que impede classificar esse excerto como poético?",
        [
            "O compromisso com a exatidão semântica e a ausência de intenção estética com o significante.",
            "O uso de verbos no imperativo que ordenam o leitor a ser caridoso em seu cotidiano.",
            "A confissão de mágoas íntimas do emissor diante das dificuldades financeiras da vida.",
            "A tentativa explícita de testar se os aparelhos de reprodução sonora estão ligados.",
            "A ausência completa de significado compreensível para os falantes da língua."
        ],
        "A",
        "O texto é conceitual e explicativo (metalinguístico/referencial), sem exploração de ritmo, rima ou desvio formal estético da mensagem."
    ),
    # q36 - C
    (
        "Em uma crónica de memórias de bairro, o autor escreve: 'Minha infância cheirava a terra molhada e a pão doce saindo do forno da padaria do seu Manoel'. A força do trecho apoia-se em quais marcas?",
        [
            "Na citação rigorosa de decretos urbanísticos municipais e estatísticas industriais.",
            "No apelo para que o leitor construa calçadas de terra em sua residência urbana.",
            "Na evocação sensorial afetiva e subjetividade pessoal da função emotiva.",
            "Na tentativa contínua de verificar se a tela do celular do leitor está limpa.",
            "Na definição dicionarizada da composição química do fermento biológico."
        ],
        "C",
        "A narrativa mobiliza lembranças sensoriais e sentimentos íntimos do emissor em primeira pessoa, características da função emotiva."
    ),
    # q37 - D
    (
        "Por que uma receita culinária em um site gastronômico utiliza verbos no imperativo ('bata as claras', 'misture devagar') sem ser considerada propaganda comercial?",
        [
            "Porque os verbos imperativos em receitas perdem sua natureza gramatical e viram substantivos.",
            "Porque a culinária é uma ciência exata que não se comunica por meio de códigos verbais.",
            "Porque receitas gastronômicas são escritas obrigatoriamente sob a função poética dos versos.",
            "Porque a função conativa orienta ações práticas e procedimentais do receptor, não apenas vendas.",
            "Porque os sites da internet dispensam a presença de receptores para publicar conteúdos."
        ],
        "D",
        "A função conativa abrange orientações, instruções práticas, receitas e regulamentos, e não exclusivamente vendas publicitárias."
    ),
    # q38 - E
    (
        "Em uma tirinha satírica, um político discursa prometendo 'a redenção total da pátria amada', enquanto o povo assiste impassível com cartazes de reivindicação básica. Que reflexão o gênero promove?",
        [
            "A demonstração de que a língua falada na política não possui nenhuma regra sintática.",
            "A prova de que a política dispensa a existência de emissores e receptores no diálogo.",
            "A constatação de que os discursos governamentais utilizam apenas a função metalinguística.",
            "A comprovação de que o canal de papel é superior a qualquer meio eletrônico moderno.",
            "A crítica ao descompasso entre o discurso retórico populista e as reais condições sociais do povo."
        ],
        "E",
        "A sátira põe em evidência o choque entre a retórica idealizada (conativa/emotiva) e as condições materiais concretas dos interlocutores."
    ),
    # q39 - A
    (
        "Quando um jornalista publica uma reportagem investigativa sobre desvios de recursos, a credibilidade do texto depende prioritariamente de qual postura linguística?",
        [
            "Do distanciamento subjetivo e comprovação documental ancorados na função referencial.",
            "Do uso de gírias juvenis para tornar a denúncia engraçada e leve para os leitores.",
            "Da confissão emotiva das dores e lágrimas derramadas pelo repórter ao ver a corrupção.",
            "Da criação de estrofes rimadas com versos alexandrinos sobre as leis quebradas.",
            "Da interrupção contínua da leitura para testar se os assinantes do jornal estão atentos."
        ],
        "A",
        "A reportagem investigativa firma sua força na factualidade verificável, precisão denotativa e sobriedade da função referencial."
    ),
    # q40 - B
    (
        "Um professor de física escreve no quadro a definição de inércia e, em seguida, pede à turma: 'Anotem essa fórmula com atenção no caderno'. Quais funções da linguagem ocorreram sucessivamente?",
        [
            "Primeiro a função poética rimada, seguida da função emotiva de desabafo pessoal.",
            "Primeiro a função metalinguística/referencial de conceito, seguida da função conativa de comando.",
            "Primeiro a função fática de alô, seguida da função referencial sobre meteorologia.",
            "Primeiro a função conativa de compra, seguida da função poética de enigma visual.",
            "Primeiro a função emotiva de choro, seguida da função metalinguística de gramática latina."
        ],
        "B",
        "O docente define o conceito teórico (referencial/metalinguístico) e em seguida orienta a conduta imediata dos estudantes (conativa)."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Analise a relação entre o manifesto de um movimento artístico de vanguarda e um despacho judicial de reintegração de posse. Ambos empregam a escrita culta formal, mas produzem efeitos de sentido opostos. Como a Teoria da Enunciação explica essa divergência estrutural?",
        [
            "A divergência decorre unicamente de erros gramaticais cometidos no despacho do juiz.",
            "O manifesto de vanguarda é um texto fático sem significado social, ao contrário da lei.",
            "A justiça atua sem nenhuma preocupação com o interlocutor ou com a sociedade civil.",
            "Os lugares sociais dos locutores e os horizontes de expectativa geram contratos discursivos distintos.",
            "A vanguarda artística utiliza apenas códigos cifrados que anulam qualquer referente real."
        ],
        "D",
        "- **Etapa 1:** Identificar que os dois textos pertencem a campos sociais e esferas de atividade distintas (campo artístico vs. campo jurídico-estatal).\n- **Etapa 2:** Concluir que a legitimidade, o poder institucional do juiz e a transgressão estética do artista criam condições de produção e contratos de leitura opostos."
    ),
    # q42 - E
    (
        "Considere o anúncio institucional de uma ONG: 'Toda criança merece sonhar. Enquanto você lia esta frase, três crianças ficaram sem merenda. Doe agora e alimente essa esperança'. Sob a ótica da engenharia discursiva, como se articulam as funções presentes?",
        [
            "A peça anula a função conativa para concentrar-se na apreciação lírica da fome infantil.",
            "O texto opera em pura metalinguagem, dissecando a morfologia do vocábulo merenda.",
            "A mensagem é estritamente fática, buscando verificar se os cartazes de rua estão legíveis.",
            "O anúncio é uma crônica emotiva descompromissada com qualquer impacto na realidade social.",
            "A função conativa orienta a meta de doação, legitimada pelo contraste entre o dado referencial e o apelo emotivo."
        ],
        "E",
        "- **Etapa 1:** Reconhecer que o objetivo final da peça é a ação de doar ('Doe agora'), característica mandatória da função conativa.\n- **Etapa 2:** Analisar que a adesão do leitor é conquistada pelo impacto do dado factual estatístico (função referencial) somado ao apelo afetivo de proteção à infância (função emotiva)."
    ),
    # q43 - A
    (
        "Ao examinar a obra de poetas da Geração de 45 como João Cabral de Melo Neto, observa-se a recusa radical do confessionalismo sentimental em favor de uma poesia de substantivos secos (pedra, faca, sol). Sob o prisma das funções de Jakobson, qual mudança paradigmática se operou nessa poética?",
        [
            "A supressão deliberada da função emotiva em benefício da função poética centrada no rigor construtivo da mensagem.",
            "O abandono da função poética para transformar a literatura em artigo referencial de jornalismo diário.",
            "A submissão da literatura à função conativa para vender produtos agrícolas do sertão nordestino.",
            "A eliminação da linguagem verbal humana em troca de ilustrações visuais sem escrita.",
            "A substituição do código da língua portuguesa por equações matemáticas de física pura."
        ],
        "A",
        "- **Etapa 1:** Lembrar que a poética cabralina combate o derramamento lírico intimista em primeira pessoa (rejeição da função emotiva desbragada).\n- **Etapa 2:** Compreender que o poeta eleva a função poética ao extremo da lucidez arquitetural, trabalhando a matéria substantiva da linguagem com precisão quase mineral."
    ),
    # q44 - B
    (
        "Em processos eleitorais contemporâneos, postagens em redes sociais utilizam títulos escandalosos com perguntas apelativas para atrair engajamento. Sob a ótica da pragmática da comunicação, qual é o mecanismo funcional predominante nessa estratégia?",
        [
            "O respeito absoluto à função referencial de neutralidade científica dos fatos.",
            "A sobreposição da função conativa de captura da atenção e da função fática de retenção do usuário.",
            "O predomínio da função metalinguística para enriquecer o vocabulário culto da população.",
            "A construção de poesias simbolistas ricas em sinestesias e musicalidade transcendental.",
            "A busca pelo entendimento cooperativo ideal teorizado pelos filósofos clássicos."
        ],
        "B",
        "- **Etapa 1:** Analisar que o modelo das redes sociais vive da economia da atenção, exigindo prender o usuário na tela (polo do canal/contato contínuo - função fática).\n- **Etapa 2:** Perceber que a provocação apelativa visa induzir cliques e reações emocionais imediatas (função conativa de comando e manipulação comportamental)."
    ),
    # q45 - C
    (
        "Analise o seguinte fragmento extraído de um tratado filosófico: 'Compreender o outro exige desconstruir os preconceitos que o meu próprio eu projeta sobre o mundo circundante'. De que modo as marcas de enunciação estruturam a densidade do raciocínio?",
        [
            "O texto limita-se a um desabafo emotivo sem conexão com a reflexão universal do ser.",
            "A oração é puramente fática, criada apenas para saudar os colegas de departamento da universidade.",
            "O autor articula a reflexão conceitual referencial com a autoanálise subjetiva do sujeito enunciador.",
            "O fragmento atua como receita prática com mandados de prisão contra cidadãos preconceituosos.",
            "O enunciado é um poema metrificado em redondilhas maiores típico do trovadorismo medieval."
        ],
        "C",
        "- **Etapa 1:** Identificar que a frase formula uma tese filosófica de caráter reflexivo sobre a alteridade humana (dimensão referencial do conhecimento).\n- **Etapa 2:** Notar a inserção consciente da primeira pessoa ('meu próprio eu'), integrando a autoanálise subjetiva à construção do postulado ético."
    ),
    # q46 - E
    (
        "Considere a transcrição de um depoimento de audiência criminal em que o réu, de baixa escolaridade, tenta explicar ao magistrado uma desavença de vizinhança. Por que a análise das condições de produção é indispensável para evitar distorções no julgamento?",
        [
            "Porque os réus de baixa escolaridade dominam códigos jurídicos arcanos que os juízes desconhecem.",
            "Porque a lei brasileira proíbe juízes de ouvirem réus que não falem em latim jurídico clássico.",
            "Porque depoimentos criminais devem ser analisados exclusivamente como poemas surrealistas de ficção.",
            "Porque os tribunais dispensam a figura do escrivão para registrar os fatos apurados no processo.",
            "Porque a disparidade de capital cultural e o medo institucional afetam a postura e as escolhas lexicais do declarante."
        ],
        "E",
        "- **Etapa 1:** Constatar que o tribunal é um espaço de altíssima solenidade institucional e assimetria de poder (juiz com autoridade legal vs réu vulnerável).\n- **Etapa 2:** Entender que julgar o réu pelo desconhecimento da norma culta ou pela hesitação verbal gerada pela coação social confunde forma de dizer com veracidade factual."
    ),
    # q47 - A
    (
        "Ao comparar uma notícia sobre uma descoberta astronômica em um portal de notícias com o artigo original publicado na revista internacional Nature, qual diferença nas condições de produção determina a reformulação discursiva?",
        [
            "A mediação de divulgação científica no portal exige simplificação lexical e analogias para o leitor leigo.",
            "A revista internacional utiliza versos livres e rimas para divertir a comunidade de astrofísicos.",
            "O portal de notícias é proibido por lei de citar nomes de telescópios ou planetas descobertos.",
            "A comunidade científica dispensa a função referencial, comunicando-se por impressões subjetivas íntimas.",
            "Ambos os veículos possuem o mesmo público-alvo e utilizam exatamente as mesmas equações sem adaptação."
        ],
        "A",
        "- **Etapa 1:** Avaliar que os públicos receptores são radicalmente distintos: especialistas em astrofísica (Nature) versus público amplo heterogêneo (portal de notícias).\n- **Etapa 2:** Concluir que o gênero da divulgação científica recorre à função metalinguística e a analogias didáticas para traduzir a densidade técnica para a esfera cidadã."
    ),
    # q48 - B
    (
        "Observe o anúncio de uma seguradora: 'O imprevisto não avisa quando vai chegar. Proteja quem depende do seu trabalho'. Qual é o percurso argumentativo traçado entre as funções da linguagem para persuadir o leitor?",
        [
            "Inicia com uma saudação fática formal e encerra com uma definição dicionarizada de seguro de vida.",
            "Apresenta uma premissa existencial referencial incontestável para legitimar o apelo imperativo conativo final.",
            "Desenvolve um poema bucólico sobre a beleza do campo e conclui com um pedido de desculpas emotivo.",
            "Começa com um xingamento agressivo ao consumidor e finaliza com equações atuariais de matemática pura.",
            "Anula qualquer relação com a realidade fática para transformar o texto em uma anedota de humor absurdo."
        ],
        "B",
        "- **Etapa 1:** Identificar que a frase 'O imprevisto não avisa...' atua como constatação incontestável da vulnerabilidade humana (função referencial).\n- **Etapa 2:** Perceber que essa certeza fundamenta logicamente o imperativo 'Proteja...' (função conativa), que orienta a contratação do serviço como decisão prudente."
    ),
    # q49 - C
    (
        "Em um romance memorialista, o narrador relata o reencontro com uma antiga paixão da juventude após quarenta anos: 'Nossos olhares se cruzaram em silêncio. Um abismo de tempo nos separava'. A contenção verbal do episódio revela qual escolha estilística?",
        [
            "A preferência por estatísticas atuariais que calculam a média de vida dos amantes no país.",
            "A tentativa desesperada de vender bilhetes de loteria por meio de ordens conativas ríspidas.",
            "A densidade emotiva expressa por meio de elipses e da força sugestiva da função poética.",
            "A total indiferença do autor em relação aos sentimentos e pensamentos de suas personagens.",
            "O uso de termos do direito imobiliário para descrever a metragem do prédio do encontro."
        ],
        "C",
        "- **Etapa 1:** Observar que a brevidade da cena não detalha fatos cotidianos, mas a intensidade silenciosa do choque existencial.\n- **Etapa 2:** Reconhecer que o sentimento (emotivo) ganha força estética por meio da metáfora ('abismo de tempo') e da economia formal poética, sem sentimentalismo raso."
    ),
    # q50 - D
    (
        "Durante uma sessão plenária do parlamento, um deputado brada: 'Exijo respeito ao regimento interno deste Parlamento!'. Sob a ótica dos atos de fala e das condições de produção, qual é a natureza dessa intervenção?",
        [
            "Trata-se de uma canção folclórica entoada para aliviar as tensões políticas da sessão plenária.",
            "É uma conferência linguística acadêmica sobre as origens medievais da palavra parlamento.",
            "Constitui uma anedota divertida contada pelo parlamentar para distrair a bancada da oposição.",
            "É um ato performativo institucional em que a fala visa intervir e restaurar o ritual de poder legislativo.",
            "É um depoimento íntimo confessional sobre as lembranças de infância da família do orador."
        ],
        "D",
        "- **Etapa 1:** Analisar que o enunciado ocorre dentro de uma instituição de Estado regida por ritos normativos rígidos (esfera parlamentar).\n- **Etapa 2:** Constatar que o ato de fala ('Exijo respeito...') não descreve o mundo, mas é uma ação performativa direta que mobiliza autoridade institucional para ordenar a conduta alheia."
    ),
    # q51 - A
    (
        "Considere uma bula de remédio que descreve as reações adversas: 'Em casos raros (menos de 0,1% dos pacientes), observou-se cefaleia e náuseas'. Qual critério justifica o banimento absoluto de recursos da função poética ou emotiva nesse texto?",
        [
            "A necessidade jurídica e sanitária de objetividade e clareza para resguardar a saúde do usuário.",
            "A proibição do Conselho de Farmácia de utilizar as letras do alfabeto latino na impressão de caixas.",
            "A crença de que os pacientes preferem ler textos em latim arcaico durante episódios de dor de cabeça.",
            "A obrigação das indústrias de medicamentos de esconderem os nomes das doenças do público leitor.",
            "A determinação de que bulas farmacêuticas devem ser lidas exclusivamente por crianças em idade pré-escolar."
        ],
        "A",
        "- **Etapa 1:** Considerar a finalidade utilitária máxima da bula médica: orientar condutas terapêuticas e prevenir riscos de intoxicação.\n- **Etapa 2:** Entender que qualquer ambiguidade poética ou interferência emotiva subjetiva comprometeria a precisão técnica da informação sanitária referencial."
    ),
    # q52 - B
    (
        "Analise a abertura da crônica machadiana: 'Não consultes dicionários. A palavra que te falta está no coração de quem te escuta'. Que jogo metalinguístico e dialógico o autor estabelece com o leitor?",
        [
            "Orienta o leitor a queimar todos os livros didáticos de gramática produzidos em território nacional.",
            "Subverte a autoridade do código dicionarizado estático em prol da comunhão viva da interação humana.",
            "Comprova que Machado de Assis desconhecia o vocabulário oficial da língua portuguesa de sua época.",
            "Exige que o leitor compre dicionários caros para enriquecer o acervo particular de sua residência.",
            "Demonstra que o coração humano é um órgão biológico desprovido de qualquer relação com a mente."
        ],
        "B",
        "- **Etapa 1:** Identificar que a frase menciona explicitamente o 'dicionário' e a 'palavra', configurando um ponto de partida metalinguístico.\n- **Etapa 2:** Perceber que a reflexão machadiana desloca o sentido das palavras do repositório estático (código) para a relação dialógica viva entre os interlocutores na enunciação."
    ),
    # q53 - C
    (
        "Em uma negociação diplomática internacional para cessar-fogo, os diplomatas debatem durante horas a escolha de um único verbo no tratado de paz. Sob a perspectiva da enunciação, o que justifica tamanho rigor terminológico?",
        [
            "O desejo dos diplomatas de disputarem um torneio de declamação de poesia no encerramento da cúpula.",
            "A obrigação de cumprir horários protocolares de almoço estipulados pelas Nações Unidas na Suíça.",
            "A consciência de que cada vocábulo em um tratado vincula compromissos soberanos e responsabilidades de guerra.",
            "O medo de que a imprensa mundial zombe de eventuais erros de acentuação ortográfica no texto final.",
            "A tentativa de criar um texto ilegível para impedir que as nações envolvidas assinem o documento oficial."
        ],
        "C",
        "- **Etapa 1:** Reconhecer que um tratado de paz constitui um documento de soberania estatal de altíssimo impacto geopolítico.\n- **Etapa 2:** Concluir que cada escolha lexical tem valor performativo e jurídico cogente, alterando as condições de produção e a vida de milhões de cidadãos."
    ),
    # q54 - D
    (
        "Examine o slogan publicitário de uma montadora de automóveis: 'Mais que um carro, a extensão da sua personalidade aventureira'. De que maneira a peça constrói o desejo de compra no interlocutor?",
        [
            "Apresentando um laudo de engenharia mecânica com a cilindrada exata e consumo por quilômetro.",
            "Repetindo fórmulas fáticas para testar se os autofalantes do estande de vendas estão regulados.",
            "Transcrevendo o código de trânsito brasileiro para ameaçar o motorista com multas pesadas.",
            "Deslocando o referente material do veículo para um valor simbólico de identidade subjetiva do comprador.",
            "Confessando os prejuízos fiscais que a fábrica acumulou durante o último ano de crise econômica."
        ],
        "D",
        "- **Etapa 1:** Observar que a propaganda não enfatiza a mecânica factual do automóvel (afastamento da função referencial estrita).\n- **Etapa 2:** Constatar que a persuasão conativa opera pela associação simbólica entre a mercadoria e o ego subjetivo do receptor ('personalidade aventureira')."
    ),
    # q55 - E
    (
        "Ao ler um poema concreto no qual as letras da palavra 'velocidade' se fragmentam na página simulando um rastro de poeira na estrada, qual constatação sobre a linguagem se impõe?",
        [
            "O autor cometeu um erro de digitação involuntário que a editora esqueceu de corrigir na impressão final.",
            "O poema perdeu seu valor artístico por desobedecer aos sonetos clássicos de Camões e Bocage.",
            "A palavra escrita deve sempre permanecer linear, sendo proibida qualquer experimentação no papel.",
            "O texto foi concebido para ser lido apenas por deficientes visuais sem necessidade de luz solar.",
            "A mensagem fundiu signo verbal e espaço visual, transformando a mancha gráfica em elemento de significação poética."
        ],
        "E",
        "- **Etapa 1:** Recordar os princípios das vanguardas poéticas concretas (o texto verbivocovisual na topologia da página).\n- **Etapa 2:** Concluir que a função poética se expande para além do som e da semântica, integrando a diagramação gráfica e visual como matéria expressiva direta da mensagem."
    ),
    # q56 - B
    (
        "Um professor de literatura analisa um soneto barroco de Gregório de Matos diante da turma, apontando o conflito entre o pecado carnal e o perdão divino. Para articular sua aula, o docente mobiliza quais eixos comunicativos?",
        [
            "Função conativa eleitoral e função fática de ligação telefônica internacional.",
            "Função metalinguística de mediação pedagógica articulada à contextualização histórica do referente lírico.",
            "Função emotiva de confissão pessoal sobre seus próprios pecados diante dos alunos adolescentes.",
            "Função poética rimada, pois o professor fala exclusivamente por meio de versos alexandrinos rimados.",
            "Função puramente burocrática de conferência de notas escolares no diário de classe."
        ],
        "B",
        "- **Etapa 1:** O docente atua como mediador do conhecimento, explicando o código estético da época e as figuras de linguagem (metalinguagem).\n- **Etapa 2:** Ele situa o tema no contexto histórico da Contrarreforma e do Barroco colonial baiano (contexto/referente), promovendo compreensão crítica."
    ),
    # q57 - C
    (
        "Considere a carta de demissão redigida por um funcionário de empresa privada: 'Venho por meio desta solicitar meu desligamento imediato por motivos de ordem pessoal'. Por que a escolha de fórmulas impessoais é a conduta mais adequada ao gênero?",
        [
            "Porque os funcionários de empresas privadas são proibidos de sentir emoções humanas durante o trabalho.",
            "Porque as cartas de demissão devem ser rimadas em versos decassílabos para terem validade comercial.",
            "Porque o gênero exige concisão, sobriedade e eficácia jurídica formal no registro institucional.",
            "Porque a empresa não possui chefes ou diretores encarregados de receber correspondências formais.",
            "Porque o emissor desconhece a grafia das palavras que expressam suas emoções de cansaço diário."
        ],
        "C",
        "- **Etapa 1:** Analisar o gênero textual 'carta de demissão' e sua função burocrática e jurídica nas relações de trabalho.\n- **Etapa 2:** Entender que a adequação linguística preconiza discrição e sobriedade factual (referencial/formal), evitando desgastes emocionais desnecessários no ato da rescisão."
    ),
    # q58 - D
    (
        "Em um manifesto político assinado por estudantes universitários que reivindicam gratuidade no transporte público, a frase 'Não aceitaremos mais o arrocho sobre o direito de ir e vir!' cumpre qual papel sociodiscursivo?",
        [
            "Demonstra que os estudantes pretendem abandonar os cursos universitários para trabalhar no transporte.",
            "Atua como definição de dicionário para esclarecer o significado financeiro da palavra arrocho.",
            "É uma fórmula fática que apenas verifica se o papel do panfleto de protesto resiste à chuva.",
            "Sintetiza a voz coletiva de resistência cidadã, articulando indignação emotiva e convocação à luta política.",
            "Constitui um laudo contábil sobre o faturamento das empresas de ônibus concessionárias da cidade."
        ],
        "D",
        "- **Etapa 1:** Avaliar o lugar social dos autores (movimento estudantil) e o gênero do discurso (manifesto reivindicatório público).\n- **Etapa 2:** Perceber que a expressão 'Não aceitaremos...' combina a força subjetiva da indignação ética (emotiva) com a interpelação conativa de mobilização e resistência cidadã."
    ),
    # q59 - E
    (
        "Durante a leitura de um clássico da literatura brasileira, um estudante se depara com termos incomuns e estruturas sintáticas com próclise atípica. Como a compreensão das condições de produção históricas previne o erro de julgar o autor como prolixo?",
        [
            "Fazendo o estudante acreditar que os autores antigos eram intelectualmente inferiores aos jovens de hoje.",
            "Obrigando o estudante a reescrever o livro inteiro utilizando gírias atuais das redes sociais digitais.",
            "Provando que a literatura do passado foi toda escrita sob efeito de delírios sem nenhum propósito real.",
            "Mostrando que todos os livros do século XIX deveriam ser banidos das bibliotecas escolares do país.",
            "Permitindo situar as escolhas do autor nas convenções estilísticas, estéticas e linguísticas de sua época."
        ],
        "E",
        "- **Etapa 1:** Entender que nenhum texto do passado pode ser julgado pelo padrão estético ou coloquial contemporâneo (combate ao anacronismo).\n- **Etapa 2:** Concluir que reconhecer o horizonte histórico de produção permite ao aluno apreciar a densidade e a mestria da obra em seu contexto legítimo de criação."
    ),
    # q60 - A
    (
        "Sintetizando a Teoria da Comunicação e a Pragmática da Enunciação, qual é o supremo ganho pedagógico que o estudante do Ensino Médio adquire ao dominar o estudo das funções da linguagem e das condições de produção?",
        [
            "A capacidade de analisar criticamente as intenções de qualquer discurso e produzir textos adequados e éticos.",
            "A obrigação de falar de modo rebuscado e difícil com seus amigos no horário de intervalo da escola.",
            "O direito de ridicularizar pessoas que não conhecem os nomes técnicos inventados por Roman Jakobson.",
            "A certeza de que a língua escrita é o único meio pelo qual os seres humanos conseguem ser felizes.",
            "A habilidade de memorizar regras gramaticais antigas para nunca mais precisar ler livros literários."
        ],
        "A",
        "- **Etapa 1:** Resgatar os objetivos centrais da BNCC e da Educação Cidadã (Competências Gerais e da Área de Linguagens).\n- **Etapa 2:** Concluir que a reflexão sobre as funções da linguagem capacita o jovem a decodificar discursos manipulatórios, defender seus direitos e atuar como cidadão consciente e autônomo."
    )
]

# Construção do Documento Markdown
linhas = []
linhas.append("---")
linhas.append('série: "Ensino Médio"')
linhas.append('disciplina: "Língua Portuguesa"')
linhas.append('objeto_de_conhecimento: "Comunicação, Enunciação e Interação: Funções da Linguagem e Condições de Produção Discursiva"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Comunicação, Enunciação e Interação: Funções da Linguagem e Condições de Produção Discursiva")
linhas.append("")
linhas.append("## Nível Básico (Questões 1-20)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_basicas, 1):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: basico | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append(f"**Resolução:** {resol}")
    linhas.append("")

linhas.append("## Nível Intermediário (Questões 21-40)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_intermediarias, 21):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: intermediario | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append(f"**Resolução:** {resol}")
    linhas.append("")

linhas.append("## Nível Difícil (Questões 41-60)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_dificeis, 41):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: dificil | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append("**Resolução Detalhada:**")
    linhas.append(resol)
    linhas.append("")

linhas.append("## Referências")
linhas.append("")
linhas.append("- BAKHTIN, Mikhail. *Estética da Criação Verbal*. Tradução de Paulo Bezerra. 6. ed. São Paulo: Editora WMF Martins Fontes, 2011.")
linhas.append("- BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
linhas.append("- FIORIN, José Luiz. *Introdução ao Pensamento de Bakhtin*. 2. ed. São Paulo: Contexto, 2016.")
linhas.append("- JAKOBSON, Roman. *Linguística e Comunicação*. Tradução de Izidoro Blikstein e José Paulo Paes. 24. ed. São Paulo: Cultrix, 2010.")
linhas.append("- KOCH, Ingedore Grunfeld Villaça. *A Coesão Textual*. 22. ed. São Paulo: Contexto, 2014.")

conteudo_md = "\n".join(linhas)

with open(arquivo_temporario, "w", encoding="utf-8") as f:
    f.write(conteudo_md)

print(f"[OK] Draft gerado com sucesso em: {arquivo_temporario}")
print("Acionando validador_educamob.py...")

cmd = [
    sys.executable,
    r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py",
    arquivo_temporario,
    caminho_final
]

res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print(res.stdout)
if res.stderr:
    print(res.stderr)

if res.returncode == 0:
    print(f"🏆 SUCESSO: Capítulo 01 100% Validado e Salvo em {caminho_final}")
else:
    print(f"❌ ERRO: Falha na validação do Capítulo 01 (Exit Code {res.returncode})")
    sys.exit(res.returncode)

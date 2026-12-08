# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 11
Objeto: O Gênero Entrevista Jornalística: Pauta, Roteiro, Registro da Oralidade, Marcas de Fala e Transposição para a Escrita
Habilidades BNCC: EF67LP14, EF67LP15, EF69LP10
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
        "Como se conceitua o gênero textual da Entrevista Jornalística?",
        [
            "Diálogo estruturado entre entrevistador e entrevistado para obter informações, opiniões ou relatos de vida.",
            "Poema épico rimado sobre a fundação de grandes cidades brasileiras.",
            "Documento fiscal de prestação de contas assinado por diretores de empresas.",
            "Texto narrativo de ficção científica ambientado em outros planetas.",
            "Manual técnico que ensina a consertar gravadores de áudio antigos."
        ],
        "A entrevista jornalística é um diálogo institucional e planejado cujo propósito comunicativo é partilhar dados ou vivências com o público."
    ),
    # Q02 (B)
    (
        "Qual é a função do parágrafo de abertura (introdução) em uma entrevista publicada em jornal ou revista?",
        [
            "Exibir uma lista de preços de anúncios publicitários da edição impressa.",
            "Apresentar o entrevistado, justificar a relevância de sua voz e situar o tema da conversa.",
            "Copiar integralmente a conclusão da matéria antes mesmo das perguntas.",
            "Criticar a aparência física e a roupa que o entrevistado utilizava no dia.",
            "Substituir todas as respostas do entrevistado pela opinião do repórter."
        ],
        "A introdução situa o leitor: explica quem é o entrevistado, por que ele foi ouvido e o contexto em que a conversa se deu."
    ),
    # Q03 (C)
    (
        "O que caracteriza uma 'pergunta aberta' na condução de uma entrevista?",
        [
            "Pergunta que só pode ser respondida com as palavras 'sim' ou 'não'.",
            "Pergunta com erro de concordância verbal formulada de improviso.",
            "Pergunta que estimula o entrevistado a explicar, refletir, opinar e narrar com liberdade.",
            "Pergunta impressa sem ponto de interrogação no final da linha.",
            "Pergunta formulada exclusivamente em línguas estrangeiras arcaicas."
        ],
        "Perguntas abertas (ex: 'Como você avalia a educação hoje?') geram respostas ricas, detalhadas e aprofundadas."
    ),
    # Q04 (D)
    (
        "Por outro lado, o que define uma 'pergunta fechada'?",
        [
            "Pergunta feita em sussurro que o entrevistado não consegue ouvir.",
            "Pergunta escrita em código secreto para proteger a segurança do jornal.",
            "Pergunta que exige conhecimento prévio de física nuclear ou astronomia.",
            "Pergunta objetiva que busca dados pontuais ou respostas curtas como sim ou não.",
            "Pergunta eliminada da versão final publicada após a revisão do texto."
        ],
        "Perguntas fechadas buscam confirmação objetiva e imediata (ex: 'Você nasceu em Curitiba?')."
    ),
    # Q05 (E)
    (
        "Por que o jornalista deve elaborar uma pauta e um roteiro prévios antes do encontro com o entrevistado?",
        [
            "Para obrigar o entrevistado a assinar um contrato comercial de patrocínio.",
            "Para memorizar o texto da conversa e não precisar levar nenhum caderno.",
            "Para poder faltar à entrevista e enviar um estagiário sem avisar a redação.",
            "Para transformar o diálogo em um monólogo em que só o jornalista discursa.",
            "Para estudar a trajetória da fonte, evitar perguntas ingênuas e guiar a conversa com rigor."
        ],
        "O roteiro garante foco, segurança e profundidade à apuração, baseando-se em pesquisa rigorosa sobre o tema."
    ),
    # Q06 (B)
    (
        "O que significa o conceito de 'escuta ativa' no exercício da reportagem?",
        [
            "Gravar o áudio no volume máximo para incomodar os vizinhos da sala.",
            "Ouvir com atenção plena para formular novas perguntas a partir do que a fonte revela.",
            "Interromper o entrevistado a cada dez segundos para corrigi-lo gramaticalmente.",
            "Fingir interesse pela conversa enquanto digita mensagens em redes sociais.",
            "Recusar anotações no caderno para não cansar as mãos durante a sessão."
        ],
        "A escuta ativa permite ao repórter escapar da rigidez do roteiro, aproveitando ganchos inesperados que a fonte traz à tona."
    ),
    # Q07 (C)
    (
        "Na publicação escrita da entrevista, como os turnos de fala costumam ser identificados?",
        [
            "Por notas de rodapé numeradas em ordem decrescente de tamanho.",
            "Pelo uso exclusivo de imagens fotográficas sem nenhum texto verbal.",
            "Por nomes em negrito ou iniciais que identificam quem pergunta e quem responde.",
            "Por versos poéticos rimados no final de cada uma das frases.",
            "Pela exclusão de todos os sinais de pontuação das respostas."
        ],
        "A alternância de vozes é demarcada visualmente por negrito (ex: 'Educamob:' e 'Especialista:') para orientar a leitura."
    ),
    # Q08 (D)
    (
        "O que são 'marcas de oralidade' em uma conversa gravada?",
        [
            "Palavras impressas com fontes caligráficas antigas em papel de jornal.",
            "Assinaturas manuais dos repórteres registradas no final da página.",
            "Erros tipográficos cometidos pela impressora rotativa da gráfica.",
            "Hesitações, repetições espontâneas, pausas e gírias típicas da fala cotidiana.",
            "Citações extraídas de dicionários enciclopédicos da língua portuguesa."
        ],
        "Marcas de oralidade (como 'né', 'tipo assim', 'é...', repetições e pausas) são fenômenos naturais da fala humana espontânea."
    ),
    # Q09 (E)
    (
        "O que é a 'degravação' no processo de produção de uma entrevista jornalística?",
        [
            "A quebra física da fita cassete ou do cartão de memória do gravador.",
            "A exclusão de fotografias da matéria por falta de espaço gráfico na folha.",
            "A gravação clandestina de conversas particulares sem autorização legal.",
            "A impressão imediata do texto sem qualquer revisão ortográfica ou estilística.",
            "A transcrição do áudio gravado para o formato de texto escrito no computador."
        ],
        "Degravar é passar para o papel o registro sonoro da entrevista, servindo como base bruta para a edição."
    ),
    # Q10 (A)
    (
        "Ao transpor a fala para o texto escrito (retextualização), qual é a tarefa do jornalista ético?",
        [
            "Eliminar ruídos e repetições sem distorcer o sentido pretendido pelo entrevistado.",
            "Substituir todas as respostas do entrevistado pelas opiniões do partido político.",
            "Inventar frases sofisticadas e colocá-las na boca da personagem para parecer culta.",
            "Cortar todas as críticas que a fonte fez aos órgãos públicos da cidade.",
            "Excluir o nome do entrevistado e assumir a autoria de todas as ideias da matéria."
        ],
        "A edição justa limpa cacoetes da fala para dar fluidez à leitura escrita, mantendo fidelidade absoluta ao pensamento da fonte."
    ),
    # Q11 (C)
    (
        "Numa publicação jornalística impressa, a presença de '(risos)' ou '(pausa)' entre parênteses cumpre a função de:",
        [
            "Corrigir um erro gramatical que o entrevistado cometeu na resposta.",
            "Indicar que a entrevista foi cancelada e os interlocutores deixaram a sala.",
            "Registrar reações corporais, ambiente e tom emocional da conversa (rubrica cênica).",
            "Sinalizar que a resposta foi censurada pela direção do veículo de imprensa.",
            "Orientar os leitores a lerem o parágrafo seguinte com voz cantada e suave."
        ],
        "As rubricas cênicas trazem para a página a atmosfera viva do encontro presencial, revelando humor, comoção ou hesitação."
    ),
    # Q12 (D)
    (
        "Qual é o objetivo principal de uma 'entrevista de perfil'?",
        [
            "Testar a velocidade com que o entrevistado consegue responder perguntas difíceis.",
            "Vender planos de previdência privada para a família da personagem ouvida.",
            "Calcular o número de seguidores nas redes sociais da pessoa entrevistada.",
            "Mergulhar na biografia, na personalidade e nas motivações humanas de uma figura pública.",
            "Obrigar a personagem a assinar contratos de exclusividade com a editora do jornal."
        ],
        "A entrevista de perfil investiga a trajetória existencial, hábitos, dilemas e visões de mundo da pessoa homenageada."
    ),
    # Q13 (E)
    (
        "Como se define a dinâmica de uma 'coletiva de imprensa' em termos de participantes e objetivos?",
        [
            "Uma conversa privada entre dois amigos em um restaurante do centro histórico.",
            "Um recital de poesias barrocas realizado em uma praça pública da capital.",
            "Uma reunião de condomínio para debater o valor das taxas de limpeza predial.",
            "Uma aula expositiva em que os alunos apenas ouvem sem fazer nenhuma pergunta.",
            "Um evento em que uma autoridade responde simultaneamente a repórteres de múltiplos veículos."
        ],
        "Na coletiva, um porta-voz ou personalidade atende jornalistas de diversos meios ao mesmo tempo sobre fato de interesse público."
    ),
    # Q14 (A)
    (
        "Identifique a frase que exemplifica uma pergunta aberta formulada em tom investigativo:",
        [
            "De que maneira as novas tecnologias modificaram a rotina de trabalho em sua fábrica?",
            "Você é o proprietário desta fábrica desde o ano de 2015?",
            "A fábrica encerra o expediente às dezoito horas em dias úteis?",
            "O senhor concorda que trabalhar cansa o corpo físico das pessoas?",
            "Esta empresa utiliza água tratada no processo de resfriamento das caldeiras?"
        ],
        "Perguntas que iniciam por 'De que maneira...', 'Como...' ou 'Por que razão...' abrem espaço para reflexões detalhadas."
    ),
    # Q15 (B)
    (
        "Por que as perguntas de uma entrevista bem planejada não devem induzir a resposta do entrevistado?",
        [
            "Porque os entrevistados não gostam de responder perguntas curtas em revistas.",
            "Porque perguntas indutivas comprometem a imparcialidade e a honestidade da apuração.",
            "Porque as leis eleitorais proíbem perguntas que contenham adjetivos qualificativos.",
            "Porque o jornalista deve concordar sempre com tudo o que a fonte declarar à mesa.",
            "Porque os leitores preferem entrevistas em que o repórter fique em silêncio absoluto."
        ],
        "Perguntas tendenciosas (ex: 'O senhor não concorda que seu adversário errou?') violam a ética da escuta isenta."
    ),
    # Q16 (D)
    (
        "No jargão da reportagem, o que significa a expressão 'em off' (ou off the record)?",
        [
            "Que a gravação deve ser tocada na rádio comunitária em volume ensurdecedor.",
            "Que o entrevistado autorizou a publicação de sua foto em outdoors da cidade.",
            "Que a conversa ocorreu em um local desprovido de iluminação pública ou lâmpadas.",
            "Que a informação foi passada para orientar a apuração, mas a fonte não pode ser citada.",
            "Que o jornalista foi demitido e o texto não sairá em nenhuma edição futura."
        ],
        "O 'off' é um pacto de confiança: o repórter usa o dado como pista investigativa, mas guarda sigilo estrito sobre a identidade da fonte."
    ),
    # Q17 (E)
    (
        "Qual sinal de pontuação é indispensável no título de uma entrevista quando se destaca uma frase textual do entrevistado?",
        [
            "Ponto e vírgula.",
            "Dois-pontos seguidos de ponto de exclamação.",
            "Travessão duplo de oração intercalada.",
            "Reticências continuadas no início do texto.",
            "Aspas delimitando a declaração marcante da fonte."
        ],
        "No título, declarações literais vêm entre aspas para atribuir a autoria clara e imediata das palavras à personagem."
    ),
    # Q18 (A)
    (
        "Quando o entrevistado é uma pessoa idosa de comunidade tradicional, manter algumas palavras regionais serve para:",
        [
            "Valorizar a identidade cultural e a riqueza da linguagem oral daquela comunidade.",
            "Zombar da escolaridade da pessoa perante os leitores dos grandes centros urbanos.",
            "Provar que as pessoas do campo não sabem aplicar as regras ortográficas da língua.",
            "Facilitar a tradução da entrevista para outros idiomas no mercado europeu.",
            "Cumprir uma penalidade imposta pelos órgãos de patrimônio histórico nacional."
        ],
        "A preservação de traços linguísticos regionais legítimos humaniza o texto e celebra a diversidade sociocultural do país."
    ),
    # Q19 (B)
    (
        "O que o repórter deve fazer quando um entrevistado foge da pergunta com respostas vagas ou evasivas?",
        [
            "Encerrar a entrevista imediatamente e ir embora sem se despedir da pessoa.",
            "Reformular a pergunta com educação e firmeza, insistindo no ponto central não respondido.",
            "Inventar uma resposta polêmica e publicá-la no jornal como se fosse da fonte.",
            "Chamar policiais para obrigar a autoridade a responder sob ameaça de prisão.",
            "Concordar com a evasiva e mudar de assunto para não causar desconforto à autoridade."
        ],
        "A réplica educada e firme ('Compreendo sua colocação, mas sobre a denúncia de desvios, o que o senhor tem a dizer?') é dever do jornalista."
    ),
    # Q20 (C)
    (
        "Por que uma boa entrevista requer que o repórter tenha lido previamente as obras do escritor entrevistado?",
        [
            "Para poder revender os livros usados em sebos e feiras comunitárias da cidade.",
            "Para recitar os poemas de cor e demonstrar que tem memória prodigiosa aos ouvintes.",
            "Para fazer perguntas inteligentes e originais que vão além do óbvio e do superficial.",
            "Para exigir que o escritor mude o final de suas histórias de acordo com seu gosto pessoal.",
            "Para substituir as respostas do autor pelas resenhas de críticos literários estrangeiros."
        ],
        "A leitura prévia demonstra respeito profissional, evita perguntas tolas e permite mergulhar nas minúcias do processo criativo."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Considere o áudio bruto: 'Eu... tipo... não queria aquilo, entende? Foi sem querer, né?'. Na edição jornalística culta, a frase torna-se:",
        [
            "'Eu tipo entende que não queria aquilo né'.",
            "'Aquilo foi sem querer tipo assim que eu não queria'.",
            "'O entrevistado disse que tipo assim entende né'.",
            "'Eu não queria que tipo de coisa entende sem querer'.",
            "'Eu não queria aquilo; foi sem querer'."
        ],
        "A edição remove os cacoetes de oralidade ('tipo', 'entende?', 'né?') mantendo o núcleo semântico límpido e objetivo."
    ),
    # Q22 (A)
    (
        "Em que situação a manutenção da marca de oralidade é recomendada na publicação de uma entrevista?",
        [
            "Quando a expressão regional ou o giro linguístico é parte inseparável da identidade expressiva da fonte.",
            "Quando o objetivo do repórter é envergonhar a personagem diante do público acadêmico.",
            "Quando a gráfica do jornal não possui letras maiúsculas suficientes no teclado.",
            "Quando o texto for destinado exclusivamente a crianças em fase de alfabetização inicial.",
            "Quando a entrevista tiver menos de dez linhas impressas no encarte de domingo."
        ],
        "Expressões típicas carregadas de afeto ou sabedoria regional enriquecem o texto quando mantidas com respeito antropológico."
    ),
    # Q23 (B)
    (
        "Observe o trecho: '— Você se arrepende? — (Silêncio longo de dez segundos. Os olhos marejam.) — Sim, todos os dias'. A rubrica cênica:",
        [
            "Mostra que o entrevistador desligou o microfone durante a conversa presencial.",
            "Intensifica o drama humano e a verdade emocional do momento, revelando o peso da culpa.",
            "Representa uma falha técnica do computador que travou no meio da resposta.",
            "Comprova que o entrevistado esqueceu as palavras da língua portuguesa por um instante.",
            "Obriga o leitor a ficar dez segundos sem respirar durante a leitura do parágrafo."
        ],
        "O silêncio prolongado e os olhos marejados dizem mais do que palavras; registrar a reação física confere verdade humana à cena."
    ),
    # Q24 (C)
    (
        "Qual é a diferença entre uma entrevista temática e uma entrevista de perfil em termos de foco discursivo?",
        [
            "A temática foca nas fofocas familiares e a de perfil nas teorias científicas abstratas.",
            "A temática é sempre gravada em vídeo e a de perfil exclusivamente transmitida pelo rádio.",
            "A temática centra-se em um assunto ou problema social; a de perfil foca na trajetória da pessoa.",
            "A temática só aceita perguntas fechadas e a de perfil apenas perguntas com rimas poéticas.",
            "Não existe nenhuma distinção metodológica entre os dois modelos de apuração jornalística."
        ],
        "Na temática, o especialista é ouvido como ponte para entender um assunto; no perfil, a própria vida da personagem é o tema central."
    ),
    # Q25 (D)
    (
        "Por que o jornalista não deve transformar a entrevista em um interrogatório policial agressivo?",
        [
            "Porque os entrevistados podem chamar advogados para responder todas as questões.",
            "Porque jornais impressos proíbem o uso de termos jurídicos em matérias de entretenimento.",
            "Porque o objetivo do repórter é sempre fazer com que o entrevistado saia da sala chorando.",
            "Porque a agressividade gera bloqueio e desconfiança, fechando o canal do diálogo e da revelação sincera.",
            "Porque as câmeras fotográficas não funcionam quando há discussões acaloradas na sala."
        ],
        "A agressividade destrói a empatia; a firmeza serena e a civilidade são as verdadeiras ferramentas para extrair a verdade."
    ),
    # Q26 (A)
    (
        "Em uma entrevista publicada, o uso de aspas na manchete ('Não aceito retrocessos nos direitos civis') cumpre o papel de:",
        [
            "Identificar de imediato que a declaração contundente pertence ao entrevistado e não à opinião do jornal.",
            "Sinalizar que a palavra retrocessos é um vocábulo de grafia duvidosa na língua portuguesa.",
            "Indicar que a declaração foi dita em tom de deboche irônico pelo repórter da matéria.",
            "Avisar aos leitores que a frase foi traduzida de uma língua estrangeira de sinais.",
            "Omitir o nome da autoridade política que concedeu o depoimento exclusivo à redação."
        ],
        "As aspas na manchete conferem peso institucional à declaração, destacando a voz literal do entrevistado com responsabilidade."
    ),
    # Q27 (C)
    (
        "Observe: 'P: O que motivou sua pesquisa? R: A perda precoce de minha mãe por falta de diagnóstico'. Essa alternância textual expressa:",
        [
            "Um poema em versos livres estruturado em duas estrofes de tamanho assimétrico.",
            "Uma ata formal de assembleia de acionistas com registro de votos individuais.",
            "A estrutura canônica de pergunta e resposta que reproduz o dinamismo do diálogo original.",
            "Uma mensagem cifrada destinada exclusivamente aos alunos de cursos de pós-graduação.",
            "Uma oração subordinada adjetiva restritiva sem conectivo de subordinação."
        ],
        "A marcação P: e R: (ou nomes dos interlocutores) é o padrão gráfico mais claro para transpor a alternância conversacional."
    ),
    # Q28 (E)
    (
        "Qual é o risco ético de publicar trechos da fala de um entrevistado fora de contexto (cortes sensacionalistas)?",
        [
            "Diminuir o número de compartilhamentos da notícia em canais de redes sociais.",
            "Fazer com que a entrevista seja lida em menos de três minutos pelos estudantes.",
            "Aumentar o custo de papel utilizado pelas gráficas de jornais comunitários.",
            "Obrigar o jornalista a pedir desculpas em público aos leitores de poesia moderna.",
            "Distorcer o verdadeiro pensamento da fonte, gerando escândalos artificiais e desinformação."
        ],
        "Descontextualizar respostas para produzir cliques fáceis (*clickbait*) é grave violação ética que destrói reputações inocentes."
    ),
    # Q29 (B)
    (
        "Em 'A cientista explicou que o projeto levou cinco anos para ser homologado', temos um exemplo de:",
        [
            "Discurso direto marcado por dois-pontos e abertura de aspas duplas.",
            "Discurso indireto em que o repórter parafraseia a explicação da cientista.",
            "Catáfora misteriosa que oculta a área científica da pesquisa acadêmica.",
            "Onomatopeia que expressa o barulho dos tubos de ensaio no laboratório.",
            "Monólogo dramático teatral em que a cientista fala sozinha com o espelho."
        ],
        "No discurso indireto, o jornalista integra a declaração da fonte à sua própria oração por meio do conectivo integrante ('que...')."
    ),
    # Q30 (D)
    (
        "Por que uma boa entrevista deve mesclar perguntas sobre a trajetória do entrevistado com perguntas sobre dilemas do presente?",
        [
            "Para fazer com que a conversa dure mais de oito horas consecutivas de gravação.",
            "Porque as academias de letras exigem a presença de verbos no tempo pretérito mais-que-perfeito.",
            "Para impedir que o entrevistado beba água durante o intervalo da sessão de fotos.",
            "Para construir profundidade histórica sem perder a conexão imediata com os debates atuais.",
            "Para transformar o jornalismo em um álbum de memórias nostálgicas sem interesse cívico."
        ],
        "O equilíbrio entre memória biográfica e relevância contemporânea confere densidade e atratividade à matéria."
    ),
    # Q31 (B)
    (
        "Ao transcrever uma entrevista de áudio, como o repórter deve lidar com gagueiras acidentais causadas pelo nervosismo da fonte?",
        [
            "Transcrever cada gagueira com precisão milimétrica para constranger a pessoa.",
            "Suprimir as gagueiras acidentais com sensibilidade, preservando a dignidade da fonte e a clareza da fala.",
            "Cancelar a entrevista por considerar que pessoas nervosas não merecem ser ouvidas.",
            "Colocar notas de rodapé irônicas zombando da timidez do profissional entrevistado.",
            "Substituir o áudio da pessoa por uma trilha sonora de marchinhas de carnaval."
        ],
        "Gagueiras passageiras são ruídos involuntários que não agregam sentido; eliminá-las na edição é dever de respeito humano."
    ),
    # Q32 (D)
    (
        "Num diálogo publicado sobre desigualdade, a líder comunitária afirma: 'Aqui, nós sobrevivemos da solidariedade mútua'. A frase revela:",
        [
            "Que a comunidade possui investimentos bilionários em bancos internacionais privados.",
            "Uma reclamação contra os vizinhos que não compartilham ferramentas de jardinagem.",
            "Que a líder comunitária desconhece a realidade social das famílias que habitam a favela.",
            "Um depoimento pungente que traduz a força das redes comunitárias de apoio frente à ausência do Estado.",
            "Um conselho financeiro destinado aos grandes empresários do mercado imobiliário."
        ],
        "A fala direta da líder expõe com crueza e dignidade a teia de amparo mútuo criada pela população periférica para sobreviver."
    ),
    # Q33 (A)
    (
        "Qual é a utilidade de submeter a entrevista à leitura da fonte antes da publicação (quando acordado previamente)?",
        [
            "Checar a exatidão técnica de dados, nomes e conceitos complexos que possam ter sido mal compreendidos.",
            "Permitir que o entrevistado mude de ideia e censure perguntas incômodas sobre suas fraudes.",
            "Obrigar o entrevistado a reescrever todas as respostas utilizando poemas parnasianos rimados.",
            "Fazer com que a matéria seja publicada somente após o término do mandato da autoridade.",
            "Dividir os lucros das assinaturas do jornal entre o repórter e a pessoa ouvida."
        ],
        "A checagem de conceitos técnicos com especialistas assegura precisão informativa, sem conceder censura prévia à fonte."
    ),
    # Q34 (C)
    (
        "Em 'O historiador ponderou: Não podemos julgar o século dezesseis com os olhos de hoje', o verbo 'ponderou' expressa:",
        [
            "Agressividade e deboche contra os professores de história do Ensino Fundamental.",
            "Dúvida profunda e insegurança acadêmica sobre os acontecimentos do passado.",
            "Equilíbrio reflexivo, cautela metodológica e convite ao bom senso histórico.",
            "Ordem judicial de censura aos livros didáticos adotados pelas redes públicas.",
            "Tristeza inconsolável diante da passagem irreversível dos séculos no calendário."
        ],
        "'Ponderar' denota prudência, equilíbrio e reflexão madura, qualificando a fala da fonte com valor de sobriedade intelectual."
    ),
    # Q35 (E)
    (
        "Por que as fotos que acompanham uma entrevista de perfil buscam capturar o entrevistado em seu ambiente de trabalho ou lar?",
        [
            "Porque os estúdios fotográficos profissionais cobram preços inacessíveis para jornais.",
            "Para provar que os jornalistas têm autorização judicial para entrar em residências privadas.",
            "Porque é proibido fotografar personalidades públicas em frente a fundos brancos neutros.",
            "Para economizar energia elétrica aproveitando exclusivamente a iluminação solar matinal.",
            "Porque o cenário (livros, instrumentos, bancadas) complementa visualmente a identidade da personagem."
        ],
        "O ambiente revela hábitos, gostos e a intimidade da personagem, dialogando com o texto e enriquecendo a leitura."
    ),
    # Q36 (C)
    (
        "Considere: Um jovem atleta de 15 anos é entrevistado sobre sua rotina. O tom da linguagem do repórter deve:",
        [
            "Adotar termos em latim jurídico para demonstrar autoridade severa perante o adolescente.",
            "Tratar o jovem como uma criança de berçário que não compreende regras de convivência.",
            "Ser respeitoso, empático, acessível e adequado à faixa etária, valorizando suas aspirações.",
            "Obrigar o atleta a responder questões sobre política partidária e economia internacional.",
            "Fazer piadas constrangedoras sobre a vida amorosa do rapaz para gerar gargalhadas no leitor."
        ],
        "A adequação da abordagem à faixa etária e ao universo do entrevistado constrói empatia e extrai depoimentos sinceros."
    ),
    # Q37 (E)
    (
        "Em 'A ativista olhou para a janela e, com a voz embargada, respondeu à pergunta', a oração intercalada cumpre o papel de:",
        [
            "Corrigir uma falha de concordância nominal cometida pela personagem.",
            "Anunciar uma catáfora de mistério que só será esclarecida no próximo mês.",
            "Substituir o tema ambiental por uma conversa médica sobre problemas de garganta.",
            "Excluir os leitores que não gostam de relatos com teor dramático ou poético.",
            "Registrar a dimensão afetiva e corporal do momento, enriquecendo o retrato humano da entrevistada."
        ],
        "A descrição da pausa e da emoção visualiza o instante íntimo da resposta, aproximando o leitor da sensibilidade da fonte."
    ),
    # Q38 (B)
    (
        "O que o repórter deve evitar quando o entrevistado é uma pessoa que pensa de modo radicalmente diferente dele?",
        [
            "Ouvir com atenção as respostas e registrar os argumentos com honestidade intelectual.",
            "Deixar que seus próprios preconceitos e antipatias contaminem as perguntas ou distorçam as respostas.",
            "Formular perguntas difíceis e educadas que confrontem as incoerências da fonte.",
            "Anotar as falas no caderno de campo para checagem posterior de veracidade factual.",
            "Publicar a foto da pessoa com créditos adequados e legenda contextualizadora."
        ],
        "A honestidade intelectual exige que o repórter não sabote a fala da fonte, garantindo a lisura do registro mesmo na divergência."
    ),
    # Q39 (D)
    (
        "Em gravações audiovisuais para canais digitais, o que diferencia a versão em vídeo da versão transposta para texto?",
        [
            "O vídeo não possui som audível e o texto escrito não possui letras do alfabeto.",
            "O vídeo é exclusivo para pessoas com deficiência auditiva e o texto para cegos.",
            "O texto escrito é sempre mais longo do que duas horas de exibição audiovisual.",
            "O vídeo capta entonação, gestos e pausas em tempo real; o texto exige edição coesiva para manter a fluidez.",
            "Não existe nenhuma diferença entre linguagens audiovisuais e linguagens impressas."
        ],
        "Cada suporte tem sua gramática: o vídeo exibe a espontaneidade corporal; o texto demanda retextualização para garantir clareza sintática."
    ),
    # Q40 (A)
    (
        "Ao finalizar a entrevista, o agradecimento do jornalista cumpre qual princípio deontológico?",
        [
            "Reconhecer a generosidade da fonte em ceder seu tempo e conhecimento ao debate público.",
            "Obrigar o entrevistado a pagar pelos custos de transporte da equipe de reportagem.",
            "Assinar um termo de compromisso para que a personagem nunca mais fale com outros jornais.",
            "Pedir desculpas por ter feito perguntas sobre a atuação pública da autoridade.",
            "Transformar a entrevista em um comunicado institucional assinado por ambos."
        ],
        "O encerramento cortês reafirma a relação de respeito ético e gratidão cívica pelo diálogo partilhado em prol da coletividade."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: 'P: O senhor desviou as verbas da merenda? R: Nós sempre priorizamos a educação dos jovens'. Como avaliar essa interação?",
        [
            "A resposta foi precisa, transparente e respondeu plenamente à acusação formulada pelo jornalista.",
            "O jornalista deveria ter aceitado a declaração como prova de honestidade e encerrado o assunto.",
            "A pergunta foi considerada ilegal pelas normas constitucionais de proteção às autoridades públicas.",
            "O entrevistado utilizou uma manobra evasiva clássica, exigindo réplica firme do repórter para cobrar a resposta real.",
            "A interação comprova que a merenda escolar nunca faltou nas instituições de ensino do município."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A pergunta do repórter é direta, incisiva e factual ('desviou as verbas?'). O entrevistado responde com uma generalidade positiva desconectada ('priorizamos a educação').\n>\n"
            "> - **Etapa 2:** O desvio da resposta evidencia fuga retórica deliberada; o papel ético do jornalista não é conformar-se, mas insistir na réplica respeitosa para esclarecer o fato concreto."
        )
    ),
    # Q42 (A)
    (
        "Considere: Na retextualização, o repórter troca 'A gente foi lá e viu tudo podre' por 'Visitamos o local e constatamos a degradação'. Essa mudança:",
        [
            "Adequa a declaração da autoridade ao registro formal culto sem alterar o conteúdo essencial da denúncia.",
            "Comete calúnia grave por utilizar palavras que a autoridade não pronunciou no dia da vistoria.",
            "Deveria ter sido rejeitada, pois a norma-padrão proíbe o uso do verbo constatar em reportagens.",
            "Mostra que o jornalista tentou esconder a podridão dos alimentos para proteger os gestores.",
            "Invalida a entrevista perante os tribunais de justiça por adulteração de documentos públicos."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Na passagem da fala oral espontânea para a escrita em registro formal culto, é legítimo polir expressões coloquiais excessivas ('a gente foi lá e viu').\n>\n"
            "> - **Etapa 2:** Desde que o núcleo fático permaneça rigorosamente preservado (a vistoria in loco e a presença de degradação), a adequação estilística atende às convenções do gênero."
        )
    ),
    # Q43 (C)
    (
        "Observe: Em uma entrevista, o cientista afirma 'Nossos ensaios clínicos demonstraram 95% de eficácia', e o repórter titula 'Vacina cura todas as doenças'. O título é:",
        [
            "Um exemplo de síntese brilhante que valoriza a ciência nacional perante o público internacional.",
            "Uma figura de linguagem lírica que deve ser celebrada por inspirar esperança e otimismo social.",
            "Uma distorção sensacionalista perigosa que desrespeita os dados rigorosos informados pelo especialista.",
            "Um procedimento padrão recomendado pelos manuais de redação de grandes agências de notícias.",
            "Uma demonstração de que a ciência contemporânea já não necessita de laboratórios de controle."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A declaração do cientista ancora-se em dados precisos e limitados ('95% de eficácia em ensaios').\n>\n"
            "> - **Etapa 2:** O título generaliza e exagera de forma irresponsável ('cura todas as doenças'), gerando desinformação, expectativas falsas e quebrando a ética jornalística mais elementar."
        )
    ),
    # Q44 (E)
    (
        "Em uma entrevista com uma sobrevivente de guerra, o repórter registra: 'Ela olha a foto do filho, engole o choro e prossegue'. Esse recurso semiótico:",
        [
            "Mostra que o jornalista não sabe fazer perguntas sobre estratégias geopolíticas de conflito armado.",
            "Viola a privacidade da mãe e deveria ser compulsoriamente apagado antes da diagramação final.",
            "Serve apenas para aumentar o tamanho do texto e justificar a cobrança de anúncios mais caros.",
            "Comprova que a mãe esqueceu o nome do filho durante a conversa gravada na redação do jornal.",
            "Atua como registro testemunhal comovente, materializando a dor da perda no corpo da personagem para além da fala."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A linguagem não se resume aos vocábulos falados; gestos, olhares e contenção emocional constituem rica linguagem não verbal expressiva.\n>\n"
            "> - **Etapa 2:** Ao incluir a rubrica descritiva do choro contido diante da fotografia, o texto atinge densidade humana insubstituível, revelando a tragédia da guerra na intimidade de uma mãe."
        )
    ),
    # Q45 (B)
    (
        "Analise: 'P: Por que a vacinação estagnou? R: As redes sociais foram inundadas por mentiras criminosas'. A resposta do médico identifica:",
        [
            "Que a culpa pela falta de vacinas é exclusivamente dos fabricantes que aumentaram os preços.",
            "O impacto destrutivo da desinformação organizada na saúde coletiva e na confiança comunitária.",
            "Que os postos de saúde da família não possuem computadores conectados à internet rápida.",
            "A recomendação de fechar todas as clínicas pediátricas do país durante os meses de inverno.",
            "Uma falha na fiscalização sanitária das fronteiras marítimas que permitiu a entrada de vírus."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A pergunta problematiza um fenômeno epidemiológico preocupante (queda na cobertura vacinal).\n>\n"
            "> - **Etapa 2:** A resposta da autoridade aponta com clareza o agente causador: a proliferação sistemática de boatos falsos nas redes, que sabota a adesão popular às campanhas de imunização."
        )
    ),
    # Q46 (E)
    (
        "Considere: Em uma entrevista coletiva, cinco repórteres fazem perguntas sobre corrupção e o ministro responde apenas sobre futebol. A cena reflete:",
        [
            "O amor profundo e admirável que todas as autoridades brasileiras dedicam aos esportes de bola.",
            "A incompetência dos jornalistas que deveriam ter preparado questões sobre regras de arbitragem esportiva.",
            "Que o ministério da fazenda foi transformado em um centro de treinamento de atletas olímpicos.",
            "Uma penalidade imposta pela FIFA que proíbe governantes de conversarem sobre economia em anos de Copa.",
            "Uma estratégia deliberada de diversionismo para fugir da prestação de contas de temas espinhosos de interesse público."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A pauta de interesse público trazida pelos múltiplos repórteres concentra-se na apuração de desvios orçamentários graves.\n>\n"
            "> - **Etapa 2:** A insistência do governante em falar sobre temas amenos e recreativos configura a manobra retórica de diversionismo, buscando esvaziar a pressão da imprensa crítica."
        )
    ),
    # Q47 (B)
    (
        "Observe: Ao entrevistar um jovem cientista indígena, o repórter pergunta sobre sua tese em física e também sobre seus saberes ancestrais. O recurso:",
        [
            "Confunde o leitor ao misturar crenças populares sem valor com teorias acadêmicas consolidadas.",
            "Descontrói estereótipos preconceituosos, mostrando que saberes tradicionais e excelência científica moderna coexistem.",
            "Comprova que os povos originários não possuem capacidade de atuar em laboratórios universitários.",
            "Viola o rigor metodológico da física quântica ao introduzir relatos de anciãos de aldeias remotas.",
            "Obriga o estudante indígena a escolher entre sua herança cultural e a carreira de pesquisador acadêmico."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O enquadramento da entrevista recusa a oposição simplista que opõe identidade indígena a erudição acadêmica contemporânea.\n>\n"
            "> - **Etapa 2:** Ao valorizar tanto a titulação em ciências exatas quanto a cosmovisão ancestral, a matéria emancipa a personagem e enriquece o olhar do leitor contra preconceitos históricos."
        )
    ),
    # Q48 (D)
    (
        "Em 'O escritor admitiu: Meus primeiros livros eram imaturos e cheios de clichês', o emprego do verbo 'admitiu' denota:",
        [
            "Orgulho desmedido pela conquista de prêmios literários no início de sua juventude.",
            "Tentativa de enganar a crítica para que comprem suas edições antigas em livrarias virtuais.",
            "Inveja de outros autores contemporâneos que publicaram obras consagradas na mesma época.",
            "Reconhecimento sincero e autocrítico de limitações passadas, conferindo humildade e autenticidade ao depoimento.",
            "Uma determinação judicial que obriga escritores a pedirem desculpas por suas obras de juventude."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O verbo 'admitir' introduz o ato de conceder a existência de um defeito ou vulnerabilidade própria perante o interlocutor.\n>\n"
            "> - **Etapa 2:** Longe de diminuir o autor, essa autocrítica corajosa revela maturidade intelectual e aproxima o escritor do leitor por meio da honestidade afetiva."
        )
    ),
    # Q49 (A)
    (
        "Considere: Um jornalista entrevista o líder comunitário que denunciou o tráfico e, na matéria, publica o endereço de sua residência. Essa falha é:",
        [
            "Uma quebra gravíssima da ética jornalística que expõe a fonte a risco iminente de morte e violência extrema.",
            "Um procedimento padrão exemplar para que os leitores possam enviar cartas de parabéns ao líder.",
            "Uma obrigação constitucional imposta aos jornais diários para comprovar a existência real dos cidadãos.",
            "Uma demonstração de carinho e respeito pela comunidade que merece ser visitada por turistas estrangeiros.",
            "Um erro tipográfico sem maiores consequências que pode ser ignorado na próxima edição dominical."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A segurança física e a integridade de testemunhas e denunciantes em territórios conflagrados é o bem maior tutelado pela deontologia jornalística.\n>\n"
            "> - **Etapa 2:** Revelar dados pessoais de localização de alguém sob ameaça configura imprudência criminosa inaceitável, violando todos os princípios da profissão."
        )
    ),
    # Q50 (C)
    (
        "Analise: 'P: Qual foi o maior obstáculo? R: A falta de investimento. Os laboratórios não tinham nem microscópios adequados'. Como a resposta opera?",
        [
            "O entrevistado utilizou metáforas poéticas abstratas sem conexão com as dificuldades reais da ciência.",
            "A resposta desvia do assunto central da pesquisa para elogiar a gestão dos ministérios da educação.",
            "O entrevistado articula uma causa geral ('falta de investimento') e a comprova com um fato material concreto ('sem microscópios').",
            "O repórter cometeu erro de concordância verbal ao aceitar que laboratórios não possuíssem ferramentas.",
            "Trata-se de uma resposta ficcional extraída de um roteiro de cinema policial sem rigor investigativo."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O cientista introduz o cenário amplo de escassez orçamentária orçamentária para a ciência nacional.\n>\n"
            "> - **Etapa 2:** Logo em seguida, ele ancora a abstração em uma imagem tangível e dramática da rotina laboratorial (ausência de microscópios básicos), convencendo pela força do exemplo."
        )
    ),
    # Q51 (A)
    (
        "Em uma entrevista sobre saúde mental na adolescência, a psicóloga recomenda: 'Precisamos validar as dores dos jovens sem julgá-las como drama fútil'. A fala adverte para:",
        [
            "A urgência de acolher o sofrimento psicológico dos jovens com empatia, escuta qualificada e seriedade médica.",
            "A necessidade de proibir que os estudantes conversem sobre sentimentos dentro das salas de aula.",
            "A obrigatoriedade de internar todos os jovens tristes em hospitais psiquiátricos de segurança máxima.",
            "Uma crítica contra os pais que compram livros de psicologia infantil para ler nos finais de semana.",
            "A sugestão de ignorar as crises de ansiedade juvenil por se tratarem de modismos passageiros de internet."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O núcleo da mensagem centra-se no verbo técnico 'validar' em oposição à prática comum de desqualificar o sofrimento como 'mimimi' ou drama.\n>\n"
            "> - **Etapa 2:** A especialista convoca a sociedade a desconstruir preconceitos e oferecer acolhimento profissional solidário à vulnerabilidade emocional das novas gerações."
        )
    ),
    # Q52 (B)
    (
        "Considere: Na entrevista de um músico popular, o repórter escreve na abertura: 'Ele chega arrastando os chinelos de dedo e traz no olhar a calma de quem venceu tempestades'. Essa introdução:",
        [
            "Zomba das condições financeiras do artista por não utilizar sapatos de couro importados.",
            "Utiliza recursos do jornalismo literário para desenhar um retrato sensorial e humano da personagem antes das perguntas.",
            "Comprova que o músico estava atrasado para o ensaio e não teve tempo de se arrumar adequadamente.",
            "Viola as normas da ABNT sobre textos científicos ao incluir impressões de vestuário na folha de rosto.",
            "Elimina a necessidade de incluir a transcrição das perguntas e respostas nas páginas seguintes."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A descrição visual e expressiva (chinelos de dedo, olhar calmo) mobiliza técnicas de caracterização poética típicas da crônica e do perfil literário.\n>\n"
            "> - **Etapa 2:** Esse enquadramento imersivo envolve o leitor no clima do encontro presencial, apresentando a personagem em sua desarmada autenticidade cotidiana."
        )
    ),
    # Q53 (D)
    (
        "Observe: 'P: O senhor aceitaria concorrer a novo mandato? R: Meu foco hoje é concluir as obras da creche'. Qual é a intenção da resposta?",
        [
            "Declarar solenemente e com todas as letras que já registrou sua candidatura no tribunal eleitoral.",
            "Pedir desculpas aos pais das crianças que aguardam por vagas na educação infantil do bairro.",
            "Explicar aos engenheiros como se calcula a resistência de lajes de concreto em prédios públicos.",
            "Esquivar-se do tema eleitoral futuro, refugiando-se em uma obrigação administrativa nobre do presente.",
            "Comprovar que a política partidária é o tema mais relevante e urgente da sociedade moderna."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A pergunta inquiriu sobre planos políticos no horizonte futuro ('aceitaria concorrer?').\n>\n"
            "> - **Etapa 2:** O político adota uma clássica saída tática de evasão elegante: desloca o foco da ambição pessoal futura para o dever de serviço imediato à comunidade ('concluir a creche')."
        )
    ),
    # Q54 (C)
    (
        "Em uma entrevista sobre alimentação saudável, a nutricionista afirma: 'Comida de verdade não tem rótulo com cinquenta ingredientes químicos'. Essa síntese busca:",
        [
            "Obrigar as pessoas a deixarem de comer vegetais e grãos produzidos pela agricultura familiar.",
            "Explicar que todas as substâncias químicas da tabela periódica são indispensáveis à longevidade.",
            "Contrapor alimentos naturais in natura aos produtos ultraprocessados artificiais por meio de uma frase marcante.",
            "Criticar os agricultores que utilizam adubos orgânicos na plantação de verduras e legumes frescos.",
            "Proibir o funcionamento de supermercados e quitandas em cidades com mais de cem mil habitantes."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A entrevistada utiliza uma fórmula condensada e aforística de alto impacto comunicativo ('comida de verdade não tem rótulo extenso').\n>\n"
            "> - **Etapa 2:** A oposição entre o alimento vivo e o pacote ultraprocessado educa o leitor com clareza pedagógica, facilitando a tomada de decisões nutricionais no dia a dia."
        )
    ),
    # Q55 (E)
    (
        "Considere: 'P: Como você avalia a leitura no Brasil? R: O brasileiro lê pouco porque os livros são caros e as bibliotecas públicas escassas'. A resposta articula:",
        [
            "Uma ofensa preconceituosa contra a inteligência inata de toda a população brasileira.",
            "Uma celebração dos altos lucros obtidos pelas grandes editoras de livros de capa dura.",
            "A recomendação de substituir a leitura de livros clássicos por vídeos curtos de cinco segundos.",
            "Uma aula de ortografia demonstrando que as palavras caros e escassas pertencem à mesma raiz.",
            "A relação de causa e efeito entre barreiras socioeconômicas estruturais e o baixo índice de leitura do país."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A pergunta pede uma avaliação diagnóstica de um hábito cultural complexo da sociedade brasileira.\n>\n"
            "> - **Etapa 2:** Em vez de culpar o cidadão individualmente, o entrevistado aponta com lucidez as causas estruturais materiais (preço de mercado e ausência de equipamentos públicos de acesso gratuito)."
        )
    ),
    # Q56 (E)
    (
        "Analise: Em uma entrevista com uma ambientalista, o repórter pergunta: 'A senhora não acha que defender árvores atrapalha o progresso da economia?'. A formulação é:",
        [
            "Um exemplo de neutralidade científica impecável que deve ser seguido por todos os estagiários de jornalismo.",
            "Uma pergunta poética que elogia a dedicação das organizações não governamentais à preservação da mata.",
            "Uma ordem judicial de reintegração de posse emitida por magistrados de varas cíveis da capital.",
            "Uma declaração de amor do jornalista pela beleza das florestas tropicais de planície costeira.",
            "Uma pergunta tendenciosa e provocativa que contrapõe ecologia e desenvolvimento sob uma premissa questionável."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A pergunta é formulada a partir de uma negação indutora ('A senhora não acha que...') que embute a tese de que preservação ambiental é atraso econômico.\n>\n"
            "> - **Etapa 2:** Embora provocativa, essa construção coloca a ambientalista em confronto com um argumento do senso comum desenvolvimentista, exigindo resposta sólida e desconstrução da falsa oposição rígida."
        )
    ),
    # Q57 (D)
    (
        "Observe: 'P: O que a senhora sentiu ao ver sua casa inundada? R: (Lágrimas nos olhos. Aperta as mãos.) Eu senti que minha história tinha se afogado'. O recurso revela:",
        [
            "Uma falha na gravação do áudio que impediu a moradora de citar os nomes de seus móveis estragados.",
            "Que a moradora estava encenando uma peça de teatro para atrair doações financeiras na internet.",
            "Que o repórter esqueceu de desligar a câmera fotográfica durante a vistoria das ruas alagadas.",
            "A força do testemunho humano, no qual a perda material é traduzida pelo sofrimento moral de ver a memória apagada.",
            "Uma aula de hidráulica demonstrando como a água invade imóveis construídos abaixo do nível do rio."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A pergunta busca a dimensão subjetiva e psicológica do desastre ('o que a senhora sentiu?').\n>\n"
            "> - **Etapa 2:** A resposta metafórica ('minha história se afogou') aliada à reação física das mãos apertadas transcende o prejuízo contábil, revelando a tragédia existencial da destruição de um lar."
        )
    ),
    # Q58 (C)
    (
        "Na diagramação de uma matéria impressa, o uso de 'olhos' (frases destacadas em letras garrafais no meio do texto) cumpre a função de:",
        [
            "Esconder erros graves de gramática cometidos pelo entrevistado durante a gravação presencial.",
            "Obrigar o leitor a ler a mesma frase cinco vezes seguidas para memorizar as regras ortográficas.",
            "Atrair visualmente a atenção do leitor para trechos de alto impacto ou sínteses conceituais marcantes.",
            "Substituir o título principal e o nome do repórter nas páginas das edições semanais do jornal.",
            "Provar que o jornal utiliza tintas especiais à prova de água nas páginas dedicadas a entrevistas."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O 'olho' jornalístico (pull quote) é um recurso clássico de diagramação e design editorial na imprensa escrita.\n>\n"
            "> - **Etapa 2:** Ao destacar uma declaração contundente da fonte em corpo maior, ele rompe a monotonia da massa de texto e funciona como isca atrativa para a leitura aprofundada."
        )
    ),
    # Q59 (B)
    (
        "Considere: 'P: Qual conselho você daria aos jovens que sonham em ser cientistas? R: Sejam curiosos, não tenham medo de errar e questionem tudo'. A resposta promove:",
        [
            "A desobediência civil contra as leis democráticas aprovadas pelo parlamento federal.",
            "A valorização da curiosidade metódica, da humildade experimental e da atitude crítica investigativa.",
            "O abandono dos estudos escolares regulares em benefício de brincadeiras perigosas com produtos químicos.",
            "A exigência de que os jovens cientistas trabalhem sem remuneração salarial durante toda a juventude.",
            "A proibição de utilizar bibliotecas públicas para pesquisar teorias formuladas no passado."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A pergunta de encerramento convida a uma reflexão pedagógica e motivacional para a juventude leitora.\n>\n"
            "> - **Etapa 2:** Os três conselhos articulados sintetizam a essência do espírito científico: curiosidade insaciável, resiliência diante do erro experimental e inconformismo com verdades prontas."
        )
    ),
    # Q60 (A)
    (
        "Ao estudar o gênero Entrevista Jornalística no 7º ano, os estudantes desenvolvem a capacidade de:",
        [
            "Reconhecer diferentes pontos de vista, praticar a escuta empática e compreender a dinâmica entre fala e escrita.",
            "Decorar nomes de jornalistas famosos da televisão para responder questionários rápidos de entretenimento.",
            "Copiar integralmente textos alheios sem citar as fontes que participaram das investigações comunitárias.",
            "Desprezar a linguagem oral como forma inferior de comunicação humana perante os livros de gramática.",
            "Interromper as pessoas mais velhas sempre que elas tentarem contar suas memórias do passado familiar."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O trabalho com entrevistas mobiliza competências fundamentais da BNCC de leitura, oralidade, análise linguística e produção textual ética.\n>\n"
            "> - **Etapa 2:** Essa formação emancipa o jovem estudante, ensinando-o a valorizar a alteridade, ouvir o outro com respeito cívico e dominar a arte de transformar diálogos em saber compartilhado."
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
unidade_temática: "Campo Jornalístico-Midiático"
objeto_de_conhecimento: "O Gênero Entrevista Jornalística: Pauta, Roteiro Investigativo, Registro da Oralidade, Marcas de Fala e Transposição para a Escrita"
habilidades: "EF67LP14, EF67LP15, EF69LP10"
ebook_fonte: "ef67lp14-ef67lp15-entrevista-jornalistica.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: O Gênero Entrevista Jornalística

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
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP14 | dificuldade: {dif} | objeto: genero-entrevista-jornalistica -->\n"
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

1. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
2. DIONISIO, Angela Paiva; MACHADO, Anna Rachel; BEZERRA, Maria Auxiliadora (Org.). **Gêneros Textuais e Ensino**. 4. ed. Rio de Janeiro: Lucerna, 2005.
3. MARCUSCHI, Luiz Antônio. **Da Fala para a Escrita: Atividades de Retextualização**. 10. ed. São Paulo: Cortez, 2010.
4. MEDINA, Cremilda. **Entrevista: O Diálogo Possível**. 5. ed. São Paulo: Ática, 2008.
5. PRETI, Dino (Org.). **Fala e Escrita em Questão**. São Paulo: Humanitas, 2000.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 11!")

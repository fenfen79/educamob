# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 15 de Língua Portuguesa - 6º Ano:
Objeto: A Voz do Leitor na Esfera Pública: Carta do Leitor, Comentários em Redes Sociais, Fóruns Digitais e Moderação Ética
Habilidades: EF67LP02, EF67LP05, EF67LP07
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-15-opiniao-leitor-comentarios-redes-sociais/ebooks/ef67lp02-ef67lp05-carta-leitor-comentarios-exercicios.md"
TEMP_DRAFT = "temp_draft.md"

GABARITO = [
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A"
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Jornalístico-Midiático e Participação Social"
objeto_de_conhecimento: "A Voz do Leitor na Esfera Pública: Carta do Leitor, Comentários em Redes Sociais, Fóruns Digitais e Moderação Ética"
habilidades: "EF67LP02, EF67LP05, EF67LP07"
ebook_fonte: "ef67lp02-ef67lp05-carta-leitor-comentarios.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: A Voz do Leitor e a Convivência Ética na Rede

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Qual é a finalidade principal do gênero textual carta do leitor?",
            [
                "Permitir ao leitor expressar sua opinião, elogio, crítica ou sugestão sobre uma matéria publicada.",
                "Ensinar o leitor a consertar motores de veículos antigos através de esquemas técnicos.",
                "Divulgar poesias líricas sem qualquer relação com os temas debatidos no jornal.",
                "Fazer propaganda comercial de produtos de beleza para os assinantes da revista.",
                "Contar piadas e adivinhações para divertir as crianças nos fins de semana."
            ],
            "A carta do leitor é o canal formal de interação discursiva entre o público e o veículo de comunicação."
        ),
        # Q02 (B)
        (
            "Onde a carta do leitor costuma circular prioritariamente?",
            [
                "Em manuais de instrução de aparelhos de micro-ondas.",
                "Em seções específicas de jornais, revistas impressas e portais de notícias da internet.",
                "Em livros didáticos de álgebra e geometria espacial do ensino superior.",
                "Em bulas de medicamentos vendidas com receita médica em farmácias.",
                "Em cardápios de restaurantes de comida italiana da cidade."
            ],
            "A carta do leitor habita a esfera jornalística, em seções consagradas como 'Painel do Leitor' ou 'Cartas'."
        ),
        # Q03 (C)
        (
            "Qual elemento de identificação é fundamental na assinatura de uma carta do leitor?",
            [
                "O número da placa do carro do remetente.",
                "O apelido secreto usado em jogos eletrônicos de computador.",
                "O nome civil completo do autor, acompanhado de sua cidade e estado.",
                "A lista de todos os filmes a que o leitor assistiu no cinema.",
                "A cor favorita de caneta usada para assinar documentos particulares."
            ],
            "A transparência cívica exige nome completo e localização para validar a legitimidade da manifestação do leitor."
        ),
        # Q04 (D)
        (
            "Qual é o formato típico dos comentários postados pelo público em páginas jornalísticas virtuais?",
            [
                "São cartas escritas à mão que levam semanas para serem entregues pelos correios.",
                "São poemas que exigem obrigatoriamente versos rimados em todas as linhas.",
                "São textos longos com mais de dez páginas encadernadas em capa dura.",
                "São manifestações digitais imediatas publicadas logo abaixo da postagem jornalística.",
                "São relatórios secretos que só os diretores do jornal têm permissão para ler."
            ],
            "Comentários virtuais destacam-se pelo imediatismo, brevidade e publicação instantânea no ambiente web."
        ),
        # Q05 (E)
        (
            "De acordo com a netiqueta, o que significa escrever mensagens inteiras em LETRAS MAIÚSCULAS na web?",
            [
                "Demonstrar que o texto foi escrito com muita tranquilidade e paciência.",
                "Indicar que a pessoa está sussurrando em segredo para o interlocutor.",
                "Provar que o teclado do computador foi fabricado no Japão.",
                "Cumprir uma regra gramatical obrigatória de todas as orações afirmativas.",
                "Equivale a gritar agressivamente ou falar em tom rude com o interlocutor."
            ],
            "O uso de caixa alta integral na comunicação virtual é interpretado convencionalmente como grito ou grosseria."
        ),
        # Q06 (B)
        (
            "Qual é a função do moderador de conteúdo em um portal de debates ou rede social?",
            [
                "Apagar comentários que elogiam a atuação de professores dedicados.",
                "Garantir o respeito às regras da comunidade, removendo agressões e discursos de ódio.",
                "Mudar as fotos dos perfis de todos os participantes sem autorização prévia.",
                "Obrigar todos os leitores a concordarem cegamente com o autor da reportagem.",
                "Bloquear o acesso de computadores que tenham conexão wi-fi rápida."
            ],
            "O moderador atua como guardião ético, assegurando civilidade e expurgando ilícitos sem calar a divergência sadia."
        ),
        # Q07 (C)
        (
            "Como se define o discurso de ódio (hate speech) no ambiente da comunicação?",
            [
                "Uma crítica severa e fundamentada a uma decisão política de um prefeito.",
                "Uma dúvida sincera sobre qual candidato tem as melhores propostas de educação.",
                "Agressão, humilhação ou incitação à violência contra pessoas por causa de raça, religião, origem ou gênero.",
                "Um debate esportivo educado sobre qual time jogou melhor a partida final.",
                "A manifestação de um leitor que aponta erros gramaticais em uma notícia."
            ],
            "Discurso de ódio ataca a dignidade humana de grupos vulneráveis, constituindo crime inaceitável na democracia."
        ),
        # Q08 (D)
        (
            "Em qual das alternativas encontramos uma manifestação de ELOGIO explícito enviada à redação?",
            [
                "Solicito a limpeza imediata do bueiro entupido na minha rua.",
                "Discordo totalmente dos dados apresentados sobre o custo da obra pública.",
                "O repórter cometeu um engano ao informar o nome do fundador da escola.",
                "Parabenizo a equipe pela excelente cobertura sobre a preservação dos rios urbanos.",
                "Gostaria de acrescentar que nossa comunidade já faz reciclagem de lixo."
            ],
            "A mensagem reconhece expressamente o mérito e a qualidade da reportagem realizada pelo veículo."
        ),
        # Q09 (E)
        (
            "O que caracteriza um argumento de autoridade na defesa de um ponto de vista?",
            [
                "O uso de xingamentos e palavras vulgares para calar o interlocutor.",
                "A repetição de boatos ouvidos na fila da padaria do bairro.",
                "A afirmação de que algo é verdade apenas porque foi sonhado pelo autor.",
                "Uma piada divertida que faz as pessoas rirem durante o recreio.",
                "A citação de estudos de cientistas, dados de órgãos oficiais ou declarações de especialistas renomados."
            ],
            "O argumento de autoridade ancora-se no saber reconhecido de instituições e cientistas consagrados."
        ),
        # Q10 (A)
        (
            "Identifique a atitude que demonstra respeito à 'netiqueta' em fóruns digitais escolares:",
            [
                "Empregar linguagem cordial e respeitosa, mesmo ao discordar das ideias de um colega.",
                "Compartilhar fotografias constrangedoras de colegas sem autorização expressa deles.",
                "Enviar dezenas de mensagens repetidas seguidas para travar o celular dos outros.",
                "Usar ofensas pessoais sempre que uma pessoa tiver uma opinião diferente da sua.",
                "Inventar apelidos humilhantes para os professores da turma nas redes sociais."
            ],
            "Civilidade, escuta atenta e respeito à diversidade de opiniões são pilares da boa convivência digital."
        ),
        # Q11 (C)
        (
            "O que é a falácia do ataque pessoal (argumento ad hominem)?",
            [
                "Apresentar uma tabela com estatísticas oficiais do censo demográfico.",
                "Citar a constituição federal para fundamentar um direito do consumidor.",
                "Atacar, insultar ou ridicularizar a pessoa do debatedor em vez de rebater seus argumentos com ideias.",
                "Explicar a causa física que provocou o rompimento de um cabo de energia.",
                "Pedir desculpas educadamente após constatar um engano na digitação."
            ],
            "O ad hominem foge do debate temático para agredir a figura física ou moral do oponente com ofensas."
        ),
        # Q12 (D)
        (
            "Ao ler apenas a manchete de uma notícia nas redes sociais, o leitor responsável deve:",
            [
                "Escrever imediatamente um comentário raivoso acusando os envolvidos na história.",
                "Compartilhar o link com todos os grupos de amigos dizendo que o mundo vai acabar.",
                "Avaliar que o título resume tudo e dispensar a leitura dos dados da matéria.",
                "Clicar no link e ler a reportagem completa com atenção antes de emitir qualquer opinião pública.",
                "Criar um meme comemorativo antes de saber o que de fato aconteceu no evento."
            ],
            "O letramento midiático exige leitura integral da apuração antes de qualquer emissão de juízo no espaço público."
        ),
        # Q13 (E)
        (
            "Qual é a diferença entre a publicação de uma carta do leitor e a postagem de um comentário em rede social?",
            [
                "A carta do leitor é lida apenas por robôs de inteligência artificial sem sentimentos.",
                "O comentário em rede social só pode ser feito uma vez por ano por cada usuário.",
                "A carta do leitor não precisa de assinatura nem de dados de identificação pessoal.",
                "O comentário em rede social precisa ser levado a cavalo até a sede da empresa.",
                "A carta passa por seleção e edição prévia da redação; o comentário digital é publicado quase instantaneamente."
            ],
            "A carta impressa subordina-se à curadoria e ao espaço editorial; os comentários virtuais são diretos e imediatos."
        ),
        # Q14 (A)
        (
            "Em relação ao vocativo inicial na carta do leitor, qual opção apresenta uma saudação formal adequada?",
            [
                "Prezado Editor da Revista Ciência Hoje,",
                "E aí, cara da redação, beleza pura?",
                "Alô, pessoal do jornal, me ouçam logo!",
                "Oi, galera que fabrica o jornal de papel,",
                "Escuta aqui, você que manda nas páginas,"
            ],
            "A carta do leitor pauta-se pelo registro culto formal, exigindo vocativo cortês e respeitoso."
        ),
        # Q15 (B)
        (
            "No Brasil, o Marco Civil da Internet (Lei nº 12.965/2014) estabelece que:",
            [
                "Qualquer pessoa pode ofender os outros anonimamente sem sofrer nenhuma consequência legal.",
                "A liberdade de expressão é garantida, mas o anonimato é proibido e crimes virtuais podem ser punidos.",
                "Ninguém mais tem autorização para comentar notícias sobre esportes e futebol.",
                "Os computadores devem ser desligados pelo governo todos os dias às vinte horas.",
                "Comentários em redes sociais só podem ser feitos por pessoas com mais de cinquenta anos."
            ],
            "O Marco Civil e a Constituição garantem a livre manifestação, mas vedam o anonimato e responsabilizam autores de crimes."
        ),
        # Q16 (D)
        (
            "Identifique o trecho em que o cidadão formula uma SOLICITAÇÃO DE PROVIDÊNCIAS aos órgãos competentes:",
            [
                "Gostei muito da reportagem sobre a vida dos felinos na savana africana.",
                "A matéria publicada na edição passada cometeu um erro na data da proclamação.",
                "Minha família visitou a exposição de arte moderna e todos adoraram as esculturas.",
                "Esperamos que a secretaria de obras repare o asfalto esburacado da nossa avenida principal.",
                "Os ciclistas precisam de mais segurança nas vias movimentadas da capital."
            ],
            "Pedir reparos no asfalto à secretaria é uma solicitação concreta de intervenção pública."
        ),
        # Q17 (E)
        (
            "Por que o debate respeitoso de ideias divergentes é valioso em uma sociedade democrática?",
            [
                "Porque faz com que todas as pessoas passem a pensar rigorosamente da mesma forma.",
                "Porque ajuda a eleger os mesmos governantes por mais de cinquenta anos seguidos.",
                "Porque elimina a necessidade de existir escolas e bibliotecas públicas no país.",
                "Porque obriga os jornais a publicarem apenas notícias boas sobre o tempo ensolarado.",
                "Porque amplia as perspectivas, estimula a tolerância e permite construir soluções melhores para os problemas coletivos."
            ],
            "O contraditório saudável e civilizado enriquece o discernimento coletivo e a convivência cidadã."
        ),
        # Q18 (A)
        (
            "Como se definem as 'threads' ou conversações encadeadas em postagens digitais?",
            [
                "Conversas encadeadas em que usuários respondem e replicam diretamente ao comentário de outro leitor.",
                "O cabo de plástico que prende o fone de ouvido ao aparelho de celular.",
                "A costura feita pelas máquinas na encadernação de livros escolares antigos.",
                "O bloqueio definitivo de um perfil que utilizou palavras com letras maiúsculas.",
                "A lista de todas as senhas de segurança gravadas na memória do navegador."
            ],
            "Fios (threads) são conversações ramificadas onde múltiplos usuários interagem e debatem em cadeia."
        ),
        # Q19 (B)
        (
            "Ao discordar educadamente de uma matéria jornalística sobre o meio ambiente, o leitor deve:",
            [
                "Ameaçar o jornalista dizendo que vai destruir a sede da empresa de notícias.",
                "Apresentar contra-argumentos fundamentados com dados, fatos e evidências verificáveis.",
                "Criar dez perfis falsos com nomes inventados para xingar os autores da matéria.",
                "Fazer comentários preconceituosos sobre a cidade onde o repórter nasceu.",
                "Compartilhar notícias falsas antigas para desmoralizar a equipe do jornal."
            ],
            "A discordância legítima e construtiva constrói-se mediante exposição lógica de argumentos consistentes."
        ),
        # Q20 (C)
        (
            "Qual termo expressa uma despedida formal típica do encerramento de uma carta do leitor?",
            [
                "Falou, valeu!",
                "Tchauzinho e até nunca mais!",
                "Atenciosamente,",
                "Fui nessa, beijos!",
                "Até logo se der tempo!"
            ],
            "'Atenciosamente' ou 'Cordialmente' são fórmulas consagradas de despedida no padrão culto epistolar."
        )
    ]

    q_data_int = [
        # Q21 (E)
        (
            "Analise os dois comentários postados sob uma reportagem sobre reciclagem urbana:\nComentário 1: 'Segundo dados do ministério, a coleta seletiva gera renda para milhares de catadores.'\nComentário 2: 'Quem escreveu essa matéria é um idiota que não entende nada da vida real.'\nQual análise é correta?",
            [
                "Ambos os comentários são construtivos e trazem excelentes contribuições para o debate.",
                "O Comentário 1 cometeu crime de discurso de ódio e deve ser removido pelo moderador.",
                "O Comentário 2 é um argumento de autoridade técnica baseado na sociologia urbana.",
                "O Comentário 1 é ambíguo e o Comentário 2 expressa a verdade absoluta sobre o repórter.",
                "O Comentário 1 utiliza argumento de fato e evidência; o Comentário 2 comete a falácia do ataque pessoal (ad hominem)."
            ],
            "O primeiro comentário ancora-se em dados factuais; o segundo descamba para a ofensa pessoal estéril e desrespeitosa."
        ),
        # Q22 (A)
        (
            "Considere o trecho de uma carta do leitor:\n'Na edição número 45, a matéria afirmou que a escola do bairro estava abandonada. Gostaria de esclarecer que a comunidade realizou um mutirão e restaurou todas as salas no mês passado.'\nQual é a finalidade dessa carta?",
            [
                "Retificar uma informação e complementar a notícia com fatos vivenciados pela comunidade local.",
                "Elogiar calorosamente o repórter por ter descoberto um segredo militar no colégio.",
                "Solicitar que a prefeitura demita todos os professores que trabalharam no mutirão.",
                "Exigir que a revista deixe de circular e encerre suas atividades comerciais.",
                "Apresentar uma tese poética sobre a arquitetura de edifícios escolares antigos."
            ],
            "A carta presta esclarecimentos pontuais, corrigindo a percepção do veículo com dados recentes da comunidade."
        ),
        # Q23 (B)
        (
            "Por que o anonimato nas redes sociais costuma estimular o surgimento de comportamentos tóxicos e agressivos?",
            [
                "Porque os computadores forçam as pessoas a digitarem palavras ofensivas sozinhas.",
                "Porque a ilusão de impunidade e a distância física da tela reduzem a empatia e a responsabilidade social do autor.",
                "Porque as redes sociais proíbem o uso de linguagem gentil e educada em seus termos de uso.",
                "Porque as pessoas que usam a internet não aprendem a falar em línguas estrangeiras.",
                "Porque todos os comentários anônimos são premiados com dinheiro pelas empresas de tecnologia."
            ],
            "A desinibição tóxica decorre da falsa crença de que a tela blinda o agressor contra consequências legais e morais."
        ),
        # Q24 (C)
        (
            "Em relação ao cyberbullying (assédio virtual), qual é a atitude ética que a comunidade escolar deve adotar?",
            [
                "Rir das piadas humilhantes e repassar as postagens ofensivas para outros grupos.",
                "Fingir que nada está acontecendo para evitar se envolver em confusão com os agressores.",
                "Repudiar as agressões, acolher a vítima, denunciar os conteúdos abusivos à moderação e comunicar a escola.",
                "Criar um perfil anônimo para agredir os familiares dos estudantes envolvidos.",
                "Proibir que a vítima frequente as aulas presenciais para evitar novos ataques."
            ],
            "Combater o cyberbullying exige denúncia imediata, acolhimento à vítima e responsabilização pedagógica e legal dos agressores."
        ),
        # Q25 (D)
        (
            "Observe a estrutura argumentativa: 'A implantação de parques arborizados reduz a temperatura nas cidades, conforme demonstram medições da USP. Dessa forma, investir em áreas verdes traz alívio térmico imediato'. Que tipos de argumentos foram articulados?",
            [
                "Argumento de preconceito e ataque pessoal ao prefeito da cidade.",
                "Argumento puramente ficcional baseado em histórias mitológicas antigas.",
                "Argumento de senso comum sem nenhuma comprovação científica observável.",
                "Articulação entre argumento de autoridade (dados da USP) e argumento lógico de causa e consequência.",
                "Argumento de apelo emocional apelativo com pontos de exclamação sucessivos."
            ],
            "O texto cita a chancela científica da USP (autoridade) e deduz a consequência lógica do benefício térmico."
        ),
        # Q26 (A)
        (
            "Considere o papel da moderação em portais de jornalismo profissional. Quando o moderador exclui uma mensagem racista, ele está:",
            [
                "Cumprindo a lei e os termos de uso éticos da comunidade, já que racismo é crime e não liberdade de expressão.",
                "Praticando censura arbitrária e antidemocrática contra um cidadão de bem.",
                "Demonstrando que o jornal não gosta de receber comentários de seus leitores.",
                "Tentando economizar memória no servidor central da empresa de comunicação.",
                "Cometendo uma infração grave contra o Marco Civil da Internet brasileira."
            ],
            "Remover crimes (como racismo e difamação) não é censura, mas dever legal e compromisso com os Direitos Humanos."
        ),
        # Q27 (B)
        (
            "Em uma discussão sobre transporte coletivo na internet, um usuário escreve: 'Você defende o metrô porque é um playboy que nunca andou de ônibus na vida'. Como se analisa essa fala?",
            [
                "Trata-se de uma análise sociológica profunda sobre as tarifas urbanas.",
                "Trata-se de uma falácia ad hominem, pois ataca a pessoa do debatedor em vez de discutir as vantagens do metrô.",
                "Trata-se de um argumento estatístico comprovado pela secretaria municipal de trânsito.",
                "Trata-se de uma citação direta que deve ser colocada entre aspas duplas no jornal.",
                "Trata-se de uma mensagem poética que celebra a diversidade de transportes urbanos."
            ],
            "O debatedor desvia o debate técnico sobre transporte para insultar pessoalmente a condição de vida do interlocutor."
        ),
        # Q28 (C)
        (
            "Qual das seguintes manifestações em redes sociais NÃO caracteriza discurso de ódio?",
            [
                "Uma postagem afirmando que pessoas de determinada religião deveriam ser expulsas da cidade.",
                "Um comentário incitando agressão física contra torcedores de um time rival no estádio.",
                "Uma crítica técnica e respeitosa apontando que o projeto de ciclovia municipal é caro e mal planejado.",
                "Uma mensagem humilhando um estudante em razão de sua condição física ou deficiência.",
                "Um boato acusando imigrantes de transmitirem doenças sem qualquer base biológica."
            ],
            "Criticar os custos e o planejamento de uma obra pública é exercício legítimo da cidadania e da liberdade de crítica."
        ),
        # Q29 (D)
        (
            "Por que os comentários em redes sociais costumam utilizar emojis de forma recorrente?",
            [
                "Porque o teclado dos celulares proíbe a digitação de substantivos e adjetivos.",
                "Porque os emojis servem para calcular o saldo bancário dos usuários em tempo real.",
                "Porque os comentários são lidos exclusivamente por crianças que não sabem ler.",
                "Porque os emojis funcionam como recursos semióticos visuais que modulam o tom de voz, a ironia ou o afeto na mensagem curta.",
                "Porque a gramática normativa da língua portuguesa tornou os emojis obrigatórios em todas as frases."
            ],
            "No ambiente digital conciso, os emojis suprem a ausência de entonação vocal e expressões faciais da fala presencial."
        ),
        # Q30 (E)
        (
            "Considere a afirmação: 'A liberdade de expressão não é um direito absoluto; ela encontra limites na dignidade da pessoa humana e nos direitos dos outros'. O que essa diretriz ensina ao jovem cidadão?",
            [
                "Ensina que as pessoas não devem expressar nenhuma opinião sobre nada na vida.",
                "Ensina que a constituição do país deve ser revogada para permitir xingamentos livres.",
                "Ensina que apenas cientistas têm direito de falar em ambientes públicos da internet.",
                "Ensina que a polícia pode prender qualquer cidadão que faça críticas pacíficas a prefeitos.",
                "Ensina que o direito de manifestar pensamentos não autoriza caluniar, ofender, discriminar ou violar os direitos alheios."
            ],
            "A liberdade de expressão é ampla, mas cessa diante da prática de ilícitos e da agressão à dignidade de terceiros."
        ),
        # Q31 (B)
        (
            "Ao redigir uma carta do leitor para uma revista de divulgação científica, qual registro linguístico é mais apropriado?",
            [
                "Gírias excessivas de internet repletas de abreviações e emojis em todas as linhas.",
                "Norma-padrão da língua, com vocabulário claro, cortês, preciso e sem agressividade.",
                "Linguagem poética arcaica do século dezessete com palavras em latim eclesiástico.",
                "Frases desconexas escritas inteiramente em letras maiúsculas para chamar atenção.",
                "Termos técnicos de informática que só programadores de computadores entendem."
            ],
            "A carta do leitor institucional requer sobriedade, correção gramatical e civilidade no trato com a redação."
        ),
        # Q32 (C)
        (
            "Em um debate online sobre o horário de início das aulas, um estudante argumenta: 'A Sociedade Brasileira de Pediatria aponta que adolescentes têm ciclo biológico de sono tardio; portanto, iniciar as aulas às oito horas melhora o rendimento'. Esse argumento é:",
            [
                "uma ofensa pessoal dirigida aos professores que acordam de madrugada",
                "um boato inventado por estudantes que não querem fazer as tarefas escolares",
                "um argumento sólido combinando autoridade médica (SBP) e causa lógica sobre a fisiologia do sono",
                "uma frase ambígua que não permite saber qual é o assunto em discussão",
                "um erro de concordância verbal que impede a compreensão da proposta"
            ],
            "O argumento baseia-se em fundamentação científica pediátrica e deduz um benefício pedagógico consistente."
        ),
        # Q33 (D)
        (
            "O que é a 'cultura do cancelamento' no ambiente contemporâneo das redes sociais?",
            [
                "A ação de devolver livros atrasados na biblioteca municipal antes do prazo final.",
                "O cancelamento de assinaturas de jornais de papel por causa de problemas na entrega.",
                "A decisão de desligar computadores escolares durante as férias de fim de ano.",
                "O linchamento virtual coletivo que busca banir, silenciar e arruinar a reputação pública de uma pessoa por um erro real ou atribuído.",
                "Uma promoção de passagens de avião com desconto para viagens de turismo no verão."
            ],
            "O cancelamento atua como punição sumária e impiedosa no tribunal da internet, substituindo o diálogo pelo linchamento moral."
        ),
        # Q34 (E)
        (
            "Em relação ao ombudsman (ou ouvidor) de um grande jornal diário, qual é a sua missão principal?",
            [
                "Escrever piadas engraçadas para a seção de tirinhas dominicais do jornal.",
                "Vender espaços de propaganda comercial para empresas de automóveis e bancos.",
                "Tirar fotografias de paisagens naturais para ilustrar matérias de turismo.",
                "Impedir que os leitores enviem cartas com críticas ou sugestões para a redação.",
                "Atuar como defensor crítico do leitor dentro do jornal, avaliando a qualidade das matérias e cobrando correções éticas da equipe."
            ],
            "O ombudsman atua como árbitro independente, analisando as reclamações do público e zelando pelo rigor ético da publicação."
        ),
        # Q35 (A)
        (
            "Observe o comentário em um fórum sobre literatura: 'Achei o livro chato e sem graça'. Por que essa manifestação tem baixo poder de persuasão?",
            [
                "Porque expressa apenas um gosto pessoal subjetivo sem apresentar nenhum argumento, análise ou dado que justifique a avaliação.",
                "Porque a palavra chato é proibida pela constituição federal em debates escolares.",
                "Porque os livros de literatura não podem ser lidos por estudantes do ensino fundamental.",
                "Porque o leitor deveria ter escrito o comentário em versos rimados de dez sílabas poéticas.",
                "Porque a frase foi redigida sem nenhuma conjunção coordenativa conclusiva."
            ],
            "Opiniões baseadas no mero 'achei' carecem de sustentação crítica; o bom leitor fundamenta suas impressões com elementos da obra."
        ),
        # Q36 (C)
        (
            "Considere a atitude de marcar pessoas com o símbolo arroba (@) em comentários de redes sociais. Esse recurso serve para:",
            [
                "Apagar as mensagens antigas que foram salvas na memória do aparelho de celular.",
                "Calcular quanto custa a mensalidade dos planos de acesso à internet móvel.",
                "Notificar, convocar ou incluir diretamente outro usuário na conversa ou no debate em andamento.",
                "Transformar a frase afirmativa em uma pergunta indireta formal com ponto final.",
                "Bloquear a visualização da matéria jornalística por motivos de segurança pública."
            ],
            "A menção com '@' funciona como chamamento e direcionamento comunicativo na arquitetura das redes sociais."
        ),
        # Q37 (D)
        (
            "Em relação aos termos de uso de uma comunidade virtual, o que o usuário faz ao marcar a caixa 'Aceito os termos'?",
            [
                "Autoriza o envio de vírus de computador para todos os seus amigos de escola.",
                "Garante que nunca mais precisará fazer tarefas escolares em casa durante o ano.",
                "Promete doar todos os seus aparelhos celulares usados para instituições de caridade.",
                "Firma um contrato ético e legal comprometendo-se a respeitar as regras de convivência e a legislação vigente na plataforma.",
                "Declara que todos os seus comentários serão escritos apenas na língua inglesa."
            ],
            "Os termos de uso constituem o pacto regulatório que rege a civilidade e a responsabilidade jurídica na comunidade digital."
        ),
        # Q38 (E)
        (
            "Qual das opções abaixo demonstra o uso de um argumento de fato em um comentário sobre coleta seletiva?",
            [
                "Eu acho que reciclar lixo é uma atividade muito cansativa para as famílias da cidade.",
                "Minha vizinha disse que ouviu falar que o caminhão do lixo não passa mais na rua.",
                "A reciclagem deveria ser proibida porque eu não gosto de separar plástico de papel.",
                "Acho que a prefeitura não deveria se intrometer no que os moradores jogam na lixeira.",
                "Relatórios da cooperativa apontam que a reciclagem reaproveitou quinhentas toneladas de papelão no ano passado."
            ],
            "Dados quantitativos auditados de cooperativas comprovam o impacto real do fato no mundo concreto."
        ),
        # Q39 (A)
        (
            "Por que os jornais impressos e portais digitais reservam espaço para a publicação de cartas e comentários dos leitores?",
            [
                "Porque o jornalismo sério valoriza o retorno crítico do público, reconhece o leitor como interlocutor ativo e fortalece a democracia.",
                "Porque os repórteres precisam de ajuda para preencher as páginas em dias de chuva no município.",
                "Porque a justiça obriga os jornais a publicarem todas as cartas recebidas sem nenhuma exceção.",
                "Porque as cartas dos leitores custam mais caro para serem impressas do que as reportagens oficiais.",
                "Porque os leitores pagam quantias milionárias para ver seus nomes impressos no papel do jornal."
            ],
            "Ouvir a comunidade enriquece o debate público, democratiza a circulação de vozes e aprimora a prática jornalística."
        ),
        # Q40 (B)
        (
            "Considere a frase de um comentário: 'Respeito sua opinião divergente sobre o transporte público, mas discordo pelos motivos que apresento a seguir'. Essa postura expressa:",
            [
                "covardia e falta de coragem para expressar pensamentos em público",
                "civilidade democrática, respeito à netiqueta e maturidade no debate argumentativo",
                "uma falha na aplicação das leis penais do Marco Civil da Internet brasileira",
                "um erro crasso de concordância nominal e pontuação da frase",
                "uma tentativa de censurar o interlocutor sem apresentar justificativas lógicas"
            ],
            "Discordar respeitando a legitimidade do interlocutor é o padrão-ouro da convivência republicana e civilizada na rede."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise os dois textos enviados a uma revista de ciências:\nTexto 1: 'Prezados editores, parabenizo a equipe pela matéria sobre energia eólica na edição 80. Gostaria de sugerir uma reportagem sobre o descarte seguro das pás dos aerogeradores.'\nTexto 2: 'Essa matéria sobre energia eólica é ridícula e quem escreveu é um vendido!'\nQual avaliação crítica diferencia os dois textos?",
            [
                "Ambos os textos são igualmente válidos e a revista deve publicar os dois na mesma página com destaque.",
                "O Texto 2 é mais corajoso e eficiente porque usa linguagem informal e direta para intimidar a redação.",
                "O Texto 1 comete erro grave de coesão e o Texto 2 apresenta argumentos técnicos baseados na física moderna.",
                "O Texto 1 estrutura uma interlocução cidadã construtiva e respeitosa; o Texto 2 reduz-se ao insulto pessoal desprovido de qualquer sustentação fática.",
                "Nenhum dos dois textos tem valor, pois cartas de leitores só podem conter elogios sem sugestões."
            ],
            "Alternativa (D).",
            "Identificar em 1 os elementos canônicos da carta do leitor (vocativo, referência, elogio fundamentado e sugestão temática pertinente).",
            "Reconhecer em 2 a ausência total de argumentos e o rebaixamento do diálogo ao ataque difamatório gratuito."
        ),
        # Q42 (E)
        (
            "Considere o texto de um comentário em rede social:\n'Os dados do Ministério da Saúde mostram que a vacinação reduziu a mortalidade infantil em 80%. Portanto, dizer que vacinas são prejudiciais contraria as evidências científicas.'\nQual é a estrutura lógica dessa argumentação?",
            [
                "Um ataque pessoal que insulta a inteligência das pessoas que têm dúvidas sobre vacinas.",
                "Um boato sem fundamento empírico que inventou a existência de porcentagens falsas.",
                "Uma frase ambígua construída com duplo sentido intencional para fins humorísticos.",
                "Um poema comemorativo sobre os profissionais de enfermagem dos postos de saúde.",
                "Uma premissa baseada em argumento de fato oficial articulada a uma conclusão lógica pelo conectivo 'Portanto'."
            ],
            "Alternativa (E).",
            "Decompor a cadeia argumentativa: premissa fática auditada (redução de 80% na mortalidade) + dedução lógica ('Portanto').",
            "Constatar que a conclusão refuta teses anticientíficas com base na coerência das evidências epidemiológicas."
        ),
        # Q43 (A)
        (
            "Avalie a reação de um leitor que escreve a um jornal:\n'A reportagem afirmou que a praça do centro está limpa, mas os bueiros continuam entupidos e com mau cheiro, como comprovam as fotos anexas.'\nQual papel discursivo o leitor desempenha?",
            [
                "O papel de cidadão fiscalizador ativo, que contesta a matéria com evidências concretas do cotidiano local.",
                "O papel de um criminoso que cometeu difamação contra a prefeitura municipal.",
                "O papel de um moderador de conteúdo que apaga postagens de terceiros nas redes sociais.",
                "O papel de um poeta barroco que descreve odores da cidade em versos clássicos.",
                "O papel de um juiz de direito que condena os jornalistas a pagarem indenização diária."
            ],
            "Alternativa (A).",
            "Compreender a função da carta do leitor como instrumento de auditoria social e cidadania participativa.",
            "Reconhecer que contrapor fotos reais à narrativa do jornal complementa a apuração da imprensa com fatos da vivência comunitária."
        ),
        # Q44 (B)
        (
            "Observe o diálogo em um fórum escolar:\nAluno A: 'Acho que deveríamos ter mais aulas de artes no laboratório.'\nAluno B: 'Cala a boca, você usa óculos e não sabe nada de pintura!'\nQual análise ética e linguística descreve a réplica do Aluno B?",
            [
                "O Aluno B apresentou um contra-argumento técnico perfeito sobre o orçamento escolar.",
                "O Aluno B cometeu uma agressão verbal descabida com falácia ad hominem e preconceito estético, violando a netiqueta e a ética escolar.",
                "Ambos os alunos mantiveram um debate enriquecedor pautado no respeito à constituição federal.",
                "O Aluno A foi derrotado na discussão porque óculos de grau impedem a apreciação de artes plásticas.",
                "A fala do Aluno B deve ser premiada pela escola como exemplo de assertividade comunicativa."
            ],
            "Alternativa (B).",
            "Identificar a quebra dos protocolos elementares de polidez comunicativa e civilidade.",
            "Reconhecer o ataque pessoal hostil e a discriminação estética como violações graves da convivência democrática."
        ),
        # Q45 (C)
        (
            "Considere as características de uma carta do leitor formal:\n1. Cabeçalho com data e localidade;\n2. Vocativo respeitoso ao editor;\n3. Citação precisa da matéria comentada;\n4. Argumentação lógica com dados;\n5. Despedida cortês e assinatura completa.\nO que a presença desses cinco elementos garante ao texto?",
            [
                "Garante que o leitor receba um pagamento financeiro em dinheiro da diretoria do jornal.",
                "Garante que a carta seja transformada em filme de cinema de longa-metragem.",
                "Garante a conformidade com o gênero canônico, conferindo clareza, legitimidade e seriedade à manifestação do leitor.",
                "Garante que todas as autoridades citadas renunciem aos seus cargos públicos no mesmo dia.",
                "Garante que a carta seja impressa em letras douradas na capa principal da revista."
            ],
            "Alternativa (C).",
            "Analisar as condições de produção e a tipologia formal do gênero carta do leitor.",
            "Constatar que a presença dos elementos estruturais atesta a maturidade textual e a pertinência discursiva da correspondência."
        ),
        # Q46 (D)
        (
            "Em relação à mediação de conflitos em grupos de redes sociais escolares, qual postura do moderador demonstra imparcialidade e justiça?",
            [
                "Expulsar do grupo apenas os alunos que ele não conhece pessoalmente.",
                "Permitir insultos e ofensas desde que sejam feitos com emojis sorridentes.",
                "Tomar partido do amigo mais próximo e proibir os outros de responderem.",
                "Aplicar as regras do regulamento com isenção a todos, advertindo agressores e incentivando o debate respeitoso de argumentos.",
                "Fechar o grupo definitivamente e proibir que os estudantes conversem sobre matérias da escola."
            ],
            "Alternativa (D).",
            "Examinar a deontologia da moderação de comunidades digitais formativas.",
            "Concluir que aplicar normas de forma universal, justa e educativa preserva o ambiente seguro e estimula a maturidade cívica."
        ),
        # Q47 (E)
        (
            "Considere a afirmação: 'A internet deu voz a milhões de cidadãos, mas também ampliou a velocidade de propagação de boatos e ofensas'. Qual competência cidadã essa realidade exige do estudante do 6º ano?",
            [
                "Deixar de utilizar a internet e voltar a se comunicar exclusivamente por sinais de fumaça.",
                "Acreditar que todas as opiniões na rede são igualmente válidas, inclusive as criminosas.",
                "Escrever comentários agressivos em todas as notícias para ganhar notoriedade virtual.",
                "Repassar correntes de mensagens sem checar a veracidade para não deixar os amigos curiosos.",
                "Desenvolver a responsabilidade discursiva, filtrando o que compartilha, checando fontes e exercendo a liberdade com empatia e respeito."
            ],
            "Alternativa (E).",
            "Refletir sobre o papel do cidadão consciente no ecossistema informacional contemporâneo.",
            "Reconhecer que o poder de publicação exige discernimento ético, responsabilidade sobre os impactos da própria voz e zelo pelos direitos humanos."
        ),
        # Q48 (A)
        (
            "Leia a mensagem postada sob uma matéria esportiva: 'O técnico da seleção escalou três novos atacantes na partida de ontem. Concordo com a escolha porque os jovens vinham se destacando nos campeonatos estaduais'. Como se estrutura o ponto de vista desse leitor?",
            [
                "Apresenta o fato da escalação, explicita a sua tese de aprovação e sustenta o elogio com base no desempenho anterior dos atletas.",
                "Comete uma infração grave de trânsito ao opinar sobre esportes sem ter diploma de educação física.",
                "Expressa um ataque pessoal e preconceituoso contra a idade dos jogadores escalados.",
                "Constrói um período com ambiguidade estrutural que impede de saber quem entrou em campo.",
                "Formula uma pergunta retórica com vocativo formal no meio da frase declarativa."
            ],
            "Alternativa (A).",
            "Decompor a manifestação de opinião em suas partes constitutivas: contexto fático, tomada de posição (tese) e justificativa racional.",
            "Constatar que a argumentação apoia-se em evidências de mérito esportivo, constituindo manifestação crítica saudável."
        ),
        # Q49 (B)
        (
            "Em relação ao Marco Civil da Internet no Brasil, por que os provedores de redes sociais mantêm registros de conexão (como endereços IP) dos usuários?",
            [
                "Para sortear prêmios em dinheiro entre as pessoas que mais comentam em notícias políticas.",
                "Para possibilitar a identificação de autores de crimes virtuais mediante determinação judicial, coibindo a impunidade do anonimato.",
                "Para apagar automaticamente todos os computadores que utilizam senhas com letras maiúsculas.",
                "Para obrigar as famílias a pagarem taxas extras de correio eletrônico no fim do mês.",
                "Para enviar fotografias dos usuários para agências de espionagem internacional."
            ],
            "Alternativa (B).",
            "Compreender a sustentação técnica e jurídica da responsabilidade civil na rede.",
            "Reconhecer que a guarda de registros sob ordem judicial combate a falsa sensação de invisibilidade e garante reparação a vítimas de delitos digitais."
        ),
        # Q50 (C)
        (
            "Considere o texto de um leitor:\n'Prezado Editor, na reportagem sobre a fauna marinha, faltou mencionar os recifes de corais da costa nordestina, que sofrem com o aquecimento das águas. Sugiro uma matéria especial sobre esse ecossistema vital.'\nQual é o objetivo primordial desse contato?",
            [
                "Exigir que a revista demita imediatamente todos os fotógrafos que viajaram para o Nordeste.",
                "Ofender os biólogos da universidade por não terem visitado todas as praias do Brasil.",
                "Contribuir construtivamente com a linha editorial, apontando uma lacuna temática e sugerindo uma pauta de grande relevância ecológica.",
                "Cobrar uma indenização financeira da revista por causa do aquecimento das águas oceânicas.",
                "Transformar a revista semanal em um catálogo de vendas de barcos e equipamentos de pesca."
            ],
            "Alternativa (C).",
            "Analisar o potencial cooperativo da interação leitor-imprensa no aprimoramento da cobertura informativa.",
            "Constatar que sugerir pautas e evidenciar temas negligenciados enriquece o papel social do jornalismo de interesse público."
        ),
        # Q51 (D)
        (
            "Observe as duas formulações sobre a reforma de uma praça pública:\nFormulação 1: 'Achei a praça horrível porque detesto bancos de madeira pintados de verde.'\nFormulação 2: 'A nova disposição dos bancos obstruiu a rampa de acessibilidade para cadeirantes, violando normas de inclusão urbana.'\nQual formulação tem maior densidade argumentativa?",
            [
                "A Formulação 1, porque expressa um sentimento genuíno de antipatia pela cor verde dos bancos.",
                "Ambas têm exatamente o mesmo valor probatório e devem ser ignoradas pelos urbanistas municipais.",
                "A Formulação 1 é mais técnica porque trata de estética de mobiliário urbano em espaços abertos.",
                "A Formulação 2, pois ancora sua crítica em um critério objetivo de acessibilidade física e conformidade com normas legais de inclusão.",
                "Nenhuma das duas, pois praças públicas não podem ser reformadas por prefeituras municipais."
            ],
            "Alternativa (D).",
            "Contrastar o mero capricho estético individualista da Formulação 1 com o fundamento cívico e legal da Formulação 2.",
            "Reconhecer que argumentos amparados em direitos coletivos e normas de acessibilidade possuem peso persuasivo incomparavelmente superior."
        ),
        # Q52 (E)
        (
            "Em relação ao uso de perfis falsos (fakes) para atacar pessoas ou disseminar boatos na internet, qual é a análise jurídica e ética correta?",
            [
                "É uma brincadeira inofensiva e criativa que demonstra inteligência e habilidade técnica com computadores.",
                "É uma prática recomendada pelas redes sociais para proteger a timidez de crianças e adolescentes.",
                "É uma exigência legal para quem deseja emitir opiniões sobre assuntos de interesse público.",
                "É um recurso literário comparável à criação de personagens em peças de teatro e romances de ficção.",
                "É uma conduta eticamente condenável e potencialmente criminosa (falsidade ideológica e calúnia), que viola as leis e os termos de uso das plataformas."
            ],
            "Alternativa (E).",
            "Examinar a tipicidade jurídica e a reprovabilidade moral do uso de perfis apócrifos para a prática de agressões.",
            "Concluir que ocultar a identidade para difamar ou disseminar desinformação constitui infração aos princípios éticos e ao ordenamento jurídico."
        ),
        # Q53 (A)
        (
            "Considere o trecho de um e-mail de reclamação sobre o atraso no transporte escolar:\n'Venho por meio desta solicitar a regularização dos horários do ônibus da linha 12, que atrasou mais de trinta minutos nos últimos quatro dias úteis, prejudicando a chegada dos alunos.'\nO que confere solidez a essa solicitação?",
            [
                "A precisão dos dados factuais (linha 12, trinta minutos de atraso, quatro dias consecutivos) associada à demonstração objetiva do prejuízo causado.",
                "O fato de o texto ter sido enviado por correio eletrônico em vez de mensagem impressa em papel.",
                "O uso de adjetivos ofensivos que intimidam os motoristas da empresa de ônibus.",
                "A exigência de que os ônibus passem a circular com velocidade três vezes maior na avenida.",
                "A ausência de pontuação no encerramento que deixa a reclamação aberta para sempre."
            ],
            "Alternativa (A).",
            "Identificar os elementos que tornam uma reivindicação legítima e eficaz perante prestadores de serviços públicos.",
            "Constatar que dados circunstanciais documentados fundamentam a queixa, distinguindo-a de reclamações genéricas ou imprecisas."
        ),
        # Q54 (B)
        (
            "Em uma discussão sobre alimentação escolar, um internauta escreve: 'Você diz que deveríamos ter mais frutas na merenda porque é um vegetariano mimado que não come carne'. Essa fala comete qual falácia lógica?",
            [
                "A falácia da autoridade científica, baseada em laudos do ministério da saúde.",
                "A falácia ad hominem, pois rotula e ataca a pessoa do colega em vez de avaliar os benefícios nutricionais das frutas.",
                "A falácia da causa e efeito reversa aplicada à digestão de carboidratos complexos.",
                "A falácia da elipse verbal com supressão de termos nominais do predicativo.",
                "A falácia da metáfora poética que compara pessoas a árvores frutíferas da mata."
            ],
            "Alternativa (B).",
            "Reconhecer o desvio argumentativo clássico que substitui a análise do mérito nutricional pelo ataque depreciativo ao estilo de vida do interlocutor.",
            "Constatar a violação dos princípios do debate sadio e da netiqueta comunicativa."
        ),
        # Q55 (C)
        (
            "Ao enviar uma carta do leitor a um jornal comemorando a vitória da turma em uma feira de ciências, os estudantes devem atentar para:",
            [
                "Exigir que o jornal publique a foto de todos os familiares dos alunos em página dupla.",
                "Escrever a carta inteiramente em letras maiúsculas para demonstrar entusiasmo ruidoso.",
                "Identificar a escola, a cidade, o projeto vencedor e agradecer o espaço de forma concisa e cortês dentro da norma culta.",
                "Omitir o nome do projeto para manter a fórmula científica em segredo absoluto.",
                "Ameaçar cancelar a assinatura do jornal caso a carta não seja publicada na capa principal."
            ],
            "Alternativa (C).",
            "Verificar as diretrizes de adequação de registro, concisão e cordialidade na produção discente do gênero carta do leitor.",
            "Compreender que clareza informativa e polidez institucional credenciam o texto para a apreciação positiva da redação."
        ),
        # Q56 (D)
        (
            "Considere o impacto de comentários violentos em redes sociais sobre a saúde emocional de jovens. Qual responsabilidade cabe aos membros de comunidades virtuais?",
            [
                "Incentivar as brigas para ver quem consegue digitar ofensas com mais rapidez no teclado.",
                "Ignorar o sofrimento alheio e achar que palavras na tela não têm poder de ferir ninguém.",
                "Postar mensagens de deboche sempre que um colega cometer um erro de ortografia.",
                "Cultivar a empatia digital, não compactuar com agressões, apoiar quem sofre assédio e utilizar as ferramentas de denúncia das plataformas.",
                "Desligar todos os roteadores de internet da cidade para acabar com a tecnologia móvel."
            ],
            "Alternativa (D).",
            "Refletir sobre a dimensão ética e a responsabilidade coletiva na preservação da saúde mental em ambientes virtuais.",
            "Reconhecer que o silêncio complacente fortalece a hostilidade, enquanto a solidariedade e a denúncia ativa reconstroem a segurança do espaço coletivo."
        ),
        # Q57 (E)
        (
            "Em relação ao direito de resposta garantido pela Constituição e pela Lei de Imprensa, o que ocorre quando um veículo divulga uma notícia falsa ou ofensiva sobre uma pessoa?",
            [
                "A pessoa ofendida é obrigada a mudar de cidade e esquecer o que aconteceu.",
                "O jornal tem permissão para inventar outra história ainda mais grave no dia seguinte.",
                "A justiça determina a prisão perpétua de todos os funcionários da empresa jornalística.",
                "O veículo de comunicação é proibido de publicar matérias esportivas por dez anos seguidos.",
                "A pessoa prejudicada tem o direito de ter sua resposta ou retificação publicada no mesmo veículo, com o mesmo destaque e de forma gratuita."
            ],
            "Alternativa (E).",
            "Analisar o instituto do direito de resposta como salvaguarda jurídica da honra e da verdade no Estado Democrático de Direito.",
            "Constatar que a ampla divulgação proporcional da versão da vítima repara o agravo e restabelece o equilíbrio informativo perante a sociedade."
        ),
        # Q58 (A)
        (
            "Observe o trecho de encerramento de uma carta do leitor: 'Certos de que esta conceituada redação continuará atenta aos interesses da comunidade escolar, subscrevemo-nos atenciosamente'. Esse segmento cumpre o papel de:",
            [
                "expressar o fecho formal de cordialidade e a despedida respeitosa típica da tradição epistolar jornalística",
                "formular uma ameaça velada de processo judicial contra os editores do periódico",
                "declarar que os leitores não querem mais receber os exemplares mensais da revista",
                "substituir a assinatura dos autores por uma frase nominal de duplo sentido",
                "anunciar a realização de uma gincana recreativa nas dependências do jornal"
            ],
            "Alternativa (A).",
            "Examinar a convencionalidade das fórmulas epistolares de encerramento na correspondência formal.",
            "Reconhecer a reafirmação da confiança na instituição jornalística e o cumprimento cortês dos protocolos de civilidade textual."
        ),
        # Q59 (B)
        (
            "Considere a diferença entre um debate fundamentado e uma troca estéril de ofensas virtuais. O que distingue essencialmente o debate enriquecedor?",
            [
                "O uso obrigatório de palavras difíceis e termos em línguas estrangeiras desconhecidas da maioria.",
                "O foco no confronto de argumentos, ideias e evidências, buscando o esclarecimento mútuo com respeito à pessoa do debatedor.",
                "A vitória indiscutível de quem escreve a mensagem com a maior quantidade de palavras na tela.",
                "A concordância unânime e imediata de todos os participantes com a primeira opinião expressa.",
                "A eliminação de qualquer pergunta reflexiva que possa colocar dúvidas sobre as certezas iniciais."
            ],
            "Alternativa (B).",
            "Sintetizar as características definidoras da interlocução racional e do diálogo colaborativo.",
            "Compreender que o debate de qualidade visa à clarificação dialógica de perspectivas mediante respeito recíproco e sustentação fática."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima fidelidade a importância do aprendizado da carta do leitor, dos comentários e da moderação ética para o estudante de 6º ano?",
            [
                "Serve unicamente para aprender a escrever cartas em papel para guardar em caixas de memórias antigas.",
                "Prepara o estudante apenas para aprovação em provas escolares de gramática normativa sem aplicação prática.",
                "Capacita o jovem a intervir criticamente na vida pública, manifestando opiniões fundamentadas com civilidade, respeitando a diversidade e exercendo a cidadania digital com ética e responsabilidade.",
                "Substitui a necessidade de estudar os gêneros da literatura e do campo jornalístico-midiático.",
                "Garante que todos os alunos devam trabalhar como moderadores profissionais de redes sociais no futuro."
            ],
            "Alternativa (C).",
            "Integrar as competências da BNCC relativas à participação social, argumentação responsável e ética na cultura digital.",
            "Reconhecer que dominar a expressão da própria voz e a convivência cidadã na rede forma estudantes reflexivos, atuantes e comprometidos com a dignidade humana."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_int, 1):
        idx = idx_offset + 20
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "intermediario"))
    # 41-60
    for idx_offset, (enunc, alts, res, et1, et2) in enumerate(q_data_dif, 1):
        idx = idx_offset + 40
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, (res, et1, et2), "dificil"))

    body = frontmatter
    current_sec = "basico"
    for q in all_q:
        idx, enunc, alts, gab, res_data, dif = q
        if dif == "intermediario" and current_sec == "basico":
            body += "\n## Nível Intermediário (Questões 21 a 40)\n\n"
            current_sec = "intermediario"
        elif dif == "dificil" and current_sec == "intermediario":
            body += "\n## Nível Difícil (Questões 41 a 60)\n\n"
            current_sec = "dificil"

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF67LP02 | dificuldade: {dif} | objeto: opiniao-leitor-comentarios-redes-sociais -->\n"
        body += tag
        body += f"### Questão {idx:02d}\n\n"
        body += f"{enunc}\n\n"
        body += f"a) {alts[0]}\n"
        body += f"b) {alts[1]}\n"
        body += f"c) {alts[2]}\n"
        body += f"d) {alts[3]}\n"
        body += f"e) {alts[4]}\n\n"
        body += f"> **Gabarito:** {gab}\n>\n"

        if dif in ("basico", "intermediario"):
            body += f"> **Resolução:** Alternativa ({gab}). {res_data}\n\n"
        else:
            res_txt, et1, et2 = res_data
            body += f"> **Resolução:** {res_txt}\n>\n"
            body += f"> - **Etapa 1:** {et1}\n>\n"
            body += f"> - **Etapa 2:** {et2}\n\n"

    body += """---

## Referências

- BAKHTIN, Mikhail. **Estética da Criação Verbal**. 6. ed. São Paulo: WMF Martins Fontes, 2011.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- DIONISIO, Ângela Paiva et al. (orgs.). **Gêneros Textuais e Ensino**. Rio de Janeiro: Lucerna, 2002.
- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. **Ler e Compreender os Sentidos do Texto**. 3. ed. São Paulo: Contexto, 2012.
- RECUERO, Raquel. **Redes Sociais na Internet**. Porto Alegre: Sulina, 2009.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 01
Objeto: Linguagem Verbal e Não Verbal, Língua, Fala, Signo Linguístico e Funções da Linguagem
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import subprocess
import sys
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-01-linguagem-signo-funcoes-comunicacao/ebooks/ef69lp55-ef69lp56-signo-linguistico-exercicios.md"

# 12 de cada: A, B, C, D, E (total 60)
GABARITO = [
    # 1-20 (Básicas: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
    # 21-40 (Intermediárias: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
    # 41-60 (Difíceis: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise linguística/semiótica"
objeto_de_conhecimento: "Linguagem Verbal e Não Verbal, Língua, Fala, Signo Linguístico e Funções da Linguagem"
habilidades: "EF69LP55, EF69LP56"
ebook_fonte: "ef69lp55-ef69lp56-signo-linguistico.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Linguagem Verbal e Não Verbal, Língua, Fala, Signo Linguístico e Funções da Linguagem

## Nível Básico (Questões 01 a 20)
"""
    # Let's craft 20 basic questions
    # Q01 (A): O que caracteriza a linguagem verbal?
    # Q02 (B): Qual das opções apresenta um exemplo claro de linguagem não verbal pura?
    # Q03 (C): O que define a linguagem mista ou multimodal?
    # Q04 (D): Como podemos definir o conceito de língua?
    # Q05 (E): Qual é a definição correta de fala?
    # Q06 (B): Segundo Ferdinand de Saussure, o que é o significante no signo linguístico?
    # Q07 (C): No estudo do signo linguístico, o que chamamos de significado?
    # Q08 (D): O que significa dizer que o signo linguístico é arbitrário?
    # Q09 (E): Qual característica do signo linguístico indica que os sons e letras ocorrem em sequência?
    # Q10 (A): No circuito da comunicação, qual elemento é a pessoa que envia a mensagem?
    # Q11 (C): Quem é o elemento receptor no circuito da comunicação?
    # Q12 (D): O que representa o código em uma situação de comunicação?
    # Q13 (E): Qual elemento da comunicação é o canal?
    # Q14 (A): Qual é o foco principal da função referencial ou denotativa?
    # Q15 (B): O que predomina em um texto com função emotiva ou expressiva?
    # Q16 (D): Qual função da linguagem tem como objetivo convencer, pedir ou orientar o leitor?
    # Q17 (E): Qual expressão do dia a dia é um exemplo típico da função fática?
    # Q18 (A): O que acontece quando um texto usa a função metalinguística?
    # Q19 (B): Em qual tipo de texto a função poética costuma ser o recurso central?
    # Q20 (C): Qual elemento do circuito comunicativo corresponde ao assunto ou contexto tratado?

    # Let's write the questions data carefully
    q_data = [
        # Q01 (A)
        (
            "O que caracteriza a linguagem verbal em nosso cotidiano?",
            [
                "O uso exclusivo ou predominante de palavras, sejam elas faladas ou escritas.",
                "O emprego de apenas sons musicais e cores sem nenhuma palavra.",
                "A comunicação realizada apenas por gestos com as mãos.",
                "A exibição de desenhos que não podem ser lidos nem pronunciados.",
                "O silêncio absoluto entre pessoas que não compartilham ideias."
            ],
            "A linguagem verbal utiliza as palavras faladas ou escritas como instrumento de comunicação social."
        ),
        # Q02 (B)
        (
            "Identifique a cena do cotidiano em que ocorre unicamente o emprego de linguagem não verbal:",
            [
                "A leitura de uma crônica em um livro didático.",
                "Um semáforo de trânsito mudando da cor verde para a vermelha.",
                "Um anúncio com foto e uma frase chamativa.",
                "Um podcast educativo gravado em áudio para os alunos.",
                "Uma carta de agradecimento enviada a um amigo de infância."
            ],
            "O semáforo utiliza cores (sinais luminosos) sem palavras, configurando linguagem não verbal pura."
        ),
        # Q03 (C)
        (
            "Como podemos identificar um texto que emprega linguagem mista?",
            [
                "Pela presença de apenas letras sem nenhuma imagem ao redor.",
                "Pela ausência completa de qualquer símbolo ou sinal gráfico.",
                "Pela combinação simultânea de palavras e imagens para produzir sentido.",
                "Pelo uso de fitas sonoras sem imagens nem diálogos escritos.",
                "Pelo formato de poema tradicional em estrofes sem figuras."
            ],
            "A linguagem mista combina elementos verbais (palavras) e não verbais (imagens, cores ou esquemas)."
        ),
        # Q04 (D)
        (
            "De acordo com os estudos da comunicação, o que define a língua?",
            [
                "O modo pessoal e imprevisível como cada falante pronuncia os sons.",
                "Uma lista aleatória de sons inventados por uma única pessoa.",
                "Um conjunto fixo de desenhos que todas as culturas usam igual.",
                "Um sistema social compartilhado de signos e regras gramaticais de uma comunidade.",
                "Apenas os gestos usados em conversas familiares cotidianas."
            ],
            "A língua é um código social compartilhado por um grupo humano para permitir a comunicação mútua."
        ),
        # Q05 (E)
        (
            "Em relação ao conceito de fala, qual afirmação está correta?",
            [
                "A fala é idêntica em todos os indivíduos que moram no mesmo país.",
                "A fala é o dicionário impresso que guarda os termos de um idioma.",
                "A fala substitui a necessidade de qualquer sistema gramatical social.",
                "A fala só existe quando usamos a escrita formal em redações.",
                "A fala é a realização individual, viva e concreta da língua por cada pessoa."
            ],
            "A fala é a concretização individual e particular do sistema da língua feita por cada usuário."
        ),
        # Q06 (B)
        (
            "No estudo do signo linguístico, o que representa o significante?",
            [
                "A ideia mental abstrata que surge em nosso pensamento ao ouvir algo.",
                "A imagem acústica ou visual materializada pelos sons ou pelas letras da palavra.",
                "O objeto real físico que podemos tocar com as mãos no mundo exterior.",
                "A intenção secreta que o autor não quis revelar aos ouvintes.",
                "A regra de acentuação que proíbe palavras sem vogal temática."
            ],
            "O significante é a face material e perceptível do signo (a cadeia sonora ou as letras escritas)."
        ),
        # Q07 (C)
        (
            "Ao pensarmos no conceito de significado de um signo, a que ele se refere?",
            [
                "Apenas ao som emitido pelas cordas vocais do falante.",
                "À tinta utilizada para imprimir um cartaz na gráfica escolar.",
                "Ao conceito ou ideia mental associada àquela sequência de sons e letras.",
                "À quantidade de sílabas que formam o vocábulo no papel.",
                "Ao número de páginas de um dicionário de bolso comum."
            ],
            "O significado é o conceito mental, a representação da ideia despertada pelo significante."
        ),
        # Q08 (D)
        (
            "O que significa afirmar que o signo linguístico possui a propriedade da arbitrariedade?",
            [
                "Que qualquer pessoa pode mudar as regras gramaticais na hora que desejar.",
                "Que as palavras são imutáveis e foram criadas pela natureza das coisas.",
                "Que todos os idiomas do planeta possuem exatamente as mesmas palavras.",
                "Que a relação entre o som da palavra e a ideia representada decorre de convenção social.",
                "Que não existem regras para combinar letras em frases de aviso."
            ],
            "A arbitrariedade indica que não há ligação natural direta entre o som da palavra e o conceito representado."
        ),
        # Q09 (E)
        (
            "A linearidade do signo linguístico expressa qual princípio essencial da linguagem?",
            [
                "As palavras podem ser pronunciadas ao mesmo tempo em uma única sílaba.",
                "O significado muda a cada segundo sem nenhum motivo aparente.",
                "O texto precisa ser lido de trás para frente para ter valor literário.",
                "Todas as línguas do mundo são formadas apenas por sinais visuais circulares.",
                "Os elementos sonoros ou gráficos se sucedem no tempo e no espaço, um após o outro."
            ],
            "A linearidade significa que os fonemas e letras se organizam em uma sucessão temporal e espacial contínua."
        ),
        # Q10 (A)
        (
            "Como se define a função do emissor durante uma troca de mensagens entre duas pessoas?",
            [
                "Aquele que produz e transmite a mensagem com uma determinada intenção comunicativa.",
                "O meio material por onde as ondas sonoras viajam até o ouvido.",
                "O assunto tratado na conversa entre dois colegas de classe.",
                "A língua portuguesa com suas regras e convenções escritas.",
                "O leitor ou ouvinte que apenas escuta e decodifica o texto."
            ],
            "O emissor (ou locutor) é quem origina a mensagem e a formula com base em um propósito discursivo."
        ),
        # Q11 (C)
        (
            "No processo comunicativo, qual é a tarefa primordial desempenhada pelo receptor ao ouvir uma mensagem?",
            [
                "Formular o primeiro rascunho de uma lei aprovada no parlamento.",
                "Inventar os códigos gramaticais de uma nova língua nacional.",
                "Receber, interpretar e decodificar a mensagem transmitida pelo emissor.",
                "Servir de instrumento elétrico para ligar o microfone da sala.",
                "Definir sozinho o assunto de todas as redações da comunidade."
            ],
            "O receptor (ou interlocutor) é quem recebe a mensagem e a decodifica, atribuindo-lhe sentido."
        ),
        # Q12 (D)
        (
            "O que chamamos de código em uma situação comunicativa entre estudantes?",
            [
                "O computador onde o texto foi digitado pelos alunos.",
                "O intervalo entre a primeira e a segunda aula da manhã.",
                "A sala de aula onde os colegas conversam durante a manhã.",
                "O sistema convencionado de sinais e regras utilizado para formular a mensagem.",
                "O volume de voz empregado pelo professor durante a explicação."
            ],
            "O código é o conjunto organizado de sinais e regras (como a língua portuguesa) conhecido pelos interlocutores."
        ),
        # Q13 (E)
        (
            "No circuito comunicativo, o canal de comunicação corresponde a qual elemento?",
            [
                "Ao sentimento de alegria manifestado pelo autor ao escrever.",
                "Ao tema histórico que inspirou o poema selecionado no livro.",
                "Ao conjunto de regras que definem o plural dos substantivos.",
                "À pessoa que lê uma carta enviada por correio tradicional.",
                "Ao meio físico ou virtual pelo qual a mensagem é transmitida entre as pessoas."
            ],
            "O canal é o suporte ou meio físico (papel, ar, cabo telefônico, tela digital) que conduz a mensagem."
        ),
        # Q14 (A)
        (
            "Qual é o foco principal da mensagem na função referencial da linguagem?",
            [
                "O assunto ou contexto, priorizando a informação precisa, objetiva e factual.",
                "A emoção íntima do emissor por meio de interjeições constantes.",
                "A persuasão imediata do leitor para que compre um novo produto escolar.",
                "O teste de conexão do canal para verificar se o aparelho está ligado.",
                "A explicação do sentido gramatical de termos do dicionário."
            ],
            "A função referencial centra-se no referente (assunto/contexto), buscando a objetividade e a clareza factual."
        ),
        # Q15 (B)
        (
            "O que caracteriza a função emotiva (ou expressiva) em uma mensagem?",
            [
                "A total neutralidade informativa sem marcas de opinião pessoal.",
                "O foco no emissor, revelando sentimentos, sensações e pontos de vista subjetivos.",
                "O uso exclusivo de verbos no imperativo para dar comandos diretos ao leitor.",
                "A preocupação de rimar todas as frases como em um soneto tradicional.",
                "A verificação contínua se o microfone está funcionando sem chiados."
            ],
            "A função emotiva centra-se no emissor, destacando suas impressões, sentimentos e atitudes pessoais."
        ),
        # Q16 (D)
        (
            "Em que meta comunicativa se concentra a chamada função conativa (ou apelativa)?",
            [
                "Explicar a origem histórica de palavras antigas do nosso vocabulário.",
                "Relatar os acontecimentos do dia com dados numéricos e gráficos.",
                "Expressar o cansaço do autor ao término de uma longa viagem de estudos.",
                "Influenciar o comportamento do receptor por meio de pedidos, conselhos ou ordens.",
                "Criar sonoridades poéticas e brincadeiras com o ritmo das sílabas."
            ],
            "A função conativa foca no receptor, buscando convencê-lo, aconselhá-lo ou estimulá-lo a uma ação."
        ),
        # Q17 (E)
        (
            "Qual das frases abaixo exemplifica o uso predominante da função fática?",
            [
                "A água ferve a cem graus Celsius ao nível do mar.",
                "Estou muito feliz por ter reencontrado meus velhos amigos da escola!",
                "Compre agora mesmo o ingresso para o festival de ciências da cidade.",
                "A palavra casa é um substantivo comum de duas sílabas.",
                "Alô? Você está me ouvindo bem por esta ligação telefônica?"
            ],
            "A função fática tem como foco o canal, servindo para estabelecer, manter ou checar o contato entre os falantes."
        ),
        # Q18 (A)
        (
            "De que maneira reconhecemos a ocorrência da metalinguagem em uma explicação escolar?",
            [
                "O próprio código linguístico, usando a linguagem para explicar a linguagem.",
                "A velocidade da conexão de dados da rede sem fio utilizada.",
                "O entusiasmo da torcida diante da vitória do time do colégio.",
                "A venda imediata de assinaturas de revistas informativas locais.",
                "A descrição de paisagens montanhosas com detalhes geográficos."
            ],
            "A função metalinguística foca no código, ocorrendo quando a língua é utilizada para explicar a si própria."
        ),
        # Q19 (B)
        (
            "Em qual situação textual a função poética se destaca com maior clareza?",
            [
                "Em uma bula de remédio que ensina a dosagem diária das gotas.",
                "Em um poema que trabalha o ritmo, a sonoridade e o arranjo visual das palavras.",
                "Em uma notícia de trânsito sobre a reforma de uma avenida movimentada.",
                "Em uma receita culinária que detalha os minutos de forno do bolo.",
                "Em uma placa que indica a saída de emergência de um cinema."
            ],
            "A função poética foca na própria mensagem, explorando a sonoridade, as rimas, as metáforas e a harmonia das palavras."
        ),
        # Q20 (C)
        (
            "No processo de comunicação, o que representa o referente (ou contexto)?",
            [
                "A pessoa encarregada de corrigir os erros ortográficos do texto.",
                "O instrumento de papel que transporta a escrita até o leitor.",
                "O tema, assunto ou situação real a que a mensagem se refere.",
                "O sinal de pontuação colocado no final de cada oração interrogativa.",
                "A sensação de alegria demonstrada pelo locutor ao falar em público."
            ],
            "O referente é o contexto, o tema ou a realidade exterior sobre a qual a mensagem é construída."
        ),
    ]

    # Let's craft 20 intermediate questions (Q21-Q40)
    q_data_int = [
        # Q21 (A)
        (
            "Ao observar uma placa de trânsito contendo um círculo vermelho com uma barra sobre a letra E, como classificamos essa linguagem?",
            [
                "Linguagem mista, pois une a letra E (verbal) ao símbolo gráfico de proibição (não verbal).",
                "Linguagem verbal pura, porque possui uma letra do alfabeto português.",
                "Linguagem não verbal pura, pois a cor vermelha anula qualquer valor textual.",
                "Língua oral, uma vez que o motorista pronuncia a proibição mentalmente.",
                "Código poético, pois a composição de cores expressa a emoção do guarda."
            ],
            "A placa integra um elemento verbal (a letra E de estacionar) e símbolos não verbais (círculo e faixa de proibição)."
        ),
        # Q22 (B)
        (
            "Em uma tirinha, um personagem diz: 'O sinal fechou!'. Ao mesmo tempo, vemos a luz vermelha acesa. Qual é o papel da linguagem não verbal?",
            [
                "Contradizer totalmente o que o personagem falou, gerando confusão no leitor.",
                "Confirmar visualmente a situação informada pela fala, complementando o sentido da cena.",
                "Eliminar a necessidade da fala, tornando o balão de diálogo inútil e descartável.",
                "Trocar o assunto da conversa para a compra de um carro novo pela família.",
                "Transformar a tirinha em uma peça publicitária de venda de lâmpadas."
            ],
            "A imagem do semáforo vermelho reforça e contextualiza a fala do personagem, trabalhando de forma complementar."
        ),
        # Q23 (C)
        (
            "Considere a frase: 'O gato subiu no telhado'. A relação entre a palavra escrita 'gato' e o felino de quatro patas baseia-se em qual propriedade?",
            [
                "Na semelhança física exata entre a forma da letra G e o focinho do animal.",
                "Na linearidade temporal que obriga todos os animais a terem nomes de quatro letras.",
                "Na convenção arbitrária da língua portuguesa, que adotou esse nome por acordo social.",
                "Na regra gramatical que determina que felinos domésticos não têm significado mental.",
                "Na função emotiva do falante, que expressa amor pelo animal a cada frase."
            ],
            "A relação entre significante e significado é fruto de uma convenção social arbitrária da comunidade de falantes."
        ),
        # Q24 (D)
        (
            "Durante um telefonema, Marina diz repetidas vezes: 'Sim... aham... entendi... tô ouvindo'. Qual é a função da linguagem que predomina nessas falas?",
            [
                "Função poética, criando efeitos musicais inovadores na linha telefônica.",
                "Função referencial, trazendo dados científicos sobre as ondas da operadora.",
                "Função conativa, ordenando que o colega desligue imediatamente o telefone.",
                "Função fática, demonstrando que o canal de comunicação continua aberto e ativo.",
                "Função metalinguística, definindo o significado dos verbos utilizados na frase."
            ],
            "Expressões como 'aham', 'tô ouvindo' e 'sim' testam e garantem a manutenção do canal de contato (função fática)."
        ),
        # Q25 (E)
        (
            "Um cartaz de vacinação traz a foto de uma criança sorrindo e o texto: 'Proteja quem você ama. Vacine seu filho neste sábado!'. Qual é a função predominante?",
            [
                "Função metalinguística, pois explica a formação da palavra vacina no dicionário.",
                "Função fática, pois testa se os olhos do pedestre enxergam as letras à distância.",
                "Função poética, pois o cartaz organiza os substantivos em estrofes medievais.",
                "Função emotiva, pois relata o diário pessoal do médico que aplicou a injeção.",
                "Função conativa, pois busca orientar e mobilizar a atitude do leitor por meio do imperativo."
            ],
            "O cartaz visa convencer o leitor a realizar a ação de vacinar, característica marcante da função apelativa ou conativa."
        ),
        # Q26 (B)
        (
            "Leia a frase de um artigo científico escolar: 'A fotossíntese é o processo pelo qual as plantas transformam luz solar em energia química'. Qual função predomina?",
            [
                "Função emotiva, pois expressa o grande amor do cientista pela luz do Sol.",
                "Função referencial, pois apresenta dados conceituais objetivos sobre um fato da natureza.",
                "Função fática, pois checa se o leitor já pegou o lápis para copiar a matéria.",
                "Função conativa, pois intima as árvores a produzirem folhas mais verdes no bosque.",
                "Função metalinguística, pois discute as regras de ortografia da palavra fotossíntese."
            ],
            "A linguagem científica preza pela função referencial, focando no referente de modo claro, informativo e neutro."
        ),
        # Q27 (C)
        (
            "Em um verbete de dicionário lemos: 'Morfema: menor unidade portadora de significado em uma palavra'. Qual é a função predominante nesse texto?",
            [
                "Função poética, pelo ritmo sonoro das consoantes nas palavras.",
                "Função emotiva, pela saudade demonstrada pelo autor das regras antigas.",
                "Função metalinguística, pois a língua é utilizada para explicar termos da própria língua.",
                "Função conativa, por ordenar ao estudante que decore as definições gramaticais.",
                "Função fática, por cumprimentar o consulente antes de apresentar a definição."
            ],
            "Dicionários e gramáticas utilizam o código verbal para explicar o próprio código, exercendo metalinguagem."
        ),
        # Q28 (D)
        (
            "Um jovem enviou a seguinte mensagem para a turma: 'Gente, não consigo conter minha empolgação! Essa feira de robótica vai ser a melhor da história!'. Qual função domina?",
            [
                "Função referencial, pois apresenta medições estatísticas sobre robôs industriais.",
                "Função conativa, pois proíbe os colegas de visitarem outros estandes da escola.",
                "Função metalinguística, pois analisa a etimologia da palavra robótica.",
                "Função emotiva, pois o foco está nos sentimentos e na grande empolgação do emissor.",
                "Função fática, pois repete termos apenas para checar se o celular tem bateria."
            ],
            "O uso de exclamações e a expressão de estados de espírito em primeira pessoa caracterizam a função emotiva."
        ),
        # Q29 (E)
        (
            "Ao ler dois versos de um poema: 'A onda andava / e a areia cantava uma canção de ninar', qual função da linguagem ganha destaque central?",
            [
                "Função conativa, por determinar que a praia pare de fazer barulho à noite.",
                "Função fática, por averiguar se o leitor comprou o livro de poesia infantil.",
                "Função referencial, por medir a temperatura exata da água do mar em graus.",
                "Função metalinguística, por apontar que onda é uma palavra paroxítona simples.",
                "Função poética, pelo trabalho artístico com a sonoridade, o ritmo e as imagens criativas."
            ],
            "O cuidado com a expressividade, musicalidade e efeitos estéticos das palavras é o núcleo da função poética."
        ),
        # Q30 (A)
        (
            "Em uma rodoviária, um painel eletrônico exibe apenas o ícone de um garfo e uma faca cruzados ao lado de uma seta. O que essa mensagem demonstra?",
            [
                "A eficiência da linguagem não verbal para orientar viajantes de diferentes idiomas.",
                "A dependência absoluta de textos escritos longos para qualquer tipo de orientação.",
                "A presença de um erro grave de comunicação por falta de adjetivos explicativos.",
                "O uso exclusivo da função conativa em letras maiúsculas na sinalização interna.",
                "A necessidade de ler um dicionário antes de compreender o símbolo do restaurante."
            ],
            "Os pictogramas são signos não verbais universais que transmitem mensagens práticas com rapidez e clareza."
        ),
        # Q31 (C)
        (
            "Dois amigos conversam: um fala português e o outro fala apenas russo, sem nenhum conhecimento mútuo dos idiomas. Por que a comunicação verbal falha?",
            [
                "Porque o canal de ar entre as duas pessoas estava com pouca pressão sonora.",
                "Porque o receptor não tinha interesse em escutar sons emitidos pelo colega.",
                "Porque os dois interlocutores não compartilham o mesmo código linguístico.",
                "Porque a mensagem não possuía nenhum referente sobre o qual conversar.",
                "Porque a fala individual é proibida quando duas culturas distintas se encontram."
            ],
            "Para que ocorra comunicação verbal bem-sucedida, emissor e receptor precisam partilhar do mesmo código."
        ),
        # Q32 (D)
        (
            "Se dissermos a palavra 'árvore', falantes de português pensarão na planta com tronco e folhas. Em inglês, usa-se 'tree'. O que isso comprova sobre o signo?",
            [
                "Que a palavra em português é melhor e mais bonita que o termo equivalente em inglês.",
                "Que o significado muda de espécie biológica a depender do país onde a semente cai.",
                "Que as letras são símbolos universais fixos criados para todos os povos da Terra.",
                "Que o signo linguístico é arbitrário, variando o significante de acordo com cada língua.",
                "Que a comunicação sobre a natureza só pode acontecer por meio de desenhos coloridos."
            ],
            "Diferentes significantes ('árvore', 'tree') associam-se ao mesmo significado mental, provando a arbitrariedade do signo."
        ),
        # Q33 (E)
        (
            "Um locutor de rádio diz antes da notícia: 'Atenção, ouvintes da cidade: sintonizem agora em nossa frequência!'. Qual é o foco comunicativo dessa fala?",
            [
                "Explicar a origem latina da palavra frequência no vocabulário técnico.",
                "Mostrar o quanto o locutor se sente cansado após a jornada de trabalho.",
                "Descrever o clima chuvoso na capital com tabelas de medição oficial.",
                "Rimar cada termo para construir um poema musical no estúdio de som.",
                "Atrair a atenção e preparar os receptores para acompanhar a transmissão."
            ],
            "Ao chamar a atenção e dar uma instrução aos ouvintes, misturam-se traços das funções fática e conativa."
        ),
        # Q34 (A)
        (
            "Em uma aula de gramática, a professora escreve: 'Adjetivo é a classe de palavras que indica características dos seres'. Qual função está em evidência?",
            [
                "Função metalinguística, pois as palavras servem para explicar o conceito de outra palavra.",
                "Função emotiva, pois expressa o amor da professora pelas matérias da escola.",
                "Função fática, pois testa se a lousa tem giz suficiente para terminar a aula.",
                "Função conativa, pois obriga os estudantes a comprarem materiais na papelaria.",
                "Função poética, pois o texto foi construído em versos com rimas perfeitas."
            ],
            "O uso da língua para conceituar e analisar elementos gramaticais da própria língua é função metalinguística típica."
        ),
        # Q35 (B)
        (
            "Durante uma partida de basquete, o técnico grita para os atletas na quadra: 'Defendam com atenção e passem a bola rápido!'. Qual é a função predominante?",
            [
                "Função poética, criando belas metáforas esportivas sobre a cesta de basquete.",
                "Função conativa, pois emite instruções diretas para conduzir a ação dos jogadores.",
                "Função referencial, pois apresenta dados sobre a história das regras do esporte.",
                "Função fática, pois quer apenas saber se o apito do juiz produz som audível.",
                "Função emotiva, pois relata as recordações de infância do treinador da equipe."
            ],
            "Ordens, comandos e instruções visando orientar o comportamento do receptor caracterizam a função conativa."
        ),
        # Q36 (D)
        (
            "Em uma reportagem de jornal sobre o lançamento de um satélite, qual conjunto de características define a função de linguagem que deve prevalecer?",
            [
                "Expressões sentimentais exageradas e opiniões sem fundamentos concretos.",
                "Jogos de palavras ambíguos para divertir e entreter o público infantil.",
                "Testes contínuos de canal com perguntas sobre o sinal da internet do leitor.",
                "Informações precisas, datas checadas, clareza conceitual e vocabulário denotativo.",
                "Uso de comandos imperativos ordenando que o leitor construa um foguete próprio."
            ],
            "O texto jornalístico informativo adota a função referencial: precisão factual, clareza e denotação."
        ),
        # Q37 (E)
        (
            "Um poeta escreveu: 'Tarde / Vento na vidraça / Passa o tempo, a vida passa'. Que recurso foi valorizado para cumprir a função poética?",
            [
                "A explicação detalhada da aerodinâmica do vento contra o vidro da janela.",
                "A enumeração de dados meteorológicos sobre a velocidade da tempestade na serra.",
                "O pedido direto para que o leitor feche as cortinas de seu quarto no inverno.",
                "A pesquisa de vocábulos no dicionário para corrigir as desinências dos verbos.",
                "A seleção rítmica, as rimas e a organização estética dos sons e sentidos das palavras."
            ],
            "A função poética molda a mensagem com atenção à métrica, musicalidade, sonoridade e poder sugestivo."
        ),
        # Q38 (A)
        (
            "Um motorista vê a placa de 'PARE' na esquina e imediatamente pisa no freio do carro. Como se deu a decodificação dessa mensagem?",
            [
                "O condutor leu a palavra no código partilhado e associou o significante à ordem de parada.",
                "O condutor ignorou a palavra escrita e apenas apreciou as cores da sinalização viária.",
                "O condutor teve uma reação emotiva aleatória sem relação com a regra de trânsito local.",
                "O condutor precisou consultar um dicionário antes de saber qual pedal do carro acionar.",
                "O condutor achou que a placa era um convite opcional para estacionar o veículo na calçada."
            ],
            "O motorista reconheceu o significante 'PARE', acessou seu significado socialmente aprendido e executou a ação."
        ),
        # Q39 (B)
        (
            "Em produções reais, qual justificativa explica a ocorrência de múltiplos propósitos comunicativos em uma única mensagem?",
            [
                "Porque todas as funções da linguagem foram inventadas para dizer exatamente a mesma coisa.",
                "Porque um texto pode informar fatos e, ao mesmo tempo, emocionar ou orientar o leitor.",
                "Porque os textos escolares só são aprovados se contiverem as seis funções em partes iguais.",
                "Porque a língua falada não aceita regras de comunicação elaboradas por linguistas.",
                "Porque os emissores nunca sabem qual objetivo desejam alcançar ao iniciar uma frase."
            ],
            "Textos reais combinam funções variadas (ex.: informar e persuadir), embora uma delas costume ser dominante."
        ),
        # Q40 (C)
        (
            "Um cartaz na biblioteca escolar diz: 'Silêncio: os livros também precisam de sossego para falar com você!'. O que podemos afirmar sobre essa mensagem?",
            [
                "Trata-se de uma ofensa aos leitores que desejam fazer barulho na sala de pesquisa.",
                "Contém apenas linguagem não verbal, pois livros não conseguem emitir som pelas páginas.",
                "Mescla função conativa (pedido de silêncio) com recursos criativos da função poética.",
                "Apresenta somente a função fática com perguntas mecânicas sobre a audição humana.",
                "É um texto de função metalinguística pura que define a encadernação das obras."
            ],
            "A mensagem orienta o comportamento dos usuários (função conativa) usando uma metáfora poética acolhedora."
        ),
    ]

    # Let's craft 20 difficult questions (Q41-Q60) with step-by-step resolution in Etapa 1 and Etapa 2
    q_data_dif = [
        # Q41 (A)
        (
            "Analise a propaganda: 'Use filtro solar todos os dias! Cuidar da sua pele é um gesto de amor. Seja consciente.'. Como se articulam as funções presentes nesse anúncio?",
            [
                "A função conativa orienta a atitude do público por verbos no imperativo, amparada pela função emotiva.",
                "A função metalinguística define os componentes químicos do creme com foco no código escrito.",
                "A função fática testa a visão dos leitores por meio de repetições contínuas de saudações casuais.",
                "A função referencial apresenta fórmulas matemáticas sem qualquer intenção persuasiva sobre o leitor.",
                "A função poética domina com versos clássicos rimados sem nenhum apelo à saúde das pessoas."
            ],
            "Alternativa (A).",
            "Identificar os verbos no imperativo ('Use', 'Seja'), que apontam diretamente para o receptor (função conativa).",
            "Reconhecer que o apelo ao afeto ('gesto de amor') apoia a persuasão com expressividade emocional equilibrada."
        ),
        # Q42 (B)
        (
            "Considere a fala: 'Filho, você não imagina a dor que senti quando vi seu joelho ralado... mas que bom que agora você já está sorrindo!'. Qual análise é mais precisa?",
            [
                "Predomina a função referencial, fornecendo o diagnóstico hospitalar formal do ferimento da criança.",
                "Predomina a função emotiva, pois o texto expressa a comoção e o alívio afetivo do locutor.",
                "Predomina a função metalinguística, ensinando a conjugar o pretérito dos verbos de sentimento.",
                "Predomina a função conativa, proibindo a criança de correr e brincar no pátio do condomínio.",
                "Predomina a função fática, averiguando se o aparelho de curativo continua firme no local."
            ],
            "Alternativa (B).",
            "Observar que o foco da enunciação está nos estados de ânimo íntimos do locutor ('a dor que senti', 'que bom').",
            "Concluir que marcas de primeira pessoa e adjetivação sentimental caracterizam a função emotiva da linguagem."
        ),
        # Q43 (C)
        (
            "Em um manual de instruções, lemos: 'Para ligar o ventilador, pressione o botão azul na lateral do aparelho'. Qual elemento do circuito da comunicação e função se destacam?",
            [
                "O elemento em destaque é o emissor, manifestando a função emotiva por meio de elogios ao aparelho.",
                "O elemento em destaque é a mensagem poética, demonstrando sonoridade nas peças do motor.",
                "O elemento em destaque é o receptor, com predomínio da função conativa voltada à ação prática do usuário.",
                "O elemento em destaque é o canal, que utiliza a função fática para verificar se o fio tem energia.",
                "O elemento em destaque é o código, explicando em termos gramaticais a palavra botão no texto."
            ],
            "Alternativa (C).",
            "Notar que o manual tem por objetivo guiar o comportamento e a operação física por parte do leitor/usuário.",
            "Constatar que a orientação prática de procedimentos direcionada ao receptor materializa a função conativa."
        ),
        # Q44 (D)
        (
            "Analise a definição: 'O substantivo comum nomeia seres de uma mesma espécie de forma genérica'. Por que esse enunciado se classifica como metalinguagem?",
            [
                "Porque o enunciador expressa grande surpresa diante do uso das palavras na frase.",
                "Porque a frase tenta vender livros didáticos para estudantes do ensino fundamental.",
                "Porque o autor rima os vocábulos para compor uma estrofe musical de teatro.",
                "Porque utiliza termos da língua portuguesa para definir o papel gramatical de outra palavra da mesma língua.",
                "Porque checa se os estudantes estão acordados durante a leitura coletiva da aula."
            ],
            "Alternativa (D).",
            "Perceber que o código verbal (a língua) está sendo utilizado como ferramenta para explicar conceitos do próprio código.",
            "Reconhecer que quando o objeto da explicação é uma categoria gramatical do idioma, temos metalinguagem plena."
        ),
        # Q45 (E)
        (
            "Dois cientistas conversam por videochamada. Um deles pergunta: 'Você consegue ver os dados na minha tela? O áudio está limpo?'. Como se classificam essas perguntas?",
            [
                "Manifestação exclusiva da função poética para embelezar o diálogo entre os pesquisadores.",
                "Uso de metalinguagem para corrigir os erros de pronúncia dos termos científicos expostos.",
                "Expressão de profunda admiração pessoal do cientista pelo colega que está do outro lado.",
                "Relato objetivo de resultados laboratoriais de um novo medicamento contra infecções.",
                "Manifestações da função fática destinadas a testar a estabilidade do canal audiovisual da transmissão."
            ],
            "Alternativa (E).",
            "Identificar que as indagações dizem respeito direto à conexão e à recepção do som e da imagem compartilhada.",
            "Concluir que checagens de recepção e estabilidade técnica pertencem prioritariamente à função fática da linguagem."
        ),
        # Q46 (B)
        (
            "Ao ler um infográfico sobre o ciclo da água que combina setas coloridas, desenhos de nuvens e pequenos blocos de texto explicativo, como avaliamos essa construção?",
            [
                "A imagem atrapalha o texto verbal, que seria muito mais rápido se não tivesse setas nem desenhos.",
                "Trata-se de texto multimodal em que elementos visuais e verbais cooperam para construir a explicação científica.",
                "O infográfico é apenas um desenho artístico sem função informativa para as aulas de ciências.",
                "A linguagem não verbal anula o valor das palavras escritas, tornando o conteúdo inacessível a crianças.",
                "A estrutura do infográfico elimina a necessidade de qualquer língua ou sistema de escrita social."
            ],
            "Alternativa (B).",
            "Examinar a integração entre recursos gráficos (setas, ilustrações) e legendas explicativas pontuais.",
            "Compreender que na multimodalidade os modos semióticos complementam-se para enriquecer a compreensão do leitor."
        ),
        # Q47 (C)
        (
            "A palavra 'pedra' em português e 'stone' em inglês designam o mesmo corpo mineral duro. O que a comparação entre esses dois idiomas comprova pedagogicamente?",
            [
                "Que o significado só existe na mente de pessoas que falam línguas de origem latina.",
                "Que a palavra em português representa melhor a dureza da pedra do que a palavra inglesa.",
                "Que a convenção social estabelece significantes distintos para o mesmo significado em cada cultura.",
                "Que a língua falada na Inglaterra não possui regras gramaticais nem signos ordenados.",
                "Que o signo linguístico é uma cópia fotográfica idêntica da substância material da terra."
            ],
            "Alternativa (C).",
            "Verificar que a realidade física é a mesma, mas os grupos linguísticos criaram sequências sonoras diferentes.",
            "Confirmar a tese de Saussure de que a relação significante/significado decorre de convenção arbitrária e social."
        ),
        # Q48 (D)
        (
            "Em uma crônica, o autor escreve: 'Naquela tarde cinzenta, senti uma saudade imensa da casa da minha avó e do cheiro de café passado'. Qual é a função predominante?",
            [
                "Função referencial, pois apresenta dados sobre a produção de café no Brasil em toneladas.",
                "Função conativa, ordenando ao leitor que prepare um café para os parentes próximos.",
                "Função fática, perguntando se o leitor também sente o cheiro das bebidas quentes.",
                "Função emotiva, pois o texto projeta as memórias afetivas e sensações nostálgicas do narrador.",
                "Função metalinguística, pois conceitua a classe gramatical das palavras tarde e saudade."
            ],
            "Alternativa (D).",
            "Notar a presença marcante de verbos na 1ª pessoa ('senti') e a evocação de sentimentos íntimos ('saudade imensa').",
            "Concluir que o protagonismo da subjetividade e da intimidade do locutor configura a função emotiva da linguagem."
        ),
        # Q49 (E)
        (
            "Analise os versos: 'O vento venta veloz / varrendo as folhas no chão'. Quais recursos formais revelam a prevalência da função poética?",
            [
                "O emprego de termos técnicos da meteorologia para alertar sobre a formação de furacões.",
                "A tentativa explícita de convencer o leitor a comprar um ancinho para limpar o jardim.",
                "O teste contínuo do fone de ouvido para ver se as ondas sonoras vibram de forma correta.",
                "A explicação do papel sintático do sujeito vento na estrutura da oração principal.",
                "A exploração da aliteração com o som da letra V e o ritmo veloz evocando a passagem da ventania."
            ],
            "Alternativa (E).",
            "Observar a repetição intencional do fonema consonantal /v/ ('vento venta veloz varrendo'), gerando efeito sonoro.",
            "Reconhecer que o trabalho estético e a sonoridade da mensagem caracterizam a predominância da função poética."
        ),
        # Q50 (A)
        (
            "Um cartaz no refeitório diz: 'Não desperdice comida! Coloque no prato apenas o que vai comer.'. Como se articulam os recursos desse aviso escolar?",
            [
                "A função conativa orienta o comportamento dos estudantes com verbos imperativos em prol da sustentabilidade.",
                "A função metalinguística explica a etimologia da palavra alimento para os alunos da escola.",
                "A função fática repete saudações para verificar se os alunos estão ouvindo o sinal do recreio.",
                "A função emotiva relata a tristeza pessoal da cozinheira ao preparar as verduras do cardápio.",
                "A função poética usa rimas sonoras e versos medievais para descrever os legumes cozidos."
            ],
            "Alternativa (A).",
            "Identificar as formas verbais imperativas diretas ('Não desperdice', 'Coloque'), voltadas ao receptor.",
            "Avaliar que a finalidade comunicativa é transformar uma atitude comunitária, essência da função conativa."
        ),
        # Q51 (C)
        (
            "Considere a afirmação: 'A língua é um produto social da faculdade de linguagem, enquanto a fala é um ato individual de vontade e inteligência'. O que isso esclarece?",
            [
                "Que a fala individual pode existir sem qualquer necessidade de regras partilhadas pela língua.",
                "Que todas as pessoas falam do mesmo modo, já que a língua é um acervo de propriedade coletiva.",
                "Que a língua oferece as regras coletivas e a fala é o modo particular como cada pessoa as coloca em prática.",
                "Que a fala deve ser proibida nas escolas para preservar a pureza das definições dos dicionários.",
                "Que a faculdade da linguagem só pertence a quem aprendeu a ler e escrever na universidade."
            ],
            "Alternativa (C).",
            "Distinguir a dimensão social e abstrata da língua da dimensão concreta e executada da fala individual.",
            "Compreender a complementaridade formulada por Saussure: a língua é o sistema comum e a fala é sua realização."
        ),
        # Q52 (D)
        (
            "Um anúncio institucional diz: 'Água limpa é vida! Feche a torneira enquanto escova os dentes e poupe nosso futuro.'. Qual é a articulação funcional desse texto?",
            [
                "Apenas metalinguagem, pois a frase detalha o significado do substantivo vida aos jovens.",
                "Apenas função fática, pois o objetivo único é testar o som da água caindo na pia.",
                "Função poética pura, pois a frase foi construída com rimas regulares e métrica perfeita.",
                "Função conativa predominante direcionando a conduta do cidadão, apoiada em uma justificativa ética.",
                "Função emotiva pura, que narra os sentimentos do autor ao tomar um banho de chuva."
            ],
            "Alternativa (D).",
            "Mapear a presença do imperativo de orientação ('Feche', 'poupe') associado ao destinatário da campanha.",
            "Constatar que a mensagem une o apelo conativo a uma justificativa cívica, sem se restringir a pura emoção pessoal."
        ),
        # Q53 (E)
        (
            "Em uma enciclopédia escolar lemos: 'As baleias são mamíferos aquáticos que respiram por pulmões e amamentam seus filhotes'. Qual é a intenção dominante desse gênero?",
            [
                "Expressar o carinho afetuoso do autor por filhotes de animais marinhos no oceano.",
                "Incentivar o leitor a nadar com baleias durante as férias escolares na praia.",
                "Testar o funcionamento das lentes de aumento utilizadas para ler livros grossos.",
                "Contar uma história de fantasia onde as baleias conversam com peixes pequenos.",
                "Transmitir conhecimento científico de modo impessoal, objetivo e centrado no referente."
            ],
            "Alternativa (E).",
            "Identificar a postura impessoal, a ausência de primeira pessoa e a prioridade das propriedades biológicas reais.",
            "Concluir que a transmissão direta de dados factuais sobre o mundo exterior caracteriza a função referencial."
        ),
        # Q54 (A)
        (
            "Ao analisar um poema de cordel que rima 'sertão' com 'coração' e descreve a bravura do sertanejo, como podemos descrever sua riqueza discursiva?",
            [
                "Combina o trabalho estético sonoro da função poética com elementos emotivos e de identidade cultural.",
                "Utiliza apenas a função fática com perguntas repetitivas sobre a saúde dos moradores locais.",
                "Funciona como um manual técnico de agricultura que ensina a irrigar a terra seca do campo.",
                "Exerce função metalinguística exclusiva para corrigir desvios gramaticais dos poetas populares.",
                "Trata-se de uma propaganda comercial que tenta vender chapéus de couro para turistas da cidade."
            ],
            "Alternativa (A).",
            "Observar as rimas ricas e a cadência melódica tradicional do cordel (características da função poética).",
            "Perceber a manifestação da memória e do orgulho comunitário (função expressiva e representação sociocultural)."
        ),
        # Q55 (B)
        (
            "Se um motorista em outro país não souber falar a língua local, mas conseguir abastecer seu carro apontando para o símbolo da bomba de combustível, o que isso prova?",
            [
                "Que os idiomas falados não servem para nada no mundo moderno das viagens.",
                "Que a linguagem não verbal por meio de pictogramas convencionados permite comunicação além das barreiras idiomáticas.",
                "Que o motorista cometeu uma infração por não falar com o funcionário do posto.",
                "Que o funcionário inventou um novo código oral secreto apenas para aquele instante.",
                "Que a gasolina só pode ser vendida se houver um texto explicativo em latim no painel."
            ],
            "Alternativa (B).",
            "Reconhecer que o pictograma da bomba de gasolina é um signo visual internacionalmente compartilhado.",
            "Constatar que a linguagem não verbal supera diferenças entre línguas verbais em situações utilitárias cotidianas."
        ),
        # Q56 (D)
        (
            "Durante um seminário, um aluno começa dizendo: 'Bom dia a todos! Antes de começar, gostaria de saber se todos lá atrás conseguem me ouvir bem.'. Qual é o objetivo funcional?",
            [
                "Apresentar as conclusões científicas da pesquisa de botânica aos professores.",
                "Emocionar os ouvintes com uma poesia lírica sobre o início da manhã de sol.",
                "Persuadir os colegas a votarem nele para representante de turma na eleição.",
                "Estabelecer o contato e verificar as condições materiais do canal sonoro antes de iniciar a exposição.",
                "Definir o significado morfológico dos pronomes utilizados no cumprimento inicial."
            ],
            "Alternativa (D).",
            "Notar que o estudante está testando o alcance da voz e o funcionamento do microfone no ambiente físico.",
            "Confirmar que enunciados voltados a checar ou regular o canal de contato exercem função fática."
        ),
        # Q57 (E)
        (
            "Em uma conversa, uma menina diz: 'A palavra generoso significa aquele que gosta de partilhar o que tem'. Qual é a função da linguagem empregada nessa fala?",
            [
                "Função conativa, proibindo o colega de usar palavras difíceis em mensagens de texto.",
                "Função emotiva, expressando tristeza profunda com a passagem dos anos na vida.",
                "Função poética, criando estrofes românticas para serem publicadas em um livro.",
                "Função fática, checando se a colega ainda está conectada na chamada de vídeo.",
                "Função metalinguística, pois utiliza palavras para explicar o sentido de outra palavra da língua."
            ],
            "Alternativa (E).",
            "Identificar que o tema da fala é a definição do vocábulo 'generoso' no próprio idioma português.",
            "Concluir que o uso da linguagem para traduzir, clarificar ou conceituar o próprio código é metalinguagem."
        ),
        # Q58 (A)
        (
            "Analise a manchete: 'Cientistas descobrem nova espécie de sapo na Amazônia'. Qual é o foco comunicativo dessa construção sintática?",
            [
                "Foco no referente (contexto), buscando transmitir a ocorrência do fato científico de modo direto e objetivo.",
                "Foco no emissor, que demonstra medo exagerado de anfíbios tropicais em florestas úmidas.",
                "Foco no receptor, intimando os leitores a viajarem à floresta para encontrar o novo animal.",
                "Foco no código, explicando a formação das palavras compostas na língua portuguesa moderna.",
                "Foco no canal, verificando se o papel do jornal suportou a impressão da tinta preta."
            ],
            "Alternativa (A).",
            "Observar a estrutura típica de lead/manchete informativa (quem, o que, onde) sem adjetivação sentimental.",
            "Confirmar que o direcionamento para o fato da realidade exterior materializa a função referencial da linguagem."
        ),
        # Q59 (B)
        (
            "Um romance traz a seguinte fala de um personagem: 'Você precisa me escutar! Se você der mais um passo em direção a essa ponte quebrada, o chão vai ceder!'. Qual função comanda a fala?",
            [
                "Função poética, rimando os passos com as tábuas de madeira da pinguela.",
                "Função conativa, buscando de modo urgente e enérgico alterar a conduta imediata do interlocutor.",
                "Função metalinguística, analisando o tempo verbal dos verbos escutar e ceder no período.",
                "Função referencial pura, sem nenhuma intenção de salvar a vida do companheiro de viagem.",
                "Função fática, pois pergunta apenas se a ponte tem largura suficiente para duas pessoas."
            ],
            "Alternativa (B).",
            "Perceber a urgência da interdição ('Você precisa me escutar!', 'Se você der mais um passo...').",
            "Concluir que o ato ilocutório visa imperativamente suspender a ação perigosa do receptor (função conativa)."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão o papel das funções da linguagem na comunicação social dos estudantes do 6º ano?",
            [
                "As funções servem apenas para provas de vestibular e não aparecem em mensagens de WhatsApp.",
                "Cada texto deve ter obrigatoriamente apenas uma única função, sendo proibido misturar intenções.",
                "As funções revelam que toda comunicação humana atende a intenções específicas (informar, emocionar, convencer, criar beleza, testar contato ou explicar o código).",
                "A única função válida na escola é a metalinguística, pois as outras causam confusão de leitura.",
                "A fala individual destrói as funções da linguagem porque cada falante ignora as regras gramaticais."
            ],
            "Alternativa (C).",
            "Sintetizar a teoria de Jakobson: as seis funções correlacionam-se aos seis elementos constitutivos da comunicação.",
            "Reconhecer que na vida social os textos cumprem propósitos discursivos deliberados e frequentemente integrados."
        ),
    ]

    # Combine all
    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data, 1):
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

    # Build markdown text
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

        # html tag
        hab = "EF69LP55" if idx % 2 == 1 else "EF69LP56"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: linguagem-signo-funcoes-comunicacao -->\n"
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

    # Add References
    body += """---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.
- GARCIA, Othon Moacyr. **Comunicação em Prosa Moderna**. 27. ed. Rio de Janeiro: Editora FGV, 2010.
- JAKOBSON, Roman. **Linguística e Comunicação**. 24. ed. São Paulo: Cultrix, 2010.
- MARTINET, André. **Elementos de Linguística Geral**. 12. ed. São Paulo: Martins Fontes, 2007.
- SAUSSURE, Ferdinand de. **Curso de Linguística Geral**. 28. ed. São Paulo: Cultrix, 2012.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 14: O Debate Regrado e a Mesa-Redonda (7º Ano - Língua Portuguesa)
Habilidades: EF67LP14, EF69LP13, EF69LP15
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis com resoluções em duas etapas)
Gabarito balanceado: exatamente 12 A, 12 B, 12 C, 12 D e 12 E
"""

import sys
import difflib

# Gabaritos (12 A, 12 B, 12 C, 12 D, 12 E)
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
        "Quem é o responsável por controlar o tempo de fala e garantir a ordem durante um debate regrado?",
        [
            "O moderador, que atua de forma imparcial organizando os turnos de fala.",
            "O debatedor mais experiente da equipe que defende a tese da maioria.",
            "O integrante do público que fizer a maior quantidade de perguntas.",
            "O secretário da mesa, que apenas anota a pontuação dos jurados.",
            "O participante convidado para apresentar a palestra de encerramento."
        ],
        "O moderador é a figura neutra que conduz os turnos de palavra e fiscaliza o cumprimento estrito do cronômetro."
    ),
    # Q02 (B)
    (
        "Ao citar dados numéricos de um censo demográfico oficial, qual tipo de argumento o debatedor utiliza?",
        [
            "Argumento de analogia fundamentado em histórias fictícias.",
            "Argumento de evidência baseado em fatos concretos e dados verificáveis.",
            "Apelo emocional direcionado aos sentimentos da plateia.",
            "Generalização apressada colhida em conversa informal.",
            "Opinião pessoal construída sem necessidade de comprovação factual."
        ],
        "Dados estatísticos e relatórios oficiais constituem argumentos de evidência ou prova factual."
    ),
    # Q03 (C)
    (
        "Como se denomina o ataque ofensivo voltado à vida pessoal do adversário para fugir da discussão central?",
        [
            "Uso de analogia figurativa para esclarecer uma comparação.",
            "Fundamentação equilibrada em princípios morais compartilhados.",
            "Falácia pessoal ad hominem, que agride o orador em vez de rebater suas teses.",
            "Apresentação metódica de uma causa que gera efeito imediato.",
            "Citação legítima de autoridade com renome acadêmico comprovado."
        ],
        "A falácia ad hominem visa desqualificar a pessoa que fala em vez de enfrentar seus argumentos técnicos."
    ),
    # Q04 (D)
    (
        "Em um debate regrado, que nome se dá à etapa destinada a responder formalmente à réplica do adversário?",
        [
            "Abertura solene de leitura dos temas da pauta.",
            "Pausa técnica para consulta aos membros do auditório.",
            "Exposição inicial de teses sem interrupções das bancadas.",
            "Tréplica, momento em que a bancada contesta os argumentos trazidos na réplica.",
            "Votação preliminar para definição dos temas da próxima sessão."
        ],
        "Na estrutura clássica do debate regrado, a tréplica responde aos questionamentos apresentados durante a réplica."
    ),
    # Q05 (E)
    (
        "Identifique a principal finalidade da realização de uma mesa-redonda entre convidados de diferentes áreas.",
        [
            "Escolher um debatedor campeão ao término de uma disputa verbal acirrada.",
            "Eliminar da conversa os participantes que apresentarem visões divergentes.",
            "Promover ataques rápidos para desestabilizar emocionalmente os colegas.",
            "Impor uma visão única e dogmática sobre o assunto discutido.",
            "Debater ângulos complementares sobre um problema comum de forma colaborativa."
        ],
        "A mesa-redonda busca a colaboração entre especialistas para iluminar um tema sob múltiplas perspectivas."
    ),
    # Q06 (A)
    (
        "Quando um participante cita as recomendações da Organização Mundial da Saúde, ele recorre ao:",
        [
            "Argumento de autoridade que aproveita o respaldo científico da instituição.",
            "Ataque direto contra a reputação dos gestores da saúde pública local.",
            "Relato caseiro de uma experiência vivenciada em ambiente familiar.",
            "Julgamento intuitivo elaborado sem apoio em pesquisas laboratoriais.",
            "Comentário espontâneo extraído de postagens de redes sociais."
        ],
        "Citar órgãos internacionais ou peritos consagrados caracteriza o argumento de autoridade legítima."
    ),
    # Q07 (B)
    (
        "Afirmar que todo o transporte público de uma capital faliu porque um ônibus atrasou exemplifica:",
        [
            "Demonstração técnica apoiada em relatórios anuais da frota.",
            "Falácia de generalização apressada que julga o todo por um episódio isolado.",
            "Fundamentação sólida reconhecida pelos conselhos metropolitanos.",
            "Comparação analógica com modelos de mobilidade de outros países.",
            "Constatação pericial comprovada por laudos de engenharia de tráfego."
        ],
        "Concluir uma regra absoluta com base em uma ocorrência isolada constitui generalização apressada."
    ),
    # Q08 (C)
    (
        "Qual deve ser o comportamento do auditório durante a fala de um participante em debate regrado?",
        [
            "Gritar slogans e vaiar sempre que discordar das posições ouvidas.",
            "Interromper o orador com aplausos e cantorias a cada argumento exposto.",
            "Manter silêncio respeitoso e prestar atenção até a abertura das perguntas.",
            "Invadir a mesa mediadora para exigir tempo extra para sua equipe favorita.",
            "Abandonar o plenário ruidosamente para demonstrar insatisfação partidária."
        ],
        "O auditório deve ouvir atentamente e aguardar o bloco apropriado para formular questionamentos educados."
    ),
    # Q09 (D)
    (
        "O que ocorre quando um debatedor exagera a ideia do rival para torná-la ridícula e fácil de combater?",
        [
            "Construção de uma analogia precisa sobre o tema debatido.",
            "Apresentação de dados estatísticos retirados de fontes primárias.",
            "Citação fiel das palavras e intenções declaradas pelo adversário.",
            "Falácia do espantalho, que ataca uma caricatura distorcida da proposta rival.",
            "Sustentação coerente amparada em documentos oficiais do colégio."
        ],
        "A falácia do espantalho deforma a tese do oponente para que pareça absurda e fácil de ser refutada."
    ),
    # Q10 (E)
    (
        "Por qual razão o controle rigoroso do tempo é obrigatório em debates formais na escola?",
        [
            "Para permitir que o moderador faça discursos longos sobre seus temas prediletos.",
            "Para conceder vantagem exclusiva à equipe que fala com volume mais alto.",
            "Para terminar o evento antes que temas polêmicos possam ser levantados.",
            "Para cansar a plateia e apressar o encerramento das atividades do dia.",
            "Para assegurar igualdade de oportunidades de fala a todas as bancadas participantes."
        ],
        "O controle isonômico do tempo protege a equidade do debate e impede o monopólio da palavra."
    ),
    # Q11 (A)
    (
        "Ao demonstrar que o acúmulo de lixo nas ruas entope bueiros e gera inundações, que recurso é empregado?",
        [
            "Relação lógica de causa e consequência conectando dois acontecimentos reais.",
            "Apelo emocional fundado em narrativas comoventes sem base prática.",
            "Uso de analogia poética desprovida de comprovação ambiental.",
            "Ofensa indireta aos moradores dos bairros afetados pela chuva.",
            "Suposição sem evidências baseada em lendas urbanas antigas."
        ],
        "Ligar uma ação direta ao seu resultado concreto estabelece um argumento de causa e efeito."
    ),
    # Q12 (B)
    (
        "Dizer que uma regra de trânsito não deve mudar só porque 'sempre foi assim' exemplifica:",
        [
            "Aplicação de princípios contemporâneos de engenharia de segurança.",
            "Falácia do apelo à tradição, que considera o costume antigo como verdade inquestionável.",
            "Estudo comparativo entre diferentes legislações rodoviárias do mundo.",
            "Proposta inovadora para reestruturar as linhas de circulação urbana.",
            "Parecer fundamentado em simulações digitais de tráfego veicular."
        ],
        "Defender uma prática apenas pelo tempo de sua existência é falácia de apelo à tradição."
    ),
    # Q13 (C)
    (
        "Qual alternativa expressa com fidelidade a tese de um estudante sobre a ampliação do recreio?",
        [
            "O anúncio sonoro que toca pontualmente na troca dos períodos de aula.",
            "O registro da quantidade total de salas de aula do prédio central da escola.",
            "A afirmação de que ampliar o recreio em dez minutos aprimora o rendimento escolar.",
            "A relação dos lanches vendidos habitualmente na cantina do estabelecimento.",
            "A descrição das dimensões do pátio coberto e das quadras poliesportivas."
        ],
        "A tese é o ponto de vista principal que orienta a argumentação e que se pretende demonstrar."
    ),
    # Q14 (D)
    (
        "Declarar que uma proposta é perfeita porque ninguém conseguiu provar o contrário configura:",
        [
            "Construção de argumento de autoridade por meio de pareceres jurídicos.",
            "Demonstração objetiva baseada em métricas colhidas pela ouvidoria escolar.",
            "Apresentação de resultados obtidos em testes controlados de laboratório.",
            "Falácia do apelo à ignorância, usando a falta de prova como confirmação da verdade.",
            "Defesa metódica respaldada nas normas da Base Nacional Comum Curricular."
        ],
        "Afirmar que algo é verdadeiro apenas pela ausência de contestação é apelo à ignorância."
    ),
    # Q15 (E)
    (
        "Como deve agir o orador quando o sinal sonoro indicar o término do seu tempo regulamentar?",
        [
            "Elevar o volume da voz e tentar discursar por mais dez minutos corridos.",
            "Pedir que os colegas da bancada iniciem vaias contra a mesa mediadora.",
            "Ignorar o aviso sonoro e recomeçar a leitura das páginas de seu relatório.",
            "Acelerar a fala de modo atropelado para impedir a réplica do oponente.",
            "Concluir imediatamente o raciocínio em curso e devolver a palavra com urbanidade."
        ],
        "Respeitar o encerramento do cronômetro é dever ético e atesta a maturidade cívica do participante."
    ),
    # Q16 (A)
    (
        "A frase 'ou banimos totalmente os celulares ou a escola deixará de ensinar' expressa:",
        [
            "Falácia do falso dilema, que reduz a questão a dois polos sem considerar o meio-termo.",
            "Proposta pedagógica completa e equilibrada sobre o uso consciente de aparelhos.",
            "Argumento de evidência baseado em laudos neurológicos e psicológicos atuais.",
            "Comparação analógica entre métodos de ensino tradicionais e ambientes virtuais.",
            "Diagnóstico estatístico da frequência escolar elaborado pelos professores da unidade."
        ],
        "Forçar a escolha entre dois extremos radicais e ignorar caminhos moderados constitui falso dilema."
    ),
    # Q17 (B)
    (
        "Qual é a utilidade do argumento por exemplificação no desenvolvimento de uma discussão regrada?",
        [
            "Ofender a honra pessoal do oponente trazendo relatos embaraçosos do passado.",
            "Ilustrar a aplicação da tese por meio de um fato concreto ocorrido na realidade.",
            "Eliminar a necessidade de apresentar dados objetivos em pesquisas acadêmicas.",
            "Provocar o encerramento da sessão antes da fala dos jurados e avaliadores.",
            "Substituir o tema oficial por histórias cômicas para dispersar a atenção geral."
        ],
        "O exemplo real materializa o raciocínio teórico e torna a explicação acessível ao público."
    ),
    # Q18 (C)
    (
        "O que se espera dos debatedores participantes de uma mesa-redonda interdisciplinar?",
        [
            "Disputas agressivas destinadas a eleger um único vencedor para a mesa.",
            "Tentativas mútuas de desqualificar a especialidade científica dos demais convidados.",
            "Contribuições que combinem saberes distintos para enriquecer a compreensão do tema.",
            "Silêncio absoluto para que apenas a autoridade política convidada se manifeste.",
            "Recusa em dialogar com colegas que apresentem linhas de raciocínio divergentes."
        ],
        "Na mesa-redonda, os especialistas reúnem seus conhecimentos de forma construtiva e dialógica."
    ),
    # Q19 (D)
    (
        "Qual conceito define uma afirmação amplamente aceita por pessoas racionais que não requer prova?",
        [
            "Falácia preconceituosa contra minorias vulneráveis do município.",
            "Distorção deliberada criada para enganar a avaliação dos jurados.",
            "Ataque desrespeitoso disfarçado sob a forma de elogio acadêmico.",
            "Argumento de consenso, alicerçado em valores e direitos humanos fundamentais.",
            "Generalização apressada colhida em enquetes rápidas de redes sociais."
        ],
        "O argumento de consenso apóia-se em princípios éticos e valores universais consagrados."
    ),
    # Q20 (E)
    (
        "Qual é a principal vantagem de anotar os argumentos do concorrente durante o debate?",
        [
            "Produzir caricaturas para distrair os colegas sentados na primeira fileira.",
            "Simular interesse apenas para obter melhor pontuação com os examinadores.",
            "Copiar integralmente as palavras do outro para divulgá-las de modo anônimo.",
            "Criar apelidos e ofensas pessoais para constranger o expositor na saída.",
            "Localizar falhas conceituais ou contradições na fala rival para estruturar a réplica."
        ],
        "Registrar os pontos frágeis do oponente possibilita elaborar réplicas lúcidas, pontuais e bem embasadas."
    ),

    # =============================================================
    # INTERMEDIÁRIO (Q21 - Q40)
    # =============================================================
    # Q21 (A)
    (
        "Considere: 'Assim como o piloto consulta o radar antes de voar, a direção deve ouvir os alunos antes de mudar as regras'. Que recurso é esse?",
        [
            "Argumento por analogia, que compara duas realidades distintas para fundamentar a prudência.",
            "Falácia ad hominem que contesta a competência dos profissionais da aviação comercial.",
            "Citação literal de uma portaria do comando da aeronáutica sobre tráfego aéreo.",
            "Falso dilema que obriga os estudantes a escolherem entre aviões ou salas de aula.",
            "Generalização precipitada baseada em um único voo comercial cancelado."
        ],
        "A comparação proporcional entre pilotagem e gestão escolar estrutura um argumento por analogia."
    ),
    # Q22 (B)
    (
        "Em debate sobre lanches, a Bancada 1 propõe frutas. A Bancada 2 rebate: 'Vocês querem matar os alunos de fome!'. Essa fala é:",
        [
            "Um argumento de autoridade respaldado por relatórios pediátricos modernos.",
            "Uma falácia do espantalho, pois deformou a ideia inicial tornando-a caricatural.",
            "Uma relação autêntica de causa e efeito demonstrada em tabelas nutricionais.",
            "Um exemplo histórico de reorganização do fornecimento de mantimentos básicos.",
            "Um consenso universal baseado na Declaração dos Direitos Fundamentais."
        ],
        "Afirmar que oferecer frutas equivale a matar de fome é distorcer grosseiramente a proposta (espantalho)."
    ),
    # Q23 (C)
    (
        "Um orador diz: 'O ator famoso afirmou que beber chá de alho cura pneumonia, logo a escola deve servir esse chá'. Por que esse argumento é falho?",
        [
            "Porque atores teatrais não têm autorização legal para gravar anúncios comerciais.",
            "Porque o chá precisa ser provado antes por todos os moradores do bairro escolar.",
            "Porque recorre a uma autoridade ilegítima, visto que a celebridade não é médica perita.",
            "Porque os jurados já haviam votado a favor da medida antes do início da fala.",
            "Porque a proposta foi lida após o término do tempo marcado pelo cronometrista."
        ],
        "Citar artistas ou celebridades para validar temas médicos configura falácia de falsa autoridade."
    ),
    # Q24 (D)
    (
        "Um debatedor recebe dados do IBGE sobre evasão escolar e responde caçoando da roupa do rival. Que atitude o mediador deve adotar?",
        [
            "Apoiar o debatedor zombador por trazer descontração ao ambiente do plenário.",
            "Suspender os dados estatísticos por considerá-los inadequados para discussões.",
            "Abrir votação com a plateia para decidir se roupas devem ser julgadas na nota.",
            "Advertir formalmente o debatedor pela ofensa pessoal e exigir foco nos dados em pauta.",
            "Conceder tempo em dobro para que a bancada prossiga comentando o figurino alheio."
        ],
        "O moderador precisa agir energicamente para conter agressões pessoais e garantir o foco substantivo."
    ),
    # Q25 (E)
    (
        "Afirmar que 'ou a escola compra computadores novos para todos ou seremos analfabetos digitais' encerra qual falha lógica?",
        [
            "Citação inadequada de dados populacionais de países distantes.",
            "Emprego abusivo de jargões técnicos sem explicação compreensível.",
            "Apresentação excessiva de planilhas orçamentárias detalhadas.",
            "Substituição do assunto central por fábulas infantis descontextualizadas.",
            "Falso dilema, pois desconsidera alternativas como laboratórios compartilhados e projetos criativos."
        ],
        "Apresentar apenas duas saídas radicais ignora soluções viáveis e graduais (falso dilema)."
    ),
    # Q26 (A)
    (
        "Qual é a diferença fundamental entre um debatedor de bancada e um participante de mesa-redonda?",
        [
            "O debatedor defende uma tese firme em confronto dialético; o participante coopera unindo olhares.",
            "O debatedor precisa sempre ofender a bancada rival; o participante apenas lê trechos de leis.",
            "O debatedor ignora o cronômetro oficial; o participante fala unicamente quando autorizado pelo público.",
            "O debatedor recusa dados estatísticos; o participante refuta todas as conclusões anteriores.",
            "O debatedor fala em silêncio; o participante da mesa usa microfones de alta sensibilidade."
        ],
        "No debate impera a defesa clara de teses concorrentes; na mesa-redonda vigora a colaboração mútua."
    ),
    # Q27 (B)
    (
        "Em discussão sobre a biblioteca, o aluno diz: 'O empréstimo de livros cresceu 40% após o clube de leitura'. Essa fala apresenta:",
        [
            "Uma agressão disfarçada contra a diretoria anterior da instituição.",
            "Um argumento de evidência quantitativa comprovando o impacto positivo da ação.",
            "Uma generalização precipitada desprovida de qualquer confirmação documental.",
            "Um apelo à piedade sentimental para comover os membros da mesa examinadora.",
            "Uma analogia figurativa comparando os leitores a viajantes solitários no mar."
        ],
        "Apresentar dados percentuais de empréstimos comprovados constitui argumento de evidência factual."
    ),
    # Q28 (C)
    (
        "Durante debate sobre ciclovias, a frase 'vi um garoto cair de bicicleta ontem, logo bicicleta não serve para locomoção' é:",
        [
            "Uma avaliação técnica homologada por engenheiros de tráfego urbano.",
            "Um argumento de analogia comparando bicicletas com trens de alta velocidade.",
            "Uma generalização apressada que julga um meio de transporte por um fato pontual.",
            "Uma diretriz pedagógica fundamentada em parâmetros curriculares oficiais.",
            "Uma prova pericial incontestável expedida por agentes de segurança pública."
        ],
        "Generalizar a utilidade de todo um meio de locomoção com base em uma queda isolada é falácia evidente."
    ),
    # Q29 (D)
    (
        "Por que oradores que dominam a concisão verbal obtêm melhor aproveitamento no debate com tempo curto?",
        [
            "Porque os ouvintes costumam reprovar exposições que empreguem regras gramaticais.",
            "Porque o regulamento das competições proíbe o uso de advérbios de modo.",
            "Porque os jurados atribuem pontuações financeiras para falas breves.",
            "Porque expor o núcleo da tese com precisão evita rodeios e valoriza os minutos disponíveis.",
            "Porque o moderador é obrigado a punir quem ultrapassa vinte palavras por período."
        ],
        "A concisão garante a clareza da tese e a transmissão das justificativas sem desperdiçar o tempo de fala."
    ),
    # Q30 (E)
    (
        "Um debatedor diz: 'Não escutem a proposta de reciclagem do colega porque ele errou a data do aniversário da cidade'. Isso é:",
        [
            "Uma sustentação com dados ecológicos colhidos em usinas de compostagem.",
            "Uma aplicação correta do princípio de autoridade em ambiente educacional.",
            "Uma analogia construtiva sobre o descarte correto de embalagens plásticas.",
            "Uma demonstração documental do baixo índice de triagem de resíduos sólidos.",
            "Uma falácia ad hominem que ataca um deslize de memória em vez de debater o projeto de lixo."
        ],
        "Errar uma data comemorativa não invalida a viabilidade técnica de um projeto de reciclagem (ad hominem)."
    ),
    # Q31 (A)
    (
        "Em qual das opções a seguir o argumento de causa e efeito se sustenta em um vínculo lógico plausível?",
        [
            "Se implantarmos a horta escolar, os estudantes aprenderão ciências vivas e comerão melhor.",
            "Se chover amanhã de manhã, todos os cadernos da biblioteca perderão suas capas.",
            "Se usarmos uniformes azuis, as notas de geografia serão superiores às de matemática.",
            "Se pintarmos os muros de amarelo, pássaros migratórios farão ninhos no telhado das salas.",
            "Se a aula começar com música instrumental, a prova final será cancelada pelo conselho."
        ],
        "A opção 'A' apresenta causalidade direta e coerente entre horta viva, vivência científica e alimentação."
    ),
    # Q32 (B)
    (
        "Um grupo sugere diminuir o consumo de carne na merenda. O rival diz: 'Vocês querem que todos comam capim!'. Esse contra-ataque é:",
        [
            "Uma ponderação científica embasada em tratados internacionais de nutrição infantil.",
            "Uma falácia do espantalho que deforma a sugestão moderada em uma caricatura absurda.",
            "Um consenso ético aprovado pelos representantes dos conselhos comunitários locais.",
            "Um argumento por analogia entre hábitos pastoris e a indústria frigorífica moderna.",
            "Um parecer documental fornecido pela comissão de fiscalização de suprimentos da rede."
        ],
        "Dizer que comer menos carne equivale a 'comer capim' distorce grotescamente a proposição original."
    ),
    # Q33 (C)
    (
        "Qual prática retórica confere maior autoridade e respeito a um orador durante o debate?",
        [
            "Inventar números grandiosos sem indicar a instituição científica responsável pelo estudo.",
            "Interromper o discurso adversário com gritos para parecer corajoso perante o auditório.",
            "Acolher dados verificáveis do adversário e demonstrar por que sua proposta é mais ampla.",
            "Gesticular de modo debochado enquanto o outro apresenta seus argumentos na tribuna.",
            "Sair da sala de forma teatral caso discorde da avaliação emitida pela comissão julgadora."
        ],
        "Reconhecer dados corretos do opositor e integrá-los a uma solução superior demonstra maturidade dialética."
    ),
    # Q34 (D)
    (
        "A afirmativa 'este xarope caseiro cura gripe porque minha avó tomava no interior' baseia-se em:",
        [
            "Parecer farmacêutico expedido pela Agência Nacional de Vigilância Sanitária.",
            "Pesquisa clínica duplo-cega realizada com milhares de voluntários em hospitais.",
            "Argumento de evidência bioquímica atestado por laboratórios universitários.",
            "Apelo à tradição e ao afeto familiar, que não substituem a comprovação científica.",
            "Falso dilema que proíbe o recurso a medicamentos alopáticos industrializados."
        ],
        "O carinho e o costume familiar têm relevância humana, mas não comprovam cientificamente a eficácia médica."
    ),
    # Q35 (E)
    (
        "Qual fala apresenta um argumento de exemplificação verídico e adequado sobre transporte escolar?",
        [
            "Quem usa van escolar tem preguiça de praticar exercícios físicos pela manhã.",
            "O transporte escolar deve acabar porque ninguém comprovou que ele evita resfriados.",
            "Ou compramos vans para todos ou as crianças caminharão trinta quilômetros no barro.",
            "As vans escolares são perfeitas porque funcionam desde a época dos nossos tataravôs.",
            "A cidade vizinha adotou vans municipais e reduziu as faltas escolares em 35% no primeiro semestre."
        ],
        "A opção 'E' relata um caso real com dados mensuráveis que ilustra com clareza o benefício da medida."
    ),
    # Q36 (A)
    (
        "Se um participante declara que 'extraterrestres visitam a Terra porque ninguém provou que eles não existem', ele comete:",
        [
            "Falácia do apelo à ignorância, invertendo erroneamente a obrigação da prova científica.",
            "Demonstração astronômica sólida amparada em dados de satélites orbitais internacionais.",
            "Argumento de autoridade referendado por centros de astrofísica conceituados no mundo.",
            "Analogia perfeita entre fenômenos atmosféricos e lendas do folclore regional brasileiro.",
            "Consenso universal reconhecido pelas comissões científicas da Organização das Nações Unidas."
        ],
        "Exigir que outros provem que algo não existe para tomá-lo como real é falácia de apelo à ignorância."
    ),
    # Q37 (B)
    (
        "De que modo o argumento de consenso se distingue do argumento de evidência factual em discussões éticas?",
        [
            "O consenso agride os debatedores; a evidência ancora-se em mexericos de redes digitais.",
            "O consenso baseia-se em princípios universais compartilhados; a evidência apoia-se em dados empíricos.",
            "O consenso vale apenas para uma família; a evidência factual só existe em poesias clássicas.",
            "O consenso requer testes em tubos de ensaio; a evidência é um palpite puramente intuitivo.",
            "O consenso é vetado pelas regras escolares; a evidência factual é opcional na rodada final."
        ],
        "O consenso invoca valores morais comuns; a evidência factual mobiliza dados numéricos e fatos verificáveis."
    ),
    # Q38 (C)
    (
        "Na preparação de uma mesa-redonda escolar, qual é o benefício de pesquisar a formação dos outros palestrantes?",
        [
            "Descobrir gafes infantis dos convidados para ridicularizá-los durante a apresentação.",
            "Decorar as frases dos participantes para repeti-las antes que eles tenham a palavra.",
            "Entender a área de especialidade de cada um para estruturar falas complementares e harmônicas.",
            "Articular vaias com a torcida estudantil contra os especialistas com posições contrárias.",
            "Danificar preventivamente o microfone daqueles que defendem abordagens científicas novas."
        ],
        "Conhecer os perfis dos debatedores viabiliza um diálogo complementar e interdisciplinar de alto nível."
    ),
    # Q39 (D)
    (
        "Ao identificar que o rival utilizou um falso dilema, qual é a forma técnica recomendada para desconstruí-lo?",
        [
            "Agredir verbalmente o oponente acusando-o de desconhecimento dos manuais de lógica.",
            "Exigir aos gritos que o moderador encerre sumariamente a participação daquela bancada.",
            "Retirar-se da plenária alegando que pessoas inteligentes não toleram raciocínios equivocados.",
            "Demonstrar que a questão não se reduz a dois polos e apresentar os caminhos moderados viáveis.",
            "Concordar fingidamente com o argumento falso para poupar os segundos restantes de fala."
        ],
        "Desarma-se o falso dilema mostrando as opções intermediárias que foram omitidas pela polarização simplista."
    ),
    # Q40 (E)
    (
        "Em um torneio de debate regrado, qual é o impacto de fundamentar as teses em referências bibliográficas seguras?",
        [
            "Diminuir a nota de oralidade por excesso de erudição perante o corpo avaliador.",
            "Provocar o desinteresse da plateia juvenil por recorrer a teorias de livros impressos.",
            "Confundir o cronometrista que não dispõe de formação superior em ciências humanas.",
            "Reduzir o tempo regulamentar concedido à equipe na fase das considerações finais.",
            "Fortalecer a autoridade do argumento, mostrando seriedade e ancoragem em fontes consolidadas."
        ],
        "Bases bibliográficas de prestígio conferem consistência e sustentam os argumentos contra refutações frágeis."
    ),

    # =============================================================
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # =============================================================
    # Q41 (A)
    (
        "A Bancada 1 defende painéis solares na escola citando economia e redução de poluição. A Bancada 2 retruca: 'Vocês querem que a cantina pare de comprar comida para pagar vidro!'. Avalie o confronto.",
        [
            "A Bancada 1 usa evidência concreta, enquanto a Bancada 2 cria uma falácia do espantalho.",
            "As duas bancadas utilizam argumentos de autoridade fundamentados em laudos contábeis.",
            "A Bancada 1 comete apelo à ignorância e a Bancada 2 traça uma analogia equilibrada.",
            "A Bancada 1 comete ataque pessoal e a Bancada 2 respeita as regras de concisão.",
            "As duas equipes incorrem em falácia ad hominem e devem ser advertidas pelo comitê."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A Bancada 1 apresenta dados materiais de economia e preservação ambiental para defender o projeto solar.\n>\n"
            "> - **Etapa 2:** A Bancada 2 deforma grosseiramente a proposta, fingindo que a instalação de energia solar provocará fome na escola (espantalho)."
        )
    ),
    # Q42 (B)
    (
        "O orador diz: 'Estudo da Fundação Oswaldo Cruz mostra que o cérebro adolescente necessita de sono matinal; iniciar as aulas às oito horas aumentará o rendimento escolar'. Julgue a argumentação.",
        [
            "O orador formula um falso dilema entre saúde neurológica e pontualidade escolar.",
            "O orador conjuga argumento de autoridade legítima com relação lógica de causa e efeito.",
            "O orador recorre a apelo à tradição preservando horários estabelecidos no passado.",
            "O orador pratica ataque pessoal contra professores que ministram aulas no primeiro turno.",
            "O orador estrutura uma analogia imprópria comparando jovens a motores industriais."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A citação de uma instituição científica de excelência (Fiocruz) confere solidez ao argumento de autoridade.\n>\n"
            "> - **Etapa 2:** A conexão entre descanso suficiente e melhora da aprendizagem estabelece um nexo causal legítimo e verificável."
        )
    ),
    # Q43 (C)
    (
        "No meio da explanação, o debatedor Alfa afirma: 'O concorrente tem doze anos e não entende nada de segurança escolar'. Como o debatedor Beta deve agir?",
        [
            "Retribuir com ofensas sobre o cansaço mental do adversário para equilibrar os ânimos.",
            "Interromper a fala e exigir que os jurados decidam quem pode permanecer no palco.",
            "Denunciar a falácia pessoal ad hominem e reconduzir a conversa aos dados e propostas do plano.",
            "Retirar-se imediatamente do local e formalizar queixa perante o juizado de menores.",
            "Fabricar dados imaginários para provar que estudantes de doze anos sabem mais que adultos."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O debatedor Beta identifica que a idade cronológica é usada indevidamente para desqualificá-lo (ad hominem).\n>\n"
            "> - **Etapa 2:** Sem descer ao nível das agressões, ele restabelece a serenidade e volta a apresentar os fatos e dados técnicos de segurança."
        )
    ),
    # Q44 (D)
    (
        "Considere: 'Se deixarmos os alunos opinarem sobre o recreio, logo eles mandarão nos professores e a escola fechará'. Que falha retórica ocorreu?",
        [
            "Construção de argumento de consenso baseado em convenções pedagógicas internacionais.",
            "Uso de analogia equilibrada comparando a sala de aula a tribunais de deliberação.",
            "Exposição metódica de evidências colhidas pelo conselho comunitário da unidade.",
            "Falácia da ladeira escorregadia, prevendo desfechos desastrosos e sem nexo a partir de ato simples.",
            "Citação de autoridade legítima extraída de manuais clássicos de psicologia infantil."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O orador toma uma consulta democrática simples (opinar no recreio) como faísca de uma sequência catastrófica inevitável.\n>\n"
            "> - **Etapa 2:** Ele projeta o fechamento da escola sem comprovar nenhuma ligação causal entre a escuta de alunos e o caos institucional."
        )
    ),
    # Q45 (E)
    (
        "Em mesa-redonda sobre coleta seletiva, um químico, um administrador e um catador dialogam sem confrontos. Por que essa dinâmica difere de um debate?",
        [
            "Porque os convidados da mesa são remunerados e os debatedores competem por pontuações.",
            "Porque a mesa autoriza que os participantes manifestem hostilidades contra a plateia.",
            "Porque na mesa-redonda o mediador escolhe a melhor resposta antes do evento começar.",
            "Porque no debate inexistem normas e na mesa-redonda as falas são sorteadas por sorteio.",
            "Porque a mesa-redonda foca na integração cooperativa de saberes sem perdedores nem campeões."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O formato da mesa-redonda não prevê vencedores nem bancadas em oposição formal de ataque e defesa.\n>\n"
            "> - **Etapa 2:** O propósito central é reunir vivências e conhecimentos complementares para enriquecer a solução coletiva de um problema."
        )
    ),
    # Q46 (A)
    (
        "O debatedor 1 cita dados da Unesco sobre leitura. O debatedor 2 rebate: 'Você só defende livros porque é amigo do dono da livraria'. Avalie as falas.",
        [
            "O debatedor 1 apresenta evidência institucional legítima; o debatedor 2 comete ataque pessoal.",
            "Ambos os participantes utilizam falácia do espantalho ao analisar a formação literária.",
            "O primeiro debatedor apela à tradição secular e o segundo propõe uma relação de causa e efeito.",
            "O primeiro constrói falso dilema e o segundo sustenta um consenso ético universal.",
            "Os dois oradores preservam o rigor e a polidez recomendados pelo regulamento da prova."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O primeiro debatedor apoia-se em autoridade e evidência estatística de organismo internacional de prestígio (Unesco).\n>\n"
            "> - **Etapa 2:** O segundo esquiva-se de debater os dados e lança suspeitas sem prova sobre interesses particulares do rival (ad hominem)."
        )
    ),
    # Q47 (B)
    (
        "A declaração 'ou o colégio instala catracas eletrônicas ou bandidos invadirão o prédio amanhã' deve ser classificada criticamente como:",
        [
            "Argumento de analogia comparando o portão escolar com estações metropolitanas de trem.",
            "Falácia de falso dilema, que força escolha extrema e omite opções como portaria humana.",
            "Evidência documental amparada em registros de ocorrências da polícia comunitária.",
            "Citação de autoridade amparada em diretrizes de arquitetura preventiva moderna.",
            "Ataque ad hominem voltado aos funcionários encarregados da segurança dos pátios."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O enunciado simplifica o problema da proteção física a dois caminhos radicais e excludentes.\n>\n"
            "> - **Etapa 2:** Ignora uma multiplicidade de ações eficazes (controle de crachás, portaria atenta, iluminação e rondas escolares)."
        )
    ),
    # Q48 (C)
    (
        "Durante a réplica, um aluno cita o artigo 227 da Constituição Federal (dever de prioridade à infância). Como essa intervenção deve ser julgada?",
        [
            "Como apelo à tradição que impede o debate de propostas inovadoras da atualidade.",
            "Como ataque pessoal indireto aos estudantes que ainda não decoraram as leis nacionais.",
            "Como sustentação válida que une autoridade jurídica suprema a consenso ético e social.",
            "Como falácia do espantalho que deturpa os pontos principais levantados pelo adversário.",
            "Como infração regimental por citar textos jurídicos em competições de oratória jovem."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A Constituição é a lei máxima do ordenamento brasileiro, conferindo peso incontestável de autoridade jurídica.\n>\n"
            "> - **Etapa 2:** A defesa da infância é valor humanitário universalmente partilhado, configurando também argumento de consenso."
        )
    ),
    # Q49 (D)
    (
        "Um debatedor sustenta: 'O professor de física confirmou que a gravidade atrai os corpos para o centro da Terra, logo esse dado é seguro'. Avalie.",
        [
            "O argumento é falho por recorrer a uma autoridade sem formação em biologia celular.",
            "O argumento comete falso dilema ao contrapor a massa terrestre à pressão do ar.",
            "O argumento expressa generalização precipitada colhida em um único experimento caseiro.",
            "O argumento é legítimo pois o profissional possui autoridade técnica na disciplina em questão.",
            "O argumento oculta ataque pessoal contra os alunos que têm dúvidas conceituais de física."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O docente atua formalmente na área de física e detém legitimidade para atestar leis da mecânica clássica.\n>\n"
            "> - **Etapa 2:** O fato citado coincide com a literatura científica universal, tornando a invocação da autoridade totalmente válida."
        )
    ),
    # Q50 (E)
    (
        "Um grupo defende limitar telas à noite com base em dados médicos. O rival replica: 'Vocês querem que vivamos isolados numa caverna!'. Que falha ocorreu?",
        [
            "Apelo à autoridade legítima fundamentado em pesquisas etnográficas em aldeias.",
            "Construção de analogia equilibrada entre costumes tribais e a sociedade conectada.",
            "Demonstração objetiva de causa e consequência extraída de exames laboratoriais.",
            "Invocação de consenso ético fundamentado na Carta dos Direitos Digitais das Crianças.",
            "Falácia do espantalho, que caricaturou o limite noturno de telas transformando-o em isolamento primitivo."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A sugestão inicial tratava somente de higiene do sono e moderação noturna com suporte em pareceres de saúde.\n>\n"
            "> - **Etapa 2:** O adversário cria uma fantasia absurda ('viver numa caverna') para zombar da proposta sem responder aos fatos médicos."
        )
    ),
    # Q51 (A)
    (
        "A bancada diz: 'Na escola vizinha, o recreio monitorado reduziu o vandalismo em 50%, atestando a eficácia pedagógica'. Avalie a lógica.",
        [
            "A bancada associa argumento por exemplificação a dados de evidência estatística concreta.",
            "A bancada incorre em falso dilema forçando o público a escolher entre jogos ou estudos.",
            "A bancada comete falácia pessoal desqualificando os inspetores de alunos do colégio.",
            "A bancada recorre a apelo à ignorância por não exibir filmagens completas dos intervalos.",
            "A bancada comete apelo à tradição afirmando que velhos jogos devem substituir a tecnologia."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A menção a uma experiência vivenciada com sucesso em escola equivalente funciona como argumento de exemplificação.\n>\n"
            "> - **Etapa 2:** A apresentação do percentual numérico auditado (redução de 50%) agrega o peso persuasivo da evidência material."
        )
    ),
    # Q52 (B)
    (
        "A fala 'ele defende a reforma da quadra só para se exibir para a namorada' deve ser rebatida por meio de qual procedimento?",
        [
            "Pedir ao público que vote sobre qual debatedor possui maior carisma no plenário.",
            "Mostrar que a fala comete falácia ad hominem e reconduzir a conversa aos dados da obra.",
            "Estimular a bancada ofendida a responder com acusações similares contra o oponente.",
            "Declarar que obras escolares dispensam orçamentos e dependem apenas de vontade.",
            "Noticiar falsamente que a reforma já foi suspensa para encerrar o debate na hora."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** Expor que atribuir motivações afetivas subjetivas não altera a real necessidade física e estrutural da reforma da quadra.\n>\n"
            "> - **Etapa 2:** Retomar a análise técnica dos custos, dos riscos de pisos rachados e dos benefícios das práticas de esportes para os jovens."
        )
    ),
    # Q53 (C)
    (
        "Analise: 'Três amigos meus que praticam natação tiraram nota dez em redação; portanto, a natação garante notas máximas'. Que diagnóstico se aplica?",
        [
            "Demonstração lógica rigorosa com valor dedutivo inquestionável.",
            "Argumento de consenso sobre a importância universal da prática de natação.",
            "Falácia de generalização apressada que converte três casos particulares em lei geral.",
            "Falácia do espantalho gerada contra os praticantes de outros esportes coletivos.",
            "Analogia equilibrada comparando os estilos de nado com a estrutura dos parágrafos."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Uma amostragem restrita a três conhecidos não possui representatividade metodológica suficiente para autorizar uma conclusão ampla.\n>\n"
            "> - **Etapa 2:** O orador ignora outros determinantes do sucesso na redação (leitura diária, estudo e orientação pedagógica)."
        )
    ),
    # Q54 (D)
    (
        "O debatedor 1 calcula que o projeto custará cinquenta reais por estudante. O debatedor 2 grita: 'Você quer quebrar a escola!'. Como o moderador age?",
        [
            "Apoia o debatedor 2 pelo uso de figuras dramáticas que entusiasmam o auditório.",
            "Deixa o debatedor 2 gritar até o fim do tempo por entender que discussões são livres.",
            "Determina que temas financeiros sejam decididos exclusivamente por professores.",
            "Adverte o debatedor 2 pela hostilidade e exige foco no exame das planilhas de custo.",
            "Cancela o evento e declara a derrota das duas bancadas sem ouvir as considerações."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O mediador desempenha seu papel de fiscal das regras, proibindo acusações vazias e destemperos vocais na plenária.\n>\n"
            "> - **Etapa 2:** Ele exige que as divergências contábeis sejam fundamentadas em documentos e valores materiais discriminados."
        )
    ),
    # Q55 (E)
    (
        "Um orador diz: 'Se não jogarmos basquete todo sábado, o sedentarismo vencerá e o colégio acabará processado'. Como avaliar essa colocação?",
        [
            "Exemplo autêntico de autoridade médica embasado em relatórios de cardiologistas.",
            "Exemplo de analogia perfeita entre atletas amadores e ligas profissionais do país.",
            "Evidência documental fundamentada em processos judiciais da vara da infância.",
            "Consenso universal apoiado nas diretrizes curriculares do Ministério da Educação.",
            "Falso dilema somado à ladeira escorregadia, prevendo punições sem conexão com o fato."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O orador reduz o combate ao sedentarismo a uma única modalidade e a um único dia da semana (falso dilema).\n>\n"
            "> - **Etapa 2:** Ele projeta uma ameaça jurídica fantaciosa e improvável para coagir a assembleia pelo medo (ladeira escorregadia)."
        )
    ),
    # Q56 (A)
    (
        "Um debatedor expõe: 'Dados da Unesco mostram que ler quinze minutos diários amplia o léxico em 20%; logo, a biblioteca melhora a redação'. Julgue a sustentação.",
        [
            "A sustentação é sólida, integrando autoridade prestigiada, métrica factual e coerência causal.",
            "A argumentação comete ataque pessoal aos alunos que priorizam atividades atléticas.",
            "A argumentação apoia-se em apelo à ignorância por omitir os nomes de todos os pesquisadores.",
            "A sustentação formula falácia do espantalho caricaturando o uso de tecnologias digitais.",
            "A fala comete apelo à tradição ao exigir a leitura de obras clássicas impressas em papel."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O expositor ancora seus argumentos no renome de uma instituição educacional global de primeira linha (Unesco).\n>\n"
            "> - **Etapa 2:** O enriquecimento vocabular comprovado em percentual relaciona-se logicamente à qualificação da produção textual."
        )
    ),
    # Q57 (B)
    (
        "O debatedor Alfa diz que o cinema escolar não funciona porque ninguém provou cientificamente sua utilidade. Como a bancada Beta rebate?",
        [
            "Concorda com Alfa e encerra as atividades de projeção de filmes no auditório.",
            "Mostra que Alfa comete apelo à ignorância e apresenta pesquisas sobre o audiovisual na educação.",
            "Ofende Alfa dizendo que a família dele nunca comprou ingressos para salas de cinema.",
            "Exige que filmes substituam cem por cento dos livros em todas as disciplinas escolares.",
            "Alega que os irmãos Lumière criaram o cinema há mais de um século e são inquestionáveis."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A bancada Beta evidencia que alegar falta de conhecimento pessoal sobre provas não equivale a demonstrar ineficácia pedagógica.\n>\n"
            "> - **Etapa 2:** Em seguida, apresenta evidências empíricas e artigos educacionais que comprovam o desenvolvimento do pensamento crítico pelo cinema."
        )
    ),
    # Q58 (C)
    (
        "Dizer que 'a garrafa de vidro na cantina é melhor porque nossos avós já usavam nos anos cinquenta' merece qual julgamento crítico?",
        [
            "É evidência moderna obtida em ensaios laboratoriais de engenharia de materiais.",
            "É argumento de autoridade referendado pela associação nacional de sanitaristas.",
            "É apelo à tradição, que julga pela antiguidade sem avaliar riscos de quebras e ferimentos.",
            "É falácia do espantalho que deforma a fabricação de polímeros vegetais ecológicos.",
            "É analogia rigorosa comparando garrafas de cantina a ampolas de vacinas estéreis."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O orador toma o hábito de épocas passadas como padrão exclusivo de excelência para os dias contemporâneos.\n>\n"
            "> - **Etapa 2:** Ele despreza os perigos práticos de acidentes com vidro quebrado no ambiente de recreio de uma escola com centenas de crianças."
        )
    ),
    # Q59 (D)
    (
        "Um grupo alega: 'O grêmio da escola vizinha criou jogos no recreio e baixou brigas em 60%; como somos semelhantes, teremos êxito igual'. Avalie.",
        [
            "A argumentação comete infração técnica por citar instituições com nomes diferentes.",
            "A argumentação comete ataque pessoal aos alunos que apreciam jogos eletrônicos individuais.",
            "A argumentação cria falso dilema entre competições poliesportivas ou brigas no pátio.",
            "A argumentação conjuga analogia proporcional e exemplificação real fundamentada em dados.",
            "A argumentação comete apelo à ignorância por não exibir transmissões ao vivo da escola vizinha."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A comparação apoia-se em atributos semelhantes entre os dois colégios (faixa etária, público e porte predial análogos).\n>\n"
            "> - **Etapa 2:** O dado concreto documentado de pacificação serve como elemento persuasivo legítimo para respaldar a adoção da medida."
        )
    ),
    # Q60 (E)
    (
        "Ao concluir sua fala, a bancada afirma: 'Ouvimos as divergências e provamos com censo, pareceres e exemplos que nossa tese é justa'. Julgue o fecho.",
        [
            "Uma manobra para tentar ocultar agressões pessoais sob vocabulário fingido.",
            "Uma falácia de apelo à tradição que obriga a assembleia a repetir normas antigas.",
            "Um falso dilema que reduz as conclusões a uma batalha entre o bem e o mal.",
            "Uma ladeira escorregadia que ameaça a comissão avaliadora com paralisações.",
            "Uma síntese que combina postura democrática com convergência de múltiplos argumentos legítimos."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O grupo demonstra respeito cívico e maturidade ao acolher o contraditório sem recorrer a ressentimentos ou ofensas.\n>\n"
            "> - **Etapa 2:** Ele amarra as evidências factuais, as autoridades técnicas e os exemplos de forma harmoniosa para consolidar sua posição final."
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

    # 2. Comprimento e termos
    termos_proibidos = [
        "consubstancia", "prerrogativa", "prescinde", "inexorável", "efêmera",
        "estamental", "macroeconômico", "deixis", "dêitico", "oração reduzida",
        "mesóclise", "dicotomia", "R$"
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
unidade_temática: "Campo de Atuação na Vida Pública"
objeto_de_conhecimento: "O Debate Regrado e a Mesa-Redonda: Moderação, Argumentação Lógica, Tipos de Argumento e Desconstrução de Falácias"
habilidades: "EF67LP14, EF69LP13, EF69LP15"
ebook_fonte: "ef67lp14-ef69lp13-debate-regrado.md"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
distribuicao_gabarito: "12 A, 12 B, 12 C, 12 D, 12 E"
tempo_estimado_resolucao: "120-150 minutos"
status_de_revisao: "Homologado"
fonte_bibliografica: "ARISTÓTELES. Retórica. Tradução de Edson Bini. São Paulo: Edipro, 2011; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; GARCIA, Othon M. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: FGV, 2010; HABERMAS, Jürgen. Teoria da Ação Comunicativa. São Paulo: WMF Martins Fontes, 2012; PERELMAN, Chaïm; OLBRECHTS-TYTECA, Lucie. Tratado da Argumentação: A Nova Retórica. 3. ed. São Paulo: Martins Fontes, 2014; WESTON, Anthony. A Construção do Argumento. São Paulo: Martins Fontes, 2009."
---

# Banco de Exercícios: O Debate Regrado, Argumentação e Falácias Lógicas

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
        tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP14, EF69LP13, EF69LP15 | dificuldade: {dif} | objeto: debate-regrado-argumentacao -->\n"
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

1. ARISTÓTELES. **Retórica**. Tradução de Edson Bini. São Paulo: Edipro, 2011.
2. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
3. GARCIA, Othon M. **Comunicação em Prosa Moderna**. 27. ed. Rio de Janeiro: Editora FGV, 2010.
4. HABERMAS, Jürgen. **Teoria da Ação Comunicativa**. São Paulo: WMF Martins Fontes, 2012.
5. PERELMAN, Chaïm; OLBRECHTS-TYTECA, Lucie. **Tratado da Argumentação: A Nova Retórica**. 3. ed. São Paulo: Martins Fontes, 2014.
6. WESTON, Anthony. **A Construção do Argumento**. São Paulo: Martins Fontes, 2009.
"""

    return header + "".join(body) + footer

if __name__ == "__main__":
    validar_regras()
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 14!")

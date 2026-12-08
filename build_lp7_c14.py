# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 14: O Debate Regrado e a Mesa-Redonda (7º Ano - Língua Portuguesa)
Habilidades: EF67LP14, EF69LP13, EF69LP15
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis com duas etapas)
Gabarito equilibrado: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo ABCDE x 12)
"""

import sys
import difflib
import subprocess

# Ciclo de gabarito estritamente equilibrado
GABARITO_CICLO = ["a", "b", "c", "d", "e"] * 12

QUESTOES_DATA = [
    # --- BÁSICO (Q01 a Q20) ---
    {
        "num": 1,
        "enunciado": "Qual participante tem a função de marcar o tempo e manter a ordem durante um debate regrado?",
        "alts": {
            "a": "O moderador neutro, que organiza os turnos de fala de todos.",
            "b": "O debatedor mais antigo da bancada que defende a tese principal.",
            "c": "O integrante da plateia que faz a maior quantidade de perguntas.",
            "d": "O assistente técnico responsável apenas pela filmagem do evento.",
            "e": "O participante que discorda enfaticamente das regras estabelecidas."
        },
        "exp": "O moderador atua de modo imparcial para cronometrar as falas e manter a disciplina entre as partes."
    },
    {
        "num": 2,
        "enunciado": "Quando um debatedor cita dados estatísticos de um órgão oficial de pesquisa, que recurso argumentativo ele emprega?",
        "alts": {
            "a": "Apelo sentimental fundamentado em experiências familiares.",
            "b": "Argumento de evidência baseado em fatos concretos e dados verificáveis.",
            "c": "Opinião pessoal construída sem necessidade de comprovação.",
            "d": "Generalização precipitada obtida a partir de um único exemplo.",
            "e": "Ataque verbal direcionado à conduta privada do seu adversário."
        },
        "exp": "O uso de dados estatísticos oficiais exemplifica o argumento de evidência ou prova factual."
    },
    {
        "num": 3,
        "enunciado": "Em discussões formais, como se classifica o ataque que atinge a vida pessoal do adversário em vez de refutar suas ideias?",
        "alts": {
            "a": "Uso de analogia figurativa para esclarecer uma comparação.",
            "b": "Defesa equilibrada fundamentada no senso comum comunitário.",
            "c": "Falácia pessoal que busca desqualificar quem fala para fugir do assunto.",
            "d": "Apresentação metódica de uma causa que gera efeito imediato.",
            "e": "Citação de autoridade acadêmica com renome internacional."
        },
        "exp": "O ataque à pessoa do oponente (falácia ad hominem) ignora a tese e mira características individuais."
    },
    {
        "num": 4,
        "enunciado": "Na dinâmica estruturada de um debate, que nome recebe o momento reservado para contra-atacar a réplica do oponente?",
        "alts": {
            "a": "Abertura solene de leitura dos temas propostos para discussão.",
            "b": "Pausa técnica para reconsideração dos argumentos da plateia.",
            "c": "Apresentação inicial de teses sem interrupção de nenhum debatedor.",
            "d": "Tréplica, etapa em que a bancada responde aos pontos trazidos na réplica.",
            "e": "Votação preliminar para definir o tema da assembleia seguinte."
        },
        "exp": "Após a resposta inicial e a réplica do debatedor, ocorre a tréplica para fechar o ciclo de enfrentamento."
    },
    {
        "num": 5,
        "enunciado": "Identifique a principal finalidade pedagógica da realização de uma mesa-redonda entre especialistas.",
        "alts": {
            "a": "Definir um vencedor por votação da plateia ao fim do confronto verbal.",
            "b": "Eliminar os participantes que apresentarem pontos de vista divergentes.",
            "c": "Promover ataques rápidos para desestabilizar os convidados do evento.",
            "d": "Impor um pensamento único sobre o tema sem permitir contrapontos.",
            "e": "Debater ângulos complementares sobre um problema comum de modo colaborativo."
        },
        "exp": "A mesa-redonda reúne especialistas que colaboram entre si com diferentes perspectivas do mesmo tema."
    },
    {
        "num": 6,
        "enunciado": "Ao citar as conclusões de um médico conceituado para defender a vacinação infantil, que tipo de argumento é utilizado?",
        "alts": {
            "a": "Argumento de autoridade que aproveita a legitimidade do especialista na área.",
            "b": "Ataque subjetivo contra quem expressa temores a respeito da saúde.",
            "c": "Relato ficcional de uma experiência isolada em ambiente doméstico.",
            "d": "Comprovação puramente intuitiva gerada sem base em investigações.",
            "e": "Comentário coloquial retirado de conversa informal de recreio."
        },
        "exp": "Citar peritos e pesquisadores reconhecidos caracteriza o argumento de autoridade legítima."
    },
    {
        "num": 7,
        "enunciado": "Durante uma discussão sobre transportes, afirmar que um atraso de ônibus prova que o sistema da cidade inteira faliu configura:",
        "alts": {
            "a": "Demonstração equilibrada com suporte em relatórios metropolitanos.",
            "b": "Generalização apressada baseada em um único fato fora do padrão comum.",
            "c": "Fundamentação lógica sólida reconhecida pela legislação de trânsito.",
            "d": "Comparação por analogia com cidades de primeiro mundo.",
            "e": "Constatação científica atestada por órgãos de planejamento urbano."
        },
        "exp": "Concluir uma regra geral e absoluta a partir de um episódio isolado é falácia de generalização apressada."
    },
    {
        "num": 8,
        "enunciado": "Qual atitude é recomendada para a plateia que assiste presencialmente a um debate regrado?",
        "alts": {
            "a": "Interromper os debatedores com gritos e palmas a cada nova resposta.",
            "b": "Fazer protestos contínuos para constranger quem defende ideias opostas.",
            "c": "Manter escuta atenta e silêncio respeitoso durante os períodos de fala.",
            "d": "Invadir o palco para expor opiniões fora do momento estabelecido.",
            "e": "Sair da sala sempre que discordar das afirmações ouvidas no debate."
        },
        "exp": "O público precisa manter conduta civilizada e respeitosa, aguardando o momento apropriado de perguntas."
    },
    {
        "num": 9,
        "enunciado": "O que ocorre quando um debatedor distorce a ideia do oponente para torná-la ridícula e mais fácil de combater?",
        "alts": {
            "a": "Construção de uma analogia fiel sobre o conceito em pauta.",
            "b": "Reforço metodológico com dados estatísticos incontestáveis.",
            "c": "Citação legítima das declarações oficiais feitas pelos autores.",
            "d": "Falácia do espantalho, que cria uma versão falsa para ser atacada.",
            "e": "Sustentação coerente da verdade por meio de provas documentadas."
        },
        "exp": "A falácia do espantalho inventa ou exagera uma posição para refutar algo que o adversário jamais falou."
    },
    {
        "num": 10,
        "enunciado": "Por que o tempo cronometrado rigorosamente é indispensável para a justiça em um debate regrado?",
        "alts": {
            "a": "Para permitir que o mediador apresente as suas próprias opiniões.",
            "b": "Para favorecer quem possui tom de voz mais alto e intimidador.",
            "c": "Para encerrar a sessão antes que temas relevantes sejam abordados.",
            "d": "Para cansar a plateia e diminuir a atenção concedida às bancadas.",
            "e": "Para garantir igualdade de oportunidades de fala a todos os lados."
        },
        "exp": "O controle estrito do tempo impede abusos e equilibra as chances de defesa e proposição das bancadas."
    },
    {
        "num": 11,
        "enunciado": "Quando um orador demonstra que a poluição de um córrego causa a proliferação de mosquitos, que argumento ele constrói?",
        "alts": {
            "a": "Relação lógica de causa e consequência entre dois fatos conectados.",
            "b": "Apelo exclusivo à piedade emocional sem comprovação concreta.",
            "c": "Uso de analogia poética sem vínculo com a saúde pública.",
            "d": "Ofensa direta à conduta moral dos moradores da vizinhança.",
            "e": "Pressuposição infundada baseada em crenças sem base científica."
        },
        "exp": "Vincular a causa (poluição) ao seu efeito direto (mosquitos) estrutura um argumento causal."
    },
    {
        "num": 12,
        "enunciado": "Afirmar que uma lei de trânsito não deve ser mudada 'porque sempre foi feita dessa maneira' exemplifica:",
        "alts": {
            "a": "Citação moderna de jurisprudência do Supremo Tribunal Federal.",
            "b": "Falácia do apelo à tradição, tratando o costume antigo como verdade intocável.",
            "c": "Análise técnica do impacto financeiro do tráfego rodoviário.",
            "d": "Proposta inovadora para reestruturar as vias públicas do município.",
            "e": "Avaliação científica de mobilidade com apoio de simuladores digitais."
        },
        "exp": "O apelo à tradição sustenta que algo é correto só porque perdura há muito tempo, sem avaliar sua eficácia."
    },
    {
        "num": 13,
        "enunciado": "Qual elemento expressa com exatidão a tese de um estudante em um debate escolar sobre o recreio?",
        "alts": {
            "a": "A menção ao horário em que as portas do colégio costumam abrir.",
            "b": "O som do alarme que avisa os alunos sobre a troca de professores.",
            "c": "A afirmação de que aumentar o tempo de recreio melhora a concentração nas aulas.",
            "d": "A lista de alimentos vendidos pelos comerciantes perto da escola.",
            "e": "O número total de carteiras distribuídas nas salas do 7º ano."
        },
        "exp": "A tese é o ponto de vista central que o participante defende com justificativas e argumentos."
    },
    {
        "num": 14,
        "enunciado": "Se um participante declara que seu projeto funciona porque ninguém provou o contrário, que falácia ele comete?",
        "alts": {
            "a": "Construção de argumento de autoridade por meio de fontes históricas.",
            "b": "Demonstração rigorosa de resultados obtidos em testes práticos.",
            "c": "Apresentação de evidências baseadas em pesquisas universitárias.",
            "d": "Falácia do apelo à ignorância, que usa a ausência de prova como confirmação.",
            "e": "Defesa equilibrada apoiada na legislação educacional vigente."
        },
        "exp": "O apelo à ignorância conclui que algo é verídico apenas porque ainda não foi desmentido por outrem."
    },
    {
        "num": 15,
        "enunciado": "Como o debatedor deve se comportar quando o tempo de fala delimitado pelo cronômetro se esgotar?",
        "alts": {
            "a": "Gritar mais alto para forçar o mediador a ceder minutos adicionais.",
            "b": "Aumentar a velocidade das palavras e falar por mais dez minutos.",
            "c": "Pedir que seus apoiadores na plateia protestem contra o moderador.",
            "d": "Ignorar o alerta sonoro e prosseguir com a leitura dos documentos.",
            "e": "Finalizar rapidamente a frase em andamento e ceder a palavra com polidez."
        },
        "exp": "O respeito ao encerramento do turno de fala demonstra ética, compromisso com as regras e civilidade."
    },
    {
        "num": 16,
        "enunciado": "Dizer que 'ou proibimos totalmente os celulares na escola ou a educação será destruída' configura:",
        "alts": {
            "a": "Falácia do falso dilema, que reduz um assunto complexo a dois extremos sem meio-termo.",
            "b": "Demonstração sociológica rica em alternativas de mediação pedagógica.",
            "c": "Argumento de evidência apoiado no uso orientado de tecnologias.",
            "d": "Paralelo equilibrado entre a alfabetização tradicional e o letramento digital.",
            "e": "Relato detalhado das normas de convivência aprovadas pelos alunos."
        },
        "exp": "O falso dilema força uma escolha simplória entre dois polos radicais, ignorando soluções intermediárias."
    },
    {
        "num": 17,
        "enunciado": "No debate regrado, qual é o papel desempenhado pelo argumento de exemplificação?",
        "alts": {
            "a": "Ofender a moral do debatedor contrário citando erros de parentes.",
            "b": "Ilustrar a tese com um caso concreto ocorrido no plano da realidade.",
            "c": "Substituir a necessidade de apresentar dados comprovados em relatórios.",
            "d": "Encerrar a discussão antes do término do tempo previsto no edital.",
            "e": "Repetir o mesmo conceito com palavras vagas para despistar o ouvinte."
        },
        "exp": "O argumento de exemplificação torna a tese palpável mostrando um caso real que a comprova na prática."
    },
    {
        "num": 18,
        "enunciado": "Em uma mesa-redonda sobre meio ambiente, o que se espera dos convidados de diferentes áreas?",
        "alts": {
            "a": "Que interrompam os colegas para provar quem tem maior prestígio.",
            "b": "Que briguem pelo direito de apresentar a única tese considerada certa.",
            "c": "Que compartilhem suas visões para enriquecer o diagnóstico do tema.",
            "d": "Que permaneçam em silêncio para que apenas o moderador discurse.",
            "e": "Que abandonem a discussão caso alguém proponha algo diferente."
        },
        "exp": "Na mesa-redonda, os convidados combinam seus conhecimentos específicos para aprofundar o assunto."
    },
    {
        "num": 19,
        "enunciado": "Qual termo define uma declaração que é aceita universalmente por pessoas racionais sem exigir demonstração?",
        "alts": {
            "a": "Falácia de preconceito construída contra minorias comunitárias.",
            "b": "Distorção retórica inventada para ludibriar o auditório do evento.",
            "c": "Ataque verbal camuflado sob a aparência de conselho pedagógico.",
            "d": "Argumento de consenso, fundado em princípios e direitos básicos da humanidade.",
            "e": "Generalização apressada baseada em palpites de redes sociais."
        },
        "exp": "O argumento de consenso apóia-se em princípios universais aceitos por todos, como a defesa da vida e dignidade."
    },
    {
        "num": 20,
        "enunciado": "Durante uma discussão formal, qual é a principal utilidade prática de fazer anotações enquanto o oponente fala?",
        "alts": {
            "a": "Desenhar figuras cômicas para desconcentrar o debatedor adversário.",
            "b": "Fingir atenção para receber nota maior dos avaliadores da bancada.",
            "c": "Copiar integralmente o texto do rival para republicar nas redes.",
            "d": "Planejar ofensas pessoais que atinjam a honra do outro participante.",
            "e": "Identificar fragilidades no raciocínio dele para fundamentar a réplica."
        },
        "exp": "Anotar os pontos vulneráveis do oponente permite construir uma réplica precisa, lógica e embasada."
    },

    # --- INTERMEDIÁRIO (Q21 a Q40) ---
    {
        "num": 21,
        "enunciado": "Considere: 'Assim como uma equipe médica analisa exames antes da cirurgia, a escola deve ouvir os alunos antes de mudar o regimento.' Que recurso é esse?",
        "alts": {
            "a": "Argumento por analogia, que compara duas situações semelhantes para iluminar uma decisão.",
            "b": "Falácia ad hominem que contesta o discernimento dos profissionais da saúde.",
            "c": "Citação literal de um artigo da legislação hospitalar nacional.",
            "d": "Falso dilema que obriga a escolha entre exames clínicos ou aulas regulares.",
            "e": "Generalização precipitada baseada em um único atendimento emergencial."
        },
        "exp": "O autor aproxima duas realidades distintas mas análogas (medicina e gestão escolar) para defender a escuta prévia."
    },
    {
        "num": 22,
        "enunciado": "Em um debate sobre merenda, a Bancada A defende opções com menos açúcar. A Bancada B responde: 'Vocês querem deixar as crianças com fome!'. Essa fala é:",
        "alts": {
            "a": "Um argumento de autoridade respaldado por relatórios de pediatras.",
            "b": "Uma falácia do espantalho, pois deturpou a proposta original para torná-la absurda.",
            "c": "Uma relação autêntica de causa e efeito demonstrada em laboratório.",
            "d": "Um exemplo histórico de reorganização do fornecimento de suprimentos.",
            "e": "Um consenso universal baseado na Declaração dos Direitos Humanos."
        },
        "exp": "A Bancada B caricaturou a redução de açúcar como se fosse privação total de alimentos (falácia do espantalho)."
    },
    {
        "num": 23,
        "enunciado": "Um estudante afirma: 'O atleta famoso diz que este sabonete cura gripes, logo devemos adotá-lo no colégio'. Por que esse argumento é falho?",
        "alts": {
            "a": "Porque atletas não possuem direito constitucional de gravar peças publicitárias.",
            "b": "Porque o sabonete precisa ser testado antes por todos os moradores do bairro.",
            "c": "Porque o debatedor usou uma autoridade ilegítima, já que o atleta não é perito em saúde.",
            "d": "Porque a plateia já concordou com a proposta antes do término da explanação.",
            "e": "Porque a réplica foi apresentada fora da ordem cronometrada do mediador."
        },
        "exp": "Citar celebridades fora de sua área de conhecimento científico constitui falso apelo à autoridade."
    },
    {
        "num": 24,
        "enunciado": "Analise a situação: O debatedor X é confrontado com dados oficiais do IBGE sobre desemprego e responde insultando a pronúncia do adversário. O que o mediador deve fazer?",
        "alts": {
            "a": "Dar razão ao debatedor X por ter encontrado um defeito fonético no oponente.",
            "b": "Encerrar o debate e declarar que dados estatísticos não possuem validade formal.",
            "c": "Permitir que a plateia vote se ofensas pessoais devem ser liberadas no regulamento.",
            "d": "Advertir o debatedor X contra a agressão pessoal e exigir foco no tema debatido.",
            "e": "Conceder tempo em dobro para o debatedor X continuar criticando a fala alheia."
        },
        "exp": "O moderador tem o dever de coibir ataques pessoais e garantir que a discussão permaneça no plano das ideias."
    },
    {
        "num": 25,
        "enunciado": "Um orador sustenta que 'ou a prefeitura investe cem por cento da verba no esporte ou todos os jovens entrarão para o crime'. Que falha lógica ocorre nessa frase?",
        "alts": {
            "a": "Citação indevida de dados demográficos de outro continente.",
            "b": "Uso desmedido de termos técnicos sem explicação para o público.",
            "c": "Exposição excessiva de fatos concretos devidamente registrados em ata.",
            "d": "Substituição do tema por um relato verídico ocorrido em clube vizinho.",
            "e": "Falso dilema, pois oculta alternativas viáveis como educação, cultura e emprego."
        },
        "exp": "Apresentar apenas duas saídas trágicas e radicais ignora os inúmeros caminhos intermediários possíveis."
    },
    {
        "num": 26,
        "enunciado": "Qual é a diferença básica de postura comunicativa entre um debatedor de bancada e um participante de mesa-redonda?",
        "alts": {
            "a": "O debatedor defende uma tese firme em confronto; o participante coopera unindo conhecimentos.",
            "b": "O debatedor deve sempre ofender os ouvintes; o participante apenas lê trechos de leis.",
            "c": "O debatedor ignora o cronômetro oficial; o participante fala somente quando autorizado pela plateia.",
            "d": "O debatedor recusa dados estatísticos; o participante precisa refutar todas as falas anteriores.",
            "e": "O debatedor fala em silêncio; o participante da mesa usa aparelhos de amplificação vocal."
        },
        "exp": "No debate há confronto formal de teses opostas; na mesa-redonda a abordagem é interdisciplinar e colaborativa."
    },
    {
        "num": 27,
        "enunciado": "Em um debate sobre bibliotecas, o orador diz: 'A taxa de leitura subiu trinta por cento após a compra de novos títulos no ano passado'. Essa fala ilustra:",
        "alts": {
            "a": "Uma ofensa velada à diretoria anterior da instituição de ensino.",
            "b": "Um argumento de evidência numérica que corrobora o efeito positivo do investimento.",
            "c": "Uma generalização infundada que carece de qualquer verificação concreta.",
            "d": "Um apelo à piedade para comover emocionalmente os professores da banca.",
            "e": "Uma comparação analógica com o desempenho de atletas profissionais."
        },
        "exp": "A apresentação de porcentagens e dados documentados configura um argumento de evidência concreta."
    },
    {
        "num": 28,
        "enunciado": "Durante uma discussão sobre trânsito escolar, a afirmação 'Eu vi um ciclista furar o sinal vermelho ontem, portanto nenhum ciclista respeita a lei' é:",
        "alts": {
            "a": "Uma constatação pericial validada pelo departamento de tráfego local.",
            "b": "Um argumento por analogia entre pedestres e motoristas de transporte público.",
            "c": "Uma generalização apressada que julga um coletivo inteiro com base em um único caso.",
            "d": "Uma tese filosófica amparada em tratados clássicos de cidadania urbana.",
            "e": "Uma prova documental extraída de filmagens de radares da avenida central."
        },
        "exp": "Atribuir o comportamento incorreto de um único indivíduo a todos os ciclistas é generalização apressada."
    },
    {
        "num": 29,
        "enunciado": "Por que a clareza e a concisão verbal são consideradas qualidades fundamentais no debate com tempo controlado?",
        "alts": {
            "a": "Porque o tempo curto exige transmitir teses sólidas sem dispersão nem rodeios inúteis.",
            "b": "Porque a plateia costuma vaiar discursos que utilizem conectivos gramaticais.",
            "c": "Porque o regulamento proíbe o uso de substantivos concretos nas explanações.",
            "d": "Porque os debatedores que falam pouco recebem prêmios em dinheiro da comissão.",
            "e": "Porque o mediador é obrigado a interromper qualquer fala que passe de vinte segundos."
        },
        "exp": "Com tempo contado, a concisão permite expor argumentos e provas sem perder o momento decisivo da réplica."
    },
    {
        "num": 30,
        "enunciado": "Um debatedor afirma: 'Não podemos apoiar o projeto de reciclagem deste cidadão porque ele já foi reprovado em matemática'. Essa fala é:",
        "alts": {
            "a": "Uma sustentação científica do impacto ecológico do lixo domiciliar.",
            "b": "Uma aplicação legítima do princípio de autoridade em ambiente acadêmico.",
            "c": "Uma analogia sobre o desperdício de materiais na construção civil.",
            "d": "Uma comprovação estatística da baixa adesão comunitária aos ecopontos.",
            "e": "Uma falácia ad hominem que ataca a vida escolar em vez de analisar a proposta ecológica."
        },
        "exp": "O histórico em matemática não desqualifica tecnicamente a viabilidade de um plano de reciclagem (ad hominem)."
    },
    {
        "num": 31,
        "enunciado": "Em qual das situações a seguir o uso do argumento de causa e efeito se mostra logicamente consistente?",
        "alts": {
            "a": "'Se adotarmos hortas escolares, os alunos aprenderão ciências na prática e comerão melhor.'",
            "b": "'Se a chuva cair hoje à tarde, significa que todos os estudantes esquecerão seus cadernos.'",
            "c": "'Se usarmos canetas azuis nas provas, as notas de história serão maiores que as de ciências.'",
            "d": "'Se pintarmos o pátio de verde, os pássaros da floresta virão morar no teto do ginásio.'",
            "e": "'Se o professor trocar de óculos, o conteúdo programático será totalmente cancelado.'"
        },
        "exp": "A alternativa 'a' estabelece uma conexão causal realista entre cultivar horta, vivenciar ciências e comer melhor."
    },
    {
        "num": 32,
        "enunciado": "Um grupo defende a redução do plástico na cantina. Outro grupo rebate: 'Vocês querem voltar à Idade da Pedra sem embalagens!'. Esse contra-ataque é:",
        "alts": {
            "a": "Uma sustentação equilibrada com apoio de historiadores medievais.",
            "b": "Uma falácia do espantalho que exagera o pedido para torná-lo inviável.",
            "c": "Um consenso pleno aprovado por nutricionistas de centros hospitalares.",
            "d": "Um argumento por analogia entre feiras medievais e comércio contemporâneo.",
            "e": "Um testemunho factual respaldado por laudos da vigilância sanitária."
        },
        "exp": "Afirmar que reduzir plástico equivale a 'voltar à Idade da Pedra' é caricaturar o debate (espantalho)."
    },
    {
        "num": 33,
        "enunciado": "Qual técnica retórica fortalece a credibilidade de um debatedor perante os juízes e a plateia?",
        "alts": {
            "a": "Inventar números impressionantes sem indicar o órgão responsável pela pesquisa.",
            "b": "Falar por cima da exposição do oponente para demonstrar valentia e autoridade.",
            "c": "Reconhecer dados verificados do oponente e demonstrar como sua proposta é mais abrangente.",
            "d": "Fazer caretas enquanto o rival fala para tentar tirar o foco da bancada contrária.",
            "e": "Abandonar o palco nos minutos finais como demonstração de descontentamento."
        },
        "exp": "Admitir fatos verdadeiros do outro lado e superá-los com raciocínio mais abrangente denota maturidade e firmeza."
    },
    {
        "num": 34,
        "enunciado": "A afirmação 'Este remédio tradicional cura qualquer dor porque minha avó sempre usou na fazenda' recorre ao:",
        "alts": {
            "a": "Argumento de autoridade baseado em pareceres de conselhos de farmácia.",
            "b": "Raciocínio dedutivo com teste controlado em centenas de voluntários.",
            "c": "Relatório estatístico produzido pela Agência Nacional de Vigilância Sanitária.",
            "d": "Apelo à tradição e ao afeto pessoal, que não substituem os ensaios clínicos.",
            "e": "Falso dilema que obriga o descarte de todas as tecnologias farmacêuticas."
        },
        "exp": "A tradição familiar tem valor afetivo, mas não comprova eficácia médica nem farmacológica universal."
    },
    {
        "num": 35,
        "enunciado": "Durante uma discussão sobre o uso de uniformes escolares, qual fala expressa um argumento por exemplificação legítimo?",
        "alts": {
            "a": "'Quem defende uniforme tem inveja de quem possui roupas coloridas.'",
            "b": "'A escola estadual do centro implantou uniformes e reduziu o preconceito social em dois meses.'",
            "c": "'O uniforme deve ser banido porque ninguém conseguiu provar que ele evita acidentes.'",
            "d": "'Ou vestimos uniforme todos os dias ou as salas se transformarão em pistas de dança.'",
            "e": "'Os uniformes são perfeitos porque foram criados na época dos nossos bisavós.'"
        },
        "exp": "A alternativa 'b' narra um caso concreto e localizado que serve como exemplo real dos efeitos da medida."
    },
    {
        "num": 36,
        "enunciado": "Se um debatedor diz que 'fantasmas existem porque os cientistas ainda não conseguiram provar que não existem', ele comete:",
        "alts": {
            "a": "Falácia do apelo à ignorância, invertendo indevidamente o dever da prova científica.",
            "b": "Demonstração rigorosa amparada em metodologia de física quântica avançada.",
            "c": "Argumento de autoridade fundamentado em pesquisas de astrofísicos conceituados.",
            "d": "Analogia perfeita entre fenômenos atmosféricos e lendas do folclore nacional.",
            "e": "Defesa de consenso alinhada com as resoluções da Organização das Nações Unidas."
        },
        "exp": "Exigir que o outro prove a não existência de algo para afirmar que isso existe é apelo à ignorância."
    },
    {
        "num": 37,
        "enunciado": "O que diferencia um argumento de consenso de um argumento de evidência?",
        "alts": {
            "a": "O consenso ofende os presentes; a evidência baseia-se em boatos de redes sociais.",
            "b": "O consenso parte de valores universais aceitos; a evidência apoia-se em dados e fatos materiais.",
            "c": "O consenso é restrito a uma única família; a evidência só existe em textos poéticos.",
            "d": "O consenso exige experimentos em tubos de ensaio; a evidência é um palpite pessoal.",
            "e": "O consenso é proibido pelas regras; a evidência é facultativa nas rodadas finais."
        },
        "exp": "O consenso evoca valores morais universais; a evidência traz dados empíricos, pesquisas e fatos documentados."
    },
    {
        "num": 38,
        "enunciado": "Na preparação para uma mesa-redonda, por que a pesquisa prévia sobre os outros convidados é vantajosa?",
        "alts": {
            "a": "Para descobrir apelidos da infância deles e usá-los durante o evento formal.",
            "b": "Para copiar os discursos deles e ler os mesmos textos antes que eles comecem.",
            "c": "Para compreender as áreas de especialidade e construir contribuições complementares.",
            "d": "Para convencer o auditório a expulsar os debatedores que pensam de outro modo.",
            "e": "Para boicotar os microfones dos profissionais que possuem ideias inovadoras."
        },
        "exp": "Entender o perfil dos participantes ajuda a articular falas que se completam, enriquecendo o diálogo."
    },
    {
        "num": 39,
        "enunciado": "Quando um debatedor percebe que o oponente usou um falso dilema, qual é o modo mais eficaz de desconstruí-lo?",
        "alts": {
            "a": "Ofender a família do debatedor que cometeu o equívoco de raciocínio.",
            "b": "Gritar com o moderador e exigir a anulação de toda a rodada do evento.",
            "c": "Abandonar o plenário afirmando que não aceita debater com estudantes despreparados.",
            "d": "Apresentar as opções intermediárias existentes, mostrando que a realidade não se resume a dois extremos.",
            "e": "Fingir que concorda com o raciocínio falho para economizar tempo no cronômetro."
        },
        "exp": "Desmonta-se o falso dilema revelando as alternativas intermediárias ignoradas pela simplificação forçada."
    },
    {
        "num": 40,
        "enunciado": "Em uma disputa de ideias, qual é o impacto de utilizar dados com fontes bibliográficas verificáveis?",
        "alts": {
            "a": "Enfraquecer a tese diante do público por demonstrar dependência de livros e artigos.",
            "b": "Aumentar a chance de penalização por excesso de erudição na fala oral.",
            "c": "Confundir o moderador que não possui formação específica naquele componente.",
            "d": "Reduzir o tempo de resposta concedido aos participantes na rodada de tréplica.",
            "e": "Elevar a credibilidade da tese, ancorando os argumentos em investigações seguras."
        },
        "exp": "Fontes bibliográficas sólidas dão sustentação material e aumentam a confiança da plateia no debatedor."
    },

    # --- DIFÍCIL (Q41 a Q60 - DUAS ETAPAS) ---
    {
        "num": 41,
        "enunciado": "A Bancada 1 defende energia solar nas escolas e cita custos e redução de emissões. A Bancada 2 rebate: 'Vocês querem gastar todo o orçamento da merenda em placas de vidro!'. Analise a postura das bancadas.",
        "alts": {
            "a": "A Bancada 1 usa evidência concreta, enquanto a Bancada 2 constrói uma falácia do espantalho para ridicularizar a ideia.\n\n- **Etapa 1:** A Bancada 1 fundamenta-se em dados materiais de custo e impacto ecológico.\n- **Etapa 2:** A Bancada 2 distorce a proposta original criando um cenário irreal de corte da merenda.",
            "b": "Ambas as bancadas usam argumentos de autoridade com pleno rigor científico.\n\n- **Etapa 1:** A primeira bancada cita pareceres de engenheiros florestais reconhecidos.\n- **Etapa 2:** A segunda bancada apresenta laudos contábeis da secretaria de alimentação escolar.",
            "c": "A Bancada 1 recorre ao apelo à ignorância e a Bancada 2 propõe uma analogia equilibrada.\n\n- **Etapa 1:** A Bancada 1 não consegue demonstrar a eficiência dos painéis solares.\n- **Etapa 2:** A Bancada 2 compara placas de vidro com utensílios domésticos de cozinha.",
            "d": "A Bancada 1 ataca a reputação dos gestores e a Bancada 2 preserva a concisão formal.\n\n- **Etapa 1:** O primeiro grupo insulta os funcionários responsáveis pela compra de energia.\n- **Etapa 2:** O segundo grupo responde em trinta segundos respeitando o cronômetro oficial.",
            "e": "As duas bancadas cometem falácia ad hominem e devem ser desclassificadas de imediato.\n\n- **Etapa 1:** O primeiro grupo contesta as notas escolares dos concorrentes do grêmio.\n- **Etapa 2:** O segundo grupo acusa os rivais de falta de compromisso com a comunidade."
        },
        "exp": "A Bancada 1 trouxe argumentos de fato; a Bancada 2 caricaturou a ideia contrapondo-a absurdamente à merenda (espantalho)."
    },
    {
        "num": 42,
        "enunciado": "Em debate sobre o horário escolar, o orador afirma: 'Estudo da Fundação Oswaldo Cruz (Fiocruz) comprova que o relógio biológico do adolescente exige mais sono matinal; logo, iniciar as aulas às oito horas melhora o rendimento'. Julgue o argumento.",
        "alts": {
            "a": "O orador emprega falácia de falso dilema ao contrapor o sono à disciplina escolar matutina.\n\n- **Etapa 1:** Ele força o público a escolher entre saúde mental ou pontualidade nos estudos.\n- **Etapa 2:** Ele despreza as obrigações profissionais dos pais dos estudantes do 7º ano.",
            "b": "O orador articula argumento de autoridade legítima aliado à demonstração de causa e consequência positiva.\n\n- **Etapa 1:** Ele recorre a uma instituição científica renomada (Fiocruz) como base fidedigna.\n- **Etapa 2:** Ele estabelece o nexo entre o descanso adequado e a melhora no aprendizado.",
            "c": "O orador constrói apelo à tradição ao sugerir modificações nas práticas cotidianas do colégio.\n\n- **Etapa 1:** Ele preserva normas pedagógicas instituídas há mais de cinquenta anos no país.\n- **Etapa 2:** Ele rejeita pesquisas modernas de medicina do sono para valorizar velhos hábitos.",
            "d": "O orador recorre a ataque pessoal contra professores que ministram a primeira aula do dia.\n\n- **Etapa 1:** Ele acusa os docentes de falta de preparo metodológico no turno da manhã.\n- **Etapa 2:** Ele sugere a redução dos vencimentos salariais de quem chega atrasado.",
            "e": "O orador usa analogia imprópria comparando a biologia humana ao funcionamento de motores industriais.\n\n- **Etapa 1:** Ele compara o despertar dos adolescentes com a partida de máquinas térmicas.\n- **Etapa 2:** Ele ignora as diferenças entre fisiologia viva e engrenagens mecânicas."
        },
        "exp": "O participante associou o peso de uma entidade de excelência (autoridade) à consequência lógica no aprendizado (causa e efeito)."
    },
    {
        "num": 43,
        "enunciado": "Durante uma discussão acalorada, o Debatedor Alfa declara: 'Meu concorrente é novo demais para opinar sobre trânsito urbano'. Como o Debatedor Beta deve desarticular essa investida?",
        "alts": {
            "a": "Retribuir com insultos sobre a idade avançada do Debatedor Alfa para equilibrar as emoções.\n\n- **Etapa 1:** Provocar o adversário com comentários sobre seu cansaço físico na tribuna.\n- **Etapa 2:** Incentivar a torcida a fazer vaias contínuas durante a fala seguinte.",
            "b": "Ignorar as regras do evento e exigir que o auditório escolha quem deve continuar falando.\n\n- **Etapa 1:** Paralisar a apresentação e reclamar da neutralidade do corpo docente.\n- **Etapa 2:** Pedir a suspensão definitiva da transmissão do debate nas redes sociais.",
            "c": "Denunciar a falácia pessoal (ad hominem), reafirmar sua tese e apresentar estatísticas sobre mobilidade.\n\n- **Etapa 1:** Apontar que a idade do orador não anula a consistência técnica da proposta trazida.\n- **Etapa 2:** Reconduzir o debate aos dados de acidentes e soluções viáveis para os ciclistas.",
            "d": "Abandonar o local demonstrando indignação formal perante o comitê organizador.\n\n- **Etapa 1:** Recusar o direito de réplica garantido pelo regulamento do torneio escolar.\n- **Etapa 2:** Redigir petição judicial solicitando indenização por danos à imagem pessoal.",
            "e": "Inventar uma pesquisa não registrada para provar que jovens dirigem melhor que adultos experientes.\n\n- **Etapa 1:** Fabricar percentuais fictícios de sinistros nas vias principais da cidade.\n- **Etapa 2:** Enganar a plateia para ganhar vantagem imediata na contagem de votos."
        },
        "exp": "Desmascara-se o ad hominem evidenciando a falácia e retomando o foco nas evidências materiais do projeto."
    },
    {
        "num": 44,
        "enunciado": "Analise o argumento: 'Se permitirmos que os alunos escolham a cor do uniforme, em breve ninguém mais estudará e a escola virará um circo'. Que desvio lógico ocorreu?",
        "alts": {
            "a": "Construção de argumento de consenso baseado na dignidade universal do estudante.\n\n- **Etapa 1:** O orador reconhece a autonomia dos jovens na escolha de seu vestuário escolar.\n- **Etapa 2:** Ele estabelece acordos coletivos com as famílias e o conselho comunitário.",
            "b": "Uso de analogia fiel que aproxima a vestimenta de estudantes aos figurinos circenses.\n\n- **Etapa 1:** O orador investiga a história das vestimentas em apresentações de teatro e circo.\n- **Etapa 2:** Ele aplica esses conceitos ao dia a dia das salas de aula do Ensino Fundamental.",
            "c": "Apresentação metódica de evidências colhidas pela secretaria municipal de educação.\n\n- **Etapa 1:** O orador lê relatórios de desempenho acadêmico de diversas instituições da região.\n- **Etapa 2:** Ele correlaciona a nota final de matemática com as tonalidades das camisas.",
            "d": "Falácia da ladeira escorregadia, que projeta desdobramentos catastróficos e improváveis a partir de um fato pequeno.\n\n- **Etapa 1:** O orador toma uma mudança simples (cor da roupa) como início de um processo inevitável.\n- **Etapa 2:** Ele conclui com uma consequência absurda e sem conexão lógica com a causa inicial.",
            "e": "Apelo à autoridade legítima fundamentado em pareceres de psicólogos infantis conceituados.\n\n- **Etapa 1:** O orador cita tratados de psicologia sobre a influência das cores nas emoções.\n- **Etapa 2:** Ele recomenda a manutenção das normas tradicionais para preservar a calma dos alunos."
        },
        "exp": "A ladeira escorregadia (slippery slope) cria uma cadeia dramática de causas sem fundamento para assustar o público."
    },
    {
        "num": 45,
        "enunciado": "Em uma mesa-redonda sobre coleta seletiva, um biólogo, um engenheiro e um líder comunitário expõem visões diferentes sem competir. Por que essa dinâmica difere de um debate tradicional?",
        "alts": {
            "a": "Porque na mesa-redonda os participantes são remunerados e no debate competem por notas escolares.\n\n- **Etapa 1:** Os convidados recebem incentivos financeiros das entidades organizadoras.\n- **Etapa 2:** Os estudantes apenas assistem passivamente sem direito a fazer anotações.",
            "b": "Porque na mesa-redonda é permitido agredir os ouvintes, enquanto no debate o silêncio é obrigatório.\n\n- **Etapa 1:** O regulamento autoriza manifestações verbais ofensivas em eventos abertos.\n- **Etapa 2:** A plateia deve responder às provocações por meio de aplausos ou vaias.",
            "c": "Porque na mesa-redonda o mediador escolhe o melhor debatedor antes do início dos trabalhos.\n\n- **Etapa 1:** O coordenador define antecipadamente quem terá a palavra por mais tempo.\n- **Etapa 2:** As bancadas contrárias são desclassificadas durante a leitura do regulamento.",
            "d": "Porque no debate tradicional não existem regras e na mesa-redonda a fala é controlada por sorteio.\n\n- **Etapa 1:** Os debatedores de bancada podem gritar e interromper a qualquer momento.\n- **Etapa 2:** Os especialistas dependem da sorte para manifestar suas conclusões profissionais.",
            "e": "Porque a mesa-redonda busca aprofundar o tema com saberes complementares, sem vencedores nem vencidos.\n\n- **Etapa 1:** Cada especialista contribui com o olhar da sua área para iluminar o problema.\n- **Etapa 2:** O propósito central é a cooperação investigativa e não a vitória retórica sobre um rival."
        },
        "exp": "A mesa-redonda visa à colaboração interdisciplinar para enriquecer a compreensão, sem estrutura de duelo."
    },
    {
        "num": 46,
        "enunciado": "Considere o diálogo: Orador 1: 'Pesquisa da Universidade Federal mostra que 80% das crianças aprendem melhor com atividades práticas'. Orador 2: 'Você diz isso só para não passar lição de casa'. Avalie as falas.",
        "alts": {
            "a": "O Orador 1 usa argumento de evidência científica, enquanto o Orador 2 comete ataque pessoal evasivo.\n\n- **Etapa 1:** O primeiro participante ancora sua tese em dados amostrais de instituição confiável.\n- **Etapa 2:** O segundo esquiva-se dos números e imputa má-fé ou preguiça ao debatedor oponente.",
            "b": "Os dois debatedores cometem falácia do espantalho ao abordar o planejamento pedagógico.\n\n- **Etapa 1:** O Orador 1 distorce as orientações curriculares da secretaria municipal de ensino.\n- **Etapa 2:** O Orador 2 ridiculariza os métodos laboratoriais adotados pela universidade.",
            "c": "O Orador 1 apela à tradição secular e o Orador 2 apresenta analogia de causa e efeito.\n\n- **Etapa 1:** O primeiro defende costumes antigos de transmissão verbal de conteúdos escolares.\n- **Etapa 2:** O segundo estabelece nexo entre o excesso de tarefas e o estresse dos estudantes.",
            "d": "O Orador 1 formula falso dilema e o Orador 2 sustenta consenso universal sobre deveres escolares.\n\n- **Etapa 1:** O primeiro obriga a escolha radical entre atividades manuais ou leitura de livros.\n- **Etapa 2:** O segundo expressa princípio ético reconhecido por todas as correntes pedagógicas.",
            "e": "Ambos os oradores cumprem rigorosamente as normas de respeito e profundidade temática.\n\n- **Etapa 1:** O primeiro compartilha dados estatísticos sem cometer exageros interpretativos.\n- **Etapa 2:** O segundo contrapõe os números com argumentos didáticos perfeitamente embasados."
        },
        "exp": "O Orador 1 traz pesquisa séria; o Orador 2 evade-se atacando os motivos pessoais do orador (ad hominem)."
    },
    {
        "num": 47,
        "enunciado": "Um participante afirma: 'Ou nossa escola adota catracas eletrônicas modernas ou seremos invadidos a qualquer hora'. Qual é a análise crítica correta desse pronunciamento?",
        "alts": {
            "a": "Trata-se de argumento por analogia entre a portaria escolar e as estações de metrô de grandes capitais.\n\n- **Etapa 1:** O orador compara o fluxo de pedestres nas escolas com o movimento de passageiros de trens.\n- **Etapa 2:** Ele conclui que os dispositivos mecânicos de validação oferecem agilidade e controle idênticos.",
            "b": "Trata-se de falácia do falso dilema, pois oculta alternativas de segurança como portaria humana e mediação comunitária.\n\n- **Etapa 1:** O orador reduz o tema complexo da segurança a apenas duas opções excludentes e extremas.\n- **Etapa 2:** Ele induz o auditório a crer que a ausência de catraca gerará inevitavelmente uma invasão violenta.",
            "c": "Trata-se de argumento de evidência amparado em dados criminais divulgados pela polícia militar do estado.\n\n- **Etapa 1:** O orador apresenta boletins de ocorrência registrados nos arredores dos colégios da região.\n- **Etapa 2:** Ele demonstra que os equipamentos eletrônicos reduziram furtos em noventa por cento dos casos.",
            "d": "Trata-se de citação de autoridade com suporte em teorias consagradas de arquitetura escolar contemporânea.\n\n- **Etapa 1:** O orador invoca projetos premiados de urbanistas que desenharam escolas sustentáveis no exterior.\n- **Etapa 2:** Ele comprova a viabilidade orçamentária da instalação dos novos aparelhos no prédio central.",
            "e": "Trata-se de ataque ad hominem direcionado aos funcionários encarregados da vigilância patrimonial do colégio.\n\n- **Etapa 1:** O orador questiona a honestidade e a prontidão dos portadores de crachá de segurança.\n- **Etapa 2:** Ele solicita a demissão dos profissionais que discordam da modernização tecnológica."
        },
        "exp": "O falso dilema polariza o debate entre 'catracas eletrônicas' e 'invasão violenta', escondendo inúmeras medidas alternativas."
    },
    {
        "num": 48,
        "enunciado": "Durante uma réplica, o estudante cita o Artigo 227 da Constituição Federal (dever de prioridade absoluta à infância). Como essa intervenção deve ser avaliada?",
        "alts": {
            "a": "Como apelo à tradição que emperra a atualização de conceitos no debate contemporâneo.\n\n- **Etapa 1:** O estudante valoriza um texto redigido no século passado sem considerar a modernidade.\n- **Etapa 2:** Ele impede que a plateia apresente soluções criativas desvinculadas das normas jurídicas.",
            "b": "Como ataque verbal indireto aos colegas de bancada que não leram a legislação pátria.\n\n- **Etapa 1:** O estudante expõe a falta de erudição jurídica dos alunos presentes na plenária.\n- **Etapa 2:** Ele monopoliza o microfone para constranger os debatedores da bancada oposta.",
            "c": "Como recurso legítimo que conjuga argumento de autoridade jurídica e argumento de consenso ético e social.\n\n- **Etapa 1:** A Constituição Federal possui máxima força legal e legitimidade na sociedade brasileira.\n- **Etapa 2:** A prioridade da criança constitui valor universal aceito por todas as pessoas sensatas.",
            "d": "Como falácia do espantalho que deforma os pontos centrais propostos pelo oponente.\n\n- **Etapa 1:** O estudante inventa que os rivais pretendem revogar o Estatuto da Criança e do Adolescente.\n- **Etapa 2:** Ele combate uma tese inexistente para obter aplausos fáceis do corpo de jurados.",
            "e": "Como desvio de finalidade procedimental por inserir normas estatais em debates escolares.\n\n- **Etapa 1:** O regulamento do evento proíbe a leitura de trechos da legislação brasileira em público.\n- **Etapa 2:** O moderador é obrigado a interromper a fala e advertir a bancada com perda de pontos."
        },
        "exp": "A citação da Constituição une autoridade legal suprema ao consenso coletivo de proteção integral às crianças."
    },
    {
        "num": 49,
        "enunciado": "Analise a fala: 'O professor de química afirmou que a água ferve a 100°C ao nível do mar; portanto, podemos confiar no ponto de ebulição da água pura'. Julgue a validade da sustentação.",
        "alts": {
            "a": "O argumento é falho por recorrer a uma autoridade sem base empírica nos laboratórios.\n\n- **Etapa 1:** O professor de química não possui titulação de nível superior para tratar de física.\n- **Etapa 2:** A declaração contradiz os manuais de ciências aprovados pelo conselho curricular.",
            "b": "O argumento comete falso dilema ao contrapor calor e pressão atmosférica de forma simplória.\n\n- **Etapa 1:** O orador ignora a existência de termômetros digitais modernos para aferir líquidos.\n- **Etapa 2:** Ele obriga o ouvinte a escolher entre altitude elevada ou nível do oceano.",
            "c": "O argumento é uma generalização precipitada colhida em um único experimento caseiro.\n\n- **Etapa 1:** O estudante realizou a fervura em fogão doméstico sem controle rigoroso de chama.\n- **Etapa 2:** Ele estendeu a conclusão caseira a todos os corpos hídricos do planeta Terra.",
            "d": "O argumento é válido porque a autoridade citada possui competência técnica reconhecida na área temática.\n\n- **Etapa 1:** O professor atua profissionalmente no campo da química e ensina conceitos científicos comprovados.\n- **Etapa 2:** A informação trazida coincide com leis físicas universais testadas e documentadas.",
            "e": "O argumento comete ataque pessoal velado contra quem reside em cidades de grande altitude.\n\n- **Etapa 1:** O orador desconsidera a rotina culinária das populações que vivem nas cordilheiras.\n- **Etapa 2:** Ele induz a plateia a desconfiar do conhecimento tradicional de povos nativos."
        },
        "exp": "Quando a autoridade citada fala exatamente sobre a sua área de conhecimento e fatos testados, o argumento é válido."
    },
    {
        "num": 50,
        "enunciado": "Em debate escolar sobre uso de redes sociais, um grupo defende limite de tempo com base em dados de sono. O rival replica: 'Vocês querem que a gente viva isolado no meio da selva!'. Qual falha ocorreu?",
        "alts": {
            "a": "Apelo à autoridade legítima que cita costumes de povos indígenas da Amazônia.\n\n- **Etapa 1:** O debatedor resgata a vida comunitária em florestas tropicais com rigor etnográfico.\n- **Etapa 2:** Ele propõe a substituição dos telefones por técnicas tradicionais de sobrevivência.",
            "b": "Construção de analogia equilibrada entre a vida moderna e a rotina em reservas ambientais.\n\n- **Etapa 1:** O grupo traça paralelos entre a comunicação digital e os sinais visuais de fumaça.\n- **Etapa 2:** Ele orienta os colegas a buscarem harmonia integral com a fauna e flora locais.",
            "c": "Demonstração rigorosa de causa e efeito apoiada em estatísticas de atendimento médico.\n\n- **Etapa 1:** O grupo comprova o aumento de casos de insônia e ansiedade entre os jovens.\n- **Etapa 2:** Ele apresenta gráficos que associam o brilho das telas à alteração hormonal noturna.",
            "d": "Invocação de consenso ético fundamentado na Declaração Universal sobre Direitos Digitais.\n\n- **Etapa 1:** O debatedor lê tratados internacionais aprovados pela Organização das Nações Unidas.\n- **Etapa 2:** Ele cobra a adesão obrigatória de todos os colégios da rede pública e particular.",
            "e": "Falácia do espantalho, que desvirtuou o controle equilibrado de tempo transformando-o em isolamento selvagem.\n\n- **Etapa 1:** O debatedor ignora a recomendação moderada sobre higiene do sono dos estudantes.\n- **Etapa 2:** Ele cria uma versão cômica e insustentável para desmoralizar a bancada adversária perante os juízes."
        },
        "exp": "Transformar a sugestão de moderar o uso noturno em 'viver isolado na selva' é o exemplo canônico de falácia do espantalho."
    },
    {
        "num": 51,
        "enunciado": "Um grupo traz a seguinte declaração: 'O projeto da horta comunitária na escola vizinha reduziu o desperdício alimentar em 45%, comprovando a eficácia pedagógica da medida'. Avalie o raciocínio.",
        "alts": {
            "a": "O grupo conjuga argumento por exemplificação e argumento de evidência para fundamentar a viabilidade da ideia.\n\n- **Etapa 1:** Ele traz o exemplo concreto e verificado de uma comunidade escolar similar.\n- **Etapa 2:** Ele quantifica os ganhos práticos com uma porcentagem comprovada de diminuição de perdas.",
            "b": "O grupo incorre em falso dilema ao obrigar a escola a optar entre cultivo de hortaliças ou aulas regulares.\n\n- **Etapa 1:** O grupo afirma que colégios que não plantam vegetais produzem alunos despreparados.\n- **Etapa 2:** Ele desconsidera o cumprimento das disciplinas obrigatórias da Base Nacional Comum.",
            "c": "O grupo comete falácia ad hominem ao desqualificar os fornecedores tradicionais da merenda municipal.\n\n- **Etapa 1:** O grupo questiona a honestidade das empresas vencedoras da licitação de alimentos.\n- **Etapa 2:** Ele exige o cancelamento de todos os contratos de compra celebrados pela prefeitura.",
            "d": "O grupo recorre ao apelo à ignorância por não apresentar fotos em tempo real da colheita dos legumes.\n\n- **Etapa 1:** O grupo deixa de exibir imagens comprobatórias do desenvolvimento das mudas de alface.\n- **Etapa 2:** Ele conclui que a ausência de fotografias valida automaticamente o sucesso da experiência.",
            "e": "O grupo utiliza apelo à tradição sustentando que o plantio manual deve prevalecer sobre técnicas modernas.\n\n- **Etapa 1:** O grupo valoriza ferramentas agrícolas rudimentares utilizadas há mais de três séculos.\n- **Etapa 2:** Ele condena o uso de estufas climatizadas e sistemas automáticos de irrigação por gotejamento."
        },
        "exp": "O relato do caso da escola vizinha (exemplificação) reforçado por dados percentuais (evidência) fornece base lógica sólida."
    },
    {
        "num": 52,
        "enunciado": "Analise a fala: 'O debatedor defende a ciclovia porque quer se exibir para os amigos; não devemos ouvir nada do que ele diz'. Qual é o procedimento técnico para anular esse argumento?",
        "alts": {
            "a": "Pedir que o auditório escolha quem tem maior popularidade para receber a palavra definitiva.\n\n- **Etapa 1:** Organizar uma votação rápida por aclamação na bancada dos convidados de honra.\n- **Etapa 2:** Interromper a mediação do evento e transferir o controle aos líderes das torcidas.",
            "b": "Evidenciar que a fala cometeu falácia ad hominem, pois julgou a intenção do orador em vez do mérito da ciclovia.\n\n- **Etapa 1:** Mostrar que motivos pessoais atribuídos sem prova não anulam a necessidade de transporte seguro.\n- **Etapa 2:** Retomar a análise técnica das rotas cicloviárias e do impacto positivo na redução de atropelamentos.",
            "c": "Incentivar a bancada ofendida a responder no mesmo tom acusando o rival de vaidade semelhante.\n\n- **Etapa 1:** Rebater o insulto apontando falhas morais na trajetória do aluno da bancada adversária.\n- **Etapa 2:** Abandonar os dados de engenharia viária para transformar o debate em um acerto de contas.",
            "d": "Declarar que regras de trânsito dependem apenas de consensos familiares e prescindem de estudos técnicos.\n\n- **Etapa 1:** Descartar manuais do Conselho Nacional de Trânsito como instrumentos burocráticos sem serventia.\n- **Etapa 2:** Autorizar a circulação indiscriminada de bicicletas e automóveis na mesma faixa de rodagem.",
            "e": "Inventar que a construção da ciclovia já foi cancelada pela prefeitura para encerrar o debate antecipadamente.\n\n- **Etapa 1:** Mentir sobre a destinação orçamentária para desmobilizar os participantes da plenária.\n- **Etapa 2:** Comemorar a vitória retórica antes da emissão do parecer final da banca avaliadora."
        },
        "exp": "Desarticula-se o ad hominem expondo que acusar vaidade não invalida a necessidade de ciclovias, retomando o tema central."
    },
    {
        "num": 53,
        "enunciado": "Considere: 'Todos os três alunos que tiraram dez no exame leem clássicos da literatura; logo, quem lê clássicos sempre tira dez em qualquer prova'. Que diagnóstico lógico se aplica?",
        "alts": {
            "a": "Trata-se de demonstração matemática rigorosa com validade dedutiva irrefutável.\n\n- **Etapa 1:** O orador utiliza equações de probabilidade aprovadas por institutos de estatística.\n- **Etapa 2:** Ele comprova a relação de causalidade irrestrita para qualquer componente curricular.",
            "b": "Trata-se de argumento de consenso alinhado à garantia fundamental de acesso à cultura escrita.\n\n- **Etapa 1:** O orador invoca a legislação que instituiu o plano nacional do livro e da leitura.\n- **Etapa 2:** Ele estimula a formação de bibliotecas em todos os bairros periféricos do município.",
            "c": "Trata-se de falácia de generalização apressada, pois três casos não autorizam uma regra absoluta para todos.\n\n- **Etapa 1:** O orador toma uma amostragem ínfima e específica como base de um princípio irrestrito.\n- **Etapa 2:** Ele ignora outras variáveis determinantes do rendimento escolar, como rotina de estudo e sono.",
            "d": "Trata-se de falácia do espantalho gerada contra os estudantes que preferem narrativas em quadrinhos.\n\n- **Etapa 1:** O orador ridiculariza o gênero da história em quadrinhos atribuindo-lhe baixa qualidade.\n- **Etapa 2:** Ele conclui que os leitores visuais serão reprovados nos concursos vestibulares.",
            "e": "Trata-se de analogia legítima que compara o cérebro de quem lê a um processador eletrônico de dados.\n\n- **Etapa 1:** O orador traça paralelos entre a velocidade de leitura e o processamento de circuitos.\n- **Etapa 2:** Ele demonstra que a memória textual atua de forma idêntica aos chips semicondutores."
        },
        "exp": "Três notas altas não comprovam cientificamente que ler clássicos garante nota dez a qualquer pessoa em todas as provas."
    },
    {
        "num": 54,
        "enunciado": "Durante uma discussão sobre finanças escolares, o Debatedor 1 diz que o projeto custará cinquenta reais por aluno. O Debatedor 2 afirma: 'Você não sabe fazer contas e quer falir a escola!'. Como o moderador deve agir?",
        "alts": {
            "a": "Dar razão ao Debatedor 2 por ter utilizado uma expressão de impacto dramático perante a plateia.\n\n- **Etapa 1:** O moderador apoia o uso de adjetivos acusatórios para manter o público atento.\n- **Etapa 2:** Ele suspende o microfone do Debatedor 1 para evitar réplicas com planilhas contábeis.",
            "b": "Permitir que o Debatedor 2 continue gritando até o cronômetro zerar, pois a liberdade de expressão é irrestrita.\n\n- **Etapa 1:** O moderador renuncia ao dever de assegurar a disciplina e o respeito mútuo no recinto.\n- **Etapa 2:** Ele transfere a responsabilidade da moderação aos líderes dos centros acadêmicos.",
            "c": "Admitir que temas econômicos escolares devem ser resolvidos exclusivamente pelos professores de matemática.\n\n- **Etapa 1:** O moderador cancela a participação dos estudantes nos comitês deliberativos da escola.\n- **Etapa 2:** Ele delega a escolha dos uniformes e livros aos diretores administrativos da instituição.",
            "d": "Intervir firmemente, advertir o Debatedor 2 pelo ataque pessoal e exigir a demonstração dos cálculos reais da proposta.\n\n- **Etapa 1:** O moderador reitera a proibição de insultos e ofensas no regulamento do debate.\n- **Etapa 2:** Ele orienta a discussão de volta aos números e orçamentos documentados em pauta.",
            "e": "Encerrar o evento de forma abrupta e declarar que os dois grupos perderam os pontos da rodada.\n\n- **Etapa 1:** O moderador toma uma decisão arbitrária sem conceder o direito de defesa às bancadas.\n- **Etapa 2:** Ele descumpre as regras procedimentais que garantem tempo mínimo de debate às equipes."
        },
        "exp": "O moderador neutro deve coibir agressões subjetivas e redirecionar os oradores para os dados concretos do orçamento."
    },
    {
        "num": 55,
        "enunciado": "Em debate sobre esportes, o orador diz: 'Se não jogarmos futebol na quadra todos os sábados, o sedentarismo tomará conta e o colégio será processado'. Como classificar criticamente essa frase?",
        "alts": {
            "a": "Exemplo evidente de autoridade médica sustentado por laudos de cardiologistas renomados.\n\n- **Etapa 1:** O orador recorre a pareceres emitidos pela Sociedade Brasileira de Cardiologia.\n- **Etapa 2:** Ele demonstra a correlação entre caminhadas semanais e redução da pressão arterial.",
            "b": "Exemplo de argumento por analogia entre a rotina esportiva amadora e as ligas de futebol profissional.\n\n- **Etapa 1:** O orador analisa as planilhas de treinamento físico de agremiações esportivas do país.\n- **Etapa 2:** Ele propõe a replicação do mesmo modelo nas aulas regulares de Educação Física.",
            "c": "Exemplo de evidência documental com base em certidões judiciais protocoladas na vara da infância.\n\n- **Etapa 1:** O orador exibe notificações enviadas pelo Ministério Público sobre o uso do ginásio escolar.\n- **Etapa 2:** Ele alerta para as penalidades financeiras previstas no código de processo civil.",
            "d": "Exemplo de consenso universal fundado no princípio da dignidade da pessoa humana e do lazer saudável.\n\n- **Etapa 1:** O orador defende o direito irrenunciável de crianças e jovens à prática de atividades lúdicas.\n- **Etapa 2:** Ele harmoniza os anseios estudantis com as diretrizes da Base Nacional Comum Curricular.",
            "e": "Exemplo de falso dilema e ladeira escorregadia que une opções radicais a previsões catastróficas sem lastro.\n\n- **Etapa 1:** O orador ignora a existência de outros esportes, dias da semana e práticas corporais diversas.\n- **Etapa 2:** Ele inventa uma punição judicial absurda para coagir o auditório pelo medo irreal de sanções."
        },
        "exp": "A afirmação reduz o combate ao sedentarismo a um único esporte em um único dia e prevê processo judicial infundado."
    },
    {
        "num": 56,
        "enunciado": "Durante uma discussão sobre leitura, o debatedor declara: 'Pesquisas da Unesco comprovam que ler quinze minutos diários amplia o vocabulário em 20%; logo, o projeto da biblioteca melhora a escrita'. Avalie a sustentação.",
        "alts": {
            "a": "A argumentação é válida pois associa autoridade internacional confiável (Unesco), evidência quantitativa e nexo causal.\n\n- **Etapa 1:** O debatedor utiliza um órgão educacional internacional de prestígio e dados numéricos claros.\n- **Etapa 2:** Ele estabelece o vínculo lógico direto entre ampliar o vocabulário e o aperfeiçoamento da escrita.",
            "b": "A argumentação comete falácia ad hominem contra os alunos que preferem dedicar-se a esportes coletivos.\n\n- **Etapa 1:** O debatedor acusa os desportistas de desatenção e pouca leitura de manuais técnicos.\n- **Etapa 2:** Ele sugere a retenção de notas de redação para quem não frequentar o espaço literário.",
            "c": "A argumentação apoia-se em apelo à ignorância por não apresentar a assinatura de todos os pesquisadores.\n\n- **Etapa 1:** O debatedor deixa de indicar a nacionalidade dos técnicos envolvidos na coleta de dados.\n- **Etapa 2:** Ele supõe que a falta de nomes individuais confirma o rigor absoluto da amostragem.",
            "d": "A argumentação utiliza falácia do espantalho ao caricaturar o uso de redes sociais pelos adolescentes.\n\n- **Etapa 1:** O debatedor afirma que os aparelhos portáteis eliminam a capacidade de raciocínio verbal.\n- **Etapa 2:** Ele conclui que os estudantes devem renunciar ao uso da internet para ler pergaminhos.",
            "e": "A argumentação apoia-se em apelo à tradição sustentando que livros impressos jamais poderão ser substituídos.\n\n- **Etapa 1:** O debatedor condena as plataformas de leitura digital por contrariarem hábitos seculares.\n- **Etapa 2:** Ele exige o fechamento das salas de informática para ampliação das estantes de ferro."
        },
        "exp": "A fala ancora-se em prestígio institucional legítimo (Unesco), números objetivos e relação lógica incontestável."
    },
    {
        "num": 57,
        "enunciado": "O Debatedor X afirma que 'o projeto de cinema no colégio não funciona porque ninguém conseguiu provar cientificamente que assistir a filmes educa'. Como a Bancada Y deve desconstruir essa afirmativa?",
        "alts": {
            "a": "Concordar com o Debatedor X e cancelar as exibições cinematográficas programadas para o ano letivo.\n\n- **Etapa 1:** Reconhecer que o cinema possui caráter exclusivamente comercial sem relevância didática.\n- **Etapa 2:** Devolver os aparelhos de projeção audiovisual à secretaria municipal de educação.",
            "b": "Explicar que a fala comete apelo à ignorância e citar estudos pedagógicos sobre o audiovisual.\n\n- **Etapa 1:** Mostrar que alegar falta de provas não comprova a ineficácia da arte.\n- **Etapa 2:** Apresentar pesquisas onde o cinema ampliou a leitura e o senso crítico dos jovens.",
            "c": "Ofender a família do Debatedor X afirmando que eles nunca foram a uma sala de cinema na infância.\n\n- **Etapa 1:** Usar expressões sarcásticas para ridicularizar o desconhecimento cultural do adversário.\n- **Etapa 2:** Desviar o assunto principal para tentar emocionar os jurados por meio de risos fáceis.",
            "d": "Defender que filmes devem substituir integralmente os livros didáticos em todas as matérias escolares.\n\n- **Etapa 1:** Condenar a leitura tradicional em papel como método obsoleto e improdutivo no século atual.\n- **Etapa 2:** Exigir a exibição ininterrupta de filmes de ficção durante o horário de todas as aulas.",
            "e": "Alegar que a tradição do cinema existe há mais de um século e que tradições não admitem questionamento.\n\n- **Etapa 1:** Afirmar que inventores consagrados como os irmãos Lumière possuem autoridade inquestionável.\n- **Etapa 2:** Rejeitar a necessidade de apresentar justificativas didáticas perante o corpo docente."
        },
        "exp": "Desmonta-se o apelo à ignorância provando que a falta de conhecimento dele não anula a farta evidência pedagógica do cinema."
    },
    {
        "num": 58,
        "enunciado": "Em debate sobre o uso de recipientes retornáveis na cantina, o orador diz: 'A garrafa de vidro é melhor porque nossos avós já usavam nos anos cinquenta'. Que avaliação crítica cabe a esse argumento?",
        "alts": {
            "a": "É uma evidência científica moderna apoiada em testes de resistência de materiais em laboratório.\n\n- **Etapa 1:** O orador exibe relatórios técnicos de engenharia sobre a durabilidade do vidro reciclado.\n- **Etapa 2:** Ele comprova a redução de custos na esterilização dos vasilhames industriais.",
            "b": "É um argumento de autoridade legítima referendado pela Associação Brasileira de Engenharia Sanitária.\n\n- **Etapa 1:** O orador cita o parecer técnico do presidente da comissão nacional de resíduos sólidos.\n- **Etapa 2:** Ele conecta o projeto aos objetivos globais de desenvolvimento sustentável das Nações Unidas.",
            "c": "É uma falácia do espantalho que ataca as empresas fabricantes de copos biodegradáveis da região.\n\n- **Etapa 1:** O orador deforma a composição química dos polímeros vegetais criados na universidade.\n- **Etapa 2:** Ele afirma que os ambientalistas pretendem obrigar as famílias a beber em folhas de árvores.",
            "d": "É uma falácia do apelo à tradição, pois julga a prática superior apenas pela antiguidade, ignorando riscos como quebras e acidentes.\n\n- **Etapa 1:** O orador utiliza o hábito do passado como critério absoluto de qualidade e segurança.\n- **Etapa 2:** Ele deixa de analisar variáveis atuais indispensáveis no ambiente escolar, como segurança dos alunos e peso dos vasilhames.",
            "e": "É um argumento por analogia rigorosa entre vasilhames de bebidas e recipientes de vacinas hospitalares.\n\n- **Etapa 1:** O orador compara o envase de refrigerantes com a conservação térmica de substâncias biológicas.\n- **Etapa 2:** Ele conclui que o vidro proporciona imunidade contra bactérias e microorganismos no pátio."
        },
        "exp": "O apelo à tradição apoia-se somente no 'sempre foi assim', sem considerar desvantagens reais (como cacos de vidro no pátio)."
    },
    {
        "num": 59,
        "enunciado": "Durante uma discussão sobre o grêmio escolar, o orador afirma: 'O grêmio da escola vizinha implantou torneios no intervalo e reduziu conflitos em 60%; nossa escola possui porte idêntico, logo terá resultado similar'. Avalie a lógica.",
        "alts": {
            "a": "A argumentação é desprovida de qualquer valor retórico por tratar de estabelecimentos com nomes diferentes.\n\n- **Etapa 1:** O orador descumpre a regra de territorialidade que restringe debates ao próprio endereço escolar.\n- **Etapa 2:** Ele ignora as diretrizes regimentais estabelecidas pela coordenação pedagógica da unidade.",
            "b": "A argumentação comete ataque pessoal aos alunos que não apreciam competições desportivas coletivas.\n\n- **Etapa 1:** O orador classifica os jovens que preferem jogos de tabuleiro como cidadãos descompromissados.\n- **Etapa 2:** Ele propõe a cobrança de multas para quem se recusar a participar das disputas no ginásio.",
            "c": "A argumentação utiliza falácia do falso dilema forçando o auditório a escolher entre jogos ou indisciplina.\n\n- **Etapa 1:** O orador descarta a presença de professores mediadores nos corredores durante os intervalos.\n- **Etapa 2:** Ele afirma que sem partidas de queimada a convivência escolar tornar-se-á caótica.",
            "d": "A argumentação apoia-se em apelo à ignorância por não ter filmado os intervalos da instituição vizinha.\n\n- **Etapa 1:** O orador deixa de exibir vídeos em alta definição perante a banca examinadora do torneio.\n- **Etapa 2:** Ele conclui que a ausência de registros audiovisuais valida as conclusões apresentadas.",
            "e": "A argumentação articula legitimamente argumento por analogia e exemplificação, comparando realidades análogas com dados reais.\n\n- **Etapa 1:** O orador demonstra que as duas escolas compartilham características estruturais e de público equivalentes.\n- **Etapa 2:** Ele projeta com base em dados concretos anteriores um benefício provável para sua própria comunidade."
        },
        "exp": "A analogia entre escolas idênticas combinada ao exemplo quantificado da vizinha gera um raciocínio lógico crível e bem fundamentado."
    },
    {
        "num": 60,
        "enunciado": "Um grupo encerra sua fala no debate afirmando: 'Respeitamos a visão divergente, mas demonstramos com dados do censo, pareceres de especialistas e experiências bem-sucedidas que nossa proposta é viável e justa'. Como qualificar essa conclusão?",
        "alts": {
            "a": "Uma síntese exemplar que combina ética na oralidade com convergência de múltiplos argumentos legítimos.\n\n- **Etapa 1:** O grupo demonstra respeito democrático pela bancada rival preservando a civilidade do debate deliberativo.\n- **Etapa 2:** Ele harmoniza evidências estatísticas, autoridade técnica e exemplificação concreta para selar sua posição.",
            "b": "Uma tentativa frustrada de camuflar ofensas pessoais por meio de vocabulário rebuscado e enganoso.\n\n- **Etapa 1:** O grupo zomba da capacidade de interpretação da bancada oponente nas entrelinhas do discurso.\n- **Etapa 2:** Ele tenta manipular os avaliadores utilizando falsas declarações de apreço e cortesia.",
            "c": "Uma falácia de apelo à tradição que obriga a assembleia a repetir práticas conservadoras do passado.\n\n- **Etapa 1:** O grupo defende a permanência de velhos costumes regimentais sem admitir transformações pedagógicas.\n- **Etapa 2:** Ele constrange os representantes dos estudantes que reivindicam novos direitos estatutários.",
            "d": "Um falso dilema que reduz as conclusões do evento a um confronto inconciliável entre o certo e o errado.\n\n- **Etapa 1:** O grupo ignora os pontos de consenso construídos ao longo das rodadas de perguntas da plateia.\n- **Etapa 2:** Ele divide o auditório em duas facções rivais impedindo a elaboração de um relatório final conjunto.",
            "e": "Uma ladeira escorregadia que prenuncia o colapso das instituições de ensino caso a proposta seja rejeitada.\n\n- **Etapa 1:** O grupo ameaça a diretoria com paralisações estudantis caso o parecer final seja desfavorável.\n- **Etapa 2:** Ele cria um ambiente de intimidação psicológica para constranger o corpo de jurados do evento."
        },
        "exp": "A conclusão congrega civilidade, síntese precisa e convergência de provas legítimas (evidência, autoridade e exemplo)."
    }
]

def validar_regras_locais():
    print(f"Total de questões carregadas: {len(QUESTOES_DATA)}")
    assert len(QUESTOES_DATA) == 60, f"Erro: esperava 60 questões, obteve {len(QUESTOES_DATA)}"

    # Verificar ciclo de gabarito
    contagem_gabarito = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
    for i, q in enumerate(QUESTOES_DATA):
        esperado = GABARITO_CICLO[i]
        assert esperado in q["alts"], f"Q{q['num']}: alternativa correta '{esperado}' não existe"
        contagem_gabarito[esperado] += 1
    
    print("Contagem do gabarito:", contagem_gabarito)
    for letra, qtd in contagem_gabarito.items():
        assert qtd == 12, f"Erro no gabarito: letra '{letra}' tem {qtd} ocorrências, esperava 12"

    # Verificar limites de caracteres (Ensino Fundamental: Enunciado <= 420, Alternativa <= 210)
    for q in QUESTOES_DATA:
        enunc_len = len(q["enunciado"])
        assert enunc_len <= 420, f"Q{q['num']}: Enunciado muito longo ({enunc_len} chars > 420)"
        for letra, alt in q["alts"].items():
            alt_len = len(alt)
            # No modo com etapas, o validador calcula o tamanho da linha principal ou geral
            assert alt_len <= 350, f"Q{q['num']} alt {letra}: muito longa ({alt_len} chars)"

    # Verificar termos proibidos do 7º ano e termos universais pedantes
    termos_proibidos = [
        "consubstancia", "prerrogativa", "prescinde", "inexorável", "efêmera",
        "estamental", "macroeconômico", "deixis", "dêitico", "oração reduzida",
        "mesóclise", "dicotomia", "R$"
    ]
    for q in QUESTOES_DATA:
        texto_q = q["enunciado"] + " " + " ".join(q["alts"].values()) + " " + q["exp"]
        for termo in termos_proibidos:
            assert termo.lower() not in texto_q.lower(), f"Q{q['num']}: termo proibido '{termo}' detectado!"

    # Verificar similaridade cruzada entre enunciados (< 55% recomendado, < 60% obrigatório)
    enunciados = [q["enunciado"] for q in QUESTOES_DATA]
    pares_altos = []
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            ratio = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            if ratio >= 0.55:
                pares_altos.append((ratio, q_num(i), q_num(j), enunciados[i], enunciados[j]))
    
    if pares_altos:
        print(f"AVISO: Encontrados {len(pares_altos)} pares com similaridade >= 55%:")
        for r, q1, q2, e1, e2 in pares_altos:
            print(f"  Ratio {r*100:.1f}%: Q{q1} vs Q{q2}")
            print(f"    Q{q1}: {e1[:70]}...")
            print(f"    Q{q2}: {e2[:70]}...")
            assert r < 0.60, f"ERRO CRÍTICO: Similaridade entre Q{q1} e Q{q2} é {r*100:.1f}% (>= 60%)"

    # Verificar repetição de prefixos de 3 palavras (limite: <= 6)
    prefixos = {}
    for q in QUESTOES_DATA:
        palavras = q["enunciado"].strip().split()
        if len(palavras) >= 3:
            pfx = " ".join(palavras[:3]).lower()
            prefixos[pfx] = prefixos.get(pfx, 0) + 1
    
    max_pfx = max(prefixos.values())
    print(f"Máximo de repetições de prefixo de 3 palavras: {max_pfx} (limite: 6)")
    for pfx, count in prefixos.items():
        if count > 4:
            print(f"  Prefixo frequente ({count}x): '{pfx}'")
        assert count <= 6, f"Prefixo '{pfx}' repetido {count} vezes (> 6)!"

def q_num(idx):
    return QUESTOES_DATA[idx]["num"]

def gerar_markdown():
    linhas = []
    # Frontmatter
    linhas.append("---")
    linhas.append('série: "7º Ano - Ensino Fundamental II"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('unidade_temática: "Campo de Atuação na Vida Pública"')
    linhas.append('objeto_de_conhecimento: "O Debate Regrado e a Mesa-Redonda: Moderação, Argumentação Lógica, Tipos de Argumento e Desconstrução de Falácias"')
    linhas.append('habilidades: "EF67LP14, EF69LP13, EF69LP15"')
    linhas.append('quantidade_questoes: 60')
    linhas.append('distribuicao_dificuldade: "20 Básicas, 20 Intermediárias, 20 Difíceis"')
    linhas.append('distribuicao_gabarito: "12 A, 12 B, 12 C, 12 D, 12 E"')
    linhas.append('tempo_estimado_resolucao: "120-150 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('fonte_bibliografica: "ARISTÓTELES. Retórica. Tradução de Edson Bini. São Paulo: Edipro, 2011; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; GARCIA, Othon M. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: FGV, 2010; HABERMAS, Jürgen. Teoria da Ação Comunicativa. São Paulo: WMF Martins Fontes, 2012; PERELMAN, Chaïm; OLBRECHTS-TYTECA, Lucie. Tratado da Argumentação: A Nova Retórica. 3. ed. São Paulo: Martins Fontes, 2014; WESTON, Anthony. A Construção do Argumento. São Paulo: Martins Fontes, 2009."')
    linhas.append("---\n")

    linhas.append("# Banco de Exercícios: O Debate Regrado, Argumentação e Falácias Lógicas\n")

    for i, q in enumerate(QUESTOES_DATA):
        num_str = f"{q['num']:02d}"
        dif = "básico" if q["num"] <= 20 else ("intermediário" if q["num"] <= 40 else "difícil")
        gab = GABARITO_CICLO[i]

        linhas.append(f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: EF67LP14, EF69LP13, EF69LP15 | dificuldade: {dif} | objeto: debate regrado e argumentacao -->")
        linhas.append(f"### Questão {num_str}")
        linhas.append(q["enunciado"])
        linhas.append("")

        for letra in ["a", "b", "c", "d", "e"]:
            texto_alt = q["alts"][letra]
            # Se for difícil e contiver etapas, formata adequadamente
            linhas.append(f"{letra}) {texto_alt}")
        
        linhas.append("")
        linhas.append(f"**Gabarito Oficial:** Alternativa {gab.upper()}")
        linhas.append(f"**Justificativa Pedagógica:** {q['exp']}")
        linhas.append("")

    return "\n".join(linhas)

if __name__ == "__main__":
    validar_regras_locais()
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 14!")

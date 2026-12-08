# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 10
Tema: O Editorial Jornalístico: A Voz Institucional e a Linha Editorial da Imprensa
Habilidades: EF08LP01, EF89LP04, EF89LP06
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-10-editorial-jornalistico-linha-editorial/ebooks/ef08lp01-ef89lp04-editorial-jornalistico-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Jornalístico-Midiático"
objeto_de_conhecimento: "O Editorial Jornalístico: A Voz Institucional do Veículo, Posicionamento Político-Ideológico e Mecanismos de Sustentação da Opinião Coletiva"
habilidades: "EF08LP01, EF89LP04, EF89LP06"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp01-ef89lp04-editorial-jornalistico.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: Editora FGV, 2010; KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e Escrever: Estratégias de Produção Textual. 2. ed. São Paulo: Contexto, 2011; LAGE, Nilson. A Estrutura da Notícia. 5. ed. São Paulo: Ática, 2006."
---

# Banco de Exercícios: O Editorial Jornalístico e a Linha Editorial

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "O que expressa fundamentalmente um editorial jornalístico em um veículo de comunicação?",
        "A posição oficial, institucional e coletiva da empresa de comunicação sobre um tema relevante.",
        "A opinião pessoal e isolada de um leitor que enviou uma mensagem para a redação do jornal.",
        "O relato estritamente neutro e sem adjetivos de um acidente ocorrido na rodovia estadual.",
        "Um poema lírico que homenageia os jornalistas veteranos da imprensa brasileira impressa.",
        "Um anúncio publicitário que divulga as promoções de assinaturas anuais da revista semanal.",
        "O editorial é a voz institucional da empresa jornalística, expressando sua posição oficial perante a agenda pública."
    ),
    (
        2, "basico",
        "Qual é a característica definidora da autoria em um editorial jornalístico tradicional?",
        "Não é assinado por um jornalista individual, expressando a voz de todo o conselho editorial.",
        "Deve ser assinado por todos os repórteres que participaram da cobertura de campo da notícia.",
        "É assinado obrigatoriamente pelo presidente da república ou por um ministro de estado da área.",
        "Traz a assinatura de três leitores escolhidos por sorteio público na página inicial do jornal.",
        "É anônimo porque o autor tem medo de sofrer processos judiciais por suas opiniões expressas.",
        "A ausência de assinatura individual decorre do fato de o texto corporificar o posicionamento da instituição jornalística."
    ),
    (
        3, "basico",
        "O que se entende pelo conceito de 'linha editorial' de um órgão de imprensa?",
        "O conjunto de valores, princípios éticos e diretrizes que orientam o posicionamento do veículo.",
        "O número de linhas impressas permitidas em cada coluna das páginas internas do jornal diário.",
        "A rota de distribuição física dos caminhões que entregam os jornais nas bancas da cidade.",
        "O tipo de fonte tipográfica e o tamanho das letras utilizadas nas manchetes de capa da edição.",
        "A lista de assinantes cadastrados que têm direito a receber os cadernos esportivos no domingo.",
        "A linha editorial abrange os princípios políticos, éticos e filosóficos que guiam a cobertura e as opiniões do veículo."
    ),
    (
        4, "basico",
        "Em que local do jornal impresso ou portal digital o editorial é tradicionalmente publicado?",
        "Em espaço nobre e fixo, na chamada Página de Opinião ou seção de Editoriais.",
        "Nos classificados de compra e venda de imóveis comerciais do último caderno semanal.",
        "Na seção de passatempos e palavras cruzadas ao lado da tira cômica ilustrada da edição.",
        "Espalhado aleatoriamente em notas de rodapé de páginas dedicadas a receitas culinárias.",
        "Exclusivamente no verso do comprovante de pagamento da assinatura digital do portal de notícias.",
        "O editorial ocupa local de destaque reservado e constante no jornal, sinalizando sua importância institucional."
    ),
    (
        5, "basico",
        "Como se caracteriza o tom da linguagem empregada na redação de um editorial sério?",
        "Ponderado, formal, sóbrio e fundamentado em análises consistentes de interesse público.",
        "Grosseiro e informal, com o emprego abusivo de gírias e palavras ofensivas de baixo calão.",
        "Cômico e circense, buscando unicamente fazer o leitor rir das tragédias urbanas noticiadas.",
        "Fantasioso e místico, atribuindo as causas dos problemas sociais à influência das estrelas.",
        "Exageradamente emotivo, com relatos dramáticos de lágrimas e lamentos da vida do redator.",
        "A linguagem do editorial prima pela sobriedade, formalidade, rigor argumentativo e clareza analítica."
    ),
    (
        6, "basico",
        "Qual é o 'gancho noticioso' que motiva a publicação de um editorial jornalístico?",
        "Um acontecimento recente e de grande repercussão que exige posicionamento crítico da imprensa.",
        "A necessidade de preencher uma folha em branco deixada pela falta de anúncios publicitários.",
        "Uma data comemorativa sem relevância social escolhida por votação em aplicativo de mensagens.",
        "O aniversário de fundação de uma padaria tradicional do bairro onde a sede do jornal funciona.",
        "A publicação de um novo romance de ficção científica lançado no mercado editorial estrangeiro.",
        "O editorial é motivado pelo fato jornalístico recente da pauta pública que demanda reflexão institucional."
    ),
    (
        7, "basico",
        "Qual pessoa gramatical do discurso predomina na estruturação formal de um editorial?",
        "Terceira pessoa formal ou primeira pessoa do plural com sentido institucional coletivo.",
        "Primeira pessoa do singular expressando os gostos e preferências pessoais do redator de turno.",
        "Segunda pessoa do singular em tom intimista como se conversasse com um amigo de infância.",
        "Segunda pessoa do plural utilizando termos arcaicos das cortes coloniais dos séculos passados.",
        "Exclusivamente verbos defectivos conjugados no tempo futuro do pretérito do modo subjuntivo.",
        "O editorial emprega a 3ª pessoa para manter aparente impessoalidade ou o 'nós' institucional da empresa."
    ),
    (
        8, "basico",
        "O que distingue fundamentalmente o editorial jornalístico de uma simples notícia informativa?",
        "A notícia relata fatos com busca de objetividade; o editorial analisa e opina sobre o fato.",
        "A notícia é opinativa e o editorial relata apenas os dados numéricos sem qualquer avaliação.",
        "A notícia nunca é publicada em jornais e o editorial só circula em emissoras de rádio piratas.",
        "A notícia é assinada por juízes de direito e o editorial é redigido por peritos criminais federais.",
        "A notícia é restrita aos finais de semana e o editorial é publicado apenas no início do ano letivo.",
        "A notícia foca no relato fidedigno do que aconteceu; o editorial posiciona-se e avalia as consequências do fato."
    ),
    (
        9, "basico",
        "Qual função social a imprensa cumpre ao publicar editoriais críticos sobre a administração pública?",
        "Fiscalizar o poder público, cobrar transparência e orientar o debate democrático na sociedade.",
        "Impedir que os governantes eleitos democraticamente exerçam suas atribuições constitucionais.",
        "Substituir o trabalho da polícia civil e do corpo de bombeiros nas operações de resgate urbano.",
        "Garantir que as empresas privadas não precisem pagar os impostos devidos aos cofres públicos.",
        "Determinar quais candidatos têm permissão legal para disputar as eleições sindicais do estado.",
        "O editorial cumpre o papel de vigilância cívica ('Quarto Poder'), fomentando o controle social das instituições."
    ),
    (
        10, "basico",
        "Na estrutura clássica de um editorial, o que se apresenta no parágrafo de fechamento?",
        "A síntese do posicionamento institucional e recomendações ou cobranças aos responsáveis.",
        "Uma anedota cômica que visa descontrair o ambiente tenso gerado pela leitura da matéria política.",
        "A lista de compras dos equipamentos que o jornal pretende adquirir na próxima feira de tecnologia.",
        "Uma previsão astrológica sobre a economia nacional elaborada por videntes convidados da redação.",
        "A transcrição literal do hino nacional brasileiro com todas as suas estrofes poéticas completas.",
        "A conclusão do editorial reitera a tese institucional e aponta diretrizes, cobranças ou saídas para o problema."
    ),
    (
        11, "basico",
        "Por que o editorial adota uma postura de 'aparente impessoalidade' na sua redação?",
        "Para conferir autoridade, serenidade e peso institucional aos argumentos apresentados ao público.",
        "Porque os membros da redação não possuem documentos de identidade para assinar o documento.",
        "Para que o jornal possa negar perante a justiça que o texto foi escrito pelos seus próprios diretores.",
        "Porque as regras internacionais de jornalismo proíbem que empresas de mídia tenham pensamentos.",
        "Para evitar que os leitores saibam em que país o veículo de comunicação está legalmente sediado.",
        "A aparente impessoalidade transmite a solidez de um consenso colegiado e amadurecido pela diretoria do jornal."
    ),
    (
        12, "basico",
        "Identifique a frase típica de um posicionamento institucional de editorial jornalístico:",
        "É imperativo que os poderes públicos adotem medidas enérgicas para conter as perdas no saneamento.",
        "Ontem à tarde, o motorista do ônibus perdeu o controle da direção e colidiu suavemente no poste.",
        "Eu acredito sinceramente que o meu time de futebol do coração conquistará o título deste ano.",
        "O céu permaneceu claro durante quase todo o final de semana no litoral sul do estado de São Paulo.",
        "Compre duas camisas de algodão e ganhe imediatamente uma caneca térmica na loja do shopping.",
        "O tom assertivo de cobrança aos poderes públicos ('É imperativo que...') é a marca registrada do gênero editorial."
    ),
    (
        13, "basico",
        "O que significa a expressão 'imprensa como o Quarto Poder' na teoria política e jornalística?",
        "A capacidade da imprensa livre de vigiar, fiscalizar e cobrar os três poderes constitucionais do estado.",
        "A criação de um quarto ramo do governo formado exclusivamente por donos de canais de televisão aberta.",
        "A obrigação de todos os cidadãos de assinarem quatro jornais diários diferentes para manter a cidadania.",
        "O poder da imprensa de aprovar leis orçamentárias sem necessidade de votação no congresso nacional.",
        "A existência de quatro edições impressas de notícias que circulam ao longo do dia nas grandes cidades.",
        "A imprensa atua como 'Quarto Poder' pela vigilância crítica contínua exercida sobre Executivo, Legislativo e Judiciário."
    ),
    (
        14, "basico",
        "Em um jornal de linha editorial ecológica e sustentável, qual tese é mais provável encontrar no editorial?",
        "A transição energética para fontes limpas é uma necessidade inadiável para a preservação climática.",
        "O uso irrestrito de combustíveis fósseis poluentes deve ser subsidiado para acelerar o lucro imediato.",
        "A fiscalização de crimes ambientais deve ser suspensa para facilitar o avanço de garimpos ilegais.",
        "O descarte de plástico nos oceanos é um fenômeno natural que não traz riscos para a fauna marinha.",
        "O plantio de árvores nativas em áreas degradadas deve ser proibido por encarecer as obras viárias.",
        "A coerência da linha editorial impõe a defesa da sustentabilidade, da energia limpa e da proteção do meio ambiente."
    ),
    (
        15, "basico",
        "Qual conectivo atua comumente no editorial para introduzir a cobrança final ou proposta de ação?",
        "Urge, portanto.",
        "Todavia, no entanto.",
        "Embora, conquanto.",
        "Visto que, porquanto.",
        "Caso, se acaso.",
        "A locução 'Urge, portanto' alia a ideia de necessidade urgente ao operador lógico de conclusão institucional."
    ),
    (
        16, "basico",
        "Ao contrário do artigo de opinião, em que o autor pode ser um convidado externo, no editorial a voz é:",
        "Exclusivamente do conselho editorial ou da diretoria da própria empresa jornalística.",
        "De qualquer leitor que pague uma taxa de publicação estipulada pela tabela de anúncios do jornal.",
        "Do repórter estagiário mais jovem que tenha ingressado na redação durante a última semana letiva.",
        "De um robô programado para copiar artigos de opinião publicados em jornais de outros continentes.",
        "De líderes comunitários que participam de sorteios públicos na praça matriz da cidade sede.",
        "O editorial é formulado no núcleo do veículo de imprensa, refletindo a convicção de sua cúpula diretiva."
    ),
    (
        17, "basico",
        "Qual é a responsabilidade jurídica e ética de um veículo ao publicar um editorial opinativo?",
        "Responder legalmente por eventuais abusos, injúrias ou calúnias veiculadas sob a sua chancela institucional.",
        "Garantir imunidade parlamentar absoluta aos jornalistas que redigem os textos da primeira página.",
        "Exigir que a polícia apreenda todos os exemplares de jornais concorrentes que discordem de suas teses.",
        "Processar os leitores que decidirem cancelar a assinatura mensal por discordarem do ponto de vista.",
        "Proibir que os governantes citados na matéria apresentem dados oficiais de resposta na imprensa.",
        "A liberdade de imprensa e de expressão é inseparável da responsabilidade jurídica e civil pelas opiniões emitidas."
    ),
    (
        18, "basico",
        "Em um editorial sobre segurança no trânsito, a argumentação apoia-se tipicamente em:",
        "Estatísticas de acidentes, relatórios de trânsito e princípios de preservação da vida.",
        "Poemas de amor romântico sobre viagens de bicicleta em noites de lua cheia de verão.",
        "Previsões meteorológicas que indicam se haverá chuva torrencial no próximo feriado de Páscoa.",
        "Comentários anônimos e ofensivos colhidos em fóruns de jogos eletrônicos na internet.",
        "Lendas folclóricas medievais sobre carruagens assombradas que percorrem estradas rurais.",
        "A autoridade do editorial consolida-se pelo uso de evidências empíricas, dados públicos e valores humanitários."
    ),
    (
        19, "basico",
        "O que significa 'pluralismo de ideias' em um jornal que mantém sua linha editorial bem definida?",
        "Abrir suas páginas de artigos para que diferentes vozes da sociedade possam debater com liberdade.",
        "Mudar de linha editorial todos os dias para agradar unicamente aos partidos que estão no poder.",
        "Proibir que articulistas convidados expressem opiniões divergentes das opiniões do conselho editorial.",
        "Publicar a mesma reportagem traduzida para dez idiomas diferentes na mesma edição impressa.",
        "Garantir que todas as matérias do jornal sejam aprovadas previamente por uma comissão do governo.",
        "Mesmo tendo sua linha editorial própria, um grande jornal democrático acolhe vozes divergentes na sua seção de artigos."
    ),
    (
        20, "basico",
        "Em 'A modernização da infraestrutura não pode esperar mais', a oração expressa:",
        "Um posicionamento enfático de cobrança e juízo de valor sobre a urgência de obras públicas.",
        "Um dado numérico extraído de um censo demográfico oficial realizado pelo instituto de estatística.",
        "A narrativa cronológica de como as ferrovias foram construídas durante o período imperial brasileiro.",
        "Uma oração subordinada adjetiva restritiva reduzida de particípio passado na voz passiva analítica.",
        "Um aviso promocional de que as passagens de trem terão desconto para estudantes no mês de férias.",
        "A afirmação sintetiza a postura crítica e engajada do editorial perante as carências materiais da sociedade."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Analise o trecho de editorial: 'Não se trata de apontar culpados no passado, mas de desenhar um plano sustentável para o futuro da saúde pública'. A estratégia argumentativa baseia-se em:",
        "Superar disputas partidárias estéreis para propor soluções estruturantes e propositivas para a crise.",
        "Defender a impunidade total para gestores que cometeram irregularidades graves no uso de verbas públicas.",
        "Demonstrar que o sistema de saúde não possui problemas reais e que os hospitais atendem com perfeição.",
        "Acusar os médicos de negligência técnica na administração dos recursos orçamentários dos postos de saúde.",
        "Substituir os relatórios sanitários oficiais por lendas populares sobre remédios caseiros tradicionais.",
        "O editorial desvia o debate da polarização estéril ('não se trata de apontar culpados') e orienta o foco para soluções de futuro."
    ),
    (
        22, "intermediario",
        "Por que dois jornais de grande circulação podem ter posicionamentos opostos em seus editoriais sobre uma mesma reforma econômica?",
        "Porque cada veículo possui sua linha editorial própria, refletindo visões político-filosóficas distintas da sociedade.",
        "Porque um dos jornais copiou por engano o texto de uma revista estrangeira sem verificar o idioma original.",
        "Porque as leis brasileiras obrigam que os jornais da mesma cidade sempre defendam teses contraditórias.",
        "Porque os membros do conselho editorial são proibidos de ler relatórios e estatísticas da economia nacional.",
        "Porque os jornais dependem exclusivamente da vontade individual de humoristas para redigirem seus editoriais.",
        "A diversidade de linhas editoriais reflete o pluralismo democrático: veículos liberais, conservadores ou progressistas avaliam fatos sob óticas distintas."
    ),
    (
        23, "intermediario",
        "Em 'A omissão perante o analfabetismo funcional é um crime contra as futuras gerações', o termo 'crime' atua como:",
        "Metáfora moral de forte impacto ético para qualificar a gravidade da negligência educacional.",
        "Classificação penal estrita que exige a prisão preventiva imediata de todos os diretores escolares.",
        "Figura de hipérbole jocosa cujo objetivo primordial é divertir os professores de língua portuguesa.",
        "Pleonasmo vicioso que repete sem necessidade o significado de omissão na oração principal simples.",
        "Anacoluto que quebra o vínculo gramatical entre o sujeito analfabetismo e o predicativo do período.",
        "O emprego metafórico da palavra 'crime' enfatiza a repulsa moral e o repúdio cívico do jornal diante do descaso pedagógico."
    ),
    (
        24, "intermediario",
        "Qual é a função da seção 'Opinião' em um portal jornalístico moderno?",
        "Reunir os editoriais do veículo e uma pluralidade de artigos assinados por colaboradores externos.",
        "Publicar fofocas sobre a vida íntima de artistas e cantores sem qualquer compromisso com a verdade.",
        "Apresentar as previsões meteorológicas para as praias do litoral durante o feriado prolongado.",
        "Armazenar os códigos de programação de computadores que sustentam o funcionamento dos servidores.",
        "Impedir que os leitores enviem cartas e comentários críticos sobre as notícias apuradas pelos repórteres.",
        "A página de Opinião congrega a voz do jornal (editoriais) e o mosaico plural de reflexões assinadas pela sociedade (artigos/colunas)."
    ),
    (
        25, "intermediario",
        "Em 'Embora o governo celebre o superávit nas contas, a fila nos hospitais revela a precariedade dos serviços', o editorial utiliza:",
        "Contraposição entre dados contábeis abstratos e a realidade fática vivida pelos cidadãos nos serviços públicos.",
        "Apelo à fé e às tradições orais dos povos indígenas para explicar a demora no atendimento ambulatorial.",
        "Generalização de evidências singulares que desqualifica a atuação de todos os enfermeiros e auxiliares de saúde.",
        "Eufemismo burocrático com o objetivo de demonstrar que a saúde pública brasileira é modelo para o mundo.",
        "Narrativa lírica sobre a beleza das salas de espera dos centros médicos em dias ensolarados de outono.",
        "O editorial contrapõe o discurso oficial do governo ('superávit') à crueza da experiência fática da população ('fila nos hospitais')."
    ),
    (
        26, "intermediario",
        "Assinale a alternativa que expressa uma formulação de editorial com linguagem sóbria, formal e institucional:",
        "Cabe às instâncias reguladoras apurar com rigor os desvios técnicos e exigir a imediata reparação aos usuários lesados.",
        "A gente acha que esses caras deveriam levar uma bronca das boas para aprenderem a respeitar o povo trabalhador.",
        "Que bagunça vergonhosa foi aquela que aconteceu na avenida principal ontem pela manhã com os ônibus velhos!",
        "Duvidamos que aqueles políticos tenham a decência mínima de devolverem o dinheiro que sumiu do cofre municipal.",
        "Eu vi com os meus próprios olhos que o tráfego de veículos estava completamente parado perto da minha residência.",
        "A opção com 'Cabe às instâncias reguladoras apurar com rigor...' expressa o equilíbrio, a sobriedade e o peso institucional do editorial."
    ),
    (
        27, "intermediario",
        "Em um editorial sobre segurança cibernética, a expressão 'a privacidade não é mercadoria' atua como:",
        "Princípio ético e valor moral fundamental que baliza a defesa dos direitos dos usuários nas redes digitais.",
        "Anúncio promocional que divulga a contratação de planos de internet de alta velocidade para empresas privadas.",
        "Hipérbole sem embasamento que exagera os riscos de vazamento de dados cadastrais no comércio eletrônico.",
        "Zeugma que oculta os nomes das companhias de informática que operam servidores de bancos de dados no país.",
        "Ironia bem-humorada voltada a desestimular o uso de senhas alfanuméricas em computadores pessoais.",
        "A afirmação sintetiza a premissa ética e constitucional do editorial: a intimidade e a privacidade são direitos humanos inegociáveis."
    ),
    (
        28, "intermediario",
        "Como a linha editorial de um veículo de imprensa é revelada ao longo do tempo para o leitor atento?",
        "Pela constância de valores defendidos nos editoriais e pelos critérios de relevância na escolha das pautas de capa.",
        "Pela mudança constante de formato de papel do jornal impresso em cada trimestre do calendário financeiro.",
        "Pela quantidade de fotos coloridas de atletas famosos que aparecem na última página do caderno esportivo.",
        "Pela preferência declarada por um único clube de futebol nos comentários de todas as modalidades olímpicas.",
        "Pela obrigatoriedade de demitir repórteres que não tenham nascido na mesma cidade onde a sede do jornal opera.",
        "A linha editorial revela-se na coerência contínua de seus editoriais e no enquadramento ético conferido à cobertura dos fatos."
    ),
    (
        29, "intermediario",
        "No trecho 'A tolerância com o desmatamento ilegal é incompatível com as metas internacionais assumidas pelo país', o editorial defende:",
        "A fiscalização rigorosa e o cumprimento dos compromissos ecológicos assumidos pelo Estado na diplomacia global.",
        "A saída imediata do Brasil de todos os tratados climáticos das Nações Unidas para baratear a exportação de grãos.",
        "A legalização do garimpo em terras indígenas como estratégia de aceleração do crescimento econômico regional.",
        "A suspensão dos orçamentos destinados aos órgãos ambientais federais para investir em rodovias interestaduais.",
        "A permissão para que os proprietários rurais queimem florestas nativas sem a necessidade de autorização técnica.",
        "O editorial firma posição firme em favor da legalidade ambiental e do prestígio diplomático do país nos acordos de clima."
    ),
    (
        30, "intermediario",
        "Qual é o impacto de um editorial forte de um grande jornal diário sobre a agenda política dos governantes?",
        "Pautar o debate público, pressionar por esclarecimentos oficiais e estimular a revisão de medidas administrativas impopulares.",
        "Obrigar os parlamentares a votarem exatamente de acordo com as determinações expressas no texto publicado pela empresa.",
        "Anular de forma imediata e automática qualquer decisão tomada pelo Supremo Tribunal Federal na mesma semana.",
        "Substituir o processo eleitoral democrático pela indicação direta de novos prefeitos pelo conselho de redação.",
        "Impedir que os canais de televisão aberta transmitam as sessões da câmara municipal em tempo real para a população.",
        "O editorial possui peso simbólico e cívico de pressão pública, induzindo respostas institucionais e pautando a sociedade civil."
    ),
    (
        31, "intermediario",
        "Em 'A preservação do patrimônio histórico não é capricho nostálgico, mas salvaguarda da memória nacional', identifica-se:",
        "Antítese argumentativa que contrapõe a visão preconceituosa do patrimônio à sua relevância identitária real.",
        "Eufemismo que tenta justificar a demolição de casarões antigos tombados pelo patrimônio cultural do estado.",
        "Paradoxo hermético sobre a impossibilidade física de os prédios antigos resistirem à ação do tempo cronológico.",
        "Anacoluto que desarticula o substantivo patrimônio das desinências do verbo transitivo direto salvaguardar.",
        "Silepse de número entre a memória dos cidadãos e a multiplicidade de monumentos tombados no centro histórico.",
        "O texto afasta o rótulo depreciativo ('capricho nostálgico') e afirma a tese da conservação como dever identitário da nação."
    ),
    (
        32, "intermediario",
        "Assinale a alternativa que melhor exemplifica a impessoalidade sóbria característica do editorial:",
        "Espera-se que o parlamento examine a proposta com a serenidade e a responsabilidade que a gravidade do tema exige.",
        "Eu espero do fundo do meu coração que os deputados tenham vergonha e não votem nessa loucura absurda amanhã.",
        "A gente não aguenta mais ver tanta enrolação nos debates da assembleia legislativa durante as tardes de quarta-feira.",
        "Tomara que uma tempestade caia sobre a capital e impeça os políticos de comparecerem à sessão plenária da câmara.",
        "Você já viu que coisa sem sentido estão querendo aprovar para prejudicar o bolso dos motoristas de aplicativos?",
        "A construção passiva sintética/impessoal ('Espera-se que...') e o apelo à serenidade corporificam o tom clássico do editorial de jornal."
    ),
    (
        33, "intermediario",
        "No fragmento 'A ciência não pode ser tratada como inimiga do desenvolvimento econômico', o editorial combate:",
        "O obscurantismo e o negacionismo científico que enfraquecem as bases produtivas e sanitárias da sociedade moderna.",
        "A compra de microscópios eletrônicos e equipamentos laboratoriais importados pelas universidades públicas federais.",
        "A publicação de teses de doutorado e artigos acadêmicos em periódicos especializados indexados no exterior.",
        "A participação de médicos e pesquisadores brasileiros em conferências internacionais sobre vacinas de RNA.",
        "A realização de concursos públicos para o preenchimento de vagas de pesquisadores titulares na fundação de amparo.",
        "A tese editorial refuta a falsa oposição entre rigor científico e prosperidade econômica, defendendo a ciência como alavanca civilizatória."
    ),
    (
        34, "intermediario",
        "Qual é o papel da contra-argumentação em um editorial jornalístico de alta qualidade analítica?",
        "Expor e desmontar as justificativas falhas apresentadas pelas autoridades para manter o problema sem solução.",
        "Concordar com todas as decisões tomadas pelos governantes para manter relações amistosas com o poder político.",
        "Atacar a vida pessoal dos assessores de imprensa dos ministérios com o objetivo de obter vantagens financeiras.",
        "Copiar integralmente os discursos oficiais dos parlamentares sem fazer qualquer comentário ou análise crítica dos dados.",
        "Eliminar todas as informações factuais da matéria para garantir que o leitor compreenda apenas a emoção do texto.",
        "A contra-argumentação no editorial enfrenta os pretextos oficiais, demonstrando sua fragilidade perante o interesse público."
    ),
    (
        35, "intermediario",
        "Em 'A morosidade judicial corrói a confiança do cidadão nas instituições da República', a metáfora 'corrói' denota:",
        "A destruição gradual, contínua e silenciosa da credibilidade pública perante a lentidão dos processos jurídicos.",
        "A ferrugem física que atinge as estruturas metálicas dos tribunais de justiça localizados em cidades praianas.",
        "A certeza matemática de que os juízes de direito são os únicos responsáveis pelas falhas da segurança pública.",
        "Um elogio enfático aos servidores do judiciário pelo trabalho incansável na digitalização de processos criminais.",
        "Uma figura de hipérbole cômica criada para divertir os advogados durante as audiências de instrução e julgamento.",
        "A metáfora do desgaste corrosivo ilustra com precisão a perda paulatina da legitimidade das instituições quando a justiça tarda."
    ),
    (
        36, "intermediario",
        "Assinale o elemento que NÃO deve constar em um editorial jornalístico ético e profissional:",
        "Agressões pessoais chulas, preconceitos discriminatórios e acusações caluniosas sem qualquer base fática.",
        "Análise crítica de índices estatísticos divulgados por instituições públicas oficiais de pesquisa demográfica.",
        "Recomendações fundamentadas aos poderes públicos para a melhoria dos serviços de saneamento básico e saúde.",
        "Cobrança de transparência orçamentária dos órgãos municipais na contratação de obras viárias emergenciais.",
        "Defesa da liberdade de expressão, da dignidade humana e das garantias individuais inscritas na Constituição.",
        "A ética jornalística e o padrão deontológico do editorial vedam ataques pessoais, preconceitos e desinformação difamatória."
    ),
    (
        37, "intermediario",
        "No período 'O combate à evasão escolar exige mais que discursos inflamados; demanda recursos perenes e gestão eficiente', a relação é de:",
        "Contraste entre a retórica vazia dos governantes e as ações orçamentárias e administrativas estruturantes necessárias.",
        "Concordância passiva com os cortes de verbas públicas aplicados aos programas de transporte escolar rural no estado.",
        "Elogio rasgado às promessas eleitorais proferidas em palanques partidários antes das eleições para governador.",
        "Dúvida científica sobre se a frequência escolar diária traz benefícios cognitivos reais para as crianças carentes.",
        "Proposta de encerramento do ensino fundamental obrigatório para baratear a carga tributária das empresas privadas.",
        "O texto desqualifica a mera propaganda verbal ('discursos inflamados') e prescreve o remédio factual: orçamento e gestão profissional."
    ),
    (
        38, "intermediario",
        "Qual recurso de coesão textual é evidenciado pelo emprego de 'Diante desse quadro alarmante...' na abertura de um parágrafo?",
        "Coesão referencial anafórica que resume as denúncias fáticas apresentadas nos parágrafos anteriores do editorial.",
        "Coesão catafórica que antecipa o nome do jornalista responsável pela apuração da matéria investigativa exclusiva.",
        "Figura de zeugma que omite o sujeito gramatical da oração subordinada substantive subjetiva desenvolvida.",
        "Anacoluto poético que quebra a linha de raciocínio da tese para introduzir memórias nostálgicas do autor do texto.",
        "Hipérbato de vocativo que coloca o leitor em posição de inferioridade intelectual perante o conselho do jornal.",
        "A expressão opera uma síntese anafórica coesiva, encapsulando o cenário descrito antes para projetar o desdobramento argumentativo."
    ),
    (
        39, "intermediario",
        "Em um editorial intitulado 'O desafio da convivência cívica', a linha editorial demonstra preocupação primordial com:",
        "A polarização agressiva, a perda da civilidade no debate público e a necessidade de respeito democrático mútuo.",
        "O aumento das taxas de importação de aparelhos eletrônicos de comunicação nas fronteiras alfandegárias do país.",
        "A organização do trânsito de caminhões pesados durante os finais de semana na serra do mar no litoral paulista.",
        "A criação de novos aplicativos de namoro digital voltados para a terceira idade nas grandes capitais metropolitanas.",
        "A substituição de lâmpadas incandescentes por lâmpadas de led nas luminárias da praça central do município sede.",
        "O título e o tema remetem ao imperativo ético da tolerância, do diálogo cidadão e da reconstrução das pontes do convívio democrático."
    ),
    (
        40, "intermediario",
        "Assinale a alternativa que define a relação entre a 'Carta do Leitor' e o 'Editorial' no ecossistema do jornal:",
        "O editorial expressa a voz da empresa e a carta do leitor expressa a reação crítica dos cidadãos perante a cobertura e o editorial.",
        "O editorial é escrito pelos leitores e a carta do leitor é redigida pelo diretor-presidente da empresa de comunicação diária.",
        "Não existe qualquer vínculo entre eles, pois a carta do leitor só pode ser publicada em revistas de histórias em quadrinhos infantis.",
        "Ambos são textos informativos puros que não aceitam o emprego de argumentos, teses ou juízos de valor sobre o mundo exterior.",
        "A carta do leitor é obrigada a concordar integralmente com o editorial, sendo proibida a publicação de críticas ao jornal.",
        "A relação é dialógica e democrática: o jornal emite sua voz oficial no editorial e o leitor tem o espaço da carta para interagir e contestar."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise o trecho de editorial: 'A liberdade de imprensa não é um privilégio corporativo de jornalistas e empresas de comunicação, mas a garantia intransponível de que a sociedade não será mantida na escuridão dos atos sigilosos do poder'.",
        "O texto define a liberdade de imprensa como direito coletivo e pilar democrático de transparência pública, superando a visão corporativista estreita.",
        "O editorial defende que os órgãos de imprensa devem ser isentos do pagamento de qualquer imposto federal ou taxa municipal na circulação física.",
        "O autor sugere que a população comum é incapaz de interpretar os atos administrativos do estado, cabendo esse direito apenas aos repórteres.",
        "A argumentação fundamenta-se em uma falácia de apelo à força militar para garantir que os repórteres tenham acesso irrestrito aos prédios públicos.",
        "A oração final introduz uma dúvida dramática sobre se a transparência pública é realmente necessária para o funcionamento da economia moderna.",
        "O editorial formula a fundamentação constitucional da liberdade de imprensa.\n- **Etapa 1:** Afasta categoricamente a concepção míope de que o livre jornalismo seria privilégio de uma classe profissional ('privilégio corporativo').\n- **Etapa 2:** Afirma seu valor republicano máximo: a liberdade de apurar e publicar é direito difuso do cidadão à informação e à transparência."
    ),
    (
        42, "dificil",
        "No debate sobre regulamentação de plataformas digitais, um editorial de prestígio sustenta: 'Proteger a infância do algoritmo predatório e da violência cibernética não é censura; é imperativo civilizatório de responsabilidade social'. A estratégia baseia-se em:",
        "Ressignificar a regulamentação protetiva, diferenciando-a eticamente da censura autoritária e ancorando-a no dever de proteção integral da infância.",
        "Defender que as redes digitais devem ser integralmente estatizadas e controladas por uma comissão militar encarregada da vigilância moral das famílias.",
        "Apoiar a proibição definitiva de que crianças e adolescentes tenham acesso a qualquer tipo de dispositivo eletrônico conectado à internet.",
        "Cometer a falácia do falso dilema, obrigando o leitor a escolher entre o encerramento do comércio digital ou o fim das escolas públicas fundamentais.",
        "Desqualificar a capacidade técnica dos engenheiros de computação que desenvolvem sistemas operacionais para smartphones modernos.",
        "O editorial opera um refinado desmonte da armadilha retórica das grandes corporações.\n- **Etapa 1:** As corporações costumam rotular qualquer regulação protetiva como 'censura' para fugir da responsabilidade legal.\n- **Etapa 2:** O editorial desmonta esse rótulo demonstrando que proteger crianças de conteúdos nocivos e do vício algorítmico é imperativo civilizatório."
    ),
    (
        43, "dificil",
        "Avalie o impacto da polifonia no editorial: 'Ouviram-se os apelos do empresariado por incentivos fiscais e as advertências de economistas sobre o rombo orçamentário; contudo, a prioridade indeclinável deve ser o combate à fome'. O jornal:",
        "Pondera vozes contraditórias da agenda pública (polifonia) e assume com firmeza a primazia ética da dignidade humana sobre os interesses setoriais.",
        "Demonstra hesitação analítica grave, incapaz de optar por uma linha editorial clara diante das pressões econômicas contraditórias do mercado.",
        "Adota uma postura cínica que desqualifica tanto a produção industrial quanto a disciplina orçamentária dos ministérios governamentais.",
        "Incorre na falácia do espantalho ao caricaturar os alertas dos economistas como se fossem manifestações de desprezo pelas famílias pobres.",
        "Transfere a responsabilidade editorial para os leitores, encerrando o parágrafo com uma interrogação aberta que dispensa resolução pública.",
        "A maturidade editorial acolhe a complexidade do real antes de firmar sua escolha ética.\n- **Etapa 1:** O texto dá visibilidade aos argumentos econômicos concorrentes (empresariado vs equilíbrio fiscal), comprovando pluralismo apuratório.\n- **Etapa 2:** Com o conectivo adversativo 'contudo', ancora sua linha editorial no imperativo moral da vida humana: combater a fome é a prioridade zero."
    ),
    (
        44, "dificil",
        "Em 'A preservação da Amazônia exige o fim da complacência com a grilagem de terras públicas e a aplicação inflexível da lei ambiental', o editorial utiliza:",
        "Argumento por princípio legal republicano articulado em tom de cobrança incisiva ao Poder Executivo e aos órgãos de segurança e fiscalização.",
        "Metáfora de estilo lírico que ameniza a gravidade dos desmatamentos com o objetivo de promover o turismo ecológico internacional na região norte.",
        "Falácia ad hominem que ataca pessoalmente as famílias de ribeirinhos que dependem da pesca artesanal para a subsistência cotidiana.",
        "Concessão diplomática que autoriza a invasão pacífica de reservas biológicas desde que os madeireiros façam o plantio de mudas de eucalipto.",
        "Anacoluto sintático que quebra a concordância entre o substantivo floresta e os verbos de ação militar destacados no predicado composto.",
        "A editorialização firma postura firme contra a ilegalidade fundiária e florestal.\n- **Etapa 1:** Identifica a raiz fática do desastre: a grilagem e a complacência administrativa com os infratores ambientais.\n- **Etapa 2:** Conclama o Estado ao cumprimento inegociável de sua função coercitiva: aplicar a legislação com rigor e tolerância zero."
    ),
    (
        45, "dificil",
        "Analise a função das aspas e modalizadores no trecho de editorial: 'Sob o manto de uma \"modernização administrativa\", esconde-se o sucateamento deliberado dos centros de pesquisa científica'. O efeito estilístico é:",
        "Empregar ironia crítica nas aspas para denunciar a maquiagem retórica e usar o modalizador 'deliberado' para apontar a intencionalidade do desmonte.",
        "Demonstrar que o conselho editorial concorda com a modernização anunciada e apoia a redução das bolsas de pesquisa acadêmica no país.",
        "Inserir uma citação literal da Constituição de 1988 que garante aos cientistas a estabilidade funcional em cargos públicos federais.",
        "Cometer um erro ortográfico manifesto de pontuação que anula o sentido argumentativo do parágrafo de introdução da matéria opinativa.",
        "Disfarçar a falta de conhecimento dos editores sobre os custos de manutenção dos reatores e aceleradores de partículas atômicas.",
        "A ironia e a modulação operam o desmascaramento do discurso oficial.\n- **Etapa 1:** As aspas em 'modernização administrativa' distanciam o jornal daquele rótulo oficial, apontando seu caráter falacioso.\n- **Etapa 2:** O adjetivo modalizador 'deliberado' qualifica o sucateamento como política intencional, e não mero acidente orçamentário."
    ),
    (
        46, "dificil",
        "No fechamento de um editorial sobre a crise carcerária: 'Não há solução mágica nem espaço para a barbárie; o restabelecimento da legalidade nas prisões é condição indispensável para a segurança nas ruas'. A tese articula:",
        "A interdependência estrutural entre a garantia de dignidade e legalidade no sistema prisional e a redução da criminalidade no espaço urbano.",
        "A defesa do aumento irrestrito das penas e da suspensão de todos os direitos humanos para os condenados por crimes contra o patrimônio privado.",
        "A proposta de terceirização total de presídios para corporações internacionais com a anulação do papel fiscalizador do Ministério Público.",
        "A conclusão de que a violência urbana é um fenômeno invencível que independe da gestão carcerária ou das políticas de segurança do Estado.",
        "Um paradoxo poético barroco com a finalidade de entreter os advogados criminalistas durante as pausas dos julgamentos do tribunal do júri.",
        "O editorial supera o senso comum punitivista apontando a verdade sistêmica.\n- **Etapa 1:** Afasta extremos estéreis: recusa 'soluções mágicas' e rechaça 'a barbárie' violadora da lei.\n- **Etapa 2:** Demonstra que a legalidade e a ordem no sistema carcerário são a base para a segurança pública de toda a sociedade lá fora."
    ),
    (
        47, "dificil",
        "Como a imprensa exerce o seu papel de mediação cívica ao publicar editoriais sobre tragédias provocadas por eventos climáticos extremos?",
        "Apontando as causas do desastre, cobrando responsabilidade dos governantes na prevenção de áreas de risco e conclamando à solidariedade cidadã.",
        "Atribuindo as enchentes e deslizamentos unicamente à fatalidade do destino para isentar prefeitos e governadores de qualquer responsabilidade.",
        "Proibindo que os repórteres mostrem o sofrimento das famílias desalojadas para não chocar a audiência do horário nobre da televisão.",
        "Defendendo que a população atinja os prédios das prefeituras com atos de vandalismo para expressar seu desespero perante o luto familiar.",
        "Aproveitando a tragédia para vender remédios e alimentos com preços abusivos aos desabrigados reunidos nos ginásios municipais de esportes.",
        "O editorial em momentos de comoção alia o dever analítico à urgência solidária.\n- **Etapa 1:** Recusa a desculpa cômoda da 'fatalidade natural', cobrando a negligência em planejamento urbano e moradia digna.\n- **Etapa 2:** Atua na convocação dos poderes públicos para socorro urgente e estimula o engajamento cívico solidário da comunidade nacional."
    ),
    (
        48, "dificil",
        "Em 'A tentativa de asfixiar financeiramente os festivais culturais sob alegações moralistas revela uma intolerância provinciana que empobrece o espírito público', o editorial posiciona-se em defesa de:",
        "A pluralidade estética, a liberdade de criação artística e o investimento público na cultura como dimensões da cidadania democrática.",
        "O cancelamento definitivo de todos os incentivos fiscais da Lei Rouanet em favor da ampliação de rodovias de tráfego de caminhões de soja.",
        "A imposição de uma censura prévia religiosa sobre todas as peças teatrais e espetáculos de dança apresentados em praças públicas.",
        "A transferência dos museus históricos e pinacotecas para a administração de clubes de tiro esportivo e caça desportiva regional.",
        "A obrigatoriedade de que todos os artistas plásticos prestem exames de ideologia partidária perante uma comissão do ministério da justiça.",
        "O editorial combate a asfixia ideológica sobre as artes.\n- **Etapa 1:** Desqualifica as alegações moralistas como expressão de 'intolerância provinciana'.\n- **Etapa 2:** Afirma com robustez a tese de que a arte plural e livre é riqueza do espírito público que o Estado democrático tem o dever de incentivar."
    ),
    (
        49, "dificil",
        "Avalie o nexo coesivo e argumentativo em: 'O país precisa de estabilidade fiscal; por isso, cortes cegos na pesquisa científica representam um tiro no pé do próprio desenvolvimento'. O editorial expõe:",
        "A contradição entre a meta legítima de responsabilidade fiscal e a prática irracional de cortar verbas da ciência, motor do PIB futuro.",
        "A concordância plena com a extinção dos laboratórios de biologia molecular e física nuclear das universidades estaduais de ensino superior.",
        "A proposta de que o pagamento dos juros da dívida pública seja suspenso unilateralmente por decreto militar do poder executivo federal.",
        "Um caso de anacoluto grave que invalida a compreensão do parágrafo de introdução sobre a arrecadação tributária dos estados federados.",
        "A recomendação de que as empresas farmacêuticas privadas deixem de registrar patentes científicas no território nacional brasileiro.",
        "A inteligência argumentativa do editorial opera por demonstração pragmática da incoerência.\n- **Etapa 1:** Reconhece a importância do equilíbrio nas contas públicas ('precisa de estabilidade fiscal').\n- **Etapa 2:** Demonstra a irracionalidade dos 'cortes cegos': paralisar a ciência destrói a inovação e o crescimento, inviabilizando a própria arrecadação futura."
    ),
    (
        50, "dificil",
        "No fragmento 'A democracia não sobrevive como um monólogo dos vitoriosos; ela se alimenta do diálogo com as minorias e da observância estrita da Constituição', a imagem do 'monólogo' atua para:",
        "Criticar o autoritarismo de maiorias ocasionais e ressaltar a salvaguarda dos direitos fundamentais das minorias no Estado de Direito.",
        "Propor que os debates parlamentares sejam substituídos por monólogos teatrais encenados por atores profissionais de novelas de época.",
        "Defender que apenas os partidos políticos vitoriosos nas urnas tenham o direito de utilizar os microfones da câmara dos deputados federais.",
        "Recomendar a extinção das eleições gerais diretas em favor de consultas plebiscitárias informais realizadas em redes sociais privadas.",
        "Classificar a Constituição Federal de 1988 como um documento arcaico e superado que impede a manifestação soberana das massas populares.",
        "A editorialização resgata a essência contramajoritária da democracia constitucional.\n- **Etapa 1:** Rejeita a tirania da maioria que pretende calar a oposição ('monólogo dos vitoriosos').\n- **Etapa 2:** Afirma que a saúde da República depende do contraditório plural, do respeito às minorias e dos freios constitucionais ao poder."
    ),
    (
        51, "dificil",
        "Em um editorial sobre a crise da água, o veículo afirma: 'Negar a emergência hídrica com base na chuva de ontem é um atestado de miopia governamental'. A metáfora 'miopia governamental' tem o propósito de:",
        "Denunciar a falta de planejamento estratégico de longo prazo dos gestores que se apoiam em alívios temporários para não agir.",
        "Exigir que os secretários de obras públicas façam consultas oftalmológicas anuais em hospitais conveniados do sistema único de saúde.",
        "Explicar que a chuva forte do final de semana causou problemas de visibilidade nos vidros dos carros oficiais da comitiva do prefeito.",
        "Justificar a ausência de obras de transposição de bacias hidrográficas em razão da umidade relativa do ar no semiárido brasileiro.",
        "Apresentar uma hipérbole cômica com a intenção de diminuir o valor dos pluviômetros instalados pelo centro de desastres naturais.",
        "O editorial fustiga a falta de visão de estadista perante crises graves.\n- **Etapa 1:** A chuva pontual de um único dia traz alívio passageiro, mas não recarrega os aquíferos nem resolve a escassez estrutural.\n- **Etapa 2:** Rotular a inação como 'miopia governamental' cobra visão de longo prazo e responsabilidade técnica dos governantes."
    ),
    (
        52, "dificil",
        "Analise o valor ético e retórico da autocorreção no jornalismo: 'Erramos: a correção tempestiva e transparente de um dado incorreto não diminui o jornal; engrandece o seu compromisso com a verdade fática perante os leitores'.",
        "A prática reafirma a probidade deontológica da imprensa, estabelecendo que a fidelidade aos fatos é superior à vaidade institucional de infalibilidade.",
        "Trata-se de uma estratégia desonesta para escapar de multas aplicadas pelas agências de publicidade e propaganda comercial de rádio.",
        "Demonstra a incapacidade estrutural dos repórteres investigativos em verificar a autenticidade de documentos públicos confidenciais.",
        "Constitui um recurso jurídico irrelevante que não produz qualquer efeito no julgamento de ações civis indenizatórias na justiça.",
        "Comprova que as notícias divulgadas pela imprensa profissional possuem o mesmo grau de confiabilidade de mensagens anônimas de redes.",
        "A transparência do 'Erramos' é o grande divisor de águas da imprensa profissional.\n- **Etapa 1:** Ao admitir o equívoco com prontidão e sem subterfúgios, o jornal abandona a pose arrogante de infalibilidade.\n- **Etapa 2:** A correção pública consolida o pacto de confiança com o leitor, demonstrando que o compromisso supremo é com a verdade factual."
    ),
    (
        53, "dificil",
        "No trecho 'O combate à desinformação não se fará pela censura estatal prévia, mas pelo fortalecimento da educação midiática e do jornalismo profissional rigoroso', a tese sustenta que:",
        "A vacina mais eficaz contra as notícias fraudulentas reside no pensamento crítico dos cidadãos e na oferta de apuração jornalística qualificada.",
        "O governo deve criar um departamento de censura preventiva para ler todas as matérias jornalísticas antes de sua publicação nos portais.",
        "O público leitor deve ser proibido de compartilhar qualquer informação nas redes que não venha acompanhada de selo de cartório de notas.",
        "A internet deve ser desconectada no país até que todos os cidadãos completem cursos universitários de comunicação social e redação.",
        "O jornalismo profissional é o único culpado pela proliferação de boatos e calúnias durante os períodos de campanhas eleitorais municipais.",
        "O editorial formula a saída emancipatória e democrática contra as fake news.\n- **Etapa 1:** Rejeita a censura governamental prévia, que sempre degenera em instrumento de perseguição de opositores políticos.\n- **Etapa 2:** Propõe a solução sustentável: investir na formação crítica do leitor (letramento midiático) e valorizar a imprensa que apura com método."
    ),
    (
        54, "dificil",
        "Em 'A pontualidade e a limpeza do transporte coletivo não são favores da prefeitura, mas direitos básicos contratados pelo pagamento das tarifas', o autor fundamenta-se em:",
        "Argumento por princípio cívico e contratual de defesa dos direitos do consumidor de serviços públicos essenciais.",
        "Narrativa de ficção urbana inspirada nas greves de maquinistas de trem que paralisaram as ferrovias inglesas no século dezenove.",
        "Falácia do apelo à emoção com o propósito de comover os empresários donos das concessionárias de linhas de ônibus urbanos.",
        "Eufemismo que busca suavizar as panes constantes registradas nos motores a diesel dos veículos que operam no transporte escolar.",
        "Anacoluto poético que inverte os substantivos tarifa e limpeza na oração subordinada substantive predicativa invertida.",
        "O editorial desconstrói a cultura paternalista do poder público.\n- **Etapa 1:** Recusa a ótica clientelista de tratar serviços essenciais como 'benefício concedido' ou 'favor do prefeito'.\n- **Etapa 2:** Enquadra a questão na lógica do Direito Administrativo: o passageiro paga tarifa e tributos, tendo o direito legal à qualidade e pontualidade."
    ),
    (
        55, "dificil",
        "No período 'O atraso na vacinação infantil é intolerável; não faltam doses no estoque, falta competência de gestão e clareza na comunicação pública', a estrutura oracional:",
        "Identifica o cerne da falha governamental por meio de antítese contrastiva ('não faltam doses... falta competência') de alto poder persuasivo.",
        "Constrói um paradoxo biológico que impede os agentes sanitários municipais de identificarem os lotes de imunizantes armazenados nas salas frias.",
        "Utiliza eufemismos burocráticos para encobrir a responsabilidade dos secretários de saúde pelo vencimento do prazo das ampolas de vacina.",
        "Comete a falácia ad hominem ao desqualificar a integridade moral dos médicos pediatras que atuam na vacinação dos bebês recém-nascidos.",
        "Estrutura um anacoluto no qual o sujeito doses perde o controle da concordância verbal com o predicado nominal do período simples.",
        "A antítese fática isola a incompetência administrativa sem rodeios.\n- **Etapa 1:** 'Não faltam doses' derruba o pretexto material ou de desabastecimento internacional.\n- **Etapa 2:** 'Falta competência de gestão' aponta cirurgicamente a causa humana e política da crise, responsabilizando os gestores pela inércia."
    ),
    (
        56, "dificil",
        "Avalie a frase: 'A segurança nas escolas não será construída transformando colégios em quartéis, mas fortalecendo redes de acolhimento psicossocial e cultura de paz'. O editorial propõe:",
        "A substituição do modelo punitivo e militarizado pela abordagem preventiva, humanizada e multidisciplinar de mediação de conflitos escolares.",
        "A instalação de torres de vigilância armada e detectores de metal em todas as portas de salas de aula do ensino fundamental municipal.",
        "A suspensão das aulas presenciais por dois anos letivos consecutivos para que os policiais façam revistas minuciosas nas bibliotecas.",
        "A permissão para que os estudantes levem objetos cortantes para a escola para se defenderem de eventuais ameaças de agressão física.",
        "A contratação de empresas privadas de segurança para monitorar as conversas e os diários íntimos de todos os estudantes no recreio.",
        "O editorial intervém na pauta da segurança pública desconstruindo soluções fáceis e armamentistas.\n- **Etapa 1:** Rejeita a militarização da ambiência escolar ('transformar colégios em quartéis'), que adoece e intimida os alunos.\n- **Etapa 2:** Aponta a solução sustentável e pedagógica: acolhimento psicossocial, escuta ativa, valorização docente e cultura de paz."
    ),
    (
        57, "dificil",
        "Em 'A ética não é uma fantasia de ocasião que se veste conforme as conveniências do momento político; é a bússola inegociável da vida pública', as metáforas articulam:",
        "Uma condenação intransigente ao oportunismo partidário e a afirmação dos valores morais como guia permanente das decisões de governo.",
        "Uma defesa apaixonada das festas populares de carnaval em que as pessoas usam fantasias coloridas de personagens históricos brasileiros.",
        "Uma teoria de navegação marítima que exige a compra de bússolas de alta precisão para orientar os navios de guerra da marinha nacional.",
        "Um caso de pleonasmo vicioso que repete sem necessidade o significado das palavras momento e política na oração principal simples.",
        "Um hipérbato técnico que posiciona os adjuntos adverbiais de modo antes do sujeito agente nas orações reduzidas de gerúndio formal.",
        "As metáforas da 'fantasia descartável' versus 'bússola permanente' operam uma demarcação moral exemplar.\n- **Etapa 1:** A 'fantasia de ocasião' simboliza o falso moralismo de conveniência que se altera conforme os ventos do poder.\n- **Etapa 2:** A 'bússola inegociável' estabelece a ética como referencial firme e imutável que deve balizar qualquer governante republicano."
    ),
    (
        58, "dificil",
        "Assinale a alternativa que expressa o compromisso do jornalismo com o combate a fake news nas coberturas de saúde:",
        "A checagem rigorosa de dados clínicos e a consulta a entidades científicas consagradas são barreiras indeclináveis contra o charlatanismo digital.",
        "A publicação de boatos populares sobre curas milagrosas de doenças graves atende ao direito de entretenimento e imaginação poética dos leitores.",
        "A reprodução de postagens sem autoria retirada de grupos de conversas de celulares deve ser a principal fonte de notícias médicas dos jornais.",
        "Os repórteres de saúde não devem entrevistar médicos e virologistas experientes para não complicar o entendimento do público leitor comum.",
        "Os remédios caseiros vendidos em feiras livres sem autorização da vigilância sanitária devem ter anúncios gratuitos na capa das edições.",
        "O compromisso com a ciência salva vidas e fundamenta a deontologia do jornalismo sério.\n- **Etapa 1:** A desinformação em saúde mata e adoece pessoas vulneráveis seduzidas por promessas fáceis e curandeirismo digital.\n- **Etapa 2:** A checagem rigorosa e a validação por sociedades médicas e científicas constituem o dever ético indeclinável da imprensa profissional."
    ),
    (
        59, "dificil",
        "No fragmento 'A soberania nacional corporifica-se na garantia de educação de qualidade para cada criança, e não em discursos armamentistas que dividem o povo', o editorial ressignifica a soberania como:",
        "Desenvolvimento do capital humano, emancipação cidadã e universalização de direitos sociais, superando o nacionalismo belicoso estéril.",
        "A compra urgente de submarinos nucleares e caças de combate para patrulhar as fronteiras territoriais com países vizinhos da América do Sul.",
        "A expulsão imediata de todos os cidadãos estrangeiros que residam legalmente no território brasileiro exercendo atividades industriais.",
        "A criação de uma barreira alfandegária que impeça a importação de livros de literatura e dicionários didáticos de outras nações de língua portuguesa.",
        "O cancelamento de todas as bolsas de estudo no exterior oferecidas a pesquisadores e professores de universidades públicas federais.",
        "O editorial opera uma modernização conceitual de profundo teor humanista.\n- **Etapa 1:** Recusa a visão militarista e arcaica que reduz a soberania a armas, tanques e bravatas bélicas divisórias.\n- **Etapa 2:** Afirma que a verdadeira soberania de uma nação no século XXI constrói-se nas salas de aula: educando, cuidando e emancipando seus filhos."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a arquitetura, a deontologia e a relevância social do editorial jornalístico na democracia:",
        "O editorial expressa a voz institucional da empresa de mídia, sustentando sua linha editorial com aparente sobriedade e vigilância ética republicana em favor do bem comum.",
        "O editorial caracteriza-se por trazer a assinatura do jornalista mais graduado da redação, devendo defender exclusivamente os interesses comerciais de seus maiores anunciantes.",
        "A ausência de assinatura no editorial confere ao jornal o direito de publicar dados forjados e denúncias caluniosas sem qualquer possibilidade de responsabilização jurídica civil.",
        "A linha editorial de um veículo de imprensa é imutável e proíbe terminantemente a publicação de artigos de opinião que apresentem pontos de vista divergentes dos seus diretores.",
        "O editorial pertence à tipologia narrativa de crônica de costumes, tendo como objetivo exclusivo o divertimento familiar dos leitores no café da manhã dos finais de semana.",
        "A afirmativa resume com perfeição e rigor científico a essência do gênero editorial.\n- **Etapa 1:** Identifica os pilares definidores: voz institucional, sem assinatura individual, ancorada em uma linha editorial de princípios.\n- **Etapa 2:** Consagra sua função democrática: sobriedade argumentativa, cobrança do poder público ('Quarto Poder') e defesa intransigente do bem comum."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP01, EF89LP04, EF89LP06 | dificuldade: {dif} | objeto: O Editorial Jornalístico: A Voz Institucional e a Linha Editorial da Imprensa -->\n"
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
3. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
4. GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.
5. KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. *Ler e Escrever: Estratégias de Produção Textual*. 2. ed. São Paulo: Contexto, 2011.
6. LAGE, Nilson. *A Estrutura da Notícia*. 5. ed. São Paulo: Ática, 2006.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 10!")

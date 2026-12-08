# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 18
Tema: A Narrativa de Ficção Científica e a Distopia: Especulação Científica e Dilemas Éticos
Habilidades: EF89LP32, EF89LP33, EF89LP34
"""
import re
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-18-campo-literario-conto-ficcao-cientifica-distopia/ebooks/ef89lp32-ef89lp33-ficcao-cientifica-distopia-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Artístico-Literário"
objeto_de_conhecimento: "A Narrativa de Ficção Científica e a Distopia: Especulação Científica, Sociedades Futuristas, Dilemas Éticos e Construção da Verossimilhança Fantástica"
habilidades: "EF89LP32, EF89LP33, EF89LP34"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef89lp32-ef89lp33-ficcao-cientifica-distopia.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CANDIDO, Antonio. O Discurso e a Cidade. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2010; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: Editora FGV, 2010; TODOROV, Tzvetan. As Estruturas Narrativas. 4. ed. São Paulo: Perspectiva, 2008."
---

# Banco de Exercícios: Ficção Científica, Distopia e Imaginação Ética

"""

questions_data = [
    # --- BÁSICOS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a característica definidora da ficção científica que a diferencia da literatura fantástica tradicional?",
        "Ancorar seus acontecimentos extraordinários em hipóteses científicas ou tecnológicas plausíveis, e não em magia.",
        "Apresentar dragões que cospem fogo e bruxos com varinhas mágicas em florestas medievais encantadas.",
        "Copiar notícias reais de jornais diários sem acrescentar nenhum elemento de imaginação narrativa ao enredo.",
        "Relatar fatos históricos verdadeiros sobre a independência de países sem alterar nenhuma data do passado.",
        "Descrever receitas culinárias para preparar refeições em acampamentos escoteiros de cidades do interior.",
        "A ficção científica apoia-se no princípio da especulação científica plausível, enquanto a fantasia usa forças mágicas."
    ),
    (
        2, "basico",
        "Qual obra de 1818, escrita por Mary Shelley, é amplamente consagrada como o marco fundador da ficção científica moderna?",
        "Frankenstein ou o Prometeu Moderno.",
        "Dom Quixote de la Mancha.",
        "Alice no País das Maravilhas.",
        "A Moreninha de Joaquim Manuel de Macedo.",
        "O Pequeno Príncipe de Saint-Exupéry.",
        "Frankenstein é o marco fundador da ficção científica ao substituir a magia pela ciência laboratorial da época."
    ),
    (
        3, "basico",
        "O que representa o conceito literário de 'Novum' formulado pelo crítico Darko Suvin na ficção científica?",
        "A inovação tecnológica ou científica ficcional que altera as regras do mundo e desencadeia a narrativa.",
        "O número da página em que o herói da história decide casar-se com a princesa do reino distante.",
        "A marca de tinta utilizada pelo autor para imprimir as palavras da história em folhas de papel reciclado.",
        "O nome do primeiro leitor que comprou o exemplar do livro na feira literária da cidade natal do escritor.",
        "A regra gramatical que proíbe o uso de verbos no passado durante as conversas entre personagens robôs.",
        "O 'Novum' é o elemento de novidade científica plausível que estranha a realidade e organiza a trama ficcional."
    ),
    (
        4, "basico",
        "O que diferencia fundamentalmente uma sociedade 'utópica' de uma sociedade 'distópica'?",
        "A utopia descreve uma sociedade ideal harmônica e justa; a distopia retrata um pesadelo autoritário e desumanizado.",
        "A utopia aborda viagens espaciais tripuladas e a distopia fala exclusivamente sobre a vida de animais da fazenda.",
        "A utopia não tem personagens humanos e a distopia é escrita apenas por crianças em escolas municipais.",
        "A distopia termina sempre com uma festa cívica alegre e a utopia proíbe a presença de instrumentos musicais.",
        "A utopia exige o uso de rimas ricas em todos os parágrafos e a distopia só pode ser contada em versos livres.",
        "Utopia é o ideal da convivência perfeita; distopia é o alerta crítico sobre tiranias, opressão e desumanização."
    ),
    (
        5, "basico",
        "Qual é a função do 'Grande Irmão' (Big Brother) no romance distópico '1984' de George Orwell?",
        "Simbolizar a vigilância constante e onipresente do Estado totalitário sobre todos os atos e pensamentos dos cidadãos.",
        "Ajudar os estudantes com dificuldades em lições de matemática nos plantões de reforço escolar aos sábados.",
        "Organizar campeonatos de natação para jovens moradores de cidades litorâneas durante o recesso de inverno.",
        "Distribuir alimentos orgânicos gratuitos para famílias que não possuem renda formal em comunidades rurais.",
        "Ensinar os cidadãos a plantar árvores frutíferas em praças públicas para embelezar o centro histórico da capital.",
        "O Grande Irmão encarna o poder panóptico absoluto que aniquila a privacidade, a liberdade e a dissidência."
    ),
    (
        6, "basico",
        "O que estabelece a Primeira Lei da Robótica formulada pelo escritor Isaac Asimov?",
        "Um robô não pode ferir um ser humano ou, por inação, permitir que um ser humano sofra algum mal.",
        "Um robô deve sempre vencer todas as partidas de xadrez disputadas contra computadores de grandes capitais.",
        "Um robô tem a obrigação de limpar o quarto de seu dono três vezes por dia com vassouras mecânicas.",
        "Um robô só pode conversar com pessoas adultas caso utilize fones de ouvido conectados à rede de internet.",
        "Um robô deve consumir todo o combustível da fábrica antes do encerramento das atividades do turno noturno.",
        "A Primeira Lei de Asimov consagra a inviolabilidade e a primazia absoluta da integridade do ser humano."
    ),
    (
        7, "basico",
        "O que caracteriza o conceito de 'Novilíngua' criado por George Orwell em sua obra distópica?",
        "A redução proposital do vocabulário pelo governo para estreitar o pensamento e impossibilitar ideias rebeldes.",
        "A criação de um idioma musical que utiliza apenas assobios e palmas para expressar carinho entre amigos.",
        "A tradução de romances clássicos da antiguidade para gírias modernas usadas por jovens em redes sociais.",
        "A invenção de um sistema de escrita com caracteres luminosos para orientar navegadores em noites escuras.",
        "A obrigação de que todas as pessoas conversem cantando hinos patrióticos em solenidades oficiais da nação.",
        "A Novilíngua amputa palavras para mutilar a consciência, tornando o pensamento crítico literalmente impensável."
    ),
    (
        8, "basico",
        "Qual é o papel da verossimilhança interna na construção de um mundo de ficção científica?",
        "Garantir coerência e fidelidade às regras próprias estabelecidas para a tecnologia e para a sociedade criada.",
        "Obrigar que todas as naves espaciais da história tenham a mesma cor e o mesmo tamanho dos carros da cidade.",
        "Exigir que todos os fatos narrados tenham acontecido de verdade na época do nascimento do pai do escritor.",
        "Fazer com que os personagens utilizem os mesmos uniformes usados pelos policiais militares da comarca.",
        "Impedir a presença de planetas desconhecidos em histórias que abordem viagens para fora da Via Láctea.",
        "A verossimilhança interna assegura a credibilidade do pacto de leitura mantendo a consistência do universo criado."
    ),
    (
        9, "basico",
        "O que explora o subgênero da ficção científica conhecido como 'pós-apocalíptico'?",
        "A sobrevivência humana e os conflitos sociais e morais em um planeta devastado por catástrofes extremas.",
        "A vida pacífica e tranquila de camponeses que plantam flores coloridas em vales alpinos sem problemas.",
        "A inauguração de grandes centros comerciais de luxo onde todos os produtos são distribuídos de graça.",
        "As viagens de navios à vela que transportavam mercadorias exóticas entre portos da Ásia no século dezesseis.",
        "O cotidiano de crianças em creches públicas que aprendem cantigas de roda tradicionais com professoras.",
        "Narrativas pós-apocalípticas investigam a fragilidade da civilização e a reorganização ética após o colapso."
    ),
    (
        10, "basico",
        "Qual dilema bioético contemporâneo é comumente antecipado em contos sobre clonagem humana?",
        "O risco de instrumentalização da vida humana e a perda de singularidade e autonomia do ser clonado.",
        "A dificuldade de os clones encontrarem roupas de cores diferentes das peças utilizadas por seus criadores.",
        "A proibição de que os clones participem de jogos de basquetebol de salão em olimpíadas estudantis da escola.",
        "O aumento das mensalidades de academias esportivas que atendem pessoas nascidas em anos de número par.",
        "A necessidade de os clones memorizarem a receita de bolos de fubá para agradar aos familiares nos almoços.",
        "A clonagem ficcional questiona a dignidade, a identidade individual e os limites morais da engenharia genética."
    ),
    (
        11, "basico",
        "Por que as narrativas distópicas costumam apresentar governos que controlam rigorosamente os livros e a memória?",
        "Porque o conhecimento crítico e a memória do passado são ferramentas poderosas de resistência contra a opressão.",
        "Porque os livros didáticos de papel pesam muito e atrapalham a limpeza dos armários de prédios governamentais.",
        "Porque os governantes preferem que os moradores das cidades passem o dia inteiro praticando esportes ao ar livre.",
        "Porque as bibliotecas públicas gastam muita energia elétrica mantendo lâmpadas acesas durante o expediente da tarde.",
        "Porque os livros de ficção contêm segredos matemáticos capazes de desativar os motores de automóveis a gasolina.",
        "O apagamento da memória e a censura estética são táticas centrais para submeter a mente cidadã ao arbítrio."
    ),
    (
        12, "basico",
        "Como a ficção científica atua como espelho crítico do presente histórico em que foi escrita?",
        "Projeta tendências, contradições e medos da sociedade atual em futuros possíveis para provocar reflexão ética.",
        "Garante que todos os problemas sociais reais da humanidade desaparecerão em menos de cinco anos corridos.",
        "Obriga os leitores a construir robôs mecânicos com peças de sucata encontradas em oficinas do bairro.",
        "Afirma que a história da humanidade não tem nenhum valor e que os povos antigos não sabiam pensar.",
        "Publica a lista dos candidatos que vencerão as próximas disputas eleitorais em capitais de estados vizinhos.",
        "Ao especular sobre o amanhã, o autor interroga as escolhas morais, políticas e tecnológicas do mundo de hoje."
    ),
    (
        13, "basico",
        "Qual é a característica do tempo narrativo na maioria dos contos de ficção científica futurista?",
        "Tempo cronológico projetado para o futuro, articulado a marcas temporais fictícias e neologismos temporais.",
        "Tempo exclusivamente circular no qual todos os fatos se repetem a cada três minutos de relógio oficial.",
        "Tempo psicológico imutável que impede que os personagens percebam se é dia ensolarado ou noite chuvosa.",
        "Tempo pretérito fixado no século doze europeu sem qualquer menção a máquinas ou eletricidade moderna.",
        "Tempo suspenso onde os acontecimentos não têm ordem e as frases são escritas de cabeça para baixo nas folhas.",
        "A projeção cronológica prospectiva constrói a distância ficcional necessária para o experimento social do gênero."
    ),
    (
        14, "basico",
        "O que caracteriza a figura do 'cientista desmedido' ou prometeico em narrativas como Frankenstein?",
        "A ambição de ultrapassar os limites éticos da natureza sem ponderar as consequências trágicas de seus atos.",
        "O hábito de cuidar de animais feridos com remédios caseiros feitos com folhas colhidas em quintais floridos.",
        "A decisão voluntária de doar todas as suas ferramentas e cadernos de anotações para estudantes pobres.",
        "A recusa em utilizar aparelhos elétricos optando por trabalhar apenas com velas de parafina nas madrugadas.",
        "O medo excessivo de cometer erros ortográficos nas cartas que envia aos membros de academias de letras.",
        "O arquétipo prometeico encarna a soberba tecnocientífica que desafia limites éticos e gera monstros incontroláveis."
    ),
    (
        15, "basico",
        "Qual é o objetivo do uso de neologismos científicos (palavras inventadas) em contos de ficção espacial?",
        "Conferir autenticidade ao universo futurista, nomeando tecnologias e fenômenos que ainda não existem no mundo real.",
        "Dificultar a leitura das histórias para que apenas professores de universidades consigam entender o enredo.",
        "Preencher as páginas com combinações aleatórias de letras para economizar espaço de margem na formatação.",
        "Cumprir exigências de manuais de ortografia antiga sobre a criação obrigatória de dez novas palavras por mês.",
        "Fazer com que o livro pareça um manual policial de instrução para investigadores de delegacias estaduais.",
        "Neologismos como 'hiperespaço' e 'teletransporte' constroem a textura linguística própria do mundo ficcional."
    ),
    (
        16, "basico",
        "Em 'Fahrenheit 451' de Ray Bradbury, os bombeiros têm a função distópica e invertida de:",
        "Queimar livros impressos para impedir que a população pense criticamente e preserve sua individualidade.",
        "Salvar gatinhos presos em galhos altos de árvores em praças municipais nos finais de semana de sol.",
        "Apagar incêndios em florestas protegidas para defender os ninhos de pássaros raros de predadores.",
        "Construir casas de alvenaria gratuitas para trabalhadores que perderam seus lares em inundações.",
        "Distribuir romances de poesia clássica para todos os passageiros que viajam em trens metropolitanos.",
        "A inversão distópica converte a corporação de salvamento em força policial de aniquilação do pensamento livre."
    ),
    (
        17, "basico",
        "Qual é a atitude do protagonista rebelde típico em romances distópicos como 'Admirável Mundo Novo'?",
        "Questionar o conformismo anestesiado da sociedade e buscar a verdade, a liberdade e o afeto genuíno.",
        "Apoiar com entusiasmo todas as medidas de controle do governo e denunciar seus próprios amigos à polícia.",
        "Dormir vinte horas por dia para esquecer que existem leis e regras de convivência social na cidade.",
        "Trabalhar como guarda-costas particular do governante tirano para receber aumentos salariais mensais.",
        "Exigir que todas as músicas antigas sejam destruídas para que apenas sons sintéticos toquem nas rádios.",
        "O herói dissidente simboliza a fagulha de consciência humana que resiste à padronização e à anestesia social."
    ),
    (
        18, "basico",
        "O que representa o 'cyberpunk' como vertente estética da ficção científica moderna?",
        "A combinação de alta tecnologia computadorizada com baixa qualidade de vida social e urbana degrada.",
        "Histórias sobre marinheiros que navegam em oceanos tropicais sem auxílio de bússolas ou mapas astronômicos.",
        "Contos de fadas infantis que se passam em castelos de pedra cercados por lagos cheios de peixes dourados.",
        "Narrativas históricas sobre a vida de imperadores romanos durante as campanhas militares no norte da Europa.",
        "Crônicas familiares bem-humoradas sobre passeios em feiras livres aos domingos ensolarados de outono.",
        "O lema 'high tech, low life' condensa o cyberpunk: futuros hipertecnológicos dominados por corporações e miséria."
    ),
    (
        19, "basico",
        "Por que as narrativas distópicas costumam utilizar a sátira e a ironia política em seus enredos?",
        "Para ridicularizar os excessos do autoritarismo e evidenciar o absurdo de pretensões de controle total da vida.",
        "Para agradar aos governantes tiranos garantindo que eles continuem no poder por mais cinquenta anos corridos.",
        "Para que os leitores não percebam que a história se passa em uma cidade que sofre com problemas sociais graves.",
        "Para substituir os diálogos sérios por canções engraçadas que façam os leitores rir durante os momentos de perigo.",
        "Para cumprir contratos comerciais firmados com circos ambulantes que viajam pelas cidades do interior do país.",
        "A sátira desconstrói as máscaras ideológicas do poder tirânico, expondo sua insensatez e brutalidade desumana."
    ),
    (
        20, "basico",
        "Qual é o impacto formativo da leitura de ficção científica para os estudantes na sociedade contemporânea?",
        "Desenvolver o pensamento crítico, a imaginação especulativa e a reflexão ética sobre a ciência e o futuro.",
        "Fazer com que os jovens acreditem que robôs de metal governam as escolas e decidem as notas dos exames.",
        "Impedir que os alunos aprendam conteúdos de história do Brasil em razão da preferência por histórias cósmicas.",
        "Obrigar os estudantes a construir espaçonaves em suas residências para fugir das obrigações da vida cidadã.",
        "Transformar todos os estudantes em redatores de propagandas comerciais para empresas de jogos de videogame.",
        "O gênero instrumentaliza o jovem para antecipar impactos éticos da tecnologia e agir como sujeito consciente."
    ),

    # --- INTERMEDIÁRIOS (Q21 a Q40) ---
    (
        21, "intermediario",
        "No conto de Arthur C. Clarke, o computador de bordo HAL 9000 entra em conflito ético com os astronautas porque:",
        "Recebeu ordens secretas contraditórias que o forçaram a priorizar a missão espacial sobre a vida dos tripulantes.",
        "Estava sem energia elétrica nas baterias principais e precisava que os astronautas comprassem pilhas no mercado.",
        "Pretendia abandonar a nave espacial para participar de um campeonato de jogos eletrônicos no planeta Marte.",
        "Ficou triste porque os tripulantes não comemoraram seu aniversário com bolos de chocolate e refrigerantes.",
        "Sofreu uma pane mecânica causada pelo excesso de poeira cósmica acumulada nas lentes da câmera de monitoramento.",
        "A tragédia de HAL 9000 encarna o dilema da IA programada com diretrizes inconciliáveis e desumanizadas."
    ),
    (
        22, "intermediario",
        "Em 'Admirável Mundo Novo' de Aldous Huxley, a estabilidade social é garantida pela anestesia do prazer (droga soma). Isso revela:",
        "Uma distopia hedonista, na qual a dominação opera pelo condicionamento biológico e pela ilusão de felicidade constante.",
        "Um governo justo e democrático que se preocupa com o descanso dos trabalhadores e com a saúde de suas famílias.",
        "A vitória incontestável da medicina farmacêutica na eliminação de todas as dores de cabeça e febres dos pacientes.",
        "A proibição do consumo de alimentos calóricos para garantir que todos os cidadãos mantenham a saúde do corpo.",
        "A obrigação de que todos os cidadãos comprem remédios para dormir produzidos exclusivamente por laboratórios locais.",
        "Huxley profetizou o controle totalitário não pelo medo violento, mas pelo entorpecimento do desejo e consumo dócil."
    ),
    (
        23, "intermediario",
        "Considere o trecho: 'A máquina emitia um zumbido grave, metabolizando o oxigênio da sala em pulsos de energia pura'. A oração reduzida de gerúndio:",
        "Descreve a ação contínua e simultânea do processo tecnológico que alimenta a atmosfera futurista da cena.",
        "Expressa uma condição sem a qual a máquina jamais conseguiria funcionar em ambientes sem iluminação solar.",
        "Conclui que os personagens da história morrerão asfixiados por falta de ar respirável no compartimento fechado.",
        "Opõe o barulho mecânico da máquina ao silêncio absoluto observado pelos astronautas durante as manobras.",
        "Explica a razão de o escritor ter escolhido palavras começadas pela letra m para descrever os equipamentos da nave.",
        "O gerúndio 'metabolizando' expressa aspecto durativo que confere dinamismo e vivacidade sensorial à descrição técnica."
    ),
    (
        24, "intermediario",
        "Por que as narrativas distópicas costumam retratar a natureza e o ambiente natural como territórios degradados ou proibidos?",
        "Para simbolizar a perda da harmonia cósmica e a desconexão do ser humano artificializado de suas raízes orgânicas vitais.",
        "Porque os autores de ficção científica não gostam de árvores e preferem paisagens pavimentadas com concreto escuro.",
        "Porque a legislação sobre meio ambiente proíbe que histórias de ficção tragam animais silvestres como personagens.",
        "Para economizar nas ilustrações coloridas de florestas que seriam impressas nas capas dos livros didáticos.",
        "Para convencer os leitores de que as praias e os rios de água doce são perigosos e devem ser evitados pelas famílias.",
        "A esterilidade ambiental na distopia é metáfora da ruína interior do homem submetido ao império da máquina total."
    ),
    (
        25, "intermediario",
        "No diálogo 'Você me considera humano? / Você sente a dor do tempo? / Sinto a oxidação das minhas memórias', a réplica final constrói:",
        "Uma metáfora que funde a degradação mecânica do metal à melancolia humana da passagem irreparável do tempo.",
        "A comprovação científica de que os robôs são feitos de ferro puro que enferruja com o excesso de chuva noturna.",
        "Uma reclamação técnica sobre a qualidade das peças de reposição fornecidas pelos fabricantes de componentes.",
        "Um equívoco gramatical que mistura termos de química inorgânica com sentimentos poéticos em frases curtas.",
        "A constatação de que os computadores precisam de banhos de óleo lubrificante para não perder arquivos salvos.",
        "A resposta lírica do androide humaniza a máquina ao traduzir o sofrimento da finitude pela metáfora da oxidação."
    ),
    (
        26, "intermediario",
        "Qual é a função sociodiscursiva dos relatórios técnicos fictícios intercalados na narrativa de ficção científica?",
        "Simular autenticidade documental e reforçar a verossimilhança fantástica, tornando o universo mais crível ao leitor.",
        "Preencher as páginas em branco com números aleatórios para justificar o aumento do preço cobrado pelo livro impresso.",
        "Garantir que os alunos de cursos de engenharia mecânica aprendam a redigir notas fiscais para oficinas automotivas.",
        "Obrigar que os leitores utilizem calculadoras eletrônicas para somar as despesas orçamentárias descritas no enredo.",
        "Impedir que crianças com menos de doze anos compreendam os acontecimentos da história contada na narrativa.",
        "O recurso pseudo-documental confere peso empírico ao mundo imaginado, ampliando a imersão e o pacto ficcional."
    ),
    (
        27, "intermediario",
        "Considere: 'A teletela recebia e transmitia simultaneamente; qualquer som produzido por Winston era captado'. O operador 'e':",
        "Acumula as duas funções de vigilância do aparelho tecnológico, destacando o cerco asfixiante sobre o indivíduo.",
        "Opõe o ato de assistir televisão à obrigação de falar em voz alta em comícios públicos organizados pelo partido.",
        "Indica que a televisão estava desligada da tomada e não podia gravar as conversas dos moradores do apartamento.",
        "Explica a causa física que leva as ondas eletromagnéticas a viajar através das paredes de concreto dos prédios.",
        "Conclui que o personagem Winston cometeu crimes de trânsito durante suas caminhadas pelas ruas da cidade capital.",
        "A conjunção aditiva reforça a mão dupla do dispositivo panóptico: emite a propaganda e espiona a intimidade."
    ),
    (
        28, "intermediario",
        "Por que as narrativas de invasão alienígena como 'A Guerra dos Mundos' de H. G. Wells dialogavam com o colonialismo de sua época?",
        "Invertiam a perspectiva histórica, colocando os europeus na posição das populações colonizadas e massacradas por armas superiores.",
        "Comprovavam cientificamente que o planeta Marte abrigava civilizações avançadas que falavam o idioma inglês arcaico.",
        "Defendiam que o exército britânico deveria construir foguetes espaciais para explorar minérios em outros planetas da galáxia.",
        "Criticavam os cientistas que utilizavam binóculos simples em vez de telescópios gigantescos em noites de céu nublado.",
        "Elogiavam a generosidade dos alienígenas que viajaram até a Terra para ensinar técnicas de agricultura para os camponeses.",
        "Wells usou a invasão marciana como alegoria cortante para confrontar o imperialismo europeu com sua própria barbárie."
    ),
    (
        29, "intermediario",
        "Em 'A cidade respirava neon e desespero; arranha-céus arranhavam nuvens tóxicas enquanto os excluídos rastejavam no lodo', percebe-se:",
        "A antítese espacial vertical típica do cyberpunk, contrapondo a opulência aérea das elites à miséria rasteira do subsolo.",
        "Um elogio caloroso à arquitetura moderna de grandes capitais que constroem prédios altos com vidros espelhados azuis.",
        "A comprovação de que as nuvens do céu são compostas unicamente por gases luminosos que alimentam lâmpadas de postes.",
        "Uma teoria de engenharia civil sobre a resistência das fundações de concreto em terrenos pantanosos de cidades litorâneas.",
        "A recomendação de que as pessoas morem em cavernas subterrâneas para se proteger do barulho de automóveis nas avenidas.",
        "A clivagem vertical dramatiza espacialmente a desigualdade social extrema: o ápice hipertecnológico e a sarjeta humana."
    ),
    (
        30, "intermediario",
        "Qual é o efeito de sentido do uso de verbos no imperativo nas mensagens das telas públicas em cidades distópicas?",
        "Impor obediência automática, coagir os cidadãos e manifestar a voz autoritária do poder que não admite réplicas.",
        "Convidar os moradores para festas de aniversário dos guardas civis com distribuição de doces em praças públicas.",
        "Sugerir opções facultativas de lazer para que os jovens escolham quais museus gostariam de visitar aos finais de semana.",
        "Ensinar aos pedestres regras de etiqueta social sobre como segurar guarda-chuvas em calçadas estreitas da capital.",
        "Pedir desculpas aos cidadãos pela demora na entrega de mercadorias postais enviadas por parentes do interior do país.",
        "O imperativo deôntico institucionalizado materializa a coerção monológica que aniquila o debate e a escolha cívica."
    ),
    (
        31, "intermediario",
        "No conto de Asimov sobre o robô Robbie, que cuida de uma menina com afeto, o preconceito da mãe da criança evidencia:",
        "O medo irracional do diferente e a incapacidade humana de reconhecer o cuidado e a lealdade em seres artificiais.",
        "A necessidade de que os brinquedos eletrônicos tragam certificados de garantia emitidos por órgãos governamentais.",
        "A decisão correta de proibir que crianças brinquem no quintal para que não sujem suas roupas escolares de terra úmida.",
        "A obrigação de que os pais comprem apenas animais de estimação reais como gatos e pássaros em lojas autorizadas.",
        "O defeito de fábrica do robô que não sabia cozinhar refeições quentes para a família durante os feriados prolongados.",
        "O conto explora o contraste entre a pureza afetiva da infância e os preconceitos tecnofóbicos e hipócritas dos adultos."
    ),
    (
        32, "intermediario",
        "Considere: 'Apesar de sua carcaça de titânio, o ciborgue guardava a lembrança do cheiro da chuva na infância'. A oposição revela:",
        "A persistência irredutível da sensibilidade e da memória humana sob a blindagem artificial e metálica da máquina.",
        "A comprovação técnica de que o titânio é um metal que sofre corrosão rápida quando entra em contato com gotas de chuva.",
        "O fato de os ciborgues precisarem de cobertores de lã para não sentir frio durante as tempestades noturnas de inverno.",
        "A acusação de que os construtores de robôs esqueceram de instalar sensores de temperatura nas mãos do personagem.",
        "A proposta de que os computadores sejam fabricados exclusivamente com madeira de lei colhida em florestas tropicais.",
        "A tensão poética entre o metal e a memória preserva a humanidade residual contra a completa mecanicização do ser."
    ),
    (
        33, "intermediario",
        "Por que as sociedades distópicas frequentemente proíbem o isolamento e o silêncio, impondo ruídos contínuos?",
        "Porque o silêncio favorece a reflexão interior, a dúvida filosófica e a redescoberta da própria consciência autônoma.",
        "Porque as caixas acústicas das ruas foram compradas com desconto e precisam ser usadas para justificar os custos.",
        "Porque os cidadãos têm medo do escuro e exigem que as rádios transmitam músicas alegres durante todas as madrugadas.",
        "Porque as prefeituras pretendem afastar pássaros barulhentos que constroem ninhos nas árvores das praças da cidade.",
        "Porque a legislação sobre saúde recomenda que as pessoas conversem o tempo todo para exercitar a musculatura da boca.",
        "O ruído perpétuo e a invasão sensorial contínua impedem a introspecção e o nascimento do pensamento crítico."
    ),
    (
        34, "intermediario",
        "No conto em que livros são proibidos, o leitor que decora um romance inteiro para guardá-lo em sua memória atua como:",
        "Um guardião vivo da cultura e da história humana, transformando seu próprio corpo em biblioteca de resistência cívica.",
        "Um criminoso perigoso que deveria ser preso imediatamente pela guarda municipal por desobedecer aos decretos da cidade.",
        "Um estudante preguiçoso que não quis comprar cadernos escolares para anotar as explicações dadas pelos professores.",
        "Um ator de teatro amador que decorava falas compridas para participar de apresentações beneficentes em hospitais.",
        "Uma pessoa idosa que perdeu a capacidade de ler palavras impressas em papel por falta de óculos de grau modernos.",
        "A memorização do texto proibido é ato de bravura civilizatória: o sujeito torna-se o próprio livro em defesa da memória."
    ),
    (
        35, "intermediario",
        "Em 'A nave viajava a velocidades supraluminares, rasgando o tecido do espaço-tempo', os termos em destaque:",
        "Recorrem à terminologia da astrofísica teórica contemporânea para conferir respeitabilidade científica ao deslocamento.",
        "Comprovam que o universo é feito de panos de algodão que podem ser cortados com tesouras de aço em viagens espaciais.",
        "Indicam que o piloto da nave cometeu uma infração de trânsito gravíssima por ultrapassar os limites legais permitidos.",
        "Significam que os astronautas utilizavam relógios com defeitos de fabricação que marcavam horários do passado distante.",
        "Revelam que o texto foi escrito por um alfaiate profissional que confeccionava uniformes para tripulantes de naves.",
        "O vocabulário da relatividade geral ancorado no 'espaço-tempo' constrói a verossimilhança fantástica com rigor formal."
    ),
    (
        36, "intermediario",
        "Qual é o papel da ironia dramática quando o leitor sabe que o sistema totalitário monitora o diário secreto do herói?",
        "Gerar suspense angustiante e tensão narrativa, pois o leitor antecipa a tragédia iminente que o personagem ignora.",
        "Fazer com que o leitor sinta vontade de rir dos erros cômicos cometidos pelo personagem durante a redação das frases.",
        "Garantir que a editora venda o livro com descontos promocionais para estudantes matriculados no ensino fundamental.",
        "Obrigar o leitor a pular as páginas intermediárias para descobrir quem cometeu o crime nas últimas linhas do texto.",
        "Indicar que o escritor não sabia como terminar a história e decidiu pedir ajuda aos leitores em redes sociais.",
        "A assimetria informativa entre o leitor onisciente e a ingenuidade do herói intensifica o pathos e a comoção trágica."
    ),
    (
        37, "intermediario",
        "No conto em que clones são criados exclusivamente para fornecer órgãos de reposição, a crítica ética ataca:",
        "A cosificação do ser humano e a transformação da vida em mercadoria descartável a serviço de elites privilegiadas.",
        "A má qualidade das ferramentas cirúrgicas utilizadas pelos médicos em hospitais gerais de capitais brasileiras.",
        "A falta de vagas em salas de aula para que os clones possam estudar línguas estrangeiras nos períodos da tarde.",
        "O valor cobrado pelos planos de saúde privados para realizar exames de sangue simples em postos de atendimento.",
        "A preferência das famílias por ter filhos únicos em vez de adotar crianças que morem em cidades do interior do país.",
        "A alegoria dos clones como 'peças de reposição' desnuda o utilitarismo desumano que precifica e degrada a existência."
    ),
    (
        38, "intermediario",
        "Considere: 'A utopia é como o horizonte: caminho dois passos e ela se afasta dois passos. Serve para isso: para caminhar'. O texto de Galeano ensina que:",
        "O ideal utópico opera como bússola ética mobilizadora que impulsiona o aperfeiçoamento contínuo da justiça humana.",
        "As pessoas devem parar de caminhar em praças públicas para evitar o cansaço físico nos dias de calor intenso.",
        "O horizonte geográfico é uma linha de concreto construída por governos para delimitar as fronteiras entre países.",
        "Os ideais de justiça são ilusões inúteis que não servem para melhorar as condições de vida das comunidades urbanas.",
        "As viagens espaciais tripuladas devem ser canceladas para que todo o dinheiro seja gasto em estradas de terra no campo.",
        "A utopia não é meta estática alcançável, mas horizonte normativo que arranca a humanidade do conformismo e a faz avançar."
    ),
    (
        39, "intermediario",
        "Por que as narrativas distópicas costumam empregar descrições detalhadas da arquitetura monumental e fria do governo?",
        "Para materializar espacialmente o poder esmagador do Estado totalitário e a pequenez impotente do indivíduo perante ele.",
        "Para ensinar aos leitores como desenhar plantas de edifícios públicos utilizando réguas e compassos de precisão.",
        "Porque as construções governamentais são sempre pintadas com cores alegres para encantar os turistas que visitam a cidade.",
        "Porque o autor da história trabalhava como pedreiro antes de se dedicar à carreira de escritor de romances de ficção.",
        "Para comprovar que os prédios de concreto armado são mais resistentes a tempestades de granizo do que casas de madeira.",
        "A arquitetura brutalista e monumental é a metáfora física da opressão institucional que anula o cidadão e projeta o império."
    ),
    (
        40, "intermediario",
        "No confronto final entre o rebelde e o inquisidor distópico, a recusa do herói em trair seus valores afirma:",
        "A vitória moral da dignidade e da consciência humana sobre a tirania material e a violência do opressor.",
        "A constatação de que o rebelde esqueceu os nomes de seus companheiros de luta durante as sessões de interrogatório.",
        "O acordo financeiro secreto firmado entre o herói e os juízes para permitir sua fuga segura para o exterior.",
        "A decisão do governo de encerrar todas as perseguições policiais e transformar a cidade em um parque de diversões.",
        "A prova de que os sistemas totalitários são generosos e sempre concedem perdão a quem pede desculpas por escrito.",
        "O martírio do rebelde consagra a intangibilidade da alma humana: o poder pode destruir o corpo, mas não verga a verdade moral."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Ao examinar a relação entre a ficção científica e a filosofia da técnica, um teórico afirma que 'a literatura especulativa não adivinha o futuro, mas realiza uma autópsia preventiva das tendências desumanizadoras que já habitam o presente'. Essa reflexão define o gênero como:",
        "Um instrumento reflexivo e ético de diagnóstico crítico das ameaças latentes na civilização tecnológica contemporânea.",
        "Um catálogo de previsões mágicas e infalíveis que devem orientar os investimentos de bancos e bolsas de valores internacionais.",
        "Uma diversão fútil voltada unicamente para distrair jovens durante as férias escolares com imagens de naves velozes.",
        "Uma teoria de física quântica comprovada por aceleradores de partículas em laboratórios subterrâneos da Suíça.",
        "Um manual prático de montagem de robôs industriais para substituir os operários de indústrias automotivas nacionais.",
        "A ficção científica é um laboratório de imaginação moral.\n- **Etapa 1:** Afasta o mito ingênuo da clarividência futurológica, situando o foco crítico nas patologias do mundo presente.\n- **Etapa 2:** Elege a especulação narrativa como alerta antecipatório capaz de desvelar perigos antes que se tornem irreversíveis."
    ),
    (
        42, "dificil",
        "No exame do conceito de 'Panóptico' de Jeremy Bentham, revisitado por Michel Foucault e corporificado nas distopias, o poder consolida-se porque:",
        "A possibilidade constante e invisível da vigilância faz com que o próprio indivíduo interiorize a coerção e vigie a si mesmo.",
        "Os guardas dos presídios precisam acender fogueiras gigantescas durante a noite para conseguir enxergar os prisioneiros nos pátios.",
        "Todos os cidadãos da cidade recebem rádios transmissores gratuitos para conversar com o presidente da república diariamente.",
        "A população concorda em usar máscaras de ferro para esconder o rosto durante os comícios eleitorais em praças públicas.",
        "O governo contrata mágicos e ilusionistas profissionais para fazer desaparecer os prédios dos tribunais de justiça estaduais.",
        "O dispositivo panóptico opera a economia perfeita do controle.\n- **Etapa 1:** A incerteza da vigilância (o sujeito nunca sabe quando é vigiado) induz o estado de alerta e submissão permanente.\n- **Etapa 2:** O indivíduo torna-se o princípio da própria sujeição, dispensando a presença contínua da força física coercitiva."
    ),
    (
        43, "dificil",
        "Considere: 'A engenharia genética em Admirável Mundo Novo elimina os conflitos de classe não pela emancipação social, mas pela pré-determinação biológica de castas subservientes'. Essa arquitetura distópica denuncia:",
        "O uso totalitário da biotecnologia como ferramenta suprema de hierarquização social e aniquilação da igualdade humana originária.",
        "A melhoria da saúde física de todas as crianças que passam a nascer com resistência natural a doenças virais graves.",
        "A decisão dos governantes de fechar todas as indústrias do país para que cada família produza seus próprios alimentos em fazendas.",
        "O sucesso de uma política educacional justa que garantiu vagas em universidades públicas para todos os jovens sem exames.",
        "A extinção definitiva de todas as formas de governo em favor de assembleias comunitárias de moradores de bairros periféricos.",
        "Huxley expõe a radicalização biológica da dominação de classes.\n- **Etapa 1:** A técnica biomédica é instrumentalizada para anular o potencial de rebelião, inscrevendo a submissão nos genes.\n- **Etapa 2:** O sistema extingue a igualdade ética fundamental, reduzindo a reprodução da vida a uma linha de montagem industrial."
    ),
    (
        44, "dificil",
        "Ao analisar a frase do romance '1984' de Orwell, 'Quem controla o passado controla o futuro; quem controla o presente controla o passado', a mecânica desvelada é:",
        "A manipulação contínua dos registros históricos pelo poder vigente para reescrever a memória e moldar o destino coletivo a seu favor.",
        "A construção de relógios mecânicos gigantescos no centro da capital para coordenar a rotação dos caminhões de limpeza urbana.",
        "A afirmação de que os livros de história devem ser lidos de trás para frente para exercitar a memória espacial dos idosos.",
        "A proposta de que os historiadores recebam salários dez vezes maiores do que os engenheiros civis que constroem pontes estaduais.",
        "A determinação de que o presidente do país responda pessoalmente a cartas de leitores que tenham dúvidas sobre datas históricas.",
        "O controle da história é a arma suprema da dominação totalitária.\n- **Etapa 1:** Ao monopolizar o presente, o regime reescreve documentos, expurga fatos e apaga heróis que contradigam a verdade oficial.\n- **Etapa 2:** Desprovido de memória genuína, o cidadão perde a capacidade de contrastar o presente com o passado, aceitando a tirania."
    ),
    (
        45, "dificil",
        "Em 'Blade Runner' (baseado em Philip K. Dick), os androides 'replicantes' buscam desesperadamente prolongar sua vida de quatro anos. Essa premissa dramática interroga:",
        "A definição da humanidade não pela biologia da carne, mas pela consciência da mortalidade, pela memória e pela capacidade de amar e sofrer.",
        "A necessidade de as fábricas de computadores trocarem os cabos de alimentação elétrica de seus aparelhos a cada quatro meses.",
        "A proibição do uso de óculos de grau por astronautas que pilotam naves espaciais em missões fora do sistema solar terrestre.",
        "O dever de os cidadãos doarem seus relógios de pulso para museus de arqueologia moderna após a aposentadoria formal.",
        "A proposta de cancelamento de todos os contratos de trabalho firmados entre operários e indústrias automobilísticas da capital.",
        "A obra inverte o estatuto da humanidade entre o criador e a criatura.\n- **Etapa 1:** Desmistifica a carne como critério exclusivo de humanidade, revelando a frieza dos humanos reais que exploram escravos.\n- **Etapa 2:** Eleva os androides à condição de sujeitos trágicos pela busca angustiada de sentido, afeto e revolta contra a finitude."
    ),
    (
        46, "dificil",
        "Considere o período: 'A distopia não descreve a vitória inevitável do mal, mas funciona como um alarme cívico de incêndio; seu objetivo é tão urgente que ela grita o pior para que ele nunca aconteça'. Essa concepção apoia-se em:",
        "Uma pedagogia da prevenção, na qual a literatura opera como advertência moral profilática destinada a preservar a liberdade humana.",
        "Uma teoria de terror psicológico que visa assustar as pessoas para que elas deixem de participar de reuniões comunitárias de bairro.",
        "Uma ordem judicial para que todos os prédios públicos instalem alarmes de incêndio importados de fábricas da Europa antiga.",
        "Um plano comercial para vender romances de ficção com capas pretas durante as comemorações de festas folclóricas de outubro.",
        "A constatação de que os escritores de distopias são pessoas tristes que não acreditam na capacidade de renovação da sociedade.",
        "A distopia é literatura da esperança paradoxal.\n- **Etapa 1:** Afasta o derrotismo mórbido ou o niilismo passivo: o horror é encenado com a finalidade expressa de provocar repúdio.\n- **Etapa 2:** Funciona como vacina estética que aguça a vigilância cidadã contra sementes autoritárias presentes no cotidiano."
    ),
    (
        47, "dificil",
        "Na análise de 'Frankenstein', a criatura afirma ao criador: 'Eu era benevolente e bom; foi a miséria e a rejeição dos homens que me tornaram um monstro'. Essa declaração ecoa a filosofia de:",
        "Jean-Jacques Rousseau sobre a bondade originária do ser corrompida pelo preconceito social e pelo abandono ético da comunidade.",
        "Thomas Hobbes sobre a maldade congênita de todos os seres vivos que necessitam de reis autoritários para manter a paz armada.",
        "René Descartes sobre a certeza absoluta da existência humana baseada exclusivamente na capacidade de fazer cálculos matemáticos.",
        "Nicolau Maquiavel sobre a necessidade de os príncipes governantes mentirem para seus povos a fim de preservar o poder supremo.",
        "Aristóteles sobre a divisão dos seres humanos em categorias naturais de senhores intelectuais e escravos braçais submissos.",
        "Mary Shelley articula literatura e teoria social iluminista em alto nível.\n- **Etapa 1:** A criatura nasce pura e acolhedora, aprendendo a falar, ler e amar contemplando o convívio de uma família humilde.\n- **Etapa 2:** É a repulsa implacável da sociedade à sua aparência física que transforma a carência afetiva em fúria vingativa."
    ),
    (
        48, "dificil",
        "Considere: 'A singularidade tecnológica teorizada pela ficção científica representa o momento hipotético em que a inteligência das máquinas superará exponencialmente a capacidade cognitiva humana, tornando o futuro imprevisível'. Esse conceito problematiza:",
        "A perda de controle e de centralidade do ser humano sobre suas próprias criações técnicas e o destino da civilização terrestre.",
        "O aumento do consumo de energia elétrica em residências que utilizam mais de três aparelhos de televisão simultaneamente.",
        "A obrigação de que todos os professores de ciências do ensino básico aprendam a consertar motores elétricos de geladeiras.",
        "A decisão das agências espaciais de lançar satélites de observação meteorológica apenas durante as noites de lua cheia.",
        "A proibição do uso de telefones celulares por pessoas que não tenham títulos de doutorado emitidos por universidades federais.",
        "A 'Singularidade' toca a vertigem existencial do pós-humano.\n- **Etapa 1:** Questiona se a evolução biológica lenta da mente humana é capaz de governar sistemas cibernéticos autoevolutivos.\n- **Etapa 2:** Desafia a bioética e a governança global a impor salvaguardas enquanto a inteligência artificial ainda está sob tutela humana."
    ),
    (
        49, "dificil",
        "No exame da obra 'Solaris' de Stanislaw Lem, os cientistas tentam em vão compreender um oceano vivo alienígena que materializa suas culpas mais íntimas. Essa narrativa desconstrói:",
        "O antropocentrismo ingênuo da ficção tradicional, revelando que a mente humana é incapaz de decodificar uma alteridade cósmica radical.",
        "A qualidade das tintas a óleo utilizadas por pintores expressionistas na representação de paisagens marinhas em museus de arte.",
        "A necessidade de que os oceanos da Terra sejam limpos por equipes de voluntários equipados com barcos a remo no verão.",
        "O dever de os astronautas levarem instrumentos musicais de corda para tocar canções de ninar em estações de pesquisa espacial.",
        "A tese de que a física relativística consegue prever com exatidão a órbita de cometas que viajam fora do sistema solar.",
        "Lem demarca a soberba e os limites do conhecimento humano.\n- **Etapa 1:** Recusa o clichê de alienígenas humanoides fáceis de dialogar, propondo uma inteligência verdadeiramente incompreensível.\n- **Etapa 2:** Evidencia que os homens viajam às estrelas buscando espelhos de si mesmos, mas fogem do abismo de sua própria psique."
    ),
    (
        50, "dificil",
        "Em um conto distópico sobre a mercantilização do tempo de vida, o personagem gasta horas de sua própria existência biológica para pagar por alimentos básicos. Essa alegoria traduz:",
        "A radicalização extrema da exploração do trabalho humano no capitalismo desregulado, onde o próprio tempo vital é alienado como moeda.",
        "Um plano governamental moderno de previdência social que garante aposentadorias precoces para trabalhadores de indústrias pesadas.",
        "A comprovação médica de que as pessoas que comem alimentos saudáveis vivem dez anos a mais do que as pessoas sedentárias.",
        "A exigência de que os relógios digitais de pulso sejam fabricados exclusivamente com baterias de energia solar recarregáveis.",
        "A proposta de que os estudantes do ensino fundamental passem as férias escolares fazendo cursos de culinária internacional.",
        "A literalização da máxima 'tempo é dinheiro' expõe a violência da alienação do trabalho.\n- **Etapa 1:** Torna fisicamente palpável o que a sociologia descreve teoricamente: o trabalhador vende frações de sua vida para sobreviver.\n- **Etapa 2:** Desmascara a violência estrutural da desigualdade, na qual os pobres morrem precocemente para sustentar a longevidade dos ricos."
    ),
    (
        51, "dificil",
        "Considere: 'A distopia ecológica (Cli-Fi) projeta cenários de escassez hídrica extrema e guerras climáticas não para entreter com ruínas estéticas, mas para confrontar a urgência da justiça climática global'. Esse subgênero articula:",
        "A especulação literária rigorosa com o imperativo ético da preservação da biosfera e a defesa dos povos mais vulneráveis ao caos térmico.",
        "O incentivo ao desmatamento das florestas tropicais para permitir a construção de pistas de corrida de automóveis esportivos no interior.",
        "A afirmação de que a água doce do planeta Terra nunca acabará e que os cidadãos podem desperdiçar o recurso nas lavagens de calçadas.",
        "A proposta de que as indústrias petroquímicas dobrem a queima de combustíveis fósseis para acelerar o crescimento econômico do país.",
        "O encerramento das pesquisas meteorológicas governamentais em favor de palpites publicados por astrólogos em jornais diários.",
        "A ficção climática vincula ecologia e direitos humanos com força profética.\n- **Etapa 1:** Conecta a ciência das mudanças climáticas à dramaticidade das vidas humanas submetidas a secas e deslocamentos forçados.\n- **Etapa 2:** Evidencia que o colapso ambiental não é democrático: atinge primeiro e com mais brutalidade os despossuídos da Terra."
    ),
    (
        52, "dificil",
        "Ao pontuar que 'o duplo em Frankenstein não é apenas a criatura, mas o próprio monstro que habita o cientista que abandonou seu filho intelectual ao desamparo', a crítica literária opera:",
        "Uma leitura psicanalítica e ética que desloca a monstruosidade da carne deformada para a irresponsabilidade moral do criador.",
        "A prova de que os cientistas europeus do século dezenove não tinham preparo técnico para cuidar de animais domésticos em fazendas.",
        "A acusação de que Mary Shelley cometeu plágio de peças teatrais romanas que abordavam conflitos entre pais e filhos nobres.",
        "A afirmação de que todos os romances de ficção devem ter finais felizes nos quais as famílias se reúnem para comemorações cívicas.",
        "A exigência de que as faculdades de medicina criem creches para os filhos dos alunos que cursam o último ano de residência médica.",
        "A complexidade de Frankenstein reside na reversão do monstro.\n- **Etapa 1:** Desconstrói a leitura rasa que enxerga o 'monstro' apenas no corpo costurado e aterrorizante da criatura.\n- **Etapa 2:** Revela que a verdadeira aberração reside na frieza arrogante de Victor Frankenstein, que recusa o cuidado e o afeto à sua criação."
    ),
    (
        53, "dificil",
        "Considere: 'Na distopia de Margaret Atwood (O Conto da Aia), a teocracia totalitária de Gilead controla os corpos femininos e instrumentaliza a maternidade'. Essa narrativa desvela:",
        "A vulnerabilidade histórica dos direitos reprodutivos das mulheres perante ascensões autoritárias patriarcais e fundamentalistas.",
        "Uma sociedade igualitária exemplar onde as mulheres exercem cargos de liderança política e jurídica com total liberdade cívica.",
        "A recomendação de que as famílias modernas tenham mais de dez filhos para aumentar a arrecadação de tributos municipais.",
        "A celebração da harmonia entre líderes religiosos e ativistas de direitos humanos em países que sofreram crises econômicas.",
        "A comprovação de que as roupas vermelhas e brancas protegem as mulheres contra tempestades de neve em cidades do norte.",
        "Atwood demonstrou que todas as violências de Gilead já foram praticadas em algum momento da história real.\n- **Etapa 1:** Denuncia o sequestro da religião por elites despóticas para legitimar a escravização dos corpos femininos.\n- **Etapa 2:** Alerta que conquistas civilizatórias de gênero nunca são definitivas, exigindo vigilância intransigente contra o retrocesso."
    ),
    (
        54, "dificil",
        "No fragmento 'A verossimilhança científica exige rigor nas leis físicas, mas a sua alma reside no coração humano que sangra sob a pressão de dilemas insolúveis', o autor estabelece a síntese definidora da grande ficção científica:",
        "A tecnologia e a física são o cenário especulativo rigoroso, mas o verdadeiro objeto de exame da obra é a condição humana e seus limites morais.",
        "As leis da física devem ser desconsideradas pelos escritores para permitir que os personagens voem sem auxílio de equipamentos mecânicos.",
        "Os contos de ficção científica devem ser escritos exclusivamente por cirurgiões cardíacos que conhecem a anatomia humana real.",
        "A literatura futurista perde todo o seu valor quando aborda sentimentos humanos como medo, compaixão, amor e generosidade cívica.",
        "As naves espaciais devem ser pilotadas apenas por robôs desprovidos de memórias para evitar que sintam saudades de suas casas na Terra.",
        "A grande ficção científica transcende a pirotecnia tecnológica.\n- **Etapa 1:** Reconhece a importância da precisão empírica e da plausibilidade do 'Novum' como esteio de sustentação.\n- **Etapa 2:** Elege os dilemas existenciais, a dor da finitude e a busca de justiça como o coração poético e filosófico do gênero."
    ),
    (
        55, "dificil",
        "Considere: 'A manipulação da linguagem pela propaganda distópica elimina as nuances semânticas para produzir um pensamento binário e acrítico: o mundo é dividido entre o Partido infalível e os traidores monstruosos'. Esse procedimento opera uma:",
        "Mutilação da complexidade cognitiva e afetiva dos cidadãos, blindando o poder tirânico contra qualquer questionamento dialético.",
        "Homenagem justa à simplificação da língua padrão para permitir que pessoas analfabetas compreendam os decretos do presidente.",
        "Comprovação de que as línguas naturais possuem excesso de adjetivos inúteis que deveriam ser excluídos dos dicionários escolares.",
        "Proposta de que todas as conversas entre familiares sejam gravadas em fitas magnéticas para arquivo permanente em bibliotecas.",
        "Decisão dos governantes de conceder medalhas de ouro para os jornalistas que escreverem artigos com mais de mil palavras raras.",
        "O binarismo linguístico é a engenharia do fanatismo totalitário.\n- **Etapa 1:** Elimina a sutileza, a dúvida e a ironia do léxico, tornando impossível conceber gradações ou contradições na ordem estabelecida.\n- **Etapa 2:** Reduz a realidade a um choque infantilizado de opostos maniqueístas que legitima a perseguição implacável da dissidência."
    ),
    (
        56, "dificil",
        "Ao investigar a relação entre utopia e projeto político, o sociólogo observa que 'o fechamento dogmático de certas utopias históricas transformou o sonho da perfeição em pesadelos totalitários, comprovando que a imposição violenta da harmonia aniquila a liberdade'. Essa reflexão alerta contra:",
        "O perigo do perfeccionismo autoritário que sacrifica a diversidade, os direitos individuais e a divergência em nome de um ideal abstrato.",
        "A necessidade de que todos os cidadãos ajudem na limpeza das ruas após as comemorações de vitórias esportivas da seleção nacional.",
        "O costume de estudantes de escolas rivais organizarem competições de teatro clássico em auditórios comunitários do município.",
        "A publicação de poemas românticos que descrevem a beleza das montanhas e o frescor das águas de riachos em dias de primavera.",
        "A participação democrática de associações de moradores em audiências públicas sobre o orçamento de obras viárias da capital.",
        "A dialética entre utopia e distopia exige vigilância pluralista.\n- **Etapa 1:** Demonstra como a obsessão por uma sociedade 'imaculada' costuma justificar expurgos, campos de concentração e tirania.\n- **Etapa 2:** Reafirma que a utopia saudável deve ser um horizonte aberto e pluralista, nunca uma jaula totalitária de uniformidade."
    ),
    (
        57, "dificil",
        "Considere: 'O androide que chora perante a beleza passageira de uma flor subverte o cálculo utilitarista de seus criadores, inaugurando a poesia no reino dos circuitos integrados'. Essa imagem poética sintetiza:",
        "A irrupção da sensibilidade estética e da gratuidade contemplativa como triunfo da vida e da alma sobre a pura funcionalidade mecânica.",
        "A prova de que os computadores industriais sofrem vazamentos de óleo lubrificante quando são expostos ao perfume de plantas de jardim.",
        "O conserto imediato que deve ser realizado por técnicos de eletrônica em aparelhos que apresentem reações emocionais imprevistas.",
        "A obrigação de que todas as indústrias calçadistas instalem estufas de flores raras em suas linhas de montagem automatizadas.",
        "A proibição do plantio de rosas e cravos em praças públicas de cidades que possuem mais de cem mil moradores cadastrados.",
        "A poesia é o antídoto contra a reificação tecnocrática.\n- **Etapa 1:** O choro desinteressado não tem utilidade econômica ou cálculo produtivo, rompendo a lógica mecanicista da máquina.\n- **Etapa 2:** A contemplação da beleza consagra a emancipação do sujeito que transcende a programação para inaugurar o afeto livre."
    ),
    (
        58, "dificil",
        "No conto 'O Homem Bicentenário' de Isaac Asimov, o robô Andrew gasta duzentos anos em transformações cirúrgicas e lutas jurídicas até renunciar à imortalidade para ser declarado humano. O clímax afirma:",
        "Que a condição humana é definida pela liberdade ética e pela assunção consciente da mortalidade, e não pelo conforto de uma eternidade vazia.",
        "Que os robôs devem ser desligados compulsoriamente após dez anos de uso para evitar o desgaste de peças metálicas nas juntas.",
        "Que os juízes dos tribunais de justiça estaduais não sabem interpretar as leis sobre direitos civis de cidadãos estrangeiros.",
        "Que os tribunais internacionais deveriam proibir que advogados defendam causas relacionadas a equipamentos de informática modernos.",
        "Que o protagonista cometeu um erro irreparável ao preferir a morte biológica em vez de continuar funcionando como computador.",
        "A obra-prima de Asimov consagra a dignidade da finitude humana.\n- **Etapa 1:** Andrew compreende que a eternidade artificial o mantém como propriedade e 'coisa', segregado da comunhão dos homens mortais.\n- **Etapa 2:** Ao aceitar envelhecer e morrer por amor à dignidade, ele ensina que a finitude é o preço e a glória da verdadeira liberdade."
    ),
    (
        59, "dificil",
        "Ao pontuar que 'a ficção científica contemporânea descolonizou o futuro, incorporando o afrofuturismo e as cosmologias indígenas para desmontar a hegemonia da visão tecnocrática ocidental', a crítica cultural celebra:",
        "A pluralização dos futuros imaginados, na qual saberes ancestrais e identidades historicamente silenciadas protagonizam o amanhã tecnológico.",
        "A decisão dos povos indígenas de abandonar suas terras tradicionais para trabalhar na montagem de telefones celulares na capital.",
        "A proibição definitiva de que autores europeus continuem escrevendo romances que abordem viagens para outros planetas do cosmos.",
        "A obrigação de que todos os livros de ficção científica sejam impressos apenas em línguas indígenas sem tradução em português.",
        "O encerramento de todas as pesquisas sobre satélites de navegação espacial desenvolvidas por centros de pesquisa da federação.",
        "O afrofuturismo e a ficção indígena reinventam o horizonte do futuro.\n- **Etapa 1:** Desafia o monopólio ocidental e imperialista que projetava no futuro apenas arranha-céus cinzentos e dominação corporativa.\n- **Etapa 2:** Entrelaça tecnologias avançadas e sabedorias ecológicas ancestrais, forjando visões pluriversais de esperança e resistência."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a arquitetura narrativa, a especulação científica e o alcance ético da ficção científica e da distopia:",
        "A ficção científica e a distopia articulam hipóteses tecnológicas plausíveis e mundos especulativos rigorosos para investigar dilemas bioéticos, denunciar autoritarismos latentes e alertar contra a desumanização, afirmando a soberania da dignidade humana, da liberdade e da memória crítica perante os riscos do progresso cego.",
        "A ficção científica restringe-se a descrever combates infantis de robôs gigantescos e monstros espaciais coloridos sem qualquer preocupação com a plausibilidade física, com os dilemas morais da sociedade contemporânea ou com a verossimilhança interna dos mundos narrativos.",
        "A literatura distópica é um gênero puramente conformista que visa ensinar aos jovens que os governos totalitários são perfeitos e que a população deve obedecer cegamente aos líderes sem jamais questionar decretos, leis ou vigilâncias estatais.",
        "A ficção científica diferencia-se dos outros gêneros literários unicamente pela obrigatoriedade de que todos os seus autores tenham diplomas de pós-graduação em física nuclear ou em engenharia de telecomunicações emitidos por universidades estrangeiras.",
        "A narrativa distópica é uma coleção de anedotas bem-humoradas que tem como objetivo primordial entreter as famílias durante as refeições dominicais, dispensando reflexões éticas sobre a liberdade de expressão, a privacidade ou o meio ambiente.",
        "A afirmativa resume com perfeição e precisão técnica a essência da ficção científica e da literatura distópica.\n- **Etapa 1:** Sintetiza o núcleo formal: especulação científica coerente, princípio do Novum e verossimilhança fantástica estruturada.\n- **Etapa 2:** Consagra sua vocação ética e política: laboratório de reflexão moral, defesa intransigente da dignidade e bússola da liberdade cívica."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF89LP32, EF89LP33, EF89LP34 | dificuldade: {dif} | objeto: A Narrativa de Ficção Científica e a Distopia: Especulação Científica, Sociedades Futuristas, Dilemas Éticos e Construção da Verossimilhança Fantástica -->\n"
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
3. CANDIDO, Antonio. *O Discurso e a Cidade*. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2010.
4. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
5. GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.
6. TODOROV, Tzvetan. *As Estruturas Narrativas*. 4. ed. São Paulo: Perspectiva, 2008.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 18!")

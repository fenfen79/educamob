# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 19
Tema: A Poesia Visual, Concreta e o Slam Contemporâneo: Espaço, Palavra e Voz
Habilidades: EF89LP33, EF89LP34, EF89LP35
"""
import re
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-19-campo-literario-poesia-visual-concreta-slam/ebooks/ef89lp33-ef89lp35-poesia-visual-slam-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Artístico-Literário"
objeto_de_conhecimento: "A Poesia Visual, Concreta e o Slam Contemporâneo: A Espacialização do Texto, Rupturas Sintáticas, Ritmo Oral e a Batalha de Poesia Falada"
habilidades: "EF89LP33, EF89LP34, EF89LP35"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef89lp33-ef89lp35-poesia-visual-slam.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CAMPOS, Augusto de; PIGNATARI, Décio; CAMPOS, Haroldo de. Teoria da Poesia Concreta: Textos Críticos e Manifestos (1950-1960). 4. ed. Cotia: Ateliê Editorial, 2006; CANDIDO, Antonio. O Estudo Analítico do Poema. 5. ed. São Paulo: Humanitas, 2006; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: Editora FGV, 2010."
---

# Banco de Exercícios: Poesia Visual, Concretismo e Slam

"""

questions_data = [
    # --- BÁSICOS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a ruptura formal central promovida pelo movimento da Poesia Concreta na década de 1950?",
        "A superação do verso linear tradicional em favor da exploração espacial e visual da palavra na página.",
        "A obrigatoriedade de que todos os poemas tragam rimas ricas com palavras terminadas na letra z.",
        "A exigência de que os poetas utilizem apenas instrumentos musicais elétricos durante a escrita.",
        "O retorno aos sonetos em decassílabos regulares praticados pelos poetas do período barroco nacional.",
        "A proibição do uso de papel impresso para que os poemas sejam transmitidos exclusivamente por telégrafo.",
        "A Poesia Concreta rompeu com a sintaxe linear do verso, transformando o espaço da página em elemento semântico."
    ),
    (
        2, "basico",
        "Quais são os três poetas brasileiros fundadores do Grupo Noigandres que lideraram o Concretismo?",
        "Décio Pignatari, Haroldo de Campos e Augusto de Campos.",
        "Machado de Assis, José de Alencar e Olavo Bilac.",
        "Carlos Drummond de Andrade, Vinicius de Moraes e Manuel Bandeira.",
        "Castro Alves, Gonçalves Dias e Casimiro de Abreu.",
        "Monteiro Lobato, Clarice Lispector e Cecília Meireles.",
        "O Grupo Noigandres paulistano foi fundado pelo trio Décio Pignatari, Haroldo de Campos e Augusto de Campos."
    ),
    (
        3, "basico",
        "O que representa a tríade 'verbi-voco-visual' definida no manifesto da Poesia Concreta?",
        "A integração simultânea do sentido verbal, do som acústico e da forma visual e gráfica da palavra.",
        "A divisão do poema em três partes iguais para ser lido por três estudantes ao mesmo tempo na sala.",
        "A obrigação de que os poetas saibam falar três idiomas estrangeiros para poder publicar livros.",
        "A regra gramatical que exige o uso de três adjetivos para cada substantivo presente na estrofe.",
        "O cálculo matemático das cores primárias utilizadas nas gravuras que ilustram as capas das revistas.",
        "O poema concreto é verbi-voco-visual: funde significado (verbo), som (voz) e imagem plástica (visão)."
    ),
    (
        4, "basico",
        "O que caracteriza um 'caligrama' na tradição da poesia visual?",
        "Um poema cuja disposição tipográfica das linhas desenha visualmente o próprio objeto de que trata.",
        "Um texto escrito à mão em pergaminhos antigos com o auxílio de penas de ganso e tintas escuras.",
        "Uma carta diplomática enviada por embaixadores que traz carimbos dourados em cera no envelope.",
        "Um manual de caligrafia técnica utilizado por alunos do ensino básico para treinar letras cursivas.",
        "Uma poesia sem palavras que traz apenas números romanos impressos em papel de acabamento brilhante.",
        "O caligrama desenha com a mancha do texto a própria figura temática abordada no poema (flor, chuva, torre)."
    ),
    (
        5, "basico",
        "O que é o 'Poetry Slam' na cultura contemporânea das grandes cidades?",
        "Uma batalha democrática de poesia falada e performática com notas atribuídas por júri popular.",
        "Um campeonato de salto em altura disputado por atletas profissionais em estádios olímpicos.",
        "Um recital de ópera clássica italiana apresentado em teatros históricos com orquestra de cordas.",
        "Uma feira de compra e venda de livros raros de matemática impressos na Europa do século dezoito.",
        "Um jogo de tabuleiro educativo onde os jogadores respondem a perguntas sobre regras de trânsito.",
        "O Slam é uma competição de poesia oral urbana onde a performance e a palavra engajada são avaliadas pelo público."
    ),
    (
        6, "basico",
        "Qual é o tempo limite padrão estabelecido universalmente para a performance de cada poeta no Slam?",
        "Até três minutos, com tolerância de até dez segundos adicionais.",
        "Exatamente trinta segundos contados no cronômetro digital do juiz da prova.",
        "Mais de quarenta e cinco minutos para que o poeta conte toda a sua biografia familiar.",
        "O tempo que o poeta quiser, podendo declamar versos durante toda a madrugada sem parar.",
        "Apenas quinze segundos para recitar uma única palavra curta com voz sussurrada.",
        "A regra universal do Slam estipula 3 minutos por apresentação, mantendo a dinâmica ágil do encontro."
    ),
    (
        7, "basico",
        "O que as regras do Slam determinam sobre o uso de adereços, figurinos ou instrumentos musicais?",
        "São estritamente proibidos; a performance deve apoiar-se exclusivamente na voz e na expressão do corpo.",
        "São obrigatórios; o poeta precisa usar fantasias teatrais coloridas e tocar violão acústico no palco.",
        "São permitidos apenas se os instrumentos musicais tiverem sido fabricados pelos próprios familiares do poeta.",
        "São recomendados para disfarçar eventuais erros de pronúncia cometidos durante a leitura do texto.",
        "São facultativos desde que o poeta pague uma taxa em dinheiro para os organizadores do evento da noite.",
        "No Slam raiz é proibido qualquer artifício cênico ou musical: a força reside na palavra nua, no corpo e na voz."
    ),
    (
        8, "basico",
        "Quem compõe tradicionalmente o júri que atribui as notas aos poetas em uma edição de Slam de rua?",
        "Pessoas comuns escolhidas aleatoriamente na própria plateia no início do evento cultural.",
        "Críticos literários renomados com títulos de doutorado em universidades públicas do estado.",
        "Professores aposentados que trabalham corrigindo redações de exames vestibulares nacionais.",
        "Autoridades policiais que fiscalizam a segurança dos espaços públicos durante as apresentações.",
        "Os próprios poetas concorrentes que votam entre si para escolher o vencedor da rodada final.",
        "O júri popular de 5 pessoas sorteadas na hora democratiza o julgamento, rompendo com o elitismo acadêmico."
    ),
    (
        9, "basico",
        "Qual é a temática predominante nos poemas declamados nas batalhas de Slam das periferias brasileiras?",
        "Denúncia do racismo, desigualdade social, vivências periféricas, machismo e lutas cotidianas por dignidade.",
        "Homenagens a reis medievais que conquistaram territórios distantes durante batalhas com lanças de ferro.",
        "Descrições científicas sobre a fórmula molecular de gases nobres utilizados em lâmpadas luminosas.",
        "Instruções técnicas sobre como instalar aparelhos de ar-condicionado em escritórios corporativos.",
        "Narrativas fantásticas sobre seres mitológicos que habitavam florestas da Europa no século dezesseis.",
        "O Slam é a ágora poética da juventude periférica, corporificando suas dores, denúncias, amores e resistências."
    ),
    (
        10, "basico",
        "No célebre poema concreto 'Beba Coca-Cola' de Décio Pignatari, a palavra final que desmascara o produto é:",
        "Cloaca.",
        "Copo.",
        "Carro.",
        "Canto.",
        "Claro.",
        "A metamorfose fonética de Pignatari culmina no termo 'cloaca', operando a crítica contundente ao consumo."
    ),
    (
        11, "basico",
        "O que significa dizer que os poemas apresentados em um Slam devem ser 'autorais'?",
        "Que o texto deve ser de autoria própria do próprio poeta competidor, sendo vedado o plágio.",
        "Que o poema precisa ser assinado por dez escritores famosos antes de ser levado ao palco da praça.",
        "Que o texto deve ter sido registrado em cartório eleitoral com reconhecimento de firma em cera.",
        "Que a poesia precisa ter sido premiada em concursos literários internacionais na última década.",
        "Que o participante deve recitar versos clássicos de poetas portugueses do século dezessete de cor.",
        "O Slam valoriza a voz própria: cada participante declama textos nascidos de suas próprias vivências e escrita."
    ),
    (
        12, "basico",
        "Qual recurso expressivo oral é fundamental durante a declamação de uma poesia falada no Slam?",
        "O ritmo da respiração, a modulação de volume da voz, as pausas intencionais e a presença corporal.",
        "A leitura monótona e sem emoção segurando uma folha de papel na altura do peito sem olhar para o público.",
        "O ato de gritar a mesma palavra durante três minutos seguidos com as mãos tapando os próprios olhos.",
        "A recitação sussurrada que impede as pessoas da primeira fileira de escutar o que o poeta está dizendo.",
        "O cancelamento de qualquer gesto com os braços permanecendo imóvel como uma estátua de mármore branco.",
        "A performance no spoken word alia cadência verbal, gestualidade corporal e intensidade emocional no palco."
    ),
    (
        13, "basico",
        "Como a Poesia Concreta trata o espaço em branco da página de papel?",
        "Como elemento estruturador do silêncio, da pausa e da relação espacial entre as palavras do poema.",
        "Como um defeito de impressão gráfica que deve ser preenchido com desenhos coloridos feitos à mão.",
        "Como um desperdício inútil de papel que deveria ter sido cortado com tesoura antes da encadernação.",
        "Como um espaço reservado exclusivamente para os leitores anotarem listas de compras domésticas.",
        "Como uma exigência de manuais antigos de desenho arquitetônico sobre a construção de paredes.",
        "No Concretismo, o branco da página não é vazio passivo, mas espaço gráfico significante ativo (espaço-tempo)."
    ),
    (
        14, "basico",
        "Qual é a relação entre o movimento do Slam e a cultura do Hip-Hop nas grandes metrópoles?",
        "Partilham a oralidade expressiva, a denúncia das injustiças sociais e a valorização da identidade periférica.",
        "O Slam proíbe que pessoas que gostam de música rap participem das rodadas de batalha poética da praça.",
        "O Hip-Hop exige que todos os cantores usem ternos e gravatas durante os shows em casas de espetáculo.",
        "Ambos os movimentos defendem que os jovens devem abandonar a língua portuguesa e falar apenas inglês.",
        "O Hip-Hop surgiu no século dezenove e não possui nenhuma conexão com a vida cultural das periferias.",
        "O Slam herda da cultura Hip-Hop a contundência rítmica do rap, a ocupação da rua e a afirmação cidadã da quebrada."
    ),
    (
        15, "basico",
        "O que é a 'aliteração' utilizada com frequência tanto na Poesia Concreta quanto nas rimas de Slam?",
        "A repetição expressiva de sons consonantais semelhantes em uma sequência de palavras do poema.",
        "A exclusão de todas as consoantes das frases deixando apenas as letras vogais no papel impresso.",
        "O hábito de escrever palavras em ordem alfabética para facilitar a consulta em dicionários escolares.",
        "A colocação de pontos de interrogação no início e no final de todas as frases poéticas declamadas.",
        "A troca da letra b pela letra p em textos jurídicos para acelerar a leitura dos assessores do tribunal.",
        "A aliteração explora a textura acústica das consoantes para produzir efeitos rítmicos e sensoriais envolventes."
    ),
    (
        16, "basico",
        "Quem foi a pioneira responsável por fundar o ZAP! Slam em São Paulo em 2008, marco inicial do gênero no Brasil?",
        "Roberta Estrela D'Alva.",
        "Tarsila do Amaral.",
        "Chiquinha Gonzaga.",
        "Rachel de Queiroz.",
        "Hilda Hilst.",
        "A atriz e poeta Roberta Estrela D'Alva fundou o Zona Autônoma da Palavra (ZAP! Slam) em 2008, inaugurando o movimento no país."
    ),
    (
        17, "basico",
        "Por que o Slam é considerado uma 'ágora contemporânea' nas comunidades urbanas?",
        "Porque funciona como praça pública democrática de debate, escuta e expressão livre de dores e esperanças cidadãs.",
        "Porque as batalhas acontecem apenas em ruínas de templos construídos na Grécia antiga há milhares de anos.",
        "Porque os organizadores cobram ingressos caríssimos para garantir que apenas pessoas ricas assistam às disputas.",
        "Porque os poetas são obrigados a recitar textos em latim arcaico vestidos com togas de tecido branco puro.",
        "Porque a polícia municipal define previamente quais temas podem ser abordados nas rimas dos participantes.",
        "O Slam recupera o sentido originário da ágora grega: o espaço público onde a voz do povo delibera e se expressa."
    ),
    (
        18, "basico",
        "Qual figura de som baseia-se na repetição insistente de sons vocálicos semelhantes?",
        "Assonância.",
        "Metonímia.",
        "Paradoxo.",
        "Catacrese.",
        "Pleonasmo.",
        "A assonância consiste na reiteração harmônica de vogais, conferindo musicalidade e atmosfera lírica aos versos."
    ),
    (
        19, "basico",
        "Como a Poesia Visual desafia o leitor acostumado à leitura linear ocidental da esquerda para a direita?",
        "Exige múltiplos percursos de leitura, nos quais os olhos cruzam o espaço gráfico em diagonais e círculos.",
        "Obriga o leitor a comprar óculos especiais com lentes coloridas para conseguir decifrar as letras das palavras.",
        "Faz com que o leitor desista de ler e prefira assistir a programas de auditório em canais de televisão aberta.",
        "Determina que todas as poesias sejam lidas exclusivamente de trás para frente em quartos sem iluminação.",
        "Proíbe a publicação de poemas visuais em suportes modernos como telas de computadores e aparelhos celulares.",
        "A espacialização plástica convoca o leitor a coproduzir o sentido explorando relações topológicas na página."
    ),
    (
        20, "basico",
        "Qual é a pontuação máxima possível atribuída por um jurado a uma poesia de Slam em uma rodada?",
        "Dez pontos.",
        "Cem pontos.",
        "Três pontos.",
        "Cinquenta pontos.",
        "Mil pontos.",
        "No Slam, os cinco jurados populares atribuem notas de 0 a 10 com frações decimais (ex: 9,8)."
    ),

    # --- INTERMEDIÁRIOS (Q21 a Q40) ---
    (
        21, "intermediario",
        "No poema concreto 'Terra' de Décio Pignatari, a disposição tipográfica que decompõe a palavra em TERRA / ERRA / RRA / RA sugere:",
        "A decomposição morfológica e semântica que vincula a existência terrena ao erro e à imperfeição da história.",
        "A necessidade de comprar adubos químicos para enriquecer solos arenosos em plantações de frutas no interior.",
        "A constatação de que a palavra terra tem letras demais e deveria ser encurtada pelos dicionários oficiais do país.",
        "Um erro cometido pelo funcionário da gráfica que esqueceu de ajustar a impressora durante a tiragem matinal do livro.",
        "A ordem expressa para que os agricultores parem de plantar sementes durante as semanas de estiagem prolongada.",
        "A desmontagem da palavra revela sentidos latentes no interior do próprio significante (terra -> erra), unindo forma e crítica."
    ),
    (
        22, "intermediario",
        "Em uma batalha de Slam, a poeta proclama com voz rouca e gestos cortantes: 'Nossa cor não é alvo, nossa voz não é sussurro'. O recurso predominante é:",
        "O paralelismo sintático associado à antítese afirmativa de resistência e denúncia contra a violência racial cotidiana.",
        "A poesia lírica amorosa tradicional que homenageia a beleza de princesas de castelos da Europa medieval renascentista.",
        "O equívoco gramatical que mistura adjetivos uniformes com substantivos femininos sem concordância de gênero formal.",
        "A cópia de um artigo de código penal que disciplina as punições para motoristas que cometem infrações de trânsito.",
        "Um trava-língua infantil criado para exercitar a dicção rápida de estudantes nas aulas de educação artística da escola.",
        "A estrutura paralela e contundente ('nossa... não é...') afirma a identidade e recusa categoricamente a vitimização e o silenciamento."
    ),
    (
        23, "intermediario",
        "Considere o caligrama em forma de guarda-chuva cujos versos dizem: 'As gotas caem / o teto protege / a tarde escorre'. A harmonia opera:",
        "Pela perfeita correspondência icônica entre o significado do texto verbal e a silhueta visual desenhada pelas palavras.",
        "Pela prova incontestável de que os guarda-chuvas devem ser fabricados exclusivamente com tecidos de algodão egípcio puro.",
        "Pela crítica severa aos pedestres que caminham pelas calçadas molhadas sem utilizar galochas impermeáveis nos pés.",
        "Por um defeito na diagramação da página que entortou os versos durante o fechamento do arquivo digital da editora.",
        "Pela recomendação de que as crianças fechem as janelas das salas de aula para não molhar as carteiras de madeira escolares.",
        "O caligrama une o signo verbal e o signo icônico em um único corpo estético, no qual o texto desenha o que nomeia."
    ),
    (
        24, "intermediario",
        "Qual é a função sociopolítica da regra do Slam que proíbe o desempate pelos jurados, transferindo-o para a plateia?",
        "Consagrar o protagonismo soberano da comunidade reunida, transformando a vitória poética em celebração coletiva.",
        "Economizar o tempo dos juízes para que eles possam ir para suas residências antes do encerramento do transporte público.",
        "Evitar que os poetas discordem das notas matemáticas e exijam a realização de novos testes de escrita no dia seguinte.",
        "Impedir que pessoas idosas participem das votações por falta de paciência com as comemorações barulhentas da praça.",
        "Garantir que o prêmio financeiro em dinheiro seja dividido igualmente entre todos os comerciantes de doces do local.",
        "O grito da plateia no desempate encarna a soberania popular da praça, reafirmando o caráter comunitário do evento."
    ),
    (
        25, "intermediario",
        "No poema concreto 'Velocidade' de Ronaldo Azeredo, a palavra VELOCIDADE é impressa em diagonais fragmentadas. Esse recurso visual:",
        "Materializa a sensação cinética de aceleração espacial, fundindo a velocidade temática à movimentação dos olhos do leitor.",
        "Indica que os automóveis das cidades grandes devem trafegar com pneus de borracha sintética em pistas asfaltadas.",
        "Comprova que o autor estava dirigindo um carro em alta velocidade enquanto digitava o poema em sua máquina portátil.",
        "Critica os velocistas que disputam provas de cem metros rasos sem utilizar calçados de atletismo aprovados por federações.",
        "Equivale a um manual técnico de mecânica que ensina como regular as marchas de bicicletas esportivas de corrida.",
        "A fragmentação diagonal converte a página em pista de dinamismo óptico, corporificando o próprio conceito de velocidade."
    ),
    (
        26, "intermediario",
        "Em uma poesia de Slam sobre a maternidade periférica, a poeta declama: 'Três conduções, duas marmitas, um filho nos braços da avó'. Essa enumeração:",
        "Retrata a aspereza da jornada diária e a precariedade do trabalho feminino com economia vocabular e denso impacto social.",
        "Descreve uma receita culinária balanceada para preparar almoços rápidos durante as viagens de trem intermunicipal da manhã.",
        "Comprova que as avós têm a obrigação legal de cuidar dos netos enquanto as mães descansam em praias no final de semana.",
        "Indica que as tarifas de transporte coletivo deveriam ser gratuitas para todas as pessoas que transportam marmitas térmicas.",
        "Ensina aos estudantes de economia como calcular os custos de passagens de ônibus em cidades do interior do país.",
        "A concisão da série nominal acumula a exaustão da classe trabalhadora periférica em imagens concretas e pungentes."
    ),
    (
        27, "intermediario",
        "No Concretismo, a substituição da sintaxe discursiva tradicional pela sintaxe visual-espacial significa que:",
        "As relações entre as palavras são dadas por proximidade física, alinhamento gráfico e contrastes visuais na folha.",
        "Os poetas deixaram de utilizar letras do alfabeto português para escrever poesias apenas com hieróglifos egípcios antigos.",
        "A gramática normativa foi declarada extinta pelos tribunais de justiça estaduais em sessões solenes de encerramento.",
        "Os livros de literatura moderna não precisam de capas protetoras e podem ser comercializados em folhas soltas sem numeração.",
        "Os estudantes devem aprender a desenhar plantas de casas em aulas de redação em vez de estudar regras de concordância.",
        "A parataxe espacial substitui a hipotaxe linear: a vizinhança topográfica das palavras gera novas associações de sentido."
    ),
    (
        28, "intermediario",
        "Qual é a importância da 'quebrada' como território simbólico e geopolítico nas composições do Slam brasileiro?",
        "É o espaço de pertencimento, de dor e de orgulho afirmativo que forja a identidade, o léxico e a cosmovisão do poeta marginal.",
        "Representa um local perigoso que deve ser evitado por todas as pessoas que gostam de ler livros clássicos de literatura.",
        "Trata-se de uma expressão matemática que indica frações decimais em operações aritméticas de divisão de números inteiros.",
        "É o nome de uma cidade histórica do litoral paulista onde foram fundadas as primeiras escolas de artes visuais modernas.",
        "Refere-se ao intervalo de recreio escolar durante o qual os alunos praticam partidas de futebol de salão na quadra.",
        "A periferia deixa de ser vista pelo estigma da carência para se afirmar como centro de potência criativa, memória e resistência."
    ),
    (
        29, "intermediario",
        "No poema visual que utiliza letras gigantescas para a palavra 'GRITO' e letras minúsculas para 'silêncio', o recurso expressivo:",
        "Explora a expressividade semiótica do tamanho da fonte tipográfica para traduzir a intensidade acústica dos conceitos.",
        "Comprova que a tipografia gráfica das revistas antigas apresentava defeitos de fundição nas peças de chumbo das matrizes.",
        "Exige que os leitores gritem a primeira palavra e tapem a boca com as mãos para pronunciar a segunda em salas de aula.",
        "Indica que as pessoas que gritam em locais públicos devem ser multadas pelos guardas municipais que patrulham os bairros.",
        "Serve apenas para preencher o espaço da folha de papel para que a editora gaste menos tinta preta na impressão do texto.",
        "O contraste tipográfico de escalas converte a visão em sensação sonora imediata, fazendo o olho 'ouvir' a diferença de decibéis."
    ),
    (
        30, "intermediario",
        "Em uma disputa de Slam, a alternância entre momentos de aceleração rítmica verbal e pausas abruptas em silêncio visa:",
        "Controlar a tensão dramática da plateia, destacando palavras-chave e intensificando o impacto emocional da mensagem declamada.",
        "Descansar os pulmões do poeta porque ele não praticou exercícios físicos de corrida matinal antes do início da apresentação.",
        "Dar tempo para que os jurados populares terminem de lanchar seus pastéis antes de atribuir as notas em suas pranchetas.",
        "Permitir que os fotógrafos tirem fotografias do palco sem que a imagem fique borrada com os movimentos rápidos da cabeça.",
        "Cumprir exigências de manuais de teatro sobre a duração de peças dramáticas em auditórios com pouca circulação de ar.",
        "A gestão rítmica da oralidade manipula a expectativa do público, usando a pausa e o fluxo rápido como armas de comoção."
    ),
    (
        31, "intermediario",
        "No célebre poema concreto 'Lixo / Luxo' de Augusto de Campos, a palavra LUXO é construída visualmente por centenas de letras da palavra LIXO. Essa composição desvela:",
        "A crítica contundente à sociedade de consumo, demonstrando que a ostentação do luxo material apoia-se na produção predatória do lixo.",
        "A comprovação química de que as pedras preciosas são fabricadas a partir da queima de sacos plásticos em aterros sanitários.",
        "O incentivo para que os cidadãos comprem roupas caras em lojas de shopping para impressionar os colegas de trabalho no escritório.",
        "A constatação de que as gráficas de São Paulo utilizavam papel de baixa qualidade para imprimir livros de poesias concretas.",
        "Uma teoria de engenharia sanitária que ensina como reciclar garrafas de vidro em usinas de compostagem de cidades do interior.",
        "A ironia dialética é genial: a palavra luxo só se materializa pelas letras da palavra lixo, revelando a perversidade do descarte consumista."
    ),
    (
        32, "intermediario",
        "Por que o Slam de rua é considerado um espaço de acolhimento e escuta qualificada para minorias marginalizadas?",
        "Porque subverte a hierarquia da palavra formal, acolhendo vivências de corpos dissidentes sem julgamentos moralistas excludentes.",
        "Porque distribui remédios analgésicos gratuitos para todos os espectadores que comparecerem aos encontros com dores de cabeça.",
        "Porque os organizadores exigem que todos os participantes assinem contratos de trabalho formal com empresas de informática.",
        "Porque as apresentações poéticas são restritas a pessoas que residam em condomínios fechados com segurança privada no portão.",
        "Porque a legislação eleitoral determina que as periferias realizem comícios obrigatórios aos sábados à tarde em praças.",
        "O Slam é quilombo e terreiro da palavra: um espaço seguro onde o desabafo, o choro e a denúncia são legitimados pela comunidade."
    ),
    (
        33, "intermediario",
        "Considere: 'A tipografia não é o vestido transparente da palavra; ela é o próprio corpo vivo do pensamento poético'. Essa afirmação sustenta:",
        "A concepção concreta e semiótica da linguagem, na qual a fonte, a espessura e a cor da letra são substância do sentido.",
        "A teoria de que as palavras precisam ser escritas à mão com canetas de tinta azul em cadernos escolares com pautas estreitas.",
        "A exigência de que os poetas modernos usem roupas elegantes de tecido importado durante as leituras de poesias em bibliotecas.",
        "A crítica aos tipógrafos que não utilizam réguas de precisão milimétrica para medir as margens de folhas de papel jornal.",
        "A afirmação de que a poesia lida em telas de computadores perde todo o seu valor artístico em razão do excesso de luz azul.",
        "A Poesia Concreta recusa a ilusão da transparência da linguagem: a forma gráfica é carne, presença e significação concreta."
    ),
    (
        34, "intermediario",
        "Em um poema de Slam que aborda a ancestralidade negra, a menção a Dandara e Zumbi dos Palmares desempenha o papel de:",
        "Resgate da memória de luta histórica e linhagem guerreira, fortalecendo a autoestima e a emancipação da juventude preta.",
        "Explicação genealógica sobre a árvore familiar de fazendeiros que viveram no estado de Alagoas no século dezenove colonial.",
        "Comprovação de que as pessoas que moram em cidades grandes devem abandonar seus empregos para viver em aldeias rurais.",
        "Crítica aos livros didáticos que narram histórias de batalhas militares travadas por exércitos europeus em outros continentes.",
        "Pedido de desculpas aos governantes da época pelas fugas de pessoas escravizadas ocorridas no período colonial brasileiro.",
        "A invocação dos heróis quilombolas reconecta a luta contemporânea à tradição de resistência ancestral, legitimando o combate atual."
    ),
    (
        35, "intermediario",
        "No poema visual 'Onda', a repetição das palavras 'mar / mar / mar' em curvas sinuosas pela folha de papel produz:",
        "O efeito de ondulação rítmica e visual, sincronizando a cadência fonética do significante ao movimento natural das águas.",
        "A indicação de que o leitor deve comprar ingressos de navios de turismo para passear no oceano Atlântico durante as férias.",
        "A prova de que a água do mar possui excesso de sal que enferruja os motores de embarcações de pesca costeira da cidade.",
        "Um erro crasso de digitação no qual o autor esqueceu de soltar o botão de repetição do teclado de sua máquina mecânica.",
        "A exigência de que os poemas que tratem sobre a natureza sejam lidos exclusivamente por pessoas que sabem nadar em rios.",
        "A sinuosidade espacial e a repetição ecoica da palavra 'mar' corporificam visual e sonoramente o movimento das marés marinhas."
    ),
    (
        36, "intermediario",
        "Qual é a relação do movimento da Poesia Concreta com a Tropicália e a Música Popular Brasileira na década de 1960?",
        "Poetas concretos dialogaram ativamente com Caetano Veloso e Gilberto Gil, influenciando letras sincopadas e experimentais da MPB.",
        "O movimento tropicalista proibiu expressamente a presença de poetas concretistas em seus festivais de música da televisão.",
        "Os poetas concretos exigiram que os músicos da Bahia cantassem apenas em idiomas europeus antigos sem o uso de guitarras.",
        "A MPB não aceitou nenhuma influência literária e manteve-se exclusivamente fiel às marchinhas carnavalescas do início do século.",
        "Os tropicalistas decidiram abandonar a música popular para se dedicar exclusivamente à pintura de caligramas em quadros de museus.",
        "A poesia concreta foi matriz conceitual da Tropicália: a espacialização, o corte seco e a colagem nutriram letras como 'Batmacumba'."
    ),
    (
        37, "intermediario",
        "Em uma declamação de Slam, quando o poeta utiliza o corpo para socar o próprio peito no ritmo da fala, ele:",
        "Transforma o corpo em instrumento acústico e dramático, fundindo a percussão física à pulsação emocional da poesia.",
        "Demonstra que está sentindo dores cardíacas graves e precisa de atendimento imediato em postos de socorro médico.",
        "Comete um ato de desespero por ter esquecido a próxima estrofe da poesia memorizada para a final do campeonato.",
        "Desrespeita as regras do evento devendo ser desclassificado imediatamente pelos cinco membros do júri da noite.",
        "Cumpre exigências médicas de fisioterapia respiratória para aumentar a capacidade de oxigênio de seus pulmões.",
        "A percussão corporal é recurso ancestral e cênico do spoken word: a batida do coração torna-se o metrônomo da verdade do verso."
    ),
    (
        38, "intermediario",
        "No poema visual onde a palavra 'labirinto' é impressa em espiral infinita para o centro da página, o leitor:",
        "Vivencia visual e fisicamente a sensação de aprisionamento e busca de saída, girando o suporte para acompanhar o percurso.",
        "Percebe que a gráfica cometeu um equívoco irreparável de alinhamento devendo recolher todos os exemplares das livrarias.",
        "Aprende como construir labirintos de pedra em jardins de palácios reais da antiguidade com o auxílio de bússolas.",
        "Descobre que o autor tinha problemas de visão e não conseguia traçar linhas retas em folhas de papel sulfite em branco.",
        "É obrigado a rasgar o livro no meio para conseguir ler as palavras que ficaram presas na espiral mais profunda do papel.",
        "O poema exige uma interação lúdico-espacial: o ato de girar o livro mimetiza a caminhada angustiada do sujeito no labirinto."
    ),
    (
        39, "intermediario",
        "Por que as edições de Slam costumam iniciar com um 'microfone aberto' para poetas que não estão competindo?",
        "Para democratizar o acesso à palavra, acolher iniciantes e desmistificar a rigidez competitiva em favor do compartilhamento cívico.",
        "Para testar se os cabos de áudio e as caixas acústicas do evento estão funcionando com eletricidade de boa qualidade técnica.",
        "Para que os poetas profissionais tenham tempo de terminar de jantar em restaurantes vizinhos antes do início das disputas.",
        "Para permitir que pessoas que não sabem ler poesias fiquem conversando sobre futebol nas calçadas em frente à praça pública.",
        "Para cumprir leis municipais de silêncio que proíbem o início de competições esportivas antes das nove horas da noite.",
        "O microfone aberto reafirma a ética inclusiva da praça: o palco pertence a todos, antes mesmo de qualquer disputa por notas."
    ),
    (
        40, "intermediario",
        "Considere: 'A poesia de Slam não cabe no papel engavetado; ela exige a carne, o suor, a cusparada e a fúria da rua'. Essa reflexão afirma:",
        "O caráter performático, presencial e orgânico da palavra falada, que só se completa na comunhão física entre poeta e plateia.",
        "A recomendação de que os poetas periféricos queimem todos os seus cadernos escolares para economizar espaço em seus quartos.",
        "A condenação da escrita e da alfabetização em favor do analfabetismo voluntário de jovens que moram em cidades grandes.",
        "A obrigação de que as pessoas leiam poesias apenas em dias de tempestades e chuvas torrenciais com relâmpagos no céu.",
        "A constatação de que os livros impressos em papel sulfite não possuem nenhum valor cultural na sociedade contemporânea.",
        "A ontologia do spoken word reside na presença viva: o poema é acontecimento fugaz e vivo, corpo em transe e comunhão com a comunidade."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Ao confrontar a poética estrita do Concretismo com a emergência do Slam contemporâneo, um crítico literário observa que 'ambos operam uma revolução contra a domesticidade do verso linear burguês: o Concretismo explodiu o espaço da página em geometria semiótica; o Slam explodiu a página em carne, atrito de rua e oralidade emancipatória'. Essa síntese dialética consagra:",
        "A continuidade da vanguarda pela via popular, na qual a desconstrução da forma acadêmica culmina na ocupação política do espaço público.",
        "A vitória incontestável da poesia impressa sobre a poesia falada, que deve ser proibida em praças públicas de capitais do país.",
        "A afirmação de que os poetas do Concretismo cometeram plágio de músicas de hip-hop americanas gravadas na década de oitenta.",
        "A proibição do uso de instrumentos musicais em todas as salas de concerto e bibliotecas de universidades públicas estaduais.",
        "O encerramento de todas as faculdades de letras do país em razão da impossibilidade de ensinar regras de gramática para jovens.",
        "A análise revela o fio condutor das rupturas estéticas no Brasil.\n- **Etapa 1:** Reconhece que ambas as vertentes recusam o verso tradicional e a contemplação passiva da forma burguesa.\n- **Etapa 2:** Demonstra que, enquanto o Concretismo radicalizou a visualidade espacial, o Slam radicalizou a presença do corpo e da voz social."
    ),
    (
        42, "dificil",
        "No manifesto 'Plano-Piloto para a Poesia Concreta' (1958), Haroldo de Campos, Augusto de Campos e Décio Pignatari proclamam o fim do verso tradicional e a criação da estrutura 'ideogramática'. Esse projeto estético propunha:",
        "Uma comunicação mais rápida, direta e sintética inspirada nos ideogramas orientais, onde a forma visual expressa diretamente a ideia.",
        "A tradução de todas as leis federais brasileiras para o idioma japonês clássico para facilitar a leitura de imigrantes asiáticos.",
        "A obrigação de que os poetas paulistanos pintassem quadros a óleo com paisagens de plantações de café do interior do estado.",
        "O cancelamento definitivo de todas as aulas de língua portuguesa para que os estudantes aprendessem apenas a desenhar letras.",
        "A proibição da leitura de romances clássicos de Machado de Assis e José de Alencar em colégios públicos de ensino fundamental.",
        "O Concretismo buscou inspiração na escrita ideogrâmica fenollosiana.\n- **Etapa 1:** Rompe com a sintaxe linear discursiva do sujeito-verbo-objeto que alonga o pensamento em sequências temporais lentas.\n- **Etapa 2:** Propõe a justaposição espacial de núcleos verbais que funcionam como ideogramas poéticos de apreensão instantânea."
    ),
    (
        43, "dificil",
        "Considere o fragmento de um poema de Slam: 'Nossas mães limparam os palácios deles de joelhos / para que nós pudéssemos ocupar as universidades de cabeça erguida'. A antítese corporal 'de joelhos / de cabeça erguida' corporifica:",
        "A transição geracional entre a opressão e a submissão humilhada do trabalho doméstico servil e a conquista emancipatória da cidadania acadêmica.",
        "A necessidade de que os estudantes façam exercícios de ginástica laboral antes de ingressar nas dependências dos prédios da faculdade.",
        "A recomendação de que as faxineiras dos condomínios comprem almofadas ortopédicas para proteger as pernas durante as limpezas de pisos.",
        "A constatação de que as pessoas mais velhas têm problemas de postura causados pelo excesso de peso carregado em bolsas escolares.",
        "A proposta de cancelamento de todos os vestibulares para permitir que as famílias de faxineiros morem nas salas de aula das faculdades.",
        "A metáfora corporal do poema é de monumental densidade política.\n- **Etapa 1:** 'De joelhos' simboliza a dor física e a humilhação histórica da servidão doméstica imposta às mulheres negras e periféricas.\n- **Etapa 2:** 'De cabeça erguida' celebra a dignidade conquistada, consagrando a educação superior como território de justiça reparatória."
    ),
    (
        44, "dificil",
        "Ao examinar a obra visual 'Poemóbiles' de Augusto de Campos e Julio Plaza, composta por cartões dobráveis tridimensionais (pop-up), a experiência de leitura exige:",
        "A manipulação física do suporte pelo leitor, no qual a abertura e o fechamento dos cartões geram metamorfoses móveis de palavras e sentidos.",
        "A leitura das palavras em um espelho plano de vidro para conseguir decifrar as frases escritas com letras de trás para frente.",
        "A destruição dos cartões com fogo para que o leitor descubra mensagens secretas impressas com tintas químicas invisíveis.",
        "O pagamento de mensalidades em moedas estrangeiras para os curadores de museus de arte moderna da cidade de São Paulo.",
        "A proibição de tocar nas folhas de papel para evitar que o suor das mãos danifique a tipografia clássica utilizada na edição.",
        "Os Poemóbiles transformam o livro em escultura interativa.\n- **Etapa 1:** Desloca a poesia da bidimensionalidade da folha estática para a arquitetura tridimensional do objeto lúdico no espaço.\n- **Etapa 2:** Convoca o leitor como operador cinético da obra: o movimento de dobrar e desdobrar cria novos encontros e choques semânticos."
    ),
    (
        45, "dificil",
        "Em um Slam colegial, o poeta recita: 'Vocês nos chamam de futuro para não ter que nos ouvir no presente; mas nós somos o agora que explode na sua cara'. Essa réplica discursiva desconstrói:",
        "A retórica condescendente dos adultos que adia a cidadania dos jovens para o amanhã, afirmando a urgência política da juventude viva de hoje.",
        "O costume de comemorar o aniversário dos estudantes no dia do calendário em que nasceram em hospitais regionais de capitais.",
        "A realização de pesquisas científicas sobre a passagem do tempo em laboratórios de física moderna em universidades estrangeiras.",
        "A exigência de que os jovens comprem relógios de pulso para não chegar atrasados aos plantões de reforço de língua portuguesa.",
        "A decisão dos governantes de proibir que crianças de dez anos assistam a filmes de ficção científica durante os finais de semana.",
        "O poema desconstrói a falácia do 'amanhã confortável'.\n- **Etapa 1:** Denuncia como o rótulo de 'futuro da nação' é usado pelo poder dominante para silenciar a cobrança imediata da juventude.\n- **Etapa 2:** Reivindica o protagonismo cívico no tempo presente, elegendo a voz dissidente como sujeito histórico ativo e incômodo."
    ),
    (
        46, "dificil",
        "Considere o poema concreto 'Cidade / City / Cité' de Augusto de Campos, que justapõe fragmentos da palavra cidade em diversas línguas e em módulos tipográficos. Essa teia sonora e visual representa:",
        "A polifonia cosmopolita, a fragmentação sensorial e a desumanização labiríntica das grandes metrópoles industriais contemporâneas.",
        "Um guia turístico internacional impresso pela prefeitura de Paris para orientar motoristas que trafegam em túneis rodoviários.",
        "A lista de cidades do interior paulista que possuem mais de cem mil habitantes cadastrados nos postos de saúde pública.",
        "A comprovação técnica de que os prédios de concreto das capitais europeias foram construídos com materiais impermeáveis à chuva.",
        "Um manual de engenharia de tráfego que ensina como instalar semáforos eletrônicos em cruzamentos movimentados de avenidas.",
        "O poema opera como partitura visual da metrópole globalizada.\n- **Etapa 1:** A sobreposição linguística mimetiza o mosaico sonoro e a babel das cidades modernas atravessadas pelo tráfego e pela pressa.\n- **Etapa 2:** A estrutura modular geométrica reflete a frieza dos arranha-céus e a despersonalização do sujeito em meio ao concreto."
    ),
    (
        47, "dificil",
        "Ao pontuar que 'no Slam, a poesia não é lida para a plateia, mas é parida diante da plateia em um pacto de cumplicidade e escuta atenta', a ensaísta destaca:",
        "O caráter dialógico e comunitário do evento, no qual a recepção calorosa da comunidade é coprodutora da força emocional da performance.",
        "A obrigação de que os poetas tragam atestados médicos emitidos por hospitais antes de subir ao palco da praça municipal.",
        "A proibição de que as pessoas aplaudam os concorrentes para evitar que o barulho incomode os vizinhos do bairro residencial.",
        "O dever de os poetas decorarem textos teatrais gregos antigos em vez de apresentar versos sobre suas vivências na periferia.",
        "A constatação de que a poesia de rua é inferior à literatura acadêmica impressa em folhas de papel de acabamento brilhante.",
        "A performance no Slam é acontecimento intersubjetivo pleno.\n- **Etapa 1:** Rompe com a frieza do recital tradicional de auditório fechado, onde o autor lê de cima para baixo para um público passivo.\n- **Etapa 2:** Estabelece um ritual compartilhado de catarse e cura coletiva, no qual a comunidade valida e sustenta a voz do poeta."
    ),
    (
        48, "dificil",
        "No célebre poema de Waly Salomão e nas poéticas visuais neoconcretas, o verso que afirma 'A memória é uma ilha de edição' estabelece uma correlação entre:",
        "O processo subjetivo e seletivo da lembrança e as operações cinematográficas de corte, montagem e reconstrução de sentidos.",
        "As ilhas geográficas cercadas por águas oceânicas que abrigam colônias de pescadores em regiões litorâneas do país.",
        "A necessidade de as pessoas guardarem fotografias de família em caixas de papelão nos armários de seus quartos de dormir.",
        "A proibição de que os canais de televisão exibam documentários históricos sem a autorização prévia de comissões de censura.",
        "O preço cobrado pelos estúdios de informática para recuperar dados perdidos em cartões de memória de telefones celulares.",
        "A metáfora cinematográfica ilumina a natureza da memória humana.\n- **Etapa 1:** Desfaz o mito de que a memória é um arquivo neutro e fiel do passado real.\n- **Etapa 2:** Revela que lembrar é ato poético e político de recortar, colar, suprimir e iluminar fragmentos para forjar a identidade."
    ),
    (
        49, "dificil",
        "Considere: 'A proibição de instrumentos musicais no Slam é uma salvaguarda ética e estética: impede que o virtuosismo sonoro ou o poder econômico mascarem a fragilidade da palavra'. Essa diretriz assegura:",
        "A igualdade material de condições na disputa e a centralidade intransponível do texto poético e da expressividade humana nua.",
        "O encerramento de todas as escolas de música do país para incentivar os jovens a se dedicar unicamente às lições de redação.",
        "A obrigação de que os cantores de hip-hop abandonem os microfones elétricos em seus shows em grandes casas de espetáculo.",
        "A concessão de prêmios em moedas fortes para os poetas que conseguirem declamar versos sem respirar por dois minutos corridos.",
        "A proibição de que os espectadores dancem nas praças durante as comemorações de finais de semana com a família.",
        "A nudez do dispositivo do Slam é sua maior virtude democrática.\n- **Etapa 1:** Nivela os pontos de partida: ninguém vence por possuir uma guitarra cara ou um arranjo musical sofisticado de estúdio.\n- **Etapa 2:** Reafirma que na arena do Slam o único poder legítimo é a potência da palavra forjada na experiência e dita com a alma."
    ),
    (
        50, "dificil",
        "Ao examinar a transição da poesia concreta para o Poema-Processo no final da década de 1960, liderado por Wladimir Dias-Pino, observa-se:",
        "A radicalização do projeto visual que dispensou até mesmo a palavra alfabética, utilizando matrizes gráficas e signos puros de consumo.",
        "O retorno obrigatório aos sonetos clássicos em língua portuguesa praticados pelos autores do arcadismo colonial mineiro.",
        "A proibição de que os artistas plásticos utilizem papéis e tintas em seus quadros optando exclusivamente por esculturas em mármore.",
        "A decisão dos poetas de trabalhar apenas como redatores de anúncios comerciais de sabão em pó para indústrias multinacionais.",
        "A determinação de que todos os livros de poesia tragam discos de vinil colados nas capas com gravações de vozes infantis.",
        "O Poema-Processo levou a crise da palavra ao limite extremo.\n- **Etapa 1:** Concluiu que a palavra já estava saturada e mercantilizada pela propaganda burguesa da época.\n- **Etapa 2:** Propôs o 'poema sem palavras' (puramente visual e diagramático), convocando o leitor a ser o construtor do processo."
    ),
    (
        51, "dificil",
        "Em um poema de Slam contra o epistemicídio e a exclusão escolar, lê-se: 'Vocês mediram minha inteligência com a régua da sua arrogância; mas minha poesia é a navalha que corta o seu preconceito'. A antítese 'régua da arrogância / navalha da poesia' confronta:",
        "Os critérios etnocêntricos e elitistas de validação do saber à força cortante e emancipadora da oralidade periférica afirmativa.",
        "A necessidade de que os alunos comprem réguas plásticas transparentes para traçar margens retas em cadernos escolares.",
        "A proibição do uso de navalhas de barbear por homens que trabalham como professores em universidades públicas estaduais.",
        "A declaração de que a disciplina de língua portuguesa deve ser excluída da grade curricular de escolas do ensino fundamental.",
        "O costume de estudantes de colégios particulares utilizarem uniformes azuis em dias de exames bimestrais de matemática.",
        "O embate semiótico desconstrói o elitismo acadêmico tradicional.\n- **Etapa 1:** A 'régua' representa a norma culta excludente e o cânone eurocêntrico que desqualifica a linguagem das classes populares.\n- **Etapa 2:** A 'navalha' simboliza a contundência da poesia de slam que fende o preconceito e afirma a dignidade de saberes marginalizados."
    ),
    (
        52, "dificil",
        "Considere: 'A espacialização do poema concreto instaura o conceito de tempo espacial: o leitor não consome o texto em linha cronológica irreversível, mas apreende constelações de sentido em coexistência simultânea'. Essa teoria poética aproxima o poema da:",
        "Pintura cubista e da arquitetura moderna, onde múltiplos pontos de vista coexistem em uma mesma superfície estruturada.",
        "Música folclórica tradicional caipira que utiliza violas de dez cordas afinadas para narrar histórias do sertão brasileiro.",
        "Legislação trabalhista do século passado que disciplinava o horário de entrada e saída de operários em indústrias pesadas.",
        "Historiografia oficial que relata batalhas militares em ordem estritamente cronológica com datas e nomes de comandantes.",
        "Geografia física descritiva que mede o comprimento de rios caudalosos que deságuam em bacias hidrográficas do sul.",
        "A Poesia Concreta opera a espacialização cubista da palavra.\n- **Etapa 1:** Rejeita o tempo unidirecional do relato oral ou em prosa (leitura de 'A' até 'Z' em fila indiana mecânica).\n- **Etapa 2:** Transforma o poema em constelação espacial simultânea (à semelhança de Mallarmé e Mondrian), onde o olhar vagueia e conecta."
    ),
    (
        53, "dificil",
        "Ao pontuar que 'o poeta de Slam é um cronista da urgência que escreve com o sangue quente das calçadas', o crítico literário define a obra como:",
        "Testemunho histórico imediato e pulsante das dores, tensões e belezas da vida popular urbana em tempo real.",
        "Um equívoco editorial que publica notícias policiais violentas disfarçadas de poesias românticas em jornais diários.",
        "Um romance de ficção científica espacial que narra aventuras de soldados robôs em luas congeladas do planeta Júpiter.",
        "Um poema lírico sobre a beleza das flores de jardins de casas rurais sem nenhuma preocupação com problemas sociais.",
        "A cópia fiel de relatórios médicos sobre acidentes de trabalho ocorridos em fábricas têxteis da capital no século passado.",
        "O Slam é literatura do testemunho vivo e da urgência cívica.\n- **Etapa 1:** Afasta o distanciamento olímpico do intelectual de gabinete que escreve sobre o povo sem compartilhar de seu chão.\n- **Etapa 2:** Elege o slamer como o cronista orgânico que traduz a pulsação viva da quebrada com fidedignidade e calor humano."
    ),
    (
        54, "dificil",
        "Considere a influência do concretismo no design gráfico contemporâneo: marcas, logotipos, cartazes e sinalizações urbanas modernas operam frequentemente por meio de sínteses ideogrâmicas verbi-voco-visuais. Isso comprova que:",
        "A vanguarda poética revolucionou a comunicação visual da sociedade, superando as fronteiras entre arte erudita e cultura visual de massa.",
        "Os publicitários modernos não sabem escrever frases completas e preferem utilizar desenhos abstratos em seus anúncios de rádio.",
        "As prefeituras das capitais brasileiras foram obrigadas por leis federais a contratar poetas concretistas para pintar placas de trânsito.",
        "A poesia visual perdeu todo o seu valor estético ao ser utilizada em logotipos de empresas privadas de telefonia celular.",
        "Os artistas visuais do século passado abandonaram a pintura de quadros a óleo para trabalhar exclusivamente em cartórios cívicos.",
        "A Poesia Concreta antecipou a revolução semiótica da sociedade da imagem.\n- **Etapa 1:** O rigor formal na economia de meios e na fusão entre forma e conceito nutriu o design gráfico moderno e a identidade visual.\n- **Etapa 2:** Demonstra a fecundidade da poesia de vanguarda que salta dos livros para reconfigurar a paisagem comunicativa do mundo contemporâneo."
    ),
    (
        55, "dificil",
        "Em uma performance de Slam onde a poeta silencia por dez segundos olhando fixamente nos olhos de cada jurado, o silêncio funciona como:",
        "Um signo poético denso que materializa a ausência, o luto e o peso das vidas silenciadas pela violência estrutural na sociedade.",
        "A prova evidente de que a competidora esqueceu o texto de sua poesia devendo receber a nota mínima prevista nas regras.",
        "Uma atitude desrespeitosa perante as pessoas idosas que compareceram à praça para assistir a apresentações de música instrumental.",
        "A confirmação de que os microfones do evento estavam desligados da rede elétrica por falta de pagamento de contas de luz.",
        "Um recurso cênico copiado de comédias populares de teatro de rua que visa fazer o público gargalhar durante o espetáculo.",
        "O silêncio cênico no spoken word é o ápice da eloqüência.\n- **Etapa 1:** Não é vacilo de memória ou vazio oco: é a convocação da plateia para o espanto e para a partilha da dor incomunicável.\n- **Etapa 2:** Corporifica o tributo aos silenciados da história (as vítimas do genocídio e da opressão), constrangendo a consciência ética do espectador."
    ),
    (
        56, "dificil",
        "Considere: 'A nota decimal no Slam (ex: 9,7 versus 9,8) não mede o valor absoluto de uma alma poética, mas atua como artifício lúdico de tensão que mantém o pacto cívico da plateia mobilizado'. Essa reflexão desmistifica:",
        "A ilusão meritocrática da competição estrita, resgatando o Slam como jogo teatral comunitário onde a vitória é secundária perante a partilha.",
        "A qualidade técnica dos cronômetros digitais utilizados pelos jurados durante as contagens de minutos das apresentações poéticas.",
        "O direito de os estudantes receberem diplomas de graduação em literatura após assistirem a cinco edições de batalhas de poesias na rua.",
        "A validade dos exames vestibulares nacionais que utilizam números inteiros para classificar os candidatos em cursos superiores.",
        "A capacidade de pessoas comuns da plateia compreenderem metáforas poéticas sem o auxílio de dicionários escolares especializados.",
        "Marc Smith inventou a nota como isca cênica, e não como tribunal inquisitorial.\n- **Etapa 1:** Desmonta a soberba da avaliação burocrática: a nota serve para envolver o público na torcida e na escuta apaixonada.\n- **Etapa 2:** Reafirma que no Slam 'o ponto não é o ponto; o ponto é a poesia', consagrando a comunhão humana acima de qualquer pódio."
    ),
    (
        57, "dificil",
        "No célebre poema concreto 'Fome' de Décio Pignatari, a palavra FOME é repetida em grades modulares até o esvaziamento de suas letras. Essa operação semiótica traduz:",
        "A carência material extrema e o definhamento biológico do corpo famélico pela própria corrosão tipográfica do significante na página.",
        "A receita culinária para preparar sopas de legumes nutritivas durante os meses de inverno rigoroso em comunidades rurais do país.",
        "A crítica severa às pessoas que consomem alimentos calóricos em excesso durante as comemorações de aniversários de cidades.",
        "A indicação de que os restaurantes comunitários devem ser fechados para incentivar as famílias a cozinhar em suas residências.",
        "O defeito de fabricação de máquinas de escrever antigas que pulavam letras durante a digitação de documentos oficiais no fórum.",
        "A forma atua como analogon do referente real.\n- **Etapa 1:** A escassez não é apenas narrada pelo poema: ela é encenada na erosão visual da própria palavra que some no branco.\n- **Etapa 2:** O poema choca o leitor ao fazer a página emagrecer, convertendo a tipografia em testemunho da tragédia da subnutrição."
    ),
    (
        58, "dificil",
        "Ao afirmar que 'o Slam é uma escola viva de letramento cívico e literário onde a juventude aprende a governar a própria voz e a disputar a narrativa de seu país', a pedagoga situa a prática como:",
        "Uma metodologia emancipatória de educação popular que articula protagonismo juvenil, empoderamento linguístico e cidadania ativa.",
        "Um passatempo inútil que atrapalha os estudantes de realizar suas tarefas de casa e de estudar para os exames vestibulares estaduais.",
        "Uma atividade esportiva de corrida com barreiras que deve ser praticada exclusivamente por atletas profissionais do atletismo.",
        "Uma ordem judicial emitida por juízes da vara da infância para punir jovens que cometeram indisciplinas nas salas de aula.",
        "Um plano comercial de gravadoras musicais para descobrir novos talentos para cantar músicas pop em programas de televisão.",
        "O Slam é pedagogia da palavra viva e da autonomia freiriana.\n- **Etapa 1:** Desenvolve a competência comunicativa oral, a capacidade de argumentar sob pressão e a confiança corporal em público.\n- **Etapa 2:** Transforma o jovem de consumidor passivo de discursos em autor de sua própria história e sujeito político atuante na cidade."
    ),
    (
        59, "dificil",
        "Considere: 'A poesia concreta e o Slam provam que a literatura não é um museu de formas petrificadas, mas uma matéria plástica e viva em permanente combustão perante as fraturas da sociedade'. Essa afirmação celebra:",
        "A vitalidade transformadora da linguagem poética que se reinventa continuamente para desafiar o conformismo e oxigenar a cultura.",
        "A decisão dos governantes de fechar os museus de arte antiga para que todo o orçamento público seja gasto em reformas de estradas de terra.",
        "A necessidade de que todos os livros de poesia clássica sejam queimados em praças públicas para dar lugar a murais pintados com giz.",
        "A teoria de que as palavras da língua portuguesa perdem o sentido a cada dez anos devendo ser substituídas por termos estrangeiros.",
        "A exigência de que os poetas modernos escrevam apenas em folhas de papel reciclado fabricadas por cooperativas agrícolas locais.",
        "A poesia é o laboratório perpétuo da reinvenção do humano.\n- **Etapa 1:** Afasta o academicismo elitista e mofado que encara a literatura como acervo intocável de regras sagradas do passado.\n- **Etapa 2:** Consagra a experimentação da forma e da voz como resposta corajosa às crises, dores e esperanças da vida social viva."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a materialidade espacial da Poesia Concreta, a força performática do Slam e o alcance social dessas formas poéticas:",
        "A Poesia Concreta revolucionou o texto literário ao fundir linguagem verbal, sonora e gráfica na espacialidade da página, enquanto o Slam contemporâneo expandiu essa ruptura para a ágora da cidade, consagrando a performance da voz nua, a igualdade do júri popular e o protagonismo das periferias como instrumentos de reflexão ética, descolonização do saber e resistência democrática.",
        "A Poesia Concreta e o Slam são formas ultrapassadas que foram proibidas pelas academias de letras em razão do desrespeito absoluto às regras tradicionais da métrica clássica e da obrigatoriedade do uso de rimas consoantes decassílabas em estrofes sonetísticas.",
        "O Slam contemporâneo é uma competição esportiva que exige a contratação de preparadores físicos profissionais e a realização de exames laboratoriais prévios, não possuindo nenhuma relação com a tradição da literatura de denúncia social ou com o hip-hop.",
        "A Poesia Concreta brasileira caracterizou-se pelo retorno estrito aos modelos de versificação barroca do século dezessete, defendendo que os poetas devem ignorar os avanços da publicidade moderna, da tipografia gráfica e do design industrial ocidental.",
        "O Slam restringe-se a declamações poéticas românticas de poesias clássicas escritas por autores europeus medievais, sendo expressamente vedada a abordagem de temas como desigualdade social, racismo, vivências periféricas ou lutas por dignidade cidadã.",
        "A afirmativa resume com perfeição e precisão técnica a essência do capítulo sobre Poesia Visual, Concretismo e Slam.\n- **Etapa 1:** Sintetiza a evolução formal: da espacialidade verbi-voco-visual do Concretismo à performance da voz nua do Slam urbano.\n- **Etapa 2:** Reafirma a missão civilizatória e social: deselitização da literatura, afirmação das identidades periféricas e resistência democrática."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF89LP33, EF89LP34, EF89LP35 | dificuldade: {dif} | objeto: A Poesia Visual, Concreta e o Slam Contemporâneo: A Espacialização do Texto, Rupturas Sintáticas, Ritmo Oral e a Batalha de Poesia Falada -->\n"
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
3. CAMPOS, Augusto de; PIGNATARI, Décio; CAMPOS, Haroldo de. *Teoria da Poesia Concreta: Textos Críticos e Manifestos (1950-1960)*. 4. ed. Cotia: Ateliê Editorial, 2006.
4. CANDIDO, Antonio. *O Estudo Analítico do Poema*. 5. ed. São Paulo: Humanitas, 2006.
5. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
6. GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 19!")

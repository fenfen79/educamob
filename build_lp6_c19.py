# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 19 de Língua Portuguesa - 6º Ano:
Objeto: Campo Artístico-Literário I: Mitos, Lendas e Narrativas de Aventura — Elementos da Narrativa e Tradição Oral
Habilidades: EF67LP27, EF67LP28, EF69LP44, EF69LP47
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-19-campo-literario-mitos-lendas-narrativas-aventura/ebooks/ef67lp27-ef67lp28-mitos-lendas-narrativas-exercicios.md"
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
unidade_temática: "Campo Artístico-Literário"
objeto_de_conhecimento: "Campo Artístico-Literário I: Mitos, Lendas e Narrativas de Aventura — Elementos da Narrativa e Tradição Oral"
habilidades: "EF67LP27, EF67LP28, EF69LP44, EF69LP47"
ebook_fonte: "ef67lp27-ef67lp28-mitos-lendas-narrativas.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Mitos, Lendas e Narrativas de Aventura

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Qual é a característica essencial do gênero textual mito na tradição oral ancestral?",
            [
                "Narrar a origem sagrada do cosmos, dos fenômenos naturais e dos seres divinos em um tempo primordial.",
                "Ensinar regras gramaticais de concordância verbal com tabelas ilustradas para provas.",
                "Vender produtos artesanais em feiras populares de cidades do interior do país.",
                "Publicar relatórios de despesas com a compra de materiais de construção civil.",
                "Divulgar notícias sobre partidas de futebol disputadas nos fins de semana."
            ],
            "O mito é uma narrativa sagrada e fundadora que explica as origens do mundo e das forças naturais."
        ),
        # Q02 (B)
        (
            "O que diferencia fundamentalmente uma lenda folclórica de um mito ancestral?",
            [
                "A lenda é sempre escrita em latim clássico por sacerdotes de catedrais europeias.",
                "A lenda está vinculada a lugares e monumentos reais, mesclando fatos populares e encantamento.",
                "O mito conta apenas histórias de animais de fazenda sem poderes sobrenaturais.",
                "A lenda proíbe a presença de personagens humanos em qualquer parte de sua trama.",
                "Nenhum dos dois gêneros textuais pode ser compartilhado por contadores de histórias."
            ],
            "A lenda ancora-se em cenários geográficos locais e memórias populares concretas, adicionando fantasia."
        ),
        # Q03 (C)
        (
            "Quem costuma protagonizar as narrativas míticas clássicas?",
            [
                "Apenas cientistas modernos que utilizam computadores e microscópios em laboratórios.",
                "Jornalistas investigativos que cobrem eleições políticas para jornais matutinos.",
                "Deuses imortais, semideuses, seres encantados e heróis com poderes prodigiosos.",
                "Fabricantes de automóveis que realizam viagens de negócios entre diferentes capitais.",
                "Jogadores profissionais de basquete que disputam campeonatos internacionais."
            ],
            "O universo mítico é povoado por divindades, forças cósmicas e figuras dotadas de atributos prodigiosos."
        ),
        # Q04 (D)
        (
            "No mito tupi-guarani sobre a criação da noite, onde a escuridão estava guardada?",
            [
                "Em uma caixa metálica trancada no porão de um castelo de pedra.",
                "No fundo de um poço artesiano perfurado por engenheiros da cidade.",
                "Dentro de um livro antigo esquecido nas prateleiras da biblioteca.",
                "Guardada dentro de um caroço de tucumã pela filha da Cobra Grande.",
                "Em uma nuvem escura que pairava acima das montanhas de gelo."
            ],
            "O mito da criação da noite narra que o repouso da terra foi libertado de dentro de um coco de tucumã."
        ),
        # Q05 (E)
        (
            "Na tradição mitológica afro-brasileira dos orixás, a deusa Iansã representa qual força da natureza?",
            [
                "As geleiras geladas que cobrem os polos do planeta Terra.",
                "As profundezas silenciosas dos abismos oceânicos do sul.",
                "A luz estática das estrelas que nunca se movimentam no céu.",
                "As areias secas dos desertos onde não crescem árvores nem ervas.",
                "Os ventos fortes, as tempestades velozes e o poder transformador dos raios."
            ],
            "Na cosmovisão iorubá, Iansã rege as tempestades, a força eólica e os relâmpagos cósmicos."
        ),
        # Q06 (B)
        (
            "Qual é a característica física e a missão do Curupira no folclore brasileiro?",
            [
                "Ele possui asas de ouro brilhante e ajuda os lenhadores a cortarem árvores antigas.",
                "Ele tem cabelos vermelhos de fogo e pés virados para trás, protegendo as matas contra caçadores predatórios.",
                "Ele usa armadura medieval de metal pesado e protege estradas asfaltadas contra pedestres.",
                "Ele nada em rios gelados usando cauda de peixe para ensinar as pessoas a pescarem redes cheias.",
                "Ele vive em cidades grandes apagando as lâmpadas dos postes durante as noites escuras."
            ],
            "O Curupira desorienta invasores com pegadas invertidas, defendendo as florestas e os animais contra a destruição."
        ),
        # Q07 (C)
        (
            "Como é descrita a figura tradicional do Saci-Pererê nas lendas populares brasileiras?",
            [
                "Um cavaleiro gigante que viaja montado em cavalos brancos pelas montanhas.",
                "Um pássaro marinho colorido que constrói ninhos em praias de areias brancas.",
                "Um menino de uma perna só, gorro vermelho mágico e cachimbo, que faz travessuras na mata.",
                "Um monstro de gelo que só aparece durante o inverno em regiões com neve.",
                "Um sábio ancião que usa capa de lã cinzenta e mora no alto de torres antigas."
            ],
            "O Saci é figura clássica do imaginário popular, associado ao redemoinho de vento e a artes travessas."
        ),
        # Q08 (D)
        (
            "Na tradição folclórica amazônica, quem é a Iara?",
            [
                "Uma árvore gigantesca que produz frutos doces durante as noites de lua cheia.",
                "Uma onça-pintada com asas de borboleta que voa sobre as copas da floresta.",
                "Uma serpente voadora com olhos brilhantes que cospe chamas incandescentes.",
                "Uma bela sereia de águas doces que seduz pescadores com seu canto melodioso.",
                "Uma nuvem de fumaça que protege as cachoeiras durante as épocas de estiagem."
            ],
            "A lenda da Iara representa a sereia fluvial dos rios amazônicos, atraindo navegantes ao mundo subaquático."
        ),
        # Q09 (E)
        (
            "Em histórias de aventura com viagens e perigos, o que caracteriza a movimentação e o ritmo das ações?",
            [
                "Longas reflexões teóricas sobre economia monetária sem acontecimentos físicos.",
                "Acontecimentos parados em uma mesma sala de estar onde ninguém conversa.",
                "Descrições de regras de trânsito em avenidas largas de capitais modernas.",
                "Receitas culinárias que ensinam a assar pães artesanais em fornos a lenha.",
                "Ação física dinâmica, desafios inesperados, perigos constantes e ritmo vertiginoso de acontecimentos."
            ],
            "Narrativas de aventura priorizam peripécias, suspense, superação de obstáculos arriscados e dinamismo."
        ),
        # Q10 (A)
        (
            "Quais são os cinco elementos fundamentais da narrativa resumidos pelo mnemônico PENTE?",
            [
                "Personagem, Enredo, Narrador, Tempo e Espaço.",
                "Poesia, Estrofe, Notícia, Título e Ensaio.",
                "Parágrafo, Exemplo, Nota, Tópico e Epígrafe.",
                "Pronome, Enunciado, Número, Texto e Exposição.",
                "Pergunta, Explicação, Norma, Tema e E-book."
            ],
            "Os componentes canônicos estruturantes do gênero narrativo são Personagem, Enredo, Narrador, Tempo e Espaço."
        ),
        # Q11 (C)
        (
            "Em uma obra ficcional, quem é a personagem designada como protagonista?",
            [
                "O figurante que passa ao fundo da cena sem pronunciar palavras.",
                "O desenhista responsável por pintar as ilustrações da capa do livro.",
                "A figura central sobre a qual o enredo gravita e cuja jornada o leitor acompanha.",
                "O adversário que cria armadilhas para destruir o equilíbrio do mundo.",
                "O crítico literário que publica resenhas avaliando a qualidade do texto."
            ],
            "O protagonista conduz a ação principal e personifica os dilemas centrais desenvolvidos pela narrativa."
        ),
        # Q12 (D)
        (
            "Qual é o papel do antagonista na estrutura clássica de uma história ficcional?",
            [
                "Ajudar o protagonista a encontrar caminhos fáceis sem nenhum perigo.",
                "Contar piadas bem-humoradas no início de todos os capítulos da aventura.",
                "Imprimir os exemplares do livro nas máquinas da gráfica da editora.",
                "Atuar como a força de oposição que cria obstáculos para barrar os objetivos do protagonista.",
                "Cozinhar banquetes para comemorar o aniversário dos heróis da história."
            ],
            "O antagonista encarna o obstáculo fundamental (seja uma criatura, rival, força natural ou dilema moral)."
        ),
        # Q13 (E)
        (
            "Qual é o conceito de enredo na análise dos elementos estruturantes de um texto de ficção?",
            [
                "O nome do autor impresso na capa da edição escolar de colecionador.",
                "O valor financeiro cobrado para alugar o exemplar na biblioteca do bairro.",
                "A quantidade de páginas em branco colocadas no final do volume.",
                "O tipo de papel escolhido para a impressão das figuras coloridas.",
                "O encadeamento causal e cronológico dos acontecimentos que constroem a história."
            ],
            "O enredo é o fio condutor estruturado pelas ações, causas e consequências experimentadas pelas personagens."
        ),
        # Q14 (A)
        (
            "Ao analisar a estrutura de uma história, qual é a função do conflito gerador?",
            [
                "O acontecimento inesperado que quebra o equilíbrio inicial e lança a personagem em uma jornada.",
                "O momento em que todos os problemas são solucionados e os heróis descansam felizes.",
                "A descrição minuciosa do clima ensolarado e pacífico no primeiro parágrafo do livro.",
                "A indicação da editora responsável pela distribuição dos livros nas livrarias.",
                "O índice de capítulos que enumera as páginas de leitura obrigatória."
            ],
            "O conflito gerador rompe a calmaria inicial, impondo à personagem um desafio ou dilema inevitável."
        ),
        # Q15 (B)
        (
            "Em relação ao clímax de uma história, qual afirmação expressa sua função dramática?",
            [
                "É o momento em que a história termina e surgem os agradecimentos finais do autor.",
                "É o ponto de máxima tensão e emoção do enredo, no qual o destino da personagem é decidido.",
                "É a apresentação dos nomes de batismo de todas as personagens coadjuvantes.",
                "É a primeira linha do livro, onde o narrador conta a que horas o sol nasceu na praia.",
                "É uma pausa silenciosa na qual ninguém se movimenta durante dois dias inteiros."
            ],
            "O clímax é o pico dramático e decisivo da narrativa, antecedendo a resolução final."
        ),
        # Q16 (D)
        (
            "Como se conceitua o momento do desenlace final ao término de uma história?",
            [
                "A compra de novos cadernos escolares para anotar resumos das aulas.",
                "A decisão de começar a escrever um novo conto com outros nomes inventados.",
                "A impressão da foto do escritor na folha de rosto da primeira edição.",
                "A resolução final do conflito gerador, instaurando um novo equilíbrio na vida das personagens.",
                "O nascimento de tempestades que duram para sempre sem que ninguém consiga escapar."
            ],
            "O desfecho conclui o percurso dramático, mostrando o resultado da jornada e a nova ordem estabelecida."
        ),
        # Q17 (E)
        (
            "O que caracteriza o foco narrativo em primeira pessoa (narrador-personagem)?",
            [
                "O narrador não participa da história e sabe o que acontecerá daqui a cem anos.",
                "A narrativa é construída apenas com verbos conjugados na voz passiva sintética.",
                "O texto não utiliza nenhum pronome pessoal em toda a extensão dos parágrafos.",
                "A história é contada por um ser invisível que atravessa paredes e conhece sonhos secretos.",
                "A voz que conta a história participa dos acontecimentos como protagonista ou testemunha com verbos em primeira pessoa."
            ],
            "No foco em 1ª pessoa, o narrador vivencia os fatos por dentro, empregando 'eu' ou 'nós'."
        ),
        # Q18 (A)
        (
            "Qual é a característica distintiva do narrador-onisciente em terceira pessoa?",
            [
                "Ele conhece o passado, o futuro e os pensamentos e sentimentos mais secretos de todas as personagens.",
                "Ele é um marinheiro novato que viaja no porão do navio sem saber o rumo das águas.",
                "Ele limita-se a relatar apenas o que seus próprios olhos conseguem enxergar na escuridão.",
                "Ele erra constantemente o nome das cidades visitadas pelos heróis ao longo da rota.",
                "Ele não sabe explicar por que as personagens tomaram decisões difíceis na viagem."
            ],
            "O narrador onisciente goza de visão totalizante: sonda a interioridade psicológica e o destino das personagens."
        ),
        # Q19 (B)
        (
            "Como funciona o tempo cronológico físico medido por relógios no enredo de um livro?",
            [
                "O tempo dos sonhos mágicos onde o relógio anda para trás sem parar.",
                "O tempo linear e objetivo da física, medido por horas, dias, meses e anos sequenciais.",
                "A lembrança de infância que surge na mente de um idoso durante uma conversa.",
                "O tempo que demora para o leitor terminar de ler o terceiro capítulo do livro.",
                "Uma fórmula matemática que calcula a temperatura da água do mar em dias quentes."
            ],
            "O tempo cronológico segue a flecha temporal física observável (horas, calendário e sucessão de dias)."
        ),
        # Q20 (C)
        (
            "Como se define o espaço físico onde se desenrola a trama ficcional?",
            [
                "O número de linhas de texto que cabem em cada página impressa do livro.",
                "A distância em centímetros entre a capa frontal e a lombada do volume escolar.",
                "O cenário material e geográfico (castelo, ilha, floresta, caverna) por onde as personagens se movem.",
                "O preço em dinheiro cobrado pelos correios para enviar o livro a outro estado.",
                "A quantidade de palavras desconhecidas que o leitor precisa procurar no dicionário."
            ],
            "O espaço físico compreende a geografia, a arquitetura e os ambientes materiais que acolhem a ação narrativa."
        )
    ]

    q_data_inter = [
        # Q21 (D)
        (
            "Qual é a diferença psicológica entre uma personagem plana e uma personagem esférica (ou redonda)?",
            [
                "A personagem plana é magra e alta, enquanto a personagem esférica tem formato redondo.",
                "A personagem plana viaja em trens e a personagem esférica prefere viajar em navios a vapor.",
                "A personagem esférica não pode participar de diálogos com outros membros da história.",
                "A plana tem traço marcante e previsível; a esférica é complexa, mutável e repleta de contradições.",
                "Nenhuma das duas personagens pode ser utilizada em contos de mistério ou ficção científica."
            ],
            "Personagens redondas apresentam densidade psicológica, hesitações e transformações ao longo da trama."
        ),
        # Q22 (E)
        (
            "De que maneira a passagem subjetiva das horas é retratada na mente das personagens pelo tempo psicológico?",
            [
                "O funcionamento exato de um cronômetro de precisão utilizado em corridas esportivas.",
                "A rotação da Terra ao redor do Sol durante os trezentos e sessenta e cinco dias do ano.",
                "A sucessão das quatro estações climáticas identificada pelo florescimento das árvores.",
                "O calendário oficial divulgado pela prefeitura para recolhimento de taxas municipais.",
                "A percepção subjetiva e interior do tempo, que parece correr rápido ou se arrastar conforme as emoções."
            ],
            "O tempo psicológico traduz o ritmo interno das emoções (angústia, ansiedade, saudade e lembrança)."
        ),
        # Q23 (A)
        (
            "Como a analepse (conhecida popularmente como flashback) opera em um conto de aventura?",
            [
                "Interrompendo o fluxo presente da narrativa para revisitar uma lembrança ou evento do passado.",
                "Adiantando o que acontecerá daqui a vinte anos com os netos do herói da história.",
                "Apagando as três últimas linhas do parágrafo anterior para surpreender os leitores.",
                "Fazendo com que as personagens se esqueçam de seus próprios nomes após um naufrágio.",
                "Obrigando o leitor a reler o livro de trás para frente para entender o mistério da ilha."
            ],
            "A analepse faz um recuo retrospectivo, iluminando razões e eventos anteriores ao presente narrativo."
        ),
        # Q24 (B)
        (
            "De que forma o espaço físico hostil (selva inexplorada, tempestade no mar) atua na narrativa de aventura?",
            [
                "Servindo apenas como uma pintura decorativa sem qualquer relação com a trama dos heróis.",
                "Intensificando os perigos enfrentados pelo protagonista, testando seus limites de coragem e astúcia.",
                "Garantindo que todos os conflitos sejam resolvidos em menos de dez minutos de caminhada.",
                "Eliminando a necessidade de personagens coadjuvantes na resolução dos mistérios.",
                "Impedindo que o autor precise descrever os sentimentos e as roupas dos marinheiros."
            ],
            "O ambiente inóspito age como força catalisadora de desafios, elevando o suspense e a tensão do enredo."
        ),
        # Q25 (C)
        (
            "De acordo com Joseph Campbell em 'A Jornada do Herói', o que representa o Chamado à Aventura?",
            [
                "A entrega de uma medalha de honra ao mérito pelo prefeito no encerramento da jornada.",
                "A compra de mantimentos e ferramentas em lojas comerciais do centro da cidade.",
                "O acontecimento ou mensagem que convida o protagonista a sair de sua rotina comum rumo ao desconhecido.",
                "O retorno do guerreiro vitorioso para sua aldeia natal após anos de ausência.",
                "A realização de festas dançantes para celebrar a chegada do verão nas montanhas."
            ],
            "O chamado rompe a inércia do mundo comum, desafiando o protagonista a cruzar o limiar da aventura."
        ),
        # Q26 (D)
        (
            "Na estrutura da Jornada do Herói, o que é a Provação Suprema (ou Clímax da Jornada)?",
            [
                "A realização de exames médicos de rotina antes de viajar em navios de passageiros.",
                "Uma conversa bem-humorada com vizinhos de infância sobre receitas de biscoitos caseiros.",
                "A escolha da cor das velas que serão içadas no mastro principal da embarcação.",
                "O confronto mais arriscado e perigoso com o maior inimigo ou dilema, onde o herói encara seus maiores temores.",
                "O momento em que os soldados decidem acampar sob as árvores e dormir durante três noites."
            ],
            "Na provação suprema, o herói beira a derrota e renasce moralmente transformado para vencer o desafio capital."
        ),
        # Q27 (E)
        (
            "Qual é o verdadeiro tesouro conquistado pelo protagonista ao final de sua jornada com o elixir?",
            [
                "Um baú de moedas de prata que ele esconde em um buraco secreto na praia.",
                "Uma espada de ferro pesada que ele utiliza para amedrontar os camponeses da aldeia.",
                "Um navio veloz com três mastros de pinho que ele vende por um preço muito alto.",
                "Uma coroa de pedras preciosas que ele exibe com vaidade nas ruas da cidade.",
                "Sua evolução ética, maturidade e sabedoria adquiridas, capacitando-o a renovar sua comunidade."
            ],
            "O retorno com o elixir simboliza a colheita do crescimento moral, da autoconsciência e da generosidade cívica."
        ),
        # Q28 (A)
        (
            "No mito clássico de Dédalo e Ícaro, qual conselho de sabedoria prudente o pai forneceu ao jovem?",
            [
                "Voar sempre pelo caminho do meio, evitando a umidade do mar e o calor do Sol que derreteria a cera.",
                "Subir o mais alto possível para tocar as estrelas e provar sua superioridade sobre os deuses.",
                "Mergulhar nas ondas profundas para recolher carapaças de tartarugas marinhas marinadas.",
                "Pousar no navio dos piratas para pedir água fresca e bússolas de navegação seguras.",
                "Voar de olhos vendados para testar a sensibilidade do vento nas penas das asas artificiais."
            ],
            "A prudência do caminho do meio adverte contra os excessos (nem a covardia da inércia, nem a audácia tola da arrogância)."
        ),
        # Q29 (B)
        (
            "O que simboliza o mito de Prometeu, o titã que roubou o fogo divino para presentear a humanidade?",
            [
                "A necessidade de queimar florestas nativas para construir cidades de tijolos vermelhos.",
                "A conquista do conhecimento racional, da técnica e da independência humana diante das forças cósmicas.",
                "A descoberta de receitas de doces que precisam de fornos quentes para serem assados.",
                "O castigo merecido de quem compartilha ferramentas úteis com parentes e amigos da vizinhança.",
                "A proibição absoluta de que os mortais observem as estrelas e o movimento das constelações."
            ],
            "Prometeu personifica a emancipação humana pela luz da razão, da ciência e da invenção técnica libertadora."
        ),
        # Q30 (C)
        (
            "Em narrativas clássicas de aventura, qual é o papel desempenhado pela figura do mentor?",
            [
                "Vender mapas falsificados para desorientar a rota das caravelas em mar aberto.",
                "Prender os heróis em masmorras escuras para impedir que descubram a verdade.",
                "Aconselhar, treinar e fornecer sabedoria e instrumentos ao herói antes do desafio maior.",
                "Competir com o protagonista para ver quem consegue nadar mais rápido nos rios.",
                "Escrever notícias nos jornais zombando dos erros cometidos pela tripulação jovem."
            ],
            "O mentor transmite o saber ancestral, inspira coragem e orienta o discípulo para o confronto inevitável."
        ),
        # Q31 (D)
        (
            "Por que os estudantes de literatura devem distinguir com rigor o autor do narrador de um texto?",
            [
                "Porque o autor sempre mente sobre a sua idade de nascimento nas capas dos livros.",
                "Porque o narrador precisa pagar impostos municipais enquanto o autor vive em alto-mar.",
                "Porque autores são figuras imaginárias que só existem na cabeça de quem lê histórias infantis.",
                "Porque o autor é a pessoa física real que redigiu a obra, enquanto o narrador é a voz ficcional inventada dentro dela.",
                "Porque ambos precisam usar o mesmo documento de identificação civil ao assinar contratos."
            ],
            "O autor pertence à esfera histórica e biográfica real; o narrador é construto de linguagem ficcional."
        ),
        # Q32 (E)
        (
            "Como o espaço psicológico (névoa espessa, ruídos soturnos, escuridão) contribui para o suspense da trama?",
            [
                "Faz com que as personagens sintam sono e decidam dormir por quarenta horas consecutivas.",
                "Demonstra que o ilustrador gastou poucas tintas coloridas na impressão do gibi escolar.",
                "Impede que os leitores consigam ler as frases impressas nas páginas dos capítulos.",
                "Obriga os personagens a comprarem lanternas elétricas modernas em armazéns de ferramentas.",
                "Espelha o medo, a dúvida e a incerteza dos viajantes, intensificando a imersão sensorial do leitor."
            ],
            "A atmosfera exterior opressiva projeta os estados de angústia interior, ampliando o efeito de suspense estético."
        ),
        # Q33 (A)
        (
            "Como as pegadas invertidas do Curupira enganam os caçadores na mata segundo o folclore?",
            [
                "Indicam que ele está caminhando para a frente quando, na verdade, segue na direção oposta.",
                "Marcam caminhos iluminados com pó de ouro para atrair as pessoas até cabanas de madeira.",
                "Fazem com que os caçadores encontrem animais mansos prontos para serem domesticados.",
                "Apagam automaticamente todos os rios e cachoeiras desenhados nos mapas da região.",
                "Criam estradas asfaltadas no meio da vegetação nativa para passagem de caminhões."
            ],
            "As pegadas viradas para trás confundem o rastro dos passos, induzindo o predador a caminhar na direção errada."
        ),
        # Q34 (B)
        (
            "Considere o fragmento: 'Subi no mastro com o coração aos pulos. O nevoeiro cobria o oceano e vi uma silhueta negra surgir nas ondas'. Qual é o foco narrativo?",
            [
                "Foco em terceira pessoa onisciente que conhece os sonhos da tripulação inimiga.",
                "Foco em primeira pessoa (narrador-personagem), que relata sua vivência e seus sentimentos diretos.",
                "Foco em terceira pessoa observador, que não sente emoções e só registra fatos externos.",
                "Foco poético em versos rimados sem presença de sujeito gramatical definido.",
                "Foco jornalístico que traz estatísticas de acidentes marítimos no litoral do estado."
            ],
            "Os verbos 'Subi' e 'vi' associados à interioridade emocional ('coração aos pulos') marcam a 1ª pessoa vivencial."
        ),
        # Q35 (C)
        (
            "Qual é o impacto do suspense no desenrolar dos desafios enfrentados pelos heróis em viagens perigosas?",
            [
                "Fazendo com que o leitor feche o livro e desista de descobrir o desfecho da jornada.",
                "Revelando todas as respostas dos enigmas logo nas primeiras cinco linhas do prólogo.",
                "Criando expectativa e incerteza sobre o que acontecerá, mantendo a atenção e o engajamento na leitura.",
                "Eliminando a necessidade de conflitos entre os tripulantes do navio de aventureiros.",
                "Proibindo o uso de pontuação como pontos de exclamação e reticências de mistério."
            ],
            "O suspense modula o ritmo da informação, postergando o alívio e aguçando a curiosidade investigativa."
        ),
        # Q36 (D)
        (
            "Qual é a importância histórica e cultural dos griôs e contadores orais nas comunidades tradicionais?",
            [
                "Fabricar tecidos finos e vender roupas bordadas em centros comerciais das metrópoles.",
                "Construir pontes de pedra sobre rios largos para passagem de carruagens antigas.",
                "Desenhar tabelas financeiras para calcular o rendimento de aplicações em bancos.",
                "Preservar oralmente a ancestralidade, os saberes éticos e a memória coletiva de geração em geração.",
                "Organizar exclusivamente torneios esportivos de corrida a cavalo para jovens nobres."
            ],
            "Os griôs são guardiões da biblioteca viva dos povos africanos, mantendo coesa a memória e a identidade ancestral."
        ),
        # Q37 (E)
        (
            "Em relação à caracterização psicológica, o que evidencia que um herói é uma personagem esférica?",
            [
                "Ele nunca comete erros de cálculo e consegue voar sem utilizar asas nem aparelhos.",
                "Ele veste sempre a mesma capa vermelha de veludo em todas as ocasiões festivas.",
                "Ele possui força física mágica capaz de erguer montanhas inteiras com um único dedo.",
                "Ele só fala em versos decassílabos rimados para impressionar os sábios da corte.",
                "Ele vivencia conflitos morais internos, sente medo diante do perigo, mas escolhe agir com perseverança."
            ],
            "A esfericidade brota da vulnerabilidade humana autêntica: a coragem não é a ausência de temor, mas sua superação consciente."
        ),
        # Q38 (A)
        (
            "Qual é a finalidade das pistas falsas deliberadamente inseridas pelo narrador em uma trama de aventura?",
            [
                "Desviar as suspeitas do leitor e criar reviravoltas surpreendentes que enriquecem o desenrolar da trama.",
                "Fazer com que a gráfica tenha problemas de encadernação nas folhas centrais do livro.",
                "Obrigar os professores de língua portuguesa a anularem todas as questões da prova escolar.",
                "Demonstrar que o escritor não tinha planejamento sobre o rumo que a história tomaria.",
                "Fazer com que o herói desista da busca e volte para casa sem encontrar nenhum tesouro."
            ],
            "As falsas pistas instigam a dedução do leitor, conferindo prazer estético ao desvendar o desfecho inesperado."
        ),
        # Q39 (B)
        (
            "Por que as lendas ribeirinhas amazônicas desempenham papel central na conservação ambiental?",
            [
                "Porque ensinam receitas de peixes assados que agradam aos turistas de outras regiões.",
                "Porque personificam a proteção das águas e das matas em seres que punem quem destrói a natureza sem respeito.",
                "Porque cobram multas financeiras em dinheiro de pescadores profissionais nos finais de semana.",
                "Porque orientam os moradores a desmatarem as margens dos rios para plantar soja e milho.",
                "Porque incentivam o uso de redes predatórias de malha fina para capturar peixes jovens."
            ],
            "Mitos e lendas ancestrais funcionam como códigos morais e ecológicos de equilíbrio e reverência à biosfera."
        ),
        # Q40 (C)
        (
            "O que caracteriza um desfecho aberto ao encerramento de uma narrativa contemporânea de aventura?",
            [
                "A revelação detalhada e definitiva de onde cada personagem viverá até a velhice.",
                "O casamento formal dos protagonistas com celebrações em praça pública da cidade.",
                "Uma resolução que deixa lacunas e perguntas reflexivas no ar, convidando o leitor a imaginar a continuidade.",
                "A interrupção do texto na metade da página em razão de falta de tinta na impressora.",
                "A devolução de todos os livros comprados para o depósito central da editora escolar."
            ],
            "O desfecho aberto instiga a cocriação imaginativa do leitor, sugerindo que a jornada existencial nunca finda inteiramente."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "No mito grego, Prometeu roubou o fogo dos deuses para dá-lo à humanidade e foi acorrentado ao monte Cáucaso por ordem de Zeus. Analisando a dinâmica do enredo, qual elemento corresponde ao conflito gerador e à punição extrema?",
            [
                "O conflito inicial é o voo de Prometeu e a punição é a perda de sua riqueza monetária na Grécia.",
                "O conflito é o casamento de Zeus e a punição é o envio de cartas secretas pelo correio dos céus.",
                "O conflito é uma disputa de corrida atlética e a punição é a expulsão temporária das arenas olímpicas.",
                "O conflito gerador é a entrega do fogo sagrado aos mortais e o ápice trágico é a ave que devorava seu fígado regenerado todos os dias.",
                "O conflito é a chuva constante sobre a montanha e a punição é o naufrágio de um navio pesqueiro."
            ],
            "Alternativa (D).",
            "Identificar a causa motriz da transgressão mítica: a doação do fogo/razão aos humanos rompe a hegemonia divina de Zeus.",
            "Constatar que a punição com a águia no cume do Cáucaso constitui o clímax punitivo de sofrimento perpétuo e heroico."
        ),
        # Q42 (E)
        (
            "No mito de Dédalo e Ícaro, o jovem encantou-se com a sensação de poder do voo, desobedeceu ao pai e aproximou-se demais do Sol. Que lição ética e estrutural sobre a jornada emerge desse desfecho trágico?",
            [
                "Que a cera de abelha nunca deve ser utilizada na confecção de artesanatos nas oficinas de arte.",
                "Que os pais nunca devem construir brinquedos voadores para presentear os filhos nos aniversários.",
                "Que gaivotas marinhas são animais perigosos que atacam viajantes voadores nos ares da Grécia.",
                "Que o mar de Creta é muito raso para receber pessoas que caem de altitudes elevadas nas praias.",
                "Que a desmedida e a quebra da cautela sábia geram a ruína, transformando a ousadia arrogante em catástrofe fatal."
            ],
            "Alternativa (E).",
            "Decodificar o conceito mítico da húbris (arrogância desmedida) frente à advertência prudente do pai e mentor.",
            "Reconhecer que o derretimento das asas e a queda nas águas sintetizam o limite intransponível das ilusões de onipotência."
        ),
        # Q43 (A)
        (
            "Considere o trecho de um conto de aventura:\n'Doze dias se passaram no relógio de bolso, mas para mim pareceram séculos intermináveis. Naquela fresta úmida da caverna, revivi cada palavra dita por minha avó no cais.'\nQuais dimensões temporais e de foco coexistem?",
            [
                "Foco em primeira pessoa combinando tempo cronológico (doze dias) e dilatação do tempo psicológico com analepse emotiva.",
                "Foco em terceira pessoa onisciente que relata exclusivamente a rotação física dos planetas do cosmos.",
                "Tempo estritamente cronológico sem qualquer menção a estados interiores ou lembranças de parentes.",
                "Foco em terceira pessoa observador com tempo psicológico rápido que faz os dias passarem em segundos.",
                "Poesia em versos livres que descreve o funcionamento de relógios de ouro fabricados na Suíça."
            ],
            "Alternativa (A).",
            "Identificar a marca da 1ª pessoa ('para mim', 'minha avó') e o registro duplo temporal (12 dias objetivos vs séculos psicológicos).",
            "Constatar a presença da analepse afetiva que resgata a memória da avó para suportar a solidão na caverna."
        ),
        # Q44 (B)
        (
            "Em um romance juvenil de aventura, a protagonista Helena vive em uma aldeia pacata, encontra um medalhão com inscrições misteriosas, recusa a missão por medo, mas decide partir após sua casa ser cercada por sombras. Que etapas da Jornada de Campbell ocorreram?",
            [
                "A provação suprema no labirinto, a morte do antagonista e o retorno imediato com o elixir dourado.",
                "Mundo comum, Chamado à aventura (medalhão), Recusa inicial do chamado pelo medo e Travessia do limiar forçada.",
                "Festa de formatura escolar, casamento com o príncipe das fadas e descanso à beira da piscina.",
                "Conversa amigável com os vizinhos, leitura de enciclopédias e decisão de nunca mais sair do quarto.",
                "Viagem espacial em foguetes velozes sem qualquer obstáculo pelo caminho interestelar da galáxia."
            ],
            "Alternativa (B).",
            "Mapear a sequência canônica inicial do monomito campbelliano no percurso ficcional da personagem.",
            "Reconhecer a transição dialética: mundo comum $\rightarrow$ chamado perturbador $\rightarrow$ hesitação/medo $\rightarrow$ rompimento e partida definitiva."
        ),
        # Q45 (C)
        (
            "Analise dois trechos sobre a mesma cena de batalha em um desfiladeiro:\nTrecho 1: 'O cavaleiro ergueu o escudo de prata e aparou a lança do guerreiro mascarado.'\nTrecho 2: 'O cavaleiro ergueu o escudo, ocultando o terror secreto que lhe paralisava a alma, sem saber que o adversário planejava render-se.'\nQual diferença analítica se destaca?",
            [
                "Ambos os narradores participam da luta como soldados de infantaria da linha de frente.",
                "O Trecho 1 foi escrito por um poeta moderno e o Trecho 2 por um desenhista de mapas de relevo.",
                "O Trecho 1 adota narrador-observador (registra ações externas); o Trecho 2 adota narrador-onisciente (sonda mentes de ambos).",
                "Nenhum dos dois fragmentos apresenta elementos narrativos típicos do campo de aventuras.",
                "O Trecho 2 é um texto normativo que dita regras para o uso de escudos em tempos de guerra."
            ],
            "Alternativa (C).",
            "Confrontar a amplitude perceptual das vozes: o Trecho 1 foca a exterioridade objetiva dos gestos físicos.",
            "Verificar que o Trecho 2 penetra na intimidade afetiva simultânea de dois polos da ação ('terror secreto' e plano de rendição)."
        ),
        # Q46 (D)
        (
            "No mito indígena d'A Criação da Noite, a terra sofria com um dia luminoso perpétuo até que a filha da Cobra Grande exigiu que seus criados buscassem a noite. Qual é o papel cosmogônico dessa narrativa para a cosmovisão tupi?",
            [
                "Comprovar que as cobras venenosas são animais perigosos que devem ser caçados pelos guerreiros.",
                "Ensinar que as pessoas devem trabalhar sem parar durante as vinte e quatro horas do dia solar.",
                "Explicar a origem dos nomes dos rios e das estrelas cadentes que caem nos campos abertos.",
                "Explicar como o equilíbrio vital do descanso biológico e o ciclo de sono foram estabelecidos na ordem do mundo.",
                "Demonstrar que o fogo dos fornos de cerâmica queima com mais facilidade na escuridão profunda."
            ],
            "Alternativa (D).",
            "Compreender a natureza explicativa e ordenadora dos mitos cosmogônicos indígenas em relação ao ciclo circadiano e à ecologia vital.",
            "Reconhecer que a libertação da noite harmoniza o cosmos, tornando viável a reprodução e o descanso dos seres vivos."
        ),
        # Q47 (E)
        (
            "Em um conto de aventura na Antártida, o explorador Lucas, após demonstrar coragem extrema contra tempestades, confessa em seu diário que chorou de solidão e quase desistiu ao lembrar-se do filho doente. Como a teoria literária classifica essa construção de personagem?",
            [
                "Uma personagem plana e sem profundidade, porque chorar é um sinal de fraqueza caricata.",
                "Um antagonista perverso que deseja a derrota de toda a equipe de cientistas da expedição.",
                "Um figurante irrelevante que não exerce nenhuma influência no desenvolvimento do enredo.",
                "Uma aberração textual que fere as convenções de contos clássicos de viagens marítimas polares.",
                "Uma personagem esférica rica em complexidade, cuja bravura exterior coexiste com vulnerabilidade afetiva genuína."
            ],
            "Alternativa (E).",
            "Analisar o estofo psicológico do protagonista: a recusa do maniqueísmo raso do 'herói invulnerável'.",
            "Constatar que a dualidade entre heroísmo físico e sensibilidade paternal humaniza a obra e gera identificação empática profunda."
        ),
        # Q48 (A)
        (
            "Em uma travessia marítima tempestuosa, o relógio de parede do navio marca que o tufão durou apenas vinte minutos, mas os marinheiros relatam que sentiram como se estivessem à deriva por dias. Qual relação conceitual explica esse fenômeno literário?",
            [
                "A discrepância dramática entre a brevidade do tempo cronológico objetivo e a dilatação agoniante do tempo psicológico do perigo.",
                "Um erro grave do fabricante do relógio da cabine que esqueceu de dar corda nas engrenagens mecânicas.",
                "A prova definitiva de que tempestades marítimas só acontecem na imaginação de pessoas cansadas.",
                "A tentativa deliberada dos marinheiros de mentirem para receberem pagamentos salariais extras da empresa.",
                "A substituição de leis físicas de navegação por regras de jogos eletrônicos de computador moderno."
            ],
            "Alternativa (A).",
            "Articular as categorias temporais na estética literária: a régua objetiva do cronômetro vs a experiência vivida da consciência.",
            "Perceber que o terror iminente da morte dilata a percepção sensorial, fazendo minutos parecerem eras."
        ),
        # Q49 (B)
        (
            "Ao descrever uma floresta equatorial, o narrador de aventura alterna detalhes da vegetação densa (cipós, lamaçal, espinhos) com a descrição da miséria dos seringueiros explorados por coronéis. Quais categorias espaciais atuam de forma articulada?",
            [
                "Apenas o espaço imaginário dos contos de fadas onde fadas mágicas voam sobre os pântanos.",
                "A conjunção orgânica entre o espaço físico geográfico hostil e o espaço social de opressão e trabalho histórico.",
                "O espaço cibernético dos computadores digitais que simulam jogos de estratégia espacial.",
                "O espaço astronômico sideral onde cometas viajam sem contato com a atmosfera da Terra.",
                "A ausência completa de espaço, pois livros de literatura não dependem de cenários físicos."
            ],
            "Alternativa (B).",
            "Distinguir a materialidade biogeográfica (relevo, flora, clima) da teia de relações sociopolíticas que a habitam.",
            "Reconhecer que a narrativa madura entrelaça desafio ecológico e denúncia social em um mesmo painel vivo."
        ),
        # Q50 (C)
        (
            "No mito grego de Perseu, para derrotar a Medusa (cujo olhar transformava humanos em pedra), o herói utilizou o escudo espelhado de Atena para mirar apenas o reflexo do monstro. Na Jornada do Herói, o que o escudo espelhado representa?",
            [
                "Um peso inútil que quase fez o jovem guerreiro cair nos abismos profundos da caverna.",
                "Uma joia preciosa roubada que ele pretendia vender na praça central de Atenas por moedas.",
                "O artefato mágico e indispensável concedido por um aliado mentor para viabilizar a superação do desafio impossível.",
                "Um brinquedo de metal criado para divertir crianças durante as celebrações de primavera.",
                "Um instrumento musical de percussão que emite sons agudos para afugentar feras da floresta."
            ],
            "Alternativa (C).",
            "Identificar o arquétipo do 'presente sagrado' outorgado pela mentora Atena na jornada iniciática.",
            "Constatar que a superação do perigo mortal requer astúcia mediada pela inteligência reflexiva (o escudo espelhado)."
        ),
        # Q51 (D)
        (
            "Em um conto de aventura na selva, o vilão está prestes a queimar a ponte por onde a caravana passará. De repente, a narrativa recua vinte anos para mostrar que ele foi traído pelo líder da caravana quando era jovem. Que recurso estrutural foi mobilizado e qual seu efeito?",
            [
                "Uma prolepse futurista que não guarda relação com os motivos dos atos das personagens.",
                "Um erro de revisão editorial que colou uma página de outro livro antigo no meio do capítulo.",
                "Um poema lírico que busca tranquilizar os animais silvestres que dormem nas árvores da mata.",
                "Uma analepse (flashback) que revela as causas do rancor do antagonista, dotando-o de densidade psicológica.",
                "Uma notícia de jornal sobre os preços de madeira de lei vendida em serrarias do interior."
            ],
            "Alternativa (D).",
            "Identificar a quebra da linearidade cronológica pelo salto retrospectivo (analepse explicativa).",
            "Perceber que a elucidação do trauma pretérito transforma o vilão maniqueísta em uma figura tragicamente motivada."
        ),
        # Q52 (E)
        (
            "A lenda do Curupira narra que ele só castiga caçadores que matam filhotes desnecessariamente e arrancam mudas novas de árvores, poupando quem caça apenas o sustento familiar. Que dimensão ética e ecológica essa lenda veicula?",
            [
                "Incentiva a destruição de toda a flora nativa para abrir espaço a estradas pavimentadas.",
                "Demonstra que o folclore não possui nenhuma utilidade para a educação de jovens e crianças.",
                "Obriga as pessoas a comprarem carnes enlatadas importadas de supermercados de outros países.",
                "Afirma que os animais silvestres devem ser aprisionados em jaulas de ferro para visitação pública.",
                "Consagra uma ética ecológica ancestral de sustentabilidade, protegendo a reprodução da vida na floresta."
            ],
            "Alternativa (E).",
            "Interpretar o conteúdo ético normativo embutido na tradição oral das lendas florestais brasileiras.",
            "Reconhecer que o mito atua como guardião da sustentabilidade comunitária e do respeito sagrado aos limites da biosfera."
        ),
        # Q53 (A)
        (
            "Em um romance de piratas, após horas de batalha tempestuosa onde o herói duela com o capitão traidor na borda do navio em chamas (ápice do perigo), o inimigo cai no oceano e o navio chega a um porto tranquilo ao nascer do sol. Qual é a sucessão estrutural ocorrida?",
            [
                "Passagem vertiginosa do clímax de máxima tensão dramática para o desfecho pacificador com restabelecimento de um novo equilíbrio.",
                "Início do conflito gerador que desencadeia a primeira viagem marítima dos jovens marinheiros.",
                "Apresentação da situação inicial e descrição pacífica da infância dos piratas nas praias.",
                "Momento em que o herói decide recusar o chamado da aventura para abrir uma padaria no porto.",
                "Permanência em um estado de dúvida eterna sem que o leitor saiba o destino de nenhuma personagem."
            ],
            "Alternativa (A).",
            "Identificar o ponto de inflexão da narrativa clássica: o embate derradeiro marca o ápice dramático (clímax).",
            "Observar a transição imediata para o desenlace (desfecho), consolidando a resolução dos perigos e a bonança."
        ),
        # Q54 (B)
        (
            "Considere a fala do narrador de um diário de naufrágio: 'Não sei o que os outros pensavam ao me verem agarrado à prancha, mas tive a certeza de que meu egoísmo os havia prejudicado'. O que essa passagem revela sobre os limites da primeira pessoa?",
            [
                "Que o narrador possui visão onisciente e sabe o futuro de todos os habitantes da praia.",
                "A parcialidade e a limitação do ponto de vista, desconhecendo a interioridade dos demais e focando sua própria consciência culpada.",
                "A certeza científica de que pranchas de madeira não flutuam sobre as ondas salgadas do mar.",
                "O fato de que o texto foi escrito por três autores diferentes que não concordavam entre si.",
                "A exigência de que narradores em primeira pessoa nunca admitam fraquezas ou defeitos morais."
            ],
            "Alternativa (B).",
            "Analisar a restrição epistêmica constitutiva do foco em 1ª pessoa: a impossibilidade de penetrar na mente alheia.",
            "Reconhecer que a autocrítica moral interior ressalta a autenticidade humana e confessional do relato."
        ),
        # Q55 (C)
        (
            "Em 'Vinte Mil Léguas Submarinas', de Júlio Verne, o Capitão Nemo navega pelas profundezas no submarino Náutilus combatendo navios de guerra de potências coloniais para defender povos oprimidos, mas afunda embarcações sem piedade. Como a crítica analisa Nemo?",
            [
                "Um herói infantil engraçado que faz mágicas marinhas para divertir turistas em aquários.",
                "Um ser mitológico grego que viaja no tempo usando conchas sonoras de praias tropicais.",
                "Uma personagem esférica fascinante e contraditória: genial cientista e justiceiro libertador, marcado por fúria vingativa e luto.",
                "Um robô autômato sem sentimentos que segue ordens matemáticas de uma central de computadores.",
                "Um figurante comum que aparece apenas no último parágrafo do livro para limpar o convés."
            ],
            "Alternativa (C).",
            "Compreender a complexidade arquetípica de Nemo: idealismo libertário aliado à intransigência trágica.",
            "Constatar que sua recusa do mundo da superfície e sua dor pessoal elevam-no a um dos maiores tipos redondos da literatura mundial."
        ),
        # Q56 (D)
        (
            "Nas tradições orais de povos indígenas e africanos, os contos de aventura e mitos são narrados durante ritos comunitários ao redor do fogo. Qual é o valor formativo e sociológico dessa prática para as novas gerações?",
            [
                "Ensinar os jovens a decorarem números de documentos de identidade para concursos futuros.",
                "Cobrar impostos alfandegários sobre as mercadorias vendidas nas feiras da aldeia.",
                "Substituir o trabalho de plantio e colheita nas roças comunitárias durante o ano inteiro.",
                "Transmitir princípios de honra, respeito aos anciãos, pertencimento coletivo e ligação sagrada com a ancestralidade e a terra.",
                "Impedir que as crianças brinquem ou conversem durante o período diurno na comunidade."
            ],
            "Alternativa (D).",
            "Avaliar a pedagogia comunitária da oralidade: a contação coletiva fortalece os vínculos de pertencimento e ética social.",
            "Reconhecer a literatura oral como repositório de matrizes identitárias, cosmovisões ecológicas e respeito aos antepassados."
        ),
        # Q57 (E)
        (
            "Em uma narrativa de ficção científica espacial contemporânea, um jovem piloto parte em uma nave desconhecida, recebe conselhos de um computador sábio antigo, enfrenta piratas estelares em asteroides e destrói uma estação bélica. Que matriz estrutural sustenta essa trama moderna?",
            [
                "As regras de redação de documentos de contratos comerciais bancários de compra e venda.",
                "As diretrizes pedagógicas de provas bimestrais de física nuclear para vestibulares.",
                "Um relatório contábil de gastos com combustível fóssil em usinas termelétricas terrestres.",
                "Um tratado de botânica descritiva sobre plantas medicinais do cerrado brasileiro.",
                "A estrutura atemporal do monomito (Jornada do Herói), reapropriada e ambientada no cosmos tecnológico moderno."
            ],
            "Alternativa (E).",
            "Reconhecer a persistência e a plasticidade dos arquétipos clássicos de Campbell através dos gêneros e épocas.",
            "Constatar que a ficção científica espacial reencena a jornada iniciática arquetípica sob a roupagem futurista."
        ),
        # Q58 (A)
        (
            "Observe o trecho de aventura subterrânea:\n'O gotejar lento da água no chão de pedra era o único som na escuridão fétida. Sentiu um sopro gelado na nuca e congelou os passos: algo rastejava atrás dele.'\nComo os recursos sensoriais e espaciais operam no leitor?",
            [
                "Constroem uma ambientação imersiva tátil e acústica que amplifica a sensação física de vulnerabilidade e pavor iminente.",
                "Demonstram que o personagem principal precisa de tratamento médico para audição em hospitais da capital.",
                "Explicam cientificamente o ciclo hídrico da evaporação e da condensação das chuvas nas cavernas.",
                "Proíbem que o leitor continue a leitura caso não tenha completado dezoito anos de idade.",
                "Fazem com que a história perca o ritmo e se transforme em um tratado de geologia mineral."
            ],
            "Alternativa (A).",
            "Analisar o emprego expressivo de dados sensoriais (acústica do gotejar, tato do sopro gelado e escuridão).",
            "Verificar que a corporeidade da cena ancora o leitor na experiência física de claustrofobia e perigo latente."
        ),
        # Q59 (B)
        (
            "Ao retornar à sua aldeia após derrotar o dragão que secava as nascentes, a jovem guerreira recusa a coroa de ouro oferecida pelos nobres e passa a ensinar os aldeões a plantarem árvores nas margens dos rios. Como esse desfecho ressignifica a vitória do herói?",
            [
                "Mostra que a personagem não sabia o valor financeiro do ouro em mercados comerciais.",
                "Sublima o heroísmo individual bélico em benefício da cidadania comunitária, da sustentabilidade e da sabedoria ecológica coletiva.",
                "Comprova que guerreiros nunca devem vencer batalhas contra monstros em narrativas fantásticas.",
                "Indica que a história não foi terminada pelo escritor e precisa de novos capítulos explicativos.",
                "Faz com que os aldeões fiquem descontentes e decidam expulsar a jovem guerreira da região."
            ],
            "Alternativa (B).",
            "Interpretar a culminância da jornada: a superação da vaidade pessoal em prol do altruísmo generoso (retorno com o elixir social).",
            "Constatar que a verdadeira maturidade heróica não busca o domínio do poder sobre os outros, mas a regeneração do bem comum."
        ),
        # Q60 (C)
        (
            "Em seu célebre ensaio 'O Direito à Literatura', Antonio Candido afirma que a narrativa ficcional tem poder humanizador indelével. Como o aprendizado de mitos, lendas e narrativas de aventura no 6º ano concretiza essa visão?",
            [
                "Obrigando os alunos a decorarem datas históricas de nascimento de escritores de séculos passados.",
                "Preparando os estudantes exclusivamente para responderem a formulários de concursos públicos burocráticos.",
                "Expandindo a imaginação ética, a empatia pelo sofrimento alheio e a capacidade crítica de sonhar com mundos mais justos e solidários.",
                "Substituindo a necessidade de estudar os conteúdos de gramática, pontuação e ortografia em sala de aula.",
                "Ensinando os jovens a viverem isolados do mundo real sem se importarem com os problemas de sua comunidade."
            ],
            "Alternativa (C).",
            "Sintetizar a função ético-humanizadora da literatura defendida por Antonio Candido.",
            "Reconhecer que mergulhar em mitos e aventuras desenvolve a sensibilidade cívica, o autoconhecimento e a solidariedade universal."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_inter, 1):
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF67LP27 | dificuldade: {dif} | objeto: mitos-lendas-narrativas-aventura -->\n"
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

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- CAMPBELL, Joseph. **O Herói de Mil Faces**. São Paulo: Cultrix/Pensamento, 2007.
- CANDIDO, Antonio. **O Direito à Literatura**. In: Vários Escritos. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2011.
- CASCUDO, Luís da Câmara. **Dicionário do Folclore Brasileiro**. 12. ed. São Paulo: Global, 2012.
- GANCHO, Cândida Vilares. **Como Analisar Narrativas**. 7. ed. São Paulo: Ática, 2006.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

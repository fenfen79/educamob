# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 16 de Língua Portuguesa - 6º Ano:
Objeto: Discurso Publicitário e Propaganda: Recursos Semióticos, Estratégias de Persuasão, Relação Texto-Imagem e Consumo Consciente
Habilidades: EF67LP08, EF67LP13
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-16-textos-publicitarios-propaganda-persuasao/ebooks/ef67lp08-ef67lp13-publicidade-propaganda-exercicios.md"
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
unidade_temática: "Campo Jornalístico-Midiático e Publicidade"
objeto_de_conhecimento: "Discurso Publicitário e Propaganda: Recursos Semióticos, Estratégias de Persuasão, Relação Texto-Imagem e Consumo Consciente"
habilidades: "EF67LP08, EF67LP13"
ebook_fonte: "ef67lp08-ef67lp13-publicidade-propaganda.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Discurso Publicitário e Propaganda

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Qual é o objetivo comunicativo principal da publicidade comercial?",
            [
                "Estimular a compra de produtos, a contratação de serviços ou a valorização de uma marca no mercado.",
                "Ensinar os cidadãos a plantar árvores frutíferas em praças públicas municipais.",
                "Narrar a história de heróis da mitologia grega em versos decassílabos clássicos.",
                "Divulgar os relatórios oficiais de despesas orçamentárias de prefeituras.",
                "Publicar receitas culinárias tradicionais da culinária colonial brasileira."
            ],
            "A publicidade comercial atua no campo mercadológico com a finalidade de impulsionar o consumo e o lucro."
        ),
        # Q02 (B)
        (
            "Como se diferencia a propaganda social da publicidade comercial tradicional?",
            [
                "A propaganda social vende automóveis caros e a publicidade promove livros escolares.",
                "A propaganda social difunde ideias, condutas éticas e causas públicas sem intuito de lucro financeiro.",
                "A publicidade comercial nunca pode utilizar imagens ou cores nas páginas de revistas.",
                "A propaganda social só pode ser transmitida por meio de aparelhos de rádio antigos.",
                "A publicidade comercial é proibida por lei em qualquer cidade do território brasileiro."
            ],
            "A propaganda foca na propagação de ideias e mobilização cívica (vacinação, trânsito, meio ambiente), sem fim lucrativo."
        ),
        # Q03 (C)
        (
            "Identifique o exemplo que corresponde a uma autêntica campanha de propaganda social:",
            [
                "Anúncio de lançamento de uma nova marca de tênis para corrida.",
                "Propaganda de um sanduíche triplo de carne bovina em uma lanchonete.",
                "Campanha do Ministério da Saúde convocando famílias para a vacinação infantil.",
                "Oferta promocional de televisores de tela plana em uma loja de shopping.",
                "Divulgação de um aplicativo pago de transporte de passageiros em celulares."
            ],
            "A vacinação é uma campanha de utilidade pública voltada para a saúde coletiva e o bem comum."
        ),
        # Q04 (D)
        (
            "O que é o slogan na estrutura de uma peça publicitária?",
            [
                "O número de registro comercial da empresa impresso em letras microscópicas.",
                "O endereço da fábrica onde os objetos de plástico são montados.",
                "A lista de ingredientes químicos utilizados na fabricação de tintas.",
                "A frase-síntese curta, musical e marcante que identifica a marca ou a campanha na memória do público.",
                "O parágrafo longo que explica o histórico financeiro da corporação."
            ],
            "O slogan é a frase de efeito concisa e rítmica que condensa a identidade da marca ou da causa."
        ),
        # Q05 (E)
        (
            "Qual modo verbal é predominante nos anúncios publicitários para convocar o leitor à ação?",
            [
                "Pretérito mais-que-perfeito do modo indicativo.",
                "Futuro do pretérito expressando dúvidas e incertezas.",
                "Infinitivo pessoal flexionado com preposição de.",
                "Pretérito imperfeito do subjuntivo com desinência -sse.",
                "Modo imperativo (ex.: 'Conheça', 'Descubra', 'Participe', 'Experimente')."
            ],
            "O modo imperativo comanda a função conativa (apelativa), convidando ou persuadindo o interlocutor a agir."
        ),
        # Q06 (B)
        (
            "O que é o logotipo (ou logomarca) em um anúncio visual?",
            [
                "A assinatura do fotógrafo escrita com caneta esferográfica azul.",
                "O símbolo gráfico ou desenho padronizado que representa a identidade visual da empresa ou entidade.",
                "A mensagem secreta em código Morse colocada nas bordas da página.",
                "O comprovante de pagamento de impostos da agência de publicidade.",
                "O título da reportagem que fica ao lado da página de classificados."
            ],
            "O logotipo é a marca visual que permite ao consumidor identificar instantaneamente a instituição anunciante."
        ),
        # Q07 (C)
        (
            "Em publicidade, o que significa a sigla CTA (Call to Action ou Chamada para Ação)?",
            [
                "Um aviso para desligar o computador imediatamente por falta de energia.",
                "Uma proibição legal que impede crianças de assistirem a comerciais na televisão.",
                "A instrução direta que orienta o leitor sobre o passo prático a ser realizado a seguir.",
                "O nome do software utilizado pelos designers gráficos para tratar imagens digitais.",
                "O selo de garantia concedido a produtos importados da Europa."
            ],
            "A CTA (ex.: 'Clique aqui', 'Faça sua doação', 'Visite nossa loja') conclui a persuasão orientando a ação do leitor."
        ),
        # Q08 (D)
        (
            "Qual é a função do título (headline) no topo de um anúncio impresso ou digital?",
            [
                "Explicar todas as leis trabalhistas do país em parágrafos técnicos.",
                "Indicar o número do telefone de emergência da polícia militar.",
                "Listar os nomes dos diretores da agência de comunicação.",
                "Capturar a atenção imediata do leitor com uma pergunta, afirmação forte ou quebra de expectativa.",
                "Encerrar a mensagem pedindo que o leitor guarde a revista na gaveta."
            ],
            "O título em destaque tipográfico serve como gancho inicial para atrair e reter a atenção do receptor."
        ),
        # Q09 (E)
        (
            "Na psicologia das cores aplicada ao design de anúncios, a cor azul é frequentemente associada a:",
            [
                "perigo iminente de explosão e urgência mecânica",
                "calor sufocante e necessidade de beber água com gelo",
                "agressividade desmedida em competições esportivas",
                "sono profundo e desatenção durante a leitura de notícias",
                "confiança, tranquilidade, higiene, serenidade e precisão tecnológica"
            ],
            "O azul desperta estabilidade, sobriedade e segurança, sendo amplamente adotado por bancos e empresas tecnológicas."
        ),
        # Q10 (A)
        (
            "Por que marcas de lanchonetes e alimentos rápidos utilizam frequentemente as cores vermelho e amarelo?",
            [
                "Porque são cores quentes que estimulam visualmente o apetite e transmitem dinamismo e urgência.",
                "Porque essas cores custam mais barato para serem impressas nas embalagens de papelão.",
                "Porque o código de trânsito exige que restaurantes usem cores de semáforos.",
                "Porque são as únicas cores que não desbotam sob a luz solar intensa das praias.",
                "Porque facilitam a leitura de pessoas que esqueceram os óculos de grau em casa."
            ],
            "Estudos semióticos comprovam que o vermelho e o amarelo despertam energia, estimulam a fome e sugerem rapidez."
        ),
        # Q11 (C)
        (
            "O que caracteriza a prática do consumo consciente estimulada pela educação cidadã?",
            [
                "Comprar o modelo mais caro de celular sempre que um novo for lançado no mercado.",
                "Gastar todo o dinheiro da mesada no primeiro dia do mês com doces e salgados.",
                "Refletir criticamente sobre a real necessidade da compra, o impacto ambiental e a durabilidade do produto.",
                "Colecionar dezenas de pares de sapatos iguais que nunca serão utilizados nas ruas.",
                "Acreditar que a felicidade humana depende exclusivamente de comprar objetos novos toda semana."
            ],
            "O consumo consciente equilibra as necessidades individuais com a preservação ecológica e a responsabilidade social."
        ),
        # Q12 (D)
        (
            "Como se define a propaganda enganosa segundo o Código de Defesa do Consumidor (CDC)?",
            [
                "Aquela que usa rimas engraçadas para falar sobre a vida dos animais da floresta.",
                "Aquela veiculada exclusivamente em emissoras de rádio de cidades do interior.",
                "Aquela que anuncia filmes de cinema para maiores de quatorze anos de idade.",
                "Aquela que induz o consumidor em erro sobre a natureza, qualidade, preço ou propriedades do produto.",
                "Aquela que oferece descontos promocionais para pagamentos realizados em dinheiro vivo."
            ],
            "A propaganda enganosa omite ou falseia dados para ludibriar o comprador, sendo infração legalmente punida."
        ),
        # Q13 (E)
        (
            "O que é a propaganda abusiva na legislação de proteção ao consumidor?",
            [
                "Um anúncio com texto curto demais que deixa o leitor curioso.",
                "Uma propaganda de sapatos femininos publicada em revistas de moda de Paris.",
                "Um comercial de televisão que utiliza atores famosos da dramaturgia nacional.",
                "Uma campanha de conscientização sobre o uso racional da água da chuva.",
                "Aquela que incita à violência, explora o medo e a superstição ou desrespeita valores éticos e a infância."
            ],
            "Propaganda abusiva viola a dignidade humana, discrimina, incita à violência ou explora a vulnerabilidade infantil."
        ),
        # Q14 (A)
        (
            "No slogan 'Economize água: o futuro do planeta depende da sua atitude', que função o verbo 'Economize' exerce?",
            [
                "Função conativa (ou apelativa), convocando diretamente o cidadão a adotar um comportamento sustentável.",
                "Função emotiva, expressando uma tristeza profunda do autor sobre o calor do verão.",
                "Função metalinguística, explicando a origem da palavra água no vocabulário latino.",
                "Função poética pura, preocupada unicamente em encontrar rimas sonoras entre as palavras.",
                "Função fática, testando se o microfone está ligado durante a gravação do comercial."
            ],
            "O imperativo 'Economize' orienta o discurso para o receptor, incitando-o a agir em prol da sustentabilidade."
        ),
        # Q15 (B)
        (
            "Qual das opções abaixo apresenta uma estratégia de persuasão baseada em trocadilho ou jogo de palavras?",
            [
                "Compre nosso detergente em qualquer supermercado da cidade.",
                "Nosso sabão em pó lava mais branco: uma ideia que não tem manchas na sua história.",
                "A empresa foi fundada no ano de mil novecentos e oitenta em São Paulo.",
                "O produto está disponível nas cores verde, azul, vermelha e amarela.",
                "Para mais informações sobre o produto, ligue para o telefone do atendimento."
            ],
            "O jogo entre 'lavar sem manchas' e 'história sem manchas' (reputação limpa) explora a polissemia do vocábulo."
        ),
        # Q16 (D)
        (
            "Em relação à publicidade voltada ao público infantil, as normas éticas do CONAR e as leis brasileiras determinam que:",
            [
                "Comerciais de brinquedos podem obrigar as crianças a exigirem compras imediatas dos pais.",
                "As crianças devem ser tratadas como adultos experientes no mercado financeiro.",
                "Anúncios para crianças podem usar cenas de violência para tornar a história emocionante.",
                "A publicidade deve proteger a vulnerabilidade da criança, sendo vedado o apelo direto imperativo ao consumo infantil.",
                "As escolas devem exibir anúncios de marcas de refrigerante em todas as salas de aula."
            ],
            "A infância goza de proteção jurídica especial contra a persuasão abusiva e o apelo consumista precoce."
        ),
        # Q17 (E)
        (
            "O que caracteriza o corpo do texto (copy) em um anúncio publicitário de página inteira?",
            [
                "A assinatura do fotógrafo no canto inferior da página.",
                "O desenho do logotipo da empresa gravado em letras douradas.",
                "A lista de cidades onde o produto não pode ser comercializado.",
                "O endereço da fábrica onde os pneus de borracha são reciclados.",
                "A argumentação verbal que detalha os atributos, vantagens e razões lógicas para adquirir o produto ou apoiar a causa."
            ],
            "O corpo do texto apresenta o desenvolvimento dos argumentos racionais e emocionais que sustentam a proposta do anúncio."
        ),
        # Q18 (A)
        (
            "Qual é o papel da imagem em um anúncio contra o abandono de animais?",
            [
                "Sensibilizar o leitor pelo apelo afetivo e visual, despertando compaixão e senso de responsabilidade humana.",
                "Obrigar o leitor a comprar ração cara em clínicas veterinárias do bairro.",
                "Enfeitar o cartaz para que ele possa ser vendido em leilões de artes plásticas.",
                "Substituir o trabalho de vacinação realizado pelos veterinários da cidade.",
                "Apagar as informações escritas sobre os números de telefone para adoção."
            ],
            "A imagem do animal vulnerável mobiliza a empatia do público, tornando a mensagem de proteção irresistível."
        ),
        # Q19 (B)
        (
            "Na propaganda 'Doe sangue, salve vidas', encontramos um exemplo clássico de:",
            [
                "anúncio comercial que vende bolsas de sangue para hospitais privados",
                "propaganda institucional de utilidade pública baseada em imperativos concisos e solidariedade cívica",
                "poema barroco que descreve o sistema circulatório do corpo humano",
                "manchete de notícia sensacionalista que explora o medo da população",
                "frase com duplo sentido que zomba de pessoas que precisam de transfusão"
            ],
            "Trata-se de campanha cívica que apela ao altruísmo para abastecer os bancos de sangue públicos."
        ),
        # Q20 (C)
        (
            "Assinale o elemento que NÃO faz parte da estrutura habitual de um anúncio publicitário impresso:",
            [
                "Título apelativo com letras em destaque tipográfico.",
                "Imagem visual carregada de simbolismo e apelo emocional.",
                "Narração fictícia em dez capítulos encadernados com índice remissivo.",
                "Slogan memorável que resume o espírito da campanha.",
                "Logotipo e canais de contato da instituição anunciante."
            ],
            "O anúncio publicitário prima pela concisão sintética e impacto visual rápido, dispensando longos romances."
        )
    ]

    q_data_int = [
        # Q21 (E)
        (
            "Considere a teoria de Roland Barthes sobre a relação texto-imagem. O que significa afirmar que o texto verbal realiza a 'ancoragem' da imagem em um anúncio?",
            [
                "Significa que o texto escrito pesa mais que o papel onde a foto foi impressa.",
                "Significa que a imagem deve ser fixada com fita adesiva na parede do quarto.",
                "Significa que as palavras servem apenas para enfeitar as bordas da fotografia.",
                "Significa que as imagens nunca possuem nenhum significado antes de serem lidas em voz alta.",
                "Significa que o texto delimita e fixa o sentido da imagem, selecionando uma interpretação entre as várias leituras possíveis que a foto polissêmica oferece."
            ],
            "A ancoragem verbal orienta o olhar do leitor, fechando a polissemia da imagem em torno da mensagem desejada."
        ),
        # Q22 (A)
        (
            "Analise as duas campanhas:\nCampanha 1: Foto de floresta com o texto 'Conheça nossa nova linha de hidratantes com essências da Amazônia'.\nCampanha 2: A mesma foto de floresta com o texto 'O oxigênio do planeta depende da mata. Denuncie o desmatamento ilegal'.\nO que essa comparação comprova sobre a ancoragem?",
            [
                "Comprova que a mesma imagem adquire sentidos totalmente diferentes (comercial em 1 e social em 2) conforme o texto verbal que a ancora.",
                "Comprova que florestas tropicais não devem ser fotografadas para campanhas publicitárias.",
                "Comprova que hidratantes de pele são fabricados exclusivamente por guardas florestais.",
                "Comprova que as duas campanhas pertencem à mesma empresa de cosméticos da capital.",
                "Comprova que textos verbais são desnecessários quando a fotografia possui árvores verdes."
            ],
            "A ancoragem discursiva do texto verbal ressignifica a imagem conforme o objetivo comunicativo da mensagem."
        ),
        # Q23 (B)
        (
            "Em um comercial de automóvel, o narrador afirma: 'Você merece o poder que move o mundo'. Qual estratégia de persuasão é explorada nessa fala?",
            [
                "Apresentação de dados estatísticos detalhados sobre o consumo de combustível por quilômetro.",
                "Associação do produto a sentimentos de prestígio, poder simbólico, autoestima elevada e status social do consumidor.",
                "Uma explicação científica sobre a física mecânica dos pistões do motor de combustão.",
                "Uma crítica severa ao trânsito congestionado das grandes capitais brasileiras.",
                "Uma convocação para que todos os motoristas utilizem transporte coletivo elétrico."
            ],
            "A publicidade automobilística frequentemente vende prestígio, autoridade e distinção social associados ao produto."
        ),
        # Q24 (C)
        (
            "Observe o anúncio de um tênis esportivo: 'Voe alto como um falcão nas quadras de basquete'. Qual figura de linguagem sustenta a persuasão?",
            [
                "Pleonasmo vicioso que repete ideias óbvias sem necessidade.",
                "Ironia cáustica que zomba da altura dos jogadores de basquete.",
                "Comparação explícita com metáfora de velocidade e agilidade, sugerindo que o calçado confere asas e leveza aos saltos.",
                "Eufemismo que busca suavizar uma notícia triste sobre atletas lesionados.",
                "Hipérbato complexo com inversão violenta dos termos da oração direta."
            ],
            "A comparação metafórica com o falcão transfere os atributos de rapidez, altitude e precisão da ave para o tênis."
        ),
        # Q25 (D)
        (
            "Considere o slogan de uma marca de refrigerante: 'Abra a felicidade'. Qual é o mecanismo semântico mobilizado por essa frase?",
            [
                "Uma descrição técnica do mecanismo de pressão do gás carbônico na lata de alumínio.",
                "Uma declaração médica que atesta que o açúcar combate a tristeza crônica.",
                "Um aviso legal exigido pela Anvisa sobre os riscos do consumo de bebidas açucaradas.",
                "Uma transposição metafórica que associa o ato físico de abrir a embalagem à conquista mágica da alegria e do bem-estar.",
                "Uma oração subordinada adverbial condicional sem conectivo de ligação."
            ],
            "O anúncio opera um salto simbólico, prometendo que abrir o produto equivale a destampar a própria felicidade humana."
        ),
        # Q26 (A)
        (
            "Em relação ao consumismo desenfreado, qual é a principal crítica formulada pelos educadores ambientais?",
            [
                "O consumismo gera descarte precoce de objetos funcionais, acelera o esgotamento de recursos naturais e agrava a crise do lixo no planeta.",
                "O consumismo faz com que as pessoas leiam mais livros de literatura do que deveriam.",
                "O consumismo impede que as fábricas contratem novos operários durante o inverno.",
                "O consumismo obriga todos os cidadãos a plantarem hortas comunitárias no quintal.",
                "O consumismo reduz o número de aparelhos de telefone celular vendidos nas capitais."
            ],
            "O consumismo compulsivo promove a obsolescência artificial, a poluição ambiental e o desperdício predatório de matérias-primas."
        ),
        # Q27 (B)
        (
            "Analise a publicidade de um creme dental: 'Recomendado por nove entre dez dentistas'. Qual tipo de argumento sustenta essa mensagem?",
            [
                "Argumento puramente poético baseado em rimas ricas consoantes.",
                "Argumento de autoridade baseado em endosso técnico de especialistas da área odontológica para conferir segurança científica.",
                "Argumento de ataque pessoal que zomba do décimo dentista que não concordou com o produto.",
                "Argumento de causa e consequência sobre a fabricação de escovas de plástico.",
                "Argumento financeiro que calcula o custo da embalagem de papelão reciclável."
            ],
            "A chancela de especialistas ('dentistas recomendam') transfere autoridade profissional para a credibilidade do creme dental."
        ),
        # Q28 (C)
        (
            "Por que os anúncios publicitários utilizam frequentemente o pronome de tratamento 'você' em vez de termos impessoais?",
            [
                "Porque o pronome você é o único pronome permitido em gramáticas escolares contemporâneas.",
                "Porque a lei de proteção ao consumidor proíbe o uso da 3ª pessoa do singular.",
                "Porque 'você' cria um efeito de proximidade afetiva, intimidade e diálogo direto com cada leitor individualmente.",
                "Porque os autores de anúncios esquecem como conjugar verbos na 1ª pessoa do plural.",
                "Porque o pronome você torna o texto mais longo para ocupar espaço na página da revista."
            ],
            "O uso de 'você' simula uma conversa tête-à-tête amigável, quebrando a frieza institucional da publicidade em massa."
        ),
        # Q29 (D)
        (
            "Em um cartaz de trânsito, lê-se: 'O cinto de segurança prende o corpo para libertar a vida'. Qual é o recurso de estilo utilizado na frase?",
            [
                "Pleonasmo enfático que repete a palavra cinto em todas as frases.",
                "Ambiguidade involuntária que deixa em dúvida quem deve dirigir o automóvel.",
                "Metonímia causal que troca o fabricante do carro pelo nome do motorista.",
                "Antítese entre os verbos 'prender' e 'libertar', gerando um contraste impactante que valoriza a proteção física no trânsito.",
                "Citação direta de um poema clássico do século dezesseis sobre cavalarias."
            ],
            "O contraste expressivo entre 'prender' (restrição física) e 'libertar' (preservar a vida) fixa o ensinamento cívico na memória."
        ),
        # Q30 (E)
        (
            "Considere a propaganda de um cereal matinal: 'Comece seu dia com energia total! Experimente agora!'. Por que o anúncio traz dois pontos de exclamação?",
            [
                "Para indicar que o autor da propaganda estava com medo de esquecer a marca do produto.",
                "Para sinalizar que a frase é uma pergunta indireta formal que exige resposta rápida.",
                "Para demonstrar que a empresa cometeu erros de pontuação na primeira edição do cartaz.",
                "Para obrigar os supermercados a venderem o produto com desconto de cinquenta por cento.",
                "Para conferir entonação entusiasmada, dinamismo vibrante e reforçar o tom apelativo e convocatório da mensagem."
            ],
            "A pontuação exclamativa traduz energia, vibração e entusiasmo, reforçando o apelo da chamada para a ação."
        ),
        # Q31 (B)
        (
            "Qual das seguintes situações exemplifica a prática de publicidade infantil abusiva segundo a legislação brasileira?",
            [
                "Uma campanha institucional do governo ensinando crianças a atravessarem a rua na faixa de pedestres.",
                "Um comercial que utiliza personagens de desenhos animados ordenando diretamente que as crianças exijam que seus pais comprem determinado brinquedo.",
                "Um anúncio em revista especializada para pais explicando os nutrientes de uma fórmula infantil médica.",
                "Uma reportagem jornalística sobre feiras de ciências organizadas por escolas públicas.",
                "Um cartaz informativo da biblioteca municipal recomendando contos de fadas para o fim de semana."
            ],
            "Usar o apelo direto à criança ('peça aos seus pais', 'compre já') aproveita-se da imaturidade infantil, sendo abusivo perante o CDC e o CONAR."
        ),
        # Q32 (C)
        (
            "Em um anúncio ecológico, vemos a fotografia de uma tartaruga marinha nadando ao lado de uma sacola plástica que se assemelha a uma água-viva. O slogan diz: 'Para você é lixo; para ela é comida. Recuse sacolas plásticas'. Qual é a estratégia de persuasão adotada?",
            [
                "Ensinar biologia marinha sobre a reprodução dos répteis marinhos do litoral.",
                "Vender tartarugas domesticadas para crianças que moram em apartamentos urbanos.",
                "Promover o choque visual e a empatia, denunciando que a semelhança visual induz o animal ao erro fatal da ingestão de plástico.",
                "Provar que os oceanos são os melhores locais para o descarte de resíduos industriais.",
                "Demonstrar que sacolas plásticas são fabricadas com materiais nutritivos e saudáveis."
            ],
            "A imagem revela a armadilha letal da poluição marinha, sensibilizando o leitor para a urgência da mudança comportamental."
        ),
        # Q33 (D)
        (
            "Por que os anúncios publicitários utilizam com frequência adjetivos no grau superlativo (ex.: 'o mais veloz', 'o mais saboroso', 'ultra macio')?",
            [
                "Porque a gramática normativa proíbe o uso de adjetivos no grau normal em textos impressos.",
                "Porque os superlativos servem para esconder os defeitos mecânicos dos motores dos carros.",
                "Porque palavras compridas deixam o texto com aparência de documento jurídico do tribunal.",
                "Porque o superlativo exalta ao extremo as qualidades do produto, destacando-o como insuperável frente aos concorrentes do mercado.",
                "Porque os leitores preferem comprar produtos que tenham nomes com mais de dez letras."
            ],
            "A adjetivação superlativa hiperboliza os atributos de eficiência, conforto ou sabor, construindo a percepção de excelência absoluta."
        ),
        # Q34 (E)
        (
            "Considere a afirmação: 'O anúncio publicitário não vende apenas um objeto material; vende um estilo de vida e uma identidade'. O que essa frase revela?",
            [
                "Revela que os produtos anunciados não existem fisicamente nas lojas de compras.",
                "Revela que todas as propagandas são peças de teatro encenadas por atores amadores.",
                "Revela que os consumidores são obrigados por lei a mudarem de nome ao comprarem um carro.",
                "Revela que o comércio de mercadorias foi banido das grandes cidades contemporâneas.",
                "Revela que a publicidade constrói significados simbólicos, associando o produto a valores como juventude, liberdade, sofisticação ou pertencimento social."
            ],
            "A publicidade moderna opera na esfera do simbólico: o comprador adquire não só a utilidade do bem, mas a imagem social que ele projeta."
        ),
        # Q35 (A)
        (
            "Observe o anúncio de um protetor solar: 'Proteja quem você mais ama sob o sol deste verão'. A expressão 'quem você mais ama' apela prioritariamente para:",
            [
                "os sentimentos de afeto familiar, cuidado e responsabilidade protetora do consumidor perante os seus entes queridos",
                "o conhecimento astronômico sobre as tempestades solares na galáxia",
                "o cálculo matemático de quanto custa comprar cinco frascos de protetor solar",
                "a história dos exploradores que atravessaram o deserto do Saara no passado",
                "o receio de que o verão termine antes do início do mês de fevereiro"
            ],
            "O anúncio desloca o foco da química do produto para o vínculo afetivo de amor e proteção à família."
        ),
        # Q36 (C)
        (
            "Em relação ao slogan 'Se beber, não dirija', qual é a sua estrutura morfossintática e comunicativa?",
            [
                "Uma frase nominal sem verbos que descreve a paisagem das rodovias à noite.",
                "Uma oração interrogativa com ponto de exclamação oculto no encerramento.",
                "Um período composto com oração condicional ('Se beber') seguida de oração imperativa negativa de alerta ('não dirija').",
                "Um poema comemorativo sobre as festas juninas tradicionais do interior.",
                "Uma citação direta entre aspas de uma autoridade médica da antiguidade."
            ],
            "O período articula a hipótese de risco ('Se beber') com o comando imperativo categórico de prevenção de acidentes."
        ),
        # Q37 (D)
        (
            "O que caracteriza a prática do 'Greenwashing' (ou lavagem verde) na publicidade empresarial contemporânea?",
            [
                "Lavar as paredes externas de fábricas com tintas de cor verde escura.",
                "Plantar árvores nativas em todas as escolas públicas do município sem cobrar nada.",
                "Fabricar produtos esportivos utilizando tecidos feitos com folhas de palmeiras.",
                "Divulgar propagandas que aparentam responsabilidade ecológica sem que a empresa adote práticas ambientais reais em sua produção.",
                "Proibir que automóveis movidos a gasolina circulem perto de reservas florestais."
            ],
            "Greenwashing é a propaganda enganosa de sustentabilidade: cria-se uma fachada verde para ocultar práticas poluidoras da corporação."
        ),
        # Q38 (E)
        (
            "Considere a frase de uma propaganda de agasalhos para o inverno: 'O frio passa; o seu gesto de amor fica. Doe cobertores'. Qual é o efeito persuasivo da antítese entre 'passa' e 'fica'?",
            [
                "Indicar que os cobertores foram esquecidos no ponto de ônibus da cidade.",
                "Demonstrar que o inverno daquele ano durará apenas duas semanas consecutivas.",
                "Fazer o leitor acreditar que doar cobertores é uma obrigação imposta pelo juiz de direito.",
                "Provar que as estações do ano ocorrem em virtude do movimento de rotação da Terra.",
                "Contrastar a transitoriedade passageira do inverno com a permanência eterna da solidariedade humana, motivando a doação imediata."
            ],
            "O contraste filosófico ressalta que o desconforto climático é breve, mas o impacto moral do gesto benevolente permanece."
        ),
        # Q39 (A)
        (
            "Por que os anúncios publicitários em redes sociais digitais utilizam vídeos com legendas embutidas?",
            [
                "Porque a maioria dos usuários assiste a vídeos em celulares no modo silencioso e as legendas garantem a apreensão imediata da mensagem.",
                "Porque o aplicativo do celular apaga os vídeos que não possuem palavras escritas em letras amarelas.",
                "Porque as legendas aumentam a velocidade da conexão de dados da internet móvel.",
                "Porque os anunciantes são obrigados a praticar caligrafia digital em todas as postagens.",
                "Porque as imagens sem legendas são consideradas ilegais pelo ministério das comunicações."
            ],
            "Legendas em vídeos curtos maximizam a acessibilidade e o alcance em ambientes onde o áudio está desativado pelo usuário."
        ),
        # Q40 (B)
        (
            "Qual das seguintes atitudes demonstra a formação de um consumidor crítico e consciente diante da publicidade?",
            [
                "Acreditar cegamente que qualquer produto anunciado na televisão é indispensável para viver com dignidade.",
                "Analisar com discernimento as promessas do anúncio, pesquisar preços e avaliar a real utilidade do bem antes de efetuar a compra.",
                "Comprar imediatamente o produto sempre que o slogan utilizar rimas engraçadas de animais.",
                "Exigir que os pais comprem todos os brinquedos lançados durante os comerciais de desenhos infantis.",
                "Colecionar cupons de desconto de produtos vencidos guardados em gavetas de casa."
            ],
            "O consumidor lúcido não se deixa seduzir pelo apelo emocional impulsivo; pesquisa, pondera e consome com sobriedade."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise as duas peças publicitárias sobre refrigerantes:\nPeça A: Imagem de amigos rindo na praia sob o sol com o slogan: 'A verdadeira felicidade tem esse sabor'.\nPeça B: Imagem da garrafa com a tabela nutricional destacando a quantidade de açúcar e o aviso legal de calorias.\nQual análise semiótica e crítica é rigorosamente exata?",
            [
                "A Peça A foca em dados técnicos da química industrial e a Peça B apela para os sentimentos líricos dos banhistas.",
                "Ambas as peças foram proibidas pelo código do consumidor por usarem cores brilhantes na rotulagem.",
                "A Peça B é um conto literário de ficção e a Peça A é um artigo de opinião assinado por médicos.",
                "A Peça A explora a sedução emocional simbólica associando o produto à alegria e juventude; a Peça B atende à exigência de informação fática e transparente sobre a saúde.",
                "Nenhuma das duas peças tem relevância para o estudo dos gêneros textuais no 6º ano."
            ],
            "Alternativa (D).",
            "Identificar na Peça A a operação de transposição afetiva (refrigerante = felicidade/amizade).",
            "Reconhecer na Peça B o cumprimento do dever de rotulagem factual e sanitária imposto pelas normas de proteção à saúde coletiva."
        ),
        # Q42 (E)
        (
            "Considere a propaganda de um calçado ecológico: 'Nossos passos não deixam pegadas no meio ambiente. Tênis fabricado com 80% de plástico reciclado dos oceanos'. Como o trocadilho com a palavra 'pegada' constrói o sentido da campanha?",
            [
                "Zomba dos animais selvagens que deixam rastros de patas na areia das praias desertas.",
                "Demonstra que o calçado flutua sobre as águas marinhas e não toca o solo durante as corridas.",
                "Afirma que o tênis é invisível e não pode ser fotografado por câmeras de telefone celular.",
                "Comete um erro semântico de homonímia imperfeita que confunde os compradores na loja de esportes.",
                "Explora o duplo sentido entre 'pegada física' (marca do solado no chão) e 'pegada ecológica' (impacto de degradação ambiental), valorizando a sustentabilidade."
            ],
            "Alternativa (E).",
            "Desvendar a polissemia da expressão 'pegada' no discurso ambiental moderno.",
            "Reconhecer que afirmar que o tênis não deixa pegadas traduz poeticamente a ideia de impacto ambiental reduzido e regenerativo."
        ),
        # Q43 (A)
        (
            "Avalie o cartaz de uma campanha de adoção responsável: 'Amor não se compra; se adota. Leve um amigo para casa'. Quais recursos persuasivos atuam de forma combinada nesse anúncio?",
            [
                "Antítese entre 'comprar' e 'adotar', personificação do animal como 'amigo' e chamada imperativa comovente ('Leve para casa').",
                "Uso de adjetivos superlativos que comparam o preço de diferentes raças de cães premiados.",
                "Citação formal de artigos do código civil sobre a propriedade privada de animais domésticos.",
                "Emprego de verbos no tempo pretérito perfeito narrando o nascimento dos filhotes de cachorro.",
                "Presença de uma pergunta retórica que coloca em dúvida a capacidade afetiva das famílias."
            ],
            "Alternativa (A).",
            "Decompor a engenharia persuasiva: oposição conceitual (comprar vs adotar), humanização empática (amigo) e imperativo acolhedor (Leve).",
            "Constatar que a sinergia dos recursos morfológicos e semânticos mobiliza a solidariedade e desestimula a mercantilização da vida animal."
        ),
        # Q44 (B)
        (
            "Observe as duas afirmações sobre a linguagem da propaganda:\nI. A publicidade utiliza prioritariamente a função conativa (apelativa), estruturando mensagens focadas em influenciar o comportamento do receptor.\nII. Em anúncios multimodais, a imagem independe totalmente do texto verbal, dispensando qualquer ancoragem de sentido.\nQual avaliação está correta?",
            [
                "Ambas as afirmações são inteiramente falsas e contradizem a linguística moderna.",
                "A afirmação I é verdadeira e a afirmação II é falsa, pois a imagem necessita da ancoragem verbal para delimitar sua polissemia aberta.",
                "A afirmação II é verdadeira e a I é falsa, já que a publicidade só usa a função emotiva poética.",
                "Ambas as afirmações são verdadeiras e podem ser comprovadas em qualquer cartaz da cidade.",
                "A afirmação I é uma opinião individual e a II é uma regra jurídica do código de trânsito."
            ],
            "Alternativa (B).",
            "Confirmar a primazia da função conativa (foco no 'tu/você' e no imperativo) na retórica publicitária.",
            "Refutar a autossuficiência absoluta da imagem, reiterando o papel indispensável da ancoragem textual para fixar a mensagem pretendida."
        ),
        # Q45 (C)
        (
            "Considere o slogan de uma campanha de doação de livros: 'Páginas que você já leu podem abrir novos mundos para outra criança. Doe livros'. O que confere densidade poética e persuasiva a essa mensagem?",
            [
                "A afirmação de que os livros velhos devem ser destruídos e transformados em cadernos novos.",
                "A proibição legal de que as pessoas guardem livros de literatura em estantes de suas casas.",
                "A metáfora de que livros abrem mundos, contraposta ao ciclo do desapego ('que você já leu' versus 'abrir para outra criança').",
                "O uso de verbos intransitivos que dispensam complementos no modo subjuntivo de dúvida.",
                "A promessa de que quem doar livros receberá dinheiro de volta em menos de trinta dias."
            ],
            "Alternativa (C).",
            "Examinar a metáfora da leitura como viagem emancipadora ('abrir novos mundos').",
            "Reconhecer que o anúncio valoriza a circulação democrática da cultura através da solidariedade entre leitores."
        ),
        # Q46 (D)
        (
            "Analise a publicidade de um alimento infantil que estampa o selo: '100% natural, sem conservantes químicos'. Todavia, a leitura das letras miúdas revela alta concentração de açúcar e gorduras saturadas. Perante o Código de Defesa do Consumidor, essa peça é classificada como:",
            [
                "uma propaganda poética com licença artística que não pode ser julgada por tribunais",
                "uma manifestação legítima da livre concorrência que enriquece o mercado alimentício",
                "um anúncio de utilidade pública patrocinado pelo ministério da saúde da família",
                "propaganda enganosa por omissão, pois esconde dados essenciais sobre a real composição e os riscos nutricionais do alimento",
                "um relatório científico irrefutável aprovado por unanimidade por conselhos de pediatria"
            ],
            "Alternativa (D).",
            "Aplicar os critérios jurídicos do Código de Defesa do Consumidor (art. 37 da Lei nº 8.078/1990).",
            "Concluir que enfatizar o 'natural' ocultando aditivos nocivos configura engodo por omissão discursiva prejudicial à saúde."
        ),
        # Q47 (E)
        (
            "Em relação ao uso de trocadilhos em anúncios de segurança no trânsito, como em: 'Não transforme a velocidade na sua última viagem', qual é a operação semântica mobilizada?",
            [
                "A criação de antônimos graduais que comparam a velocidade de aviões e bicicletas.",
                "O emprego de termos arcaicos que exigem consulta obrigatória a dicionários históricos.",
                "A presença de orações coordenadas sindéticas explicativas no meio do período composto.",
                "Uma fórmula matemática que calcula a desaceleração de veículos em pistas molhadas.",
                "A exploração do duplo sentido de 'última viagem' (desfecho de um trajeto versus morte física irreversível), gerando advertência dramática e memorável."
            ],
            "Alternativa (E).",
            "Desvendar o eufemismo trágico embutido na expressão 'última viagem'.",
            "Reconhecer o impacto reflexivo do trocadilho sombrio que alerta os motoristas sobre a fragilidade da vida humana diante do excesso de velocidade."
        ),
        # Q48 (A)
        (
            "Considere o anúncio de um museu histórico: 'Nosso passado não cabe em caixas; pertence a todos nós. Visite o Museu Nacional'. Qual apelo o texto constrói?",
            [
                "Apelo à identidade coletiva, à memória cultural e ao direito cidadão de usufruir do patrimônio histórico compartilhado.",
                "Apelo comercial para vender caixas de papelão personalizadas na recepção do museu.",
                "Aviso de que as peças antigas foram quebradas durante o transporte para a capital.",
                "Ordem expressa para que os visitantes não toquem nas paredes do edifício tombado.",
                "Convocação militar para a guarda de relíquias de guerras civis do século dezenove."
            ],
            "Alternativa (A).",
            "Analisar o discurso de valorização do patrimônio material e imaterial da nação.",
            "Constatar que a propaganda institucional reposiciona o museu como espaço vivo de pertencimento democrático e não de mero arquivo poeirento."
        ),
        # Q49 (B)
        (
            "Observe as duas formulações publicitárias:\n1. 'Compre já o novo tênis UltraPower e seja o vencedor da turma!'\n2. 'O tênis UltraPower oferece amortecimento de alta durabilidade para suas caminhadas diárias.'\nO que diferencia a abordagem persuasiva de 1 e 2?",
            [
                "1 utiliza linguagem científica de laboratório e 2 utiliza metáforas de contos de fadas.",
                "1 apela para a pressão social e o status de vitória simbólica; 2 foca nos atributos práticos e funcionais do produto.",
                "Ambas as formulações cometem crime de propaganda abusiva perante a constituição.",
                "2 é um anúncio destinado exclusivamente a atletas profissionais das olimpíadas de verão.",
                "1 é uma oração sem sujeito e 2 é uma frase nominal sem núcleo verbal."
            ],
            "Alternativa (B).",
            "Contrastar o apelo emocional de prestígio e inclusão social em 1 com a argumentação pragmática e funcional em 2.",
            "Reconhecer como a publicidade direciona diferentes gatilhos conforme o perfil psicológico do público-alvo."
        ),
        # Q50 (C)
        (
            "Em relação à psicologia das cores em campanhas de hospitais e clínicas de vacinação, por que o branco e o azul claro são predominantes nas artes visuais?",
            [
                "Porque são cores que provocam sono profundo e desmaios em crianças de pouca idade.",
                "Porque as impressoras industriais não conseguem imprimir tintas pretas em cartazes de saúde.",
                "Porque comunicam simbolicamente pureza, esterilização, assepsia, paz, tranquilidade e cuidado compassivo.",
                "Porque os médicos exigem que os cartazes tenham as mesmas cores dos jalecos cirúrgicos.",
                "Porque facilitam a identificação de bactérias microscópicas que circulam nas paredes."
            ],
            "Alternativa (C).",
            "Avaliar o repertório semiótico da cromoterapia e da psicologia visual no campo da saúde.",
            "Confirmar que o branco e o azul claro desarmam a ansiedade do paciente, transmitindo serenidade, limpeza e segurança profissional."
        ),
        # Q51 (D)
        (
            "Considere o anúncio de um banco comunitário: 'Aqui o seu dinheiro não alimenta especulações; planta raízes no seu bairro'. Qual figura de linguagem estrutura essa oposição?",
            [
                "Hipérbato com inversão da ordem direta do sujeito composto.",
                "Ironia cáustica que zomba de moradores que guardam dinheiro na poupança.",
                "Pleonasmo vicioso que repete o nome do bairro três vezes na frase.",
                "Metáfora botânica ('alimenta especulações' versus 'planta raízes'), personificando o dinheiro como semente de desenvolvimento local.",
                "Catacrese que utiliza o pé da mesa para explicar as taxas de juros mensais."
            ],
            "Alternativa (D).",
            "Identificar a analogia botânica que transforma o ato financeiro em plantio e colheita comunitária.",
            "Reconhecer a eficácia persuasiva da metáfora ao humanizar o crédito e vinculá-lo ao progresso da própria vizinhança."
        ),
        # Q52 (E)
        (
            "Analise a propaganda de combate ao desperdício de alimentos: 'Metade da comida produzida vai para a lixeira enquanto milhões passam fome. Repense seu prato'. Qual é a meta central dessa mensagem?",
            [
                "Obrigar as pessoas a comerem apenas uma refeição por semana em dias úteis.",
                "Ensinar receitas culinárias para preparar banquetes luxuosos para convidados nobres.",
                "Proibir os supermercados de venderem frutas e verduras colhidas no campo.",
                "Comprovar que o lixo orgânico pode ser transformado em diamantes de alto valor comercial.",
                "Confrontar o dado chocante do desperdício com a tragédia da fome, promovendo a reflexão ética sobre consumo consciente e solidariedade."
            ],
            "Alternativa (E).",
            "Analisar o paradoxo sociológico da abundância versus penúria na cadeia de alimentos.",
            "Constatar que a convocação 'Repense seu prato' transfere a responsabilidade ética para a conduta diária do cidadão."
        ),
        # Q53 (A)
        (
            "Em uma campanha de prevenção a incêndios na serra, o slogan estampa: 'Uma bituca de cigarro acesa apaga quilômetros de vida silvestre'. Qual recurso linguístico gera impacto reflexivo?",
            [
                "A antítese entre os verbos 'acender' e 'apagar', demonstrando a desproporção entre um ato descuidado mínimo e a destruição ambiental imensa.",
                "O uso de verbos no tempo pretérito imperfeito narrando incêndios da pré-história.",
                "A colocação de pronomes reflexivos em posição mesoclítica de norma culta antiga.",
                "O emprego de termos técnicos de química inorgânica sobre a queima de fósforo e enxofre.",
                "Uma frase ambígua que deixa em dúvida se o cigarro foi fabricado com folhas de árvores."
            ],
            "Alternativa (A).",
            "Identificar o contraste semântico magistral entre acender a ponta do fumo e apagar (aniquilar) a vida da floresta.",
            "Reconhecer a potência da antítese na conscientização sobre as graves consequências ecológicas da negligência humana."
        ),
        # Q54 (B)
        (
            "Considere a afirmação: 'O anúncio bem-sucedido não apenas informa sobre uma causa, mas transforma o leitor em um embaixador da ideia'. Como isso se concretiza nas redes digitais?",
            [
                "Pela cobrança de mensalidades financeiras de todos os seguidores que curtirem a página.",
                "Pelo engajamento ativo do usuário que compartilha o conteúdo, replica a mensagem e mobiliza sua rede de contatos para apoiar a ação.",
                "Pela exclusão automática das contas de usuários que não fizerem doações financeiras no mesmo dia.",
                "Pela obrigação de que cada seguidor grave vídeos de duas horas lendo o estatuto da entidade.",
                "Pela substituição dos celulares dos usuários por aparelhos de fax conectados a linhas fixas."
            ],
            "Alternativa (B).",
            "Compreender a dinâmica da viralização cívica e da mobilização em rede na era da cibercultura.",
            "Constatar que o leitor empoderado atua como multiplicador orgânico da causa social em seus próprios círculos de convivência."
        ),
        # Q55 (C)
        (
            "Observe o anúncio de um abrigo de animais: 'Eles não têm voz para pedir socorro. Seja você a voz deles. Adote com amor'. Qual é o papel da personificação e do imperativo nessa construção?",
            [
                "Indicar que os animais domésticos aprenderão a falar palavras da língua portuguesa na escola.",
                "Comprovar que gatos e cachorros possuem cordas vocais idênticas às dos seres humanos.",
                "Ressaltar a vulnerabilidade indefesa dos animais para convocar o leitor, por meio do imperativo ético, a agir como seu defensor e tutor responsável.",
                "Obrigar a prefeitura a fechar todos os canis municipais do estado no fim do mês.",
                "Construir uma narrativa mitológica sobre deuses protetores das florestas equatoriais."
            ],
            "Alternativa (C).",
            "Examinar a figura da prosopopeia e a delegação de representação cívica ('seja a voz deles').",
            "Reconhecer que o anúncio transfere para a consciência humana o dever ético de tutela e cuidado compassivo para com os seres sem voz."
        ),
        # Q56 (D)
        (
            "Em relação ao conceito de 'obsolescência programada', como a publicidade comercial frequentemente atua sobre esse fenômeno?",
            [
                "Ensinando os consumidores a consertarem seus aparelhos em oficinas comunitárias gratuitas.",
                "Defendendo que um mesmo celular deve durar mais de trinta anos na mão da mesma família.",
                "Proibindo o lançamento de novos modelos de eletrodomésticos pelas indústrias nacionais.",
                "Criando desejos artificiais de substituição rápida de produtos ainda perfeitamente funcionais, associando os modelos antigos a atraso e perda de prestígio.",
                "Desligando os computadores escolares para forçar o uso exclusivo de máquinas de escrever."
            ],
            "Alternativa (D).",
            "Compreender a articulação entre obsolescência planejada e obsolescência perceptiva promovida pelo marketing.",
            "Constatar que a publicidade induz a sensação de defasagem simbólica, alimentando ciclos acelerados e insustentáveis de compra e descarte."
        ),
        # Q57 (E)
        (
            "Considere a campanha contra o desperdício de água: 'Fechar a torneira enquanto escova os dentes é economizar litros de futuro. Faça a sua parte'. O que a expressão 'litros de futuro' sintetiza poeticamente?",
            [
                "A quantidade exata de água potável que o estudante deve beber antes de dormir.",
                "A medida volumétrica utilizada por químicos para fabricar pastas de dente com flúor.",
                "O preço em dinheiro cobrado pela empresa de saneamento básico por metro cúbico.",
                "A distância em quilômetros entre a nascente do rio e a torneira do banheiro da casa.",
                "A fusão metafórica entre a unidade de medida do recurso natural ('litros') e a garantia de vida das próximas gerações ('futuro'), reforçando a urgência da conservação."
            ],
            "Alternativa (E).",
            "Identificar a metáfora sinestésica e conceitual que corporifica o tempo futuro na materialidade líquida da água.",
            "Reconhecer que a imagem poética traduz com pungência o ensinamento ecológico de que cada gota poupada hoje assegura o amanhã coletivo."
        ),
        # Q58 (A)
        (
            "No cartaz de uma campanha de doação de órgãos, lê-se: 'A vida é uma história que não precisa terminar em ponto-final. Seja um doador de órgãos'. Qual figura de linguagem fundamenta a reflexão?",
            [
                "Metáfora que compara a trajetória biológica humana a uma narrativa textual, ressaltando que a doação permite a continuidade da vida em outros corpos.",
                "Aliteração de consoantes labiais que imita o som dos batimentos cardíacos na máquina.",
                "Ironia cáustica que critica os livros de romance que possuem parágrafos compridos demais.",
                "Pleonasmo vicioso que repete a palavra história quatro vezes no mesmo parágrafo.",
                "Hiperbato arcaico que inverte os complementos verbais na oração subordinada causal."
            ],
            "Alternativa (A).",
            "Analisar a metáfora da vida como livro e da morte física como encerramento textual aberto a novos capítulos.",
            "Compreender que o ponto-final da existência individual transmuta-se em reticências de esperança e recomeço para quem recebe o transplante."
        ),
        # Q59 (B)
        (
            "Observe o anúncio de um sabão líquido ecológico: 'Lava com o poder dos rios límpidos, sem poluir uma gota das nossas águas'. Como esse texto equilibra o apelo mercadológico e a responsabilidade ecológica?",
            [
                "Dizendo que as pessoas devem parar de lavar roupas para economizar água potável.",
                "Destacando a eficiência de limpeza do produto (apelo de consumo) e vinculando-a à ausência de impacto poluente (apelo sustentável).",
                "Proibindo o uso de máquinas de lavar em dias de sol pleno nas cidades do interior.",
                "Afirmando que o sabão líquido foi extraído diretamente de geleiras da Antártida.",
                "Ameaçando os consumidores que comprarem produtos concorrentes de empresas estrangeiras."
            ],
            "Alternativa (B).",
            "Examinar a estratégia híbrida contemporânea do marketing sustentável idôneo.",
            "Constatar a conjugação harmoniosa entre a promessa de performance funcional e o compromisso ético com a preservação dos mananciais aquáticos."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão o benefício formativo do estudo do discurso publicitário e da propaganda para o estudante de 6º ano?",
            [
                "Serve apenas para aprender a desenhar logotipos em programas de computador e recortar folhetos.",
                "Prepara o estudante exclusivamente para trabalhar como vendedor de cosméticos e calçados em lojas.",
                "Desenvolve a competência crítica de decodificar recursos persuasivos e visuais, resistir ao consumismo impulsivo e atuar com consciência ética e cidadã na sociedade.",
                "Substitui a necessidade de estudar os conceitos de sintaxe, morfologia e pontuação da língua portuguesa.",
                "Garante que todos os alunos devam comprar os mesmos produtos recomendados pelos professores em sala."
            ],
            "Alternativa (C).",
            "Sintetizar os objetivos centrais da BNCC relativos ao campo publicitário, multiletramentos e consumo consciente.",
            "Reconhecer que decifrar a semiótica da persuasão emancipa o jovem da manipulação mercadológica, forjando uma postura cidadã lúcida, autônoma e ética."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF67LP08 | dificuldade: {dif} | objeto: textos-publicitarios-propaganda-persuasao -->\n"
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
- CARVALHO, Nelly de. **Publicidade: A Linguagem da Sedução**. 3. ed. São Paulo: Ática, 2006.
- PINHO, J. B. **Comunicação em Marketing: Princípios da Comunicação Mercadológica e Publicitária**. 8. ed. Campinas: Papirus, 2011.
- SANDMANN, Antônio José. **A Linguagem da Propaganda**. 6. ed. São Paulo: Contexto, 2003.
- VESTERGARD, Torben; SCHRODER, Kim. **A Linguagem da Propaganda**. São Paulo: Martins Fontes, 2000.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

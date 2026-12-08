# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 25: Intertextualidade, Polifonia e Dialogismo Discursivo
Ensino Médio - Língua Portuguesa - Volume Único (Eixo II: Produção Textual, Retórica e Redação ENEM)
Gabarito balanceado: exatamente 12 A, 12 B, 12 C, 12 D, 12 E (Total: 60 questões)
"""

import os
import re
import sys
import subprocess

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# 60 questões atômicas no padrão-ouro da Educamob
questoes = [
    # -------------------------------------------------------------
    # NÍVEL BÁSICO (Questões 1 a 20)
    # -------------------------------------------------------------
    {
        "id": "q01",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A intertextualidade é o diálogo que se estabelece entre dois ou mais textos no universo cultural. Assinale a alternativa que define com precisão esse fenômeno.",
        "alternativas": {
            "a": "Relação dialógica em que um texto retoma, cita, recria ou alude a elementos formais ou temáticos de outro texto pré-existente.",
            "b": "Erro de digitação e formatação gráfica cometido por diagramadores na publicação de livros didáticos escolares.",
            "c": "Regra gramatical prescritiva que impede a utilização de sinônimos em parágrafos de desenvolvimento dissertativo.",
            "d": "Classificação exclusiva dos textos legislativos federais que tratam da regulação dos transportes coletivos.",
            "e": "Divisão matemática dos parágrafos de um ensaio acadêmico em exatamente vinte e quatro sílabas poéticas."
        },
        "gabarito": "a",
        "resolucao": "A intertextualidade manifesta-se sempre que um texto dialoga com outro (ou vários outros), absorvendo, parodiando, parafraseando ou referenciando discursos que já circulam na memória cultural da humanidade."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A intertextualidade explícita caracteriza-se pela identificação direta da fonte original. Assinale o período que exemplifica a intertextualidade explícita.",
        "alternativas": {
            "a": "Como alertava o educador Paulo Freire em Pedagogia da Autonomia: 'Ensinar não é transferir conhecimento, mas criar as possibilidades para a sua própria produção'.",
            "b": "Havia uma pedra muito dura e cinzenta no meio do caminho daquele rapaz que caminhava distraído pela calçada.",
            "c": "O jovem sentia-se um verdadeiro Dom Quixote lutando sozinho contra os moinhos de vento da burocracia diária.",
            "d": "Minha terra tem palmeiras verdejantes onde cantam pássaros de penas coloridas que encantam os turistas.",
            "e": "Eles navegaram por mares nunca antes navegados em busca de riquezas e especiarias no oriente distante."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', a citação direta cita nominalmente o autor ('Paulo Freire'), indica a obra fonte ('Pedagogia da Autonomia') e transcreve o texto literal entre aspas, configurando a intertextualidade explícita canônica."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Diferentemente da explícita, a intertextualidade implícita depende da bagagem cultural do leitor para ser decodificada. Assinale a frase que traz intertextualidade implícita.",
        "alternativas": {
            "a": "Diante de tantos obstáculos burocráticos, percebeu que havia muitas pedras no meio do caminho de sua jornada cívica.",
            "b": "O artigo terceiro da Constituição Federal de 1988 estabelece como objetivo fundamental erradicar a pobreza.",
            "c": "O sociólogo Zygmunt Bauman escreveu o livro Modernidade Líquida para analisar as relações passageiras na sociedade.",
            "d": "Segundo a tabela oficial do censo demográfico, a taxa de fecundidade caiu em todas as regiões brasileiras.",
            "e": "De acordo com as normas da ABNT, as citações diretas longas devem receber recuo de quatro centímetros da margem."
        },
        "gabarito": "a",
        "resolucao": "A expressão 'muitas pedras no meio do caminho' remete implicitamente ao célebre poema de Carlos Drummond de Andrade, sem citar o nome do autor ou o título do poema, exigindo repertório compartilhado do leitor."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A paráfrase consiste em reescrever um texto-fonte utilizando outras palavras, preservando o sentido original. Assinale a alternativa que define a paráfrase legítima.",
        "alternativas": {
            "a": "Recriação textual que reafirma a ideia do texto original com novo arranjo vocabular e sintático, mantendo a mensagem conceitual de partida.",
            "b": "Imitação cômica e debochada destinada a ridicularizar e desmoralizar o autor do texto primitivo.",
            "c": "Cópia literal disfarçada de parágrafos inteiros com o propósito de burlar detectores de plágio em vestibulares.",
            "d": "Supressão de todas as palavras substantivas em favor de orações coordenadas sindéticas explicativas.",
            "e": "Conversão de um romance em prosa em uma lista de compras para a merenda de escolas públicas."
        },
        "gabarito": "a",
        "resolucao": "Na paráfrase, o enunciador diz o mesmo conteúdo com outras palavras: confirma e reafirma a voz original em um novo registro discursivo, sem ironia e sem alteração da tese de base."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A paródia caracteriza-se por uma atitude de subversão, humor ou crítica em relação ao texto parodiado. Assinale a frase que expressa uma paródia da célebre 'Canção do Exílio'.",
        "alternativas": {
            "a": "'Minha terra tem palmares / Onde gorjeia o mar / Os passarinhos daqui / Não cantam como os de lá' (Oswald de Andrade).",
            "b": "'Minha terra tem palmeiras, / Onde canta o Sabiá; / As aves, que aqui gorjeiam, / Não gorjeiam como lá' (Gonçalves Dias).",
            "c": "'Um galo sozinho não tece uma manhã: / ele precisará sempre de outros galos' (João Cabral de Melo Neto).",
            "d": "'No meio do caminho tinha uma pedra / tinha uma pedra no meio do caminho' (Carlos Drummond de Andrade).",
            "e": "'Amor é fogo que arde sem se ver; / É ferida que dói e não se sente' (Luís de Camões)."
        },
        "gabarito": "a",
        "resolucao": "No 'Canto de Regresso à Pátria', Oswald de Andrade parodia Gonçalves Dias: troca 'palmeiras' por 'palmares' (evocando o quilombo e a resistência negra) e desconcerta o lirismo romântico ingênuo com ironia modernista."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A alusão é uma referência figurada e rápida a um personagem, evento histórico ou mito consagrado. Assinale o enunciado que contém uma alusão mitológica clássica.",
        "alternativas": {
            "a": "A arrogância desmedida do jovem executivo foi o seu verdadeiro calcanhar de Aquiles nas negociações empresariais.",
            "b": "O diretor da escola marcou uma reunião extraordinária com todos os professores no auditório central.",
            "c": "A comissão avaliadora divulgou o resultado do concurso literário no mural de avisos da universidade.",
            "d": "Os atletas treinaram intensamente durante toda a semana para conquistarem a vitória no clássico regional.",
            "e": "A leitura diária de jornais permite que os cidadãos acompanhem os acontecimentos políticos do país."
        },
        "gabarito": "a",
        "resolucao": "A expressão 'calcanhar de Aquiles' é uma alusão ao herói da Guerra de Troia, simbolizando o ponto fraco ou vulnerável de uma pessoa, mobilizando a mitologia grega compartilhada."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "O pastiche diferencia-se da paródia e da paráfrase por um traço estilístico marcante. Define-se o pastiche como:",
        "alternativas": {
            "a": "a imitação deliberada do estilo verbal, vocabulário e maneirismos de determinado autor ou época histórica, sem intuito necessariamente destrutivo ou satírico.",
            "b": "a cópia criminosa de artigos de internet com o propósito de obter vantagens financeiras imediatas.",
            "c": "a criação de uma língua totalmente nova desprovida de qualquer contato com o vocabulário português.",
            "d": "a redução de um poema épico em doze cantos a um único provérbio popular de domínio público.",
            "e": "o uso exclusivo de ilustrações visuais coloridas para substituir a necessidade da linguagem verbal."
        },
        "gabarito": "a",
        "resolucao": "O pastiche opera pela recriação mimética de um estilo: escrever um conto 'à maneira de Machado de Assis' ou pintar 'ao estilo de Van Gogh' homenageia a linguagem de um mestre sem pretensão de satirizá-lo."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Para o pensador russo Mikhail Bakhtin, o dialogismo é o princípio vital da linguagem humana. De acordo com essa perspectiva teórica:",
        "alternativas": {
            "a": "todo enunciado responde a enunciados anteriores e antecipa respostas futuras em uma cadeia infinita de comunicação social.",
            "b": "a fala humana só atinge a perfeição quando o indivíduo isola-se da sociedade e recusa o contato com outras pessoas.",
            "c": "as palavras pertencem com exclusividade aos governantes que redigem os dicionários oficiais do Estado.",
            "d": "a linguagem foi inventada por máquinas eletrônicas para controlar as vontades e sentimentos das massas populares.",
            "e": "o sentido de um texto é estático e fecha-se definitivamente assim que o autor coloca o ponto final no manuscrito."
        },
        "gabarito": "a",
        "resolucao": "O dialogismo bakhtiniano ensina que ninguém fala do vazio: nosso discurso é um elo em uma cadeia ininterrupta. Nós respondemos a discursos que vieram antes de nós e falamos já imaginando a resposta de quem nos ouve."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "O conceito de polifonia refere-se à presença de múltiplas vozes no interior de um mesmo texto. Assinale o gênero discursivo em que a polifonia é indispensável por dever profissional.",
        "alternativas": {
            "a": "A reportagem jornalística investigativa, que confronta depoimentos de autoridades, peritos e cidadãos atingidos.",
            "b": "O diário íntimo pessoal trancado a chave no qual o adolescente registra confissões privadas secretas.",
            "c": "O monólogo dramático interior em que uma personagem isolada reflete silenciosamente sobre seu destino.",
            "d": "A bula de remédio padronizada que descreve quimicamente os princípios ativos do produto farmacêutico.",
            "e": "O regulamento de trânsito que estipula os limites máximos de velocidade permitidos nas rodovias federais."
        },
        "gabarito": "a",
        "resolucao": "Na reportagem investigativa ética, a polifonia é mandatória: o jornalista deve ouvir e cotejar diferentes vozes sociais (governo, empresas, especialistas e vítimas), permitindo que a multiplicidade de visões componha o quadro informativo."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A publicidade contemporânea recorre constantemente à intertextualidade visual e verbal. Assinale a finalidade primordial dessa estratégia no anúncio comercial.",
        "alternativas": {
            "a": "Atrair a atenção do consumidor mediante o reconhecimento imediato de um ícone cultural consagrado, gerando empatia e valorizando a marca.",
            "b": "Comprovar que a agência de publicidade não dispõe de desenhistas capacitados para criar ilustrações originais.",
            "c": "Forçar o consumidor a prestar vestibulares para testar seus conhecimentos em história da arte renascentista.",
            "d": "Impedir que pessoas de baixa renda compreendam a mensagem veiculada nos painéis eletrônicos urbanos.",
            "e": "Substituir os produtos à venda nas prateleiras dos supermercados por réplicas de gesso de esculturas gregas."
        },
        "gabarito": "a",
        "resolucao": "Ao recriar a Mona Lisa de Da Vinci ou o quadro O Grito de Munch para promover um produto, o publicitário aciona a memória afetiva e cultural do público: o prazer do reconhecimento gera simpatia imediata pela marca."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Na Música Popular Brasileira (MPB), grandes compositores dialogam com a lírica clássica. Assinale a alternativa que exemplifica a intertextualidade na canção 'Monte Castelo', da banda Legião Urbana.",
        "alternativas": {
            "a": "A fusão lírica entre o soneto clássico de Luís de Camões ('Amor é fogo...') e o capítulo treze da Primeira Carta aos Coríntios do apóstolo Paulo.",
            "b": "A cópia literal de uma marcha carnavalesca da década de trinta do século vinte sem identificação dos compositores.",
            "c": "A transcrição de trechos do Código Penal brasileiro que regulam os crimes contra a honra e a moral pública.",
            "d": "O diálogo cômico entre dois palhaços de circo sobre a vida simples no interior do sertão nordestino.",
            "e": "A leitura declamada de receitas culinárias tradicionais da cozinha portuguesa do século dezoito."
        },
        "gabarito": "a",
        "resolucao": "Em 'Monte Castelo', Renato Russo entrelaça com maestria a poesia lírica camoniana ('Amor é fogo que arde sem se ver') ao texto bíblico paulino ('Ainda que eu falasse a língua dos homens... e não tivesse amor'), criando um clássico da intertextualidade poética."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A citação direta em textos acadêmicos deve obedecer a regras estritas de integridade intelectual. Assinale o procedimento correto segundo o padrão formal.",
        "alternativas": {
            "a": "Reproduzir fielmente as palavras do autor original, delimitando-as entre aspas e indicando autor, ano e página da publicação.",
            "b": "Alterar as palavras do autor sem avisar o leitor e assinar o parágrafo como se a ideia fosse de criação própria.",
            "c": "Traduzir o texto para uma língua estrangeira fictícia para impedir a checagem das referências bibliográficas.",
            "d": "Omitir o nome do autor original quando este pertencer a uma instituição universitária concorrente.",
            "e": "Inserir gírias e expressões chulas no meio da citação clássica para modernizar o pensamento do pensador antigo."
        },
        "gabarito": "a",
        "resolucao": "A citação direta exige rigor absoluto: reproduz o texto exato entre aspas (ou com recuo se longa), acompanhado da fonte documental fidedigna (sobrenome do autor, data e página da obra), respeitando o direito autoral."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "O plágio acadêmico e literário é uma infração grave que viola a ética e a legislação de direitos autorais. Configura-se o plágio quando o redator:",
        "alternativas": {
            "a": "apropria-se de frases, parágrafos ou ideias formuladas por outra pessoa, apresentando-as como se fossem de sua própria autoria.",
            "b": "cita devidamente a fonte consultada indicando autor, obra, ano e número da página de onde o trecho foi extraído.",
            "c": "elabora uma paródia com o objetivo de satirizar um evento social de interesse público e notório.",
            "d": "recomenda livros de literatura brasileira clássica aos seus colegas de classe durante a aula de redação.",
            "e": "utiliza dicionários da língua portuguesa para tirar dúvidas sobre a acentuação correta de palavras oxítonas."
        },
        "gabarito": "a",
        "resolucao": "O plágio é a apropriação desonesta do trabalho alheio: copiar textos, estruturas ou ideias de outros e assinar como se fossem originais constitui fraude intelectual grave e violação legal."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A 'Canção do Exílio', de Gonçalves Dias, é um dos poemas mais intertextualizados da literatura de língua portuguesa. Assinale a razão central dessa fecundidade intertextual.",
        "alternativas": {
            "a": "O poema cristalizou símbolos fundamentais da identidade nacional (palmeiras, sabiá), servindo de matriz de confronto para as gerações posteriores.",
            "b": "O poema foi adotado como hino de guerra militar obrigatório por todas as nações do continente americano.",
            "c": "O autor proibiu que outros poetas escrevessem versos sobre a natureza tropical sem o pagamento de tributos régios.",
            "d": "A obra consiste em um manual técnico de botânica sobre as espécies de palmeiras nativas do Maranhão.",
            "e": "O poema é a única criação literária em verso decassílabo produzida no período colonial brasileiro."
        },
        "gabarito": "a",
        "resolucao": "Ao consagrar os símbolos líricos da pátria idealizada ('palmeiras', 'sabiá'), o poema converteu-se no arquitexto da brasilidade: cada nova geração (Romantismo, Modernismo, Ditadura) revisitou o poema para celebrar ou contestar a realidade do país."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Na cultura digital contemporânea, os 'memes' operam como uma usina contínua de intertextualidade. A compreensão de um meme depende fundamentalmente de:",
        "alternativas": {
            "a": "o internauta reconhecer a imagem original ou o evento de referência sobre o qual o novo texto irônico foi sobreposto.",
            "b": "o usuário possuir diploma de pós-graduação em engenharia de telecomunicações e programação de computadores.",
            "c": "as postagens serem autorizadas previamente por um comitê de diplomatas internacionais em Genebra.",
            "d": "todas as palavras estarem redigidas em língua latina medieval com rimas consoantes perfeitas.",
            "e": "o leitor imprimir a imagem em papel fotográfico fosco antes de compartilhá-la nos aplicativos de mensagens."
        },
        "gabarito": "a",
        "resolucao": "O meme é pura intertextualidade participativa: seu humor reside na recombinação de uma cena ou foto conhecida com uma legenda nova inusitada. Quem não conhece a referência original não consegue rir ou entender o sentido."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A epígrafe é uma citação curta posicionada no início de uma obra ou capítulo. Sua principal função intertextual consiste em:",
        "alternativas": {
            "a": "estabelecer um diálogo inicial que sinaliza o tom temático, filosófico ou poético do livro que se vai ler.",
            "b": "listar os nomes civis de todas as pessoas que compraram o livro durante o lançamento oficial na livraria.",
            "c": "resumir em detalhes o enredo dos últimos três capítulos para poupar o tempo de leitura dos estudantes.",
            "d": "declarar que o autor renuncia aos direitos autorais da publicação em favor de entidades assistenciais.",
            "e": "apresentar os recibos de pagamento dos custos de impressão cobrados pela indústria gráfica responsável."
        },
        "gabarito": "a",
        "resolucao": "A epígrafe atua como bússola intertextual na soleira do texto: ao citar um autor anterior, o escritor evoca uma filiação cultural e dá ao leitor a chave de leitura profunda da obra que está começando."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A intertextualidade intersemiótica ocorre quando a relação dialógica estabelece-se entre diferentes sistemas de signos. Assinale o exemplo que ilustra essa modalidade.",
        "alternativas": {
            "a": "Um poema escrito por Vinicius de Moraes inspirado na contemplação do quadro 'Guernica', de Pablo Picasso.",
            "b": "Um artigo acadêmico que cita trechos de outro artigo acadêmico publicado no mesmo periódico científico.",
            "c": "Uma conversa telefônica entre dois amigos comentando sobre o resultado de um jogo de futebol amador.",
            "d": "Um dicionário que apresenta a definição etimológica de palavras de origem grega e hebraica antiga.",
            "e": "Um edital de concurso que transcreve os artigos da constituição sobre os direitos do funcionalismo."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', temos o diálogo entre a linguagem visual das artes plásticas (a pintura Guernica) e a linguagem verbal da poesia (o poema de Vinicius), caracterizando a intertextualidade intersemiótica (entre diferentes semioses)."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Na redação do ENEM, a Competência 2 avalia o uso de repertório sociocultural. Para que o repertório seja considerado 'legitimado', é indispensável que o candidato:",
        "alternativas": {
            "a": "vincule a referência a conceitos, autores, obras ou fatos respaldados por áreas formais do saber (como história, filosofia, sociologia, arte).",
            "b": "mencione conversas informais tidas com parentes durante o café da manhã de domingo na sua casa.",
            "c": "invente nomes de cientistas estrangeiros com o propósito de demonstrar erudição fictícia na folha de prova.",
            "d": "copie integralmente as frases do texto motivador sem adicionar nenhum vocábulo próprio ao parágrafo.",
            "e": "utilize gírias de redes sociais para explicar teorias da física quântica e da mecânica clássica."
        },
        "gabarito": "a",
        "resolucao": "Um repertório é legitimado na grade do ENEM quando remete com precisão a fontes e conhecimentos formais chancelados pelo saber humano (filósofos, obras de arte, leis, eventos históricos, dados oficiais de órgãos de pesquisa)."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A capacidade de reconhecer e interpretar intertextos depende diretamente da formação do leitor. Essa competência amplia-se na medida em que o leitor:",
        "alternativas": {
            "a": "expande sua bagagem cultural por meio da leitura diversificada de literatura, cinema, história, ciências e artes visuais.",
            "b": "restringe suas leituras exclusivamente aos posts rápidos e vídeos virais curtos nas redes sociais digitais.",
            "c": "recusa o contato com clássicos do passado sob a alegação de que toda obra antiga é irrelevante para o presente.",
            "d": "memoriza apenas fórmulas prontas de introdução e conclusão vendidas em apostilas de vestibulares na internet.",
            "e": "evita ler jornais e revistas informativas para não contaminar a sua pureza espiritual com debates cívicos."
        },
        "gabarito": "a",
        "resolucao": "A intertextualidade vive na memória do leitor: quanto mais lemos, assistimos e refletimos sobre a cultura humana, mais conexões invisíveis, ironias e diálogos subterrâneos somos capazes de enxergar nos textos do nosso tempo."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A expressão popular 'abrir a caixa de Pandora' é uma alusão mitológica clássica empregada na vida cotidiana. Seu significado figurado expressa a ação de:",
        "alternativas": {
            "a": "desencadear de forma imprevista uma sucessão incontrolável de problemas, males e dilemas complexos na realidade.",
            "b": "presentear amigos queridos com caixas artesanais de doces finos em datas festivas de aniversário.",
            "c": "organizar os livros didáticos da biblioteca escolar em prateleiras metálicas protegidas da umidade.",
            "d": "solicitar a abertura oficial de uma nova conta bancária para guardar economias de trabalho voluntário.",
            "e": "comprar brinquedos educativos em lojas infantis para doar a abrigos comunitários no dia das crianças."
        },
        "gabarito": "a",
        "resolucao": "Segundo o mito grego, Pandora abriu uma ânfora proibida, espalhando todas as desgraças pelo mundo e retendo apenas a esperança. A alusão 'abrir a caixa de Pandora' significa deflagrar crises e males imprevisíveis."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A linguista e filósofa Julia Kristeva cunhou o termo 'intertextualidade' na década de 1960 a partir da leitura das teses de Mikhail Bakhtin. Na formulação de Kristeva, todo texto é compreendido como:",
        "alternativas": {
            "a": "um mosaico de citações, no qual qualquer texto se constrói como absorção e transformação de outros textos que o antecederam.",
            "b": "uma criação pura e solitária brotada espontaneamente da mente genial de um escritor sem nenhuma influência externa.",
            "c": "um documento burocrático que só adquire validade após ser carimbado por tabeliães de cartórios públicos oficiais.",
            "d": "um cálculo probabilístico executado por máquinas de telegrafia sem a intervenção da sensibilidade de seres humanos.",
            "e": "uma colagem desordenada de letras impressas sem qualquer conexão com a história ou com a cultura de uma sociedade."
        },
        "gabarito": "a",
        "resolucao": "Kristeva formulou a célebre metáfora do texto como mosaico: 'todo texto se constrói como um mosaico de citações, todo texto é absorção e transformação de um outro texto', consagrando o conceito de intertextualidade nos estudos literários."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em 'Palimpsestos', o teórico Gérard Genette propõe uma tipologia das relações de transcendência textual (transtextualidade). A relação de 'hipertextualidade' define-se como:",
        "alternativas": {
            "a": "a relação que une um texto derivado (hipertexto) a um texto anterior (hipotexto), sobre o qual ele se enxerta por transformação ou imitação.",
            "b": "a presença literal e explícita de citações entre aspas incluídas no corpo de uma tese acadêmica universitária.",
            "c": "o comentário crítico explicativo que analisa uma obra literária em periódicos de jornalismo cultural especializado.",
            "d": "a relação entre o texto central e seus elementos marginais como títulos, epígrafes, prefácios e orelhas de livros.",
            "e": "a classificação que enquadra um texto em determinado gênero literário canônico como comédia ou tragédia."
        },
        "gabarito": "a",
        "resolucao": "Na teoria de Genette, hipertextualidade é a relação entre o hipotexto (texto-base original) e o hipertexto (texto segundo gerado a partir dele por transformação direta - como a paródia - ou por imitação de estilo - como o pastiche)."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "O Modernismo brasileiro de 1922 fez da intertextualidade antropofágica uma de suas maiores armas estéticas e políticas. No 'Manifesto Antropófago' (1928), Oswald de Andrade propunha:",
        "alternativas": {
            "a": "devorar criticamente a cultura europeia colonizadora para digeri-la e reelaborá-la com base na identidade autêntica e transgressora brasileira.",
            "b": "recusar qualquer influência da cultura estrangeira e isolar o Brasil de todas as trocas intelectuais internacionais.",
            "c": "imitar escrupulosamente a gramática e os modelos literários portugueses para obter prestígio nas cortes europeias.",
            "d": "abolir todas as manifestações artísticas populares do país em favor da pintura neoclássica e da música sacra medieval.",
            "e": "proibir a publicação de poemas que utilizassem linguagem livre ou referências à cultura indígena e afro-brasileira."
        },
        "gabarito": "a",
        "resolucao": "A Antropofagia oswaldiana ('Tupi or not tupi that is the question') é o ápice da intertextualidade crítica: não é imitação subserviente nem rejeição ingênua; é 'comer' o outro (as vanguardas europeias, a tradição ocidental) e transformá-lo em arte revolucionária genuinamente brasileira."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Na redação do ENEM, a paráfrase produtiva dos textos motivadores difere essencialmente da cópia pura. Assinale a alternativa que explica essa diferença na avaliação da prova.",
        "alternativas": {
            "a": "A paráfrase assimila as ideias da coletânea e as reelabora em uma nova estrutura sintática integrada ao projeto de texto autoral, ao passo que a cópia repete sequências literais desclassificadas na contagem de linhas.",
            "b": "A cópia literal é permitida desde que o candidato transcreva os textos motivadores com caneta de tinta vermelha na folha de prova.",
            "c": "A paráfrase zera a nota da redação porque as regras do exame proíbem que o estudante leia os textos motivadores da proposta.",
            "d": "Tanto a cópia quanto a paráfrase são punidas com anulação sumária da prova pela coordenação nacional do exame vestibular.",
            "e": "A cópia de parágrafos dos textos de apoio garante nota máxima automática na Competência 2 por demonstrar fidelidade ao tema."
        },
        "gabarito": "a",
        "resolucao": "Linhas copiadas literalmente dos textos motivadores são desconsideradas pelos corretores na contagem de linhas. A paráfrase crítica, por outro lado, dialoga com os dados da proposta, reescrevendo-os com vocabulário próprio e integrando-os à argumentação autônoma do autor."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em 'Problemas da Poética de Dostoiévski', Mikhail Bakhtin conceitua o 'romance polifônico'. Essa inovação estética do escritor russo caracteriza-se por:",
        "alternativas": {
            "a": "criar personagens com consciências plenamente autônomas que dialogam e confrontam o autor em pé de igualdade, recusando o monologismo autoritário.",
            "b": "escrever romances que deveriam ser obrigatoriamente cantados por corais sinfônicos nas óperas de São Petersburgo.",
            "c": "impor uma voz moralista única na qual o narrador julga e condena previamente todas as ações dos protagonistas do enredo.",
            "d": "eliminar todas as personagens femininas da trama para valorizar exclusivamente os debates entre generais de infantaria.",
            "e": "utilizar uma única palavra repetida exaustivamente ao longo de todas as páginas para produzir efeito sonoro hipnótico."
        },
        "gabarito": "a",
        "resolucao": "No romance polifônico bakhtiniano, o autor não é um tirano que manipula fantoches; ele cria um coro de vozes autônomas e vivas (Raskólnikov, Ivan Karamázov) que defendem suas ideias com vigor e debatem livremente entre si e com o criador."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A célebre campanha publicitária da palha de aço Bombril recriou a pintura Mona Lisa de Leonardo da Vinci, mantendo a postura clássica da modelo renascentista com o rosto do garoto-propaganda da marca. Esse anúncio configura:",
        "alternativas": {
            "a": "intertextualidade intersemiótica com traços paródicos, utilizando a reverência de uma obra de arte universal para gerar humor e simpatia imediata à marca comercial.",
            "b": "plágio criminoso passível de processo internacional impetrado pelo governo francês perante o Tribunal da Haia.",
            "c": "um quadro renascentista autêntico pintado no século dezesseis na cidade de Florença por artistas italianos.",
            "d": "uma infração gravíssima aos manuais de desenho técnico que proíbem o uso de cores vivas em embalagens de produtos de limpeza.",
            "e": "um texto puramente dissertativo-argumentativo sem qualquer manifestação de recursos visuais ou expressivos."
        },
        "gabarito": "a",
        "resolucao": "Trata-se de um clássico da publicidade brasileira: intertextualidade intersemiótica e paródica que pega uma obra-prima sagrada da história da arte (La Gioconda) e a recria com humor inteligente para humanizar a marca e consagrar o produto no imaginário popular."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A norma da ABNT NBR 10520 regulamenta as citações em documentos acadêmicos. Assinale a regra correta para citações diretas com mais de três linhas no corpo do trabalho.",
        "alternativas": {
            "a": "Devem ser destacadas em parágrafo próprio com recuo de quatro centímetros da margem esquerda, fonte menor, espaçamento simples e sem aspas.",
            "b": "Devem permanecer no corpo normal do parágrafo, entre aspas duplas, com a mesma fonte e espaçamento duplo entre linhas.",
            "c": "Devem ser escritas em versos livres com rimas alternadas para demonstrar a sensibilidade artística do pesquisador acadêmico.",
            "d": "Devem ser redigidas à mão com caneta esferográfica azul em notas de rodapé coladas na margem superior da folha.",
            "e": "Devem ser omitidas do texto e substituídas por links de páginas da internet que comercializam monografias prontas."
        },
        "gabarito": "a",
        "resolucao": "Segundo a NBR 10520 da ABNT, citações diretas longas (com mais de três linhas) devem ter destaque visual rigoroso: recuo de 4 cm da margem esquerda, tamanho de fonte reduzido (geralmente tamanho 10), entrelinhas simples e supressão das aspas."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Na cultura hip-hop, o recurso do 'sample' (recorte de um trecho musical gravado anteriormente que é inserido em uma nova base de rap) constitui um exemplo marcante de:",
        "alternativas": {
            "a": "intertextualidade sonora e musical, na qual a memória histórica de canções antigas ressurge ressignificada pela batida e pela rima contemporânea.",
            "b": "falha na execução dos instrumentos musicais provocada por ruídos de estática nos amplificadores de som do estúdio.",
            "c": "cópia mecânica sem criatividade que comprova a incapacidade dos DJs de compor harmonias musicais inéditas.",
            "d": "violação terminante das regras de afinação estabelecidas pelo Conservatório Nacional de Música Erudita.",
            "e": "técnica de gravação exclusiva de fitas magnéticas analógicas da década de cinquenta do século passado."
        },
        "gabarito": "a",
        "resolucao": "O sample no hip-hop (como os Racionais MC's sampleando Tim Maia ou Cassiano) é intertextualidade pura: pinça uma memória sonora afetiva da música negra/popular e a insere como alicerce de uma nova denúncia social contemporânea."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A distinção teórica entre 'intertextualidade' e 'interdiscursividade' fundamenta-se no seguinte critério analítico:",
        "alternativas": {
            "a": "A intertextualidade refere-se à relação material observável entre textos concretos; a interdiscursividade opera no plano ideológico e social mais amplo entre formações discursivas concorrentes.",
            "b": "A intertextualidade aplica-se exclusivamente a filmes de cinema, enquanto a interdiscursividade é restrita a sonetos líricos barrocos.",
            "c": "Não há nenhuma distinção teórica real, sendo ambos os conceitos sinônimos inventados para dificultar o aprendizado dos alunos.",
            "d": "A interdiscursividade exige a presença obrigatória de imagens coloridas na capa de todos os livros didáticos de português.",
            "e": "A intertextualidade ocorre somente na modalidade oral da língua e a interdiscursividade na modalidade escrita formal."
        },
        "gabarito": "a",
        "resolucao": "A intertextualidade dá-se entre textos tangíveis (citações, alusões, paródias). A interdiscursividade é mais profunda: diz respeito à circulação de ideologias, valores e vozes de diferentes esferas (o discurso religioso infiltrando o político, o discurso médico na publicidade)."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A Lei de Direitos Autorais brasileira (Lei nº 9.610/98, art. 47) prevê que 'são livres as paráfrases e paródias, desde que não forem verdadeiras reproduções da obra originária nem lhe implicarem descrédito'. Essa garantia legal protege:",
        "alternativas": {
            "a": "a liberdade de criação artística, o humor e a crítica social, reconhecendo que a recriação autoral de obras é legítima na cultura democrática.",
            "b": "a apropriação desonesta de teses científicas sem identificação dos autores originais para enriquecimento ilícito.",
            "c": "o monopólio eterno das corporações de entretenimento sobre todas as ideias já imaginadas pela mente humana.",
            "d": "a proibição de que escritores contemporâneos leiam livros publicados antes da promulgação da lei de 1998.",
            "e": "a criminalização de qualquer apresentação teatral de humor em território municipal ou estadual soberano."
        },
        "gabarito": "a",
        "resolucao": "O legislador brasileiro protegeu a paródia e a paráfrase como manifestações sagradas da liberdade de expressão e da criatividade artística: criar humor, sátira ou novas reflexões a partir de obras consagradas não viola direito autoral, é vital à cultura viva."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A desconstrução de contos de fadas na animação 'Shrek' (como príncipes vaidosos e ogros acolhedores) utiliza a intertextualidade para produzir o seguinte efeito discursivo:",
        "alternativas": {
            "a": "subverter os clichês maniqueístas tradicionais (beleza = bondade; feiura = maldade), promovendo reflexão crítica e divertida sobre aparências e diversidade.",
            "b": "reafirmar que apenas pessoas de linhagem aristocrática nobre possuem o direito de viver felizes para sempre.",
            "c": "banir a literatura clássica infantil de todas as creches e escolas de educação infantil do planeta.",
            "d": "comprovar que os contos dos Irmãos Grimm não possuíam valor literário antes da produção do filme em computação gráfica.",
            "e": "eliminar qualquer manifestação de humor ou afeto em obras cinematográficas destinadas a jovens e adultos."
        },
        "gabarito": "a",
        "resolucao": "A saga 'Shrek' é uma magistral paródia intertextual: subverte todos os arquétipos dos contos de fadas (o monstro verde é o herói sensível; a princesa prefere ser ogra; o príncipe perfeito é cruel e egoísta), desmontando estereótipos com inteligência e encanto."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em 'Grande Sertão: Veredas', Guimarães Rosa dialoga profundamente com a tradição mística e bíblica ocidental. O dilema de Riobaldo sobre a existência do diabo e o pacto nas Veredas Mortas recupera intertextualmente o mito de:",
        "alternativas": {
            "a": "Fausto, personagem clássico de Goethe e da lenda renascentista que negocia sua alma em troca de poder e conhecimento no mundo terreno.",
            "b": "Prometeu Acorrentado, que roubou o fogo sagrado dos deuses do Olimpo para presentear os mortais na Grécia antiga.",
            "c": "Narciso, que definhou à beira da fonte de água límpida encantado com a contemplação da própria imagem física refletida.",
            "d": "Édipo Rei, que decifrou o enigma da esfinge de Tebas e cumpriu a profecia trágica anunciada pelo oráculo de Delfos.",
            "e": "Ícaro, cujas asas de cera derreteram ao voar excessivamente próximo aos raios ardentes do sol radiante."
        },
        "gabarito": "a",
        "resolucao": "O drama existencial de Riobaldo ('o diabo na rua, no meio do redemoinho') recria a matriz do mito fáustico (Fausto de Goethe/Marlowe): o pacto com as forças do mal para vencer o inimigo e a angústia eterna sobre se o pacto realmente ocorreu ou se 'o diabo não há, o que há é o homem humano'."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Na arquitetura do texto acadêmico, as notas de rodapé cumprem uma função paratextual e metatextual indispensável. Essas notas servem para:",
        "alternativas": {
            "a": "abrigar digressões conceituais, referências suplementares, comentários secundários e diálogos com outros autores sem poluir o corpo principal da argumentação.",
            "b": "esconder os dados estatísticos que desmentem as conclusões apresentadas nos parágrafos do relatório de pesquisa.",
            "c": "descrever em versos líricos o cardápio das refeições servidas aos professores durante os congressos universitários.",
            "d": "substituir integralmente a introdução e a conclusão de monografias e teses de pós-graduação acadêmica.",
            "e": "inserir mensagens codificadas em linguagem binária para comunicação secreta entre os assistentes laboratoriais."
        },
        "gabarito": "a",
        "resolucao": "As notas de rodapé são o espaço nobre da paratextualidade e do diálogo entre pares: desdobram filiações teóricas, indicam edições comparadas e aprofundam debates conceituais sem quebrar a fluidez e a elegância da leitura principal."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "O fenômeno das 'fanfics' (fan fictions) na cultura digital juvenil representa uma nova fronteira da intertextualidade participativa. Essa prática manifesta-se quando os leitores:",
        "alternativas": {
            "a": "apropriam-se das personagens, cenários e regras de universos ficcionais consolidados (como Harry Potter ou Marvel) para criarem novas narrativas originais na internet.",
            "b": "compram livros antigos em sebos para revenderem com preços superfaturados em plataformas de comércio virtual.",
            "c": "queimam exemplares de obras clássicas em praças públicas para protestar contra a complexidade das provas de vestibular.",
            "d": "recusam a escrita em língua portuguesa em favor do uso exclusivo de hieróglifos egípcios antigos na comunicação escolar.",
            "e": "processam judicialmente os escritores profissionais por não concordarem com o desfecho final das personagens nos livros."
        },
        "gabarito": "a",
        "resolucao": "As fanfics transformam o leitor de consumidor passivo em coautor ativo: os fãs apropriam-se do hipotexto original e tecem infinitas ramificações hipertextuais nas plataformas digitais (Wattpad, Spirit), exercitando a escrita e a paixão literária."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Na redação do ENEM, a banca examinadora penaliza o chamado 'repertório improdutivo'. Um repertório torna-se improdutivo quando o candidato:",
        "alternativas": {
            "a": "insere uma citação filosófica ou histórica isolada, mas não estabelece nenhuma ponte argumentativa real entre ela e o problema concreto em debate no parágrafo.",
            "b": "cita artigos da Constituição Cidadã de 1988 e os relaciona diretamente com a negligência estatal no acesso à saúde pública.",
            "c": "mobiliza dados oficiais do IBGE para fundamentar a desigualdade de renda entre as diferentes regiões do território brasileiro.",
            "d": "utiliza metáforas literárias consagradas de Machado de Assis para ilustrar as aparências hipócritas nas relações sociais.",
            "e": "apresenta os cinco elementos obrigatórios da proposta de intervenção social com perfeita articulação sintática."
        },
        "gabarito": "a",
        "resolucao": "O repertório torna-se improdutivo quando atua como mero 'enfeite' ou 'citação decorada': o candidato joga 'Bauman disse que o mundo é líquido', mas não explica como a liquidez baumaniana ilumina o tema concreto da prova, perdendo pontos na Competência 2."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em 'Memórias Póstumas de Brás Cubas', a epígrafe do livro traz a célebre dedicatória: 'Ao verme que primeiro roeu as frias carnes do meu cadáver dedico como saudosa lembrança estas memórias póstumas'. Essa dedicatória opera uma intertextualidade irônica com:",
        "alternativas": {
            "a": "as dedicatórias românticas tradicionais da época, que consagravam as obras a mecenas aristocráticos, damas amadas ou deuses divinos, subvertendo solenemente o gênero.",
            "b": "os manuais de microbiologia médica que descrevem a reprodução de parasitas e bactérias nas sepulturas cemiteriais.",
            "c": "o código civil do Império brasileiro que disciplinava o direito das famílias à posse de jazigos perpétuos de mármore.",
            "d": "as orações litúrgicas sacras da missa de réquiem entoadas em latim nos funerais dos imperadores europeus.",
            "e": "as cartas de amor escritas por poetas medievais provençais que cantavam o amor cortês em castelos da França antiga."
        },
        "gabarito": "a",
        "resolucao": "Machado inaugura seu romance desferindo um golpe paródico demolidor: em vez de dedicar o livro a uma donzela, a um ministro ou ao Imperador (como mandava a etiqueta da época), dedica-o ao 'verme' da decomposição, zombando da vaidade de toda a glória humana."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A adaptação cinematográfica de um clássico literário (como 'O Cortiço' de Aluísio Azevedo transportado para o cinema) configura um processo de tradução intersemiótica. Essa transposição pressupõe:",
        "alternativas": {
            "a": "uma recriação estética autônoma que traduz a densidade psicológica e social das palavras em imagens em movimento, luzes, atuações e planos de câmera.",
            "b": "a reprodução estúpida e literal de cada linha do romance com os atores lendo o livro diante de uma parede branca.",
            "c": "a nulidade do texto literário de partida que perde qualquer relevância artística após a estreia do filme nas salas.",
            "d": "a proibição de que o diretor do filme altere qualquer detalhe do figurino ou da ordem das cenas do enredo original.",
            "e": "o pagamento obrigatório de indenizações financeiras aos herdeiros dos personagens fictícios retratados na história."
        },
        "gabarito": "a",
        "resolucao": "Adaptar para o cinema não é xerocar o livro na tela: é tradução intersemiótica criativa (de acordo com Haroldo de Campos e Julio Plaza), em que a matéria verbal do romance é reinventada na matéria audiovisual da linguagem cinematográfica."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "No debate contemporâneo sobre inteligência artificial generativa treinada em milhões de textos protegidos por direitos autorais, teóricos da literatura discutem se a IA pratica plágio ou intertextualidade. O argumento daqueles que a veem como usina de intertextualidade estatística sustenta que:",
        "alternativas": {
            "a": "os modelos de linguagem assimilam padrões, estilos e estruturas de milhões de textos precedentes e os recombinam em novas sequências, operando como uma macro-memória dialógica computacional.",
            "b": "os computadores possuem sentimentos humanos genuínos de compaixão e amor fraterno por todos os poetas clássicos.",
            "c": "as redes neurais eletrônicas copiam o livro de um único escritor vivo e o reproduzem sem alterar nenhuma palavra.",
            "d": "a inteligência artificial foi proibida em todos os países membros da Organização das Nações Unidas para a Educação.",
            "e": "os sistemas computacionais operam exclusivamente em linguagem oral sem nenhuma conexão com textos escritos."
        },
        "gabarito": "a",
        "resolucao": "Na visão de teóricos da cultura digital, a IA é o palimpsesto definitivo: sua 'criatividade' decorre do cálculo estatístico sobre o imenso arquivo de enunciados produzidos pela humanidade (hiper-intertextualidade mecânica), gerando novos debates éticos sobre autoria e remuneração de artistas."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em crônicas jornalísticas de autores contemporâneos como Antônio Prata e Gregório Duvivier, a alusão frequente a memes e debates passageiros das redes sociais produz:",
        "alternativas": {
            "a": "um elo imediato de cumplicidade com o leitor imerso na cibercultura, ancorando a reflexão literária nos impasses tragicômicos da contemporaneidade digital.",
            "b": "um erro imperdoável de estilo que impede a publicação da crônica nos cadernos impressos tradicionais dos jornais.",
            "c": "a transformação da crônica em um manifesto técnico de engenharia de software e inteligência artificial.",
            "d": "a perda definitiva do valor literário do texto em razão da proibição de citar fatos da cultura digital nas artes.",
            "e": "uma quebra das leis federais de telecomunicação que regulam o sigilo das correspondências privadas no país."
        },
        "gabarito": "a",
        "resolucao": "A crônica é o espelho do seu tempo: ao captar o jargão do Twitter/X, o meme da semana ou o meme viral do TikTok, o cronista dialoga com a sensibilidade do leitor digital, transformando a volatilidade do cotidiano em literatura vibrante."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A literatura indígena contemporânea (produzida por autores como Ailton Krenak, Davi Kopenawa e Daniel Munduruku) instaura um diálogo descolonizador com a tradição ocidental ao:",
        "alternativas": {
            "a": "contrapor a cosmovisão ancestral indígena (a Terra como organismo vivo sagrado e sujeito de direitos) à voracidade mercadológica e predatória do modelo de desenvolvimento ocidental.",
            "b": "renunciar ao uso da língua portuguesa para escrever seus livros em línguas mortas da antiguidade greco-romana.",
            "c": "defender que a destruição das florestas tropicais é uma exigência indispensável para o enriquecimento espiritual dos povos.",
            "d": "limitar suas obras à reprodução das cantigas medievais de amor e de amigo de tradição galego-portuguesa.",
            "e": "proibir que leitores não indígenas tenham acesso aos ensaios publicados pelas editoras acadêmicas nacionais."
        },
        "gabarito": "a",
        "resolucao": "Em obras capitais como 'Ideias para Adiar o Fim do Mundo' e 'A Queda do Céu', os pensadores originários usam o livro ocidental para dialogar e desarmar o etnocentrismo branco, apresentando a floresta viva e a sabedoria dos xamãs como salvação para a crise civilizatória global."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - RESOLUÇÃO DETALHADA COM ETAPA 1 E ETAPA 2
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Confronte os seguintes fragmentos líricos:\nI. 'Minha terra tem palmeiras, / Onde canta o Sabiá; / As aves, que aqui gorjeiam, / Não gorjeiam como lá.' (Gonçalves Dias, 1843)\nII. 'Minha terra tem palmares / Onde gorjeia o mar / Os passarinhos daqui / Não cantam como os de lá.' (Oswald de Andrade, 1924)\nSob a ótica da teoria da intertextualidade e da história literária brasileira, a substituição de 'palmeiras' por 'palmares' no fragmento II opera:",
        "alternativas": {
            "a": "uma desconstrução paródica radical do nacionalismo idílico romântico, substituindo o símbolo vegetal decorativo pela memória histórica do Quilombo dos Palmares, inscrevendo a luta antirracista no cerne da identidade nacional.",
            "b": "um erro involuntário de métrica poética cometido pelo autor modernista que desconhecia a grafia correta da flora tropical brasileira.",
            "c": "uma cópia servil sem originalidade que deveria ter sido censurada pelos críticos literários da Semana de Arte Moderna.",
            "d": "a adesão acrítica do Modernismo aos ideais aristocráticos do Império do Brasil e à exaltação da monarquia lusitana.",
            "e": "uma homenagem lírica passiva destinada unicamente a comemorar o centenário de nascimento do poeta romântico maranhense."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o hipotexto romântico de 1843: Gonçalves Dias formula o mito da pátria edênica, pura e virginal ('palmeiras', 'sabiá'), marcado pela saudade idealizada do estudante em Coimbra.\n- **Etapa 2:** Analisar a subversão hipertextual de 1924: Oswald opera uma torção paródica e política de gênio: ao trocar a palmeira botânica por Palmares (símbolo supremo da resistência quilombola de Zumbi), ele expõe a ferida da escravidão e resgata a agência histórica negra como fundamento da verdadeira identidade brasileira."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em uma polêmica editorial entre jornais concorrentes sobre regulação econômica, o editorialista do jornal A reproduz a fala do editor do jornal B: 'O ilustre colega afirma que o livre mercado é um relógio de precisão suíça capaz de autorregular-se sem intervenção estatal; contudo, a história das quebras bancárias atesta que esse relógio imaginário costuma atrasar no bolso dos mais vulneráveis.' A estratégia intertextual adotada pelo jornal A classifica-se como:",
        "alternativas": {
            "a": "paráfrase polêmica e irônica, que toma de empréstimo a metáfora do adversário ('relógio suíço') para em seguida desarmá-la com fatos históricos desfavoráveis, neutralizando a autoridade da tese concorrente.",
            "b": "citação bibliográfica direta no padrão rigoroso da ABNT que comprova o alinhamento ideológico absoluto entre os dois veículos de imprensa.",
            "c": "plágio doloso passível de processo de indenização por violação de propriedade intelectual jornalística.",
            "d": "anacoluto estilístico que deixa o sujeito do período composto desprovido de verbo predicativo transitivo.",
            "e": "poema épico de exaltação patriótica destinado a celebrar o centenário das corporações financeiras internacionais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a captação da voz adversária: o jornal A não ignora o jornal B; ele traz para seu próprio texto a metáfora sedutora do oponente ('livre mercado como relógio de precisão suíça').\n- **Etapa 2:** Analisar a desconstrução retórica: ao manter a metáfora e mostrar sua falência ('o relógio atrasa no bolso dos vulneráveis nas crises'), o autor comete uma refutação brilhante pela via da paráfrase irônica, vencendo o embate no plano simbólico."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em uma redação nota mil do ENEM sobre o tema 'Invisibilidade e registro civil: garantia de acesso à cidadania no Brasil', o candidato articulou: 'Na clássica narrativa de Graciliano Ramos, Vidas Secas, as personagens Sinhá Vitória e Fabiano têm seus filhos identificados apenas como 'Menino mais velho' e 'Menino mais novo', desprovidos de nome civil próprio. Fora da ficção modernista, essa despersonalização reflete o drama de milhões de brasileiros sem certidão de nascimento, alijados da cidadania plena.' Essa construção atinge o nível máximo da Competência 2 porque:",
        "alternativas": {
            "a": "o repertório literário mobilizado é legítimo (obra canônica da literatura), pertinente ao tema da invisibilidade civil e utilizado de forma plenamente produtiva como analogia crítica para fundamentar a tese.",
            "b": "o estudante decorou um resumo escolar do livro e o transcreveu mecanicamente sem estabelecer nenhuma ligação com o problema em pauta.",
            "c": "a menção a Graciliano Ramos é permitida apenas em redações que tratem exclusivamente da seca física e da estiagem do semiárido nordestino.",
            "d": "a candidata cometeu erro de projeto de texto ao misturar literatura ficcional com as diretrizes do código de registro civil de pessoas naturais.",
            "e": "o uso de obras modernistas é proibido nas provas do ENEM em virtude do compromisso com a linguagem contemporânea da internet."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a legitimidade e pertinência do repertório: Vidas Secas é obra consagrada da cultura brasileira e o dado literário escolhido (a ausência de nomes próprios das crianças) dialoga intimamente com a dor da invisibilidade civil.\n- **Etapa 2:** Analisar a produtividade analítica: a candidata faz a ponte direta com o mundo real ('fora da ficção modernista, essa despersonalização reflete o drama...'), convertendo a literatura em instrumento afiado de diagnóstico social e garantindo a nota 200 na Competência 2."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "O conceito de 'carnavalização' literária (formulado por Mikhail Bakhtin em 'A Cultura Popular na Idade Média e no Renascimento') descreve o impacto das festas populares sobre os gêneros discursivos. A carnavalização atua na literatura por meio de:",
        "alternativas": {
            "a": "inversão das hierarquias sociais, paródia do sagrado, celebração do corpo e do riso popular na praça pública, dessacralizando as verdades dogmáticas impostas pelas autoridades dominantes.",
            "b": "imposição de silêncio absoluto aos camponeses durante as cerimônias religiosas da corte real europeia.",
            "c": "obrigatoriedade de que todos os cidadãos usem máscaras de seda e trajes de gala em sessões parlamentares solenes.",
            "d": "substituição de todos os livros de filosofia por partituras musicais de marchas militares imperiais.",
            "e": "eliminação de qualquer forma de humor nas peças teatrais clássicas de Shakespeare e Molière."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a festa carnavalesca medieval na visão de Bakhtin: durante o carnaval, o mundo oficial parava; reis viravam mendigos, o bobo da corte era coroado e o riso destronava a solenidade austera da Igreja e dos nobres.\n- **Etapa 2:** Analisar a transposição para a literatura (Rabelais, Cervantes, Machado): a carnavalização insere na arte o riso libertador, a paródia dos dogmas e a celebração da vida popular, atuando como potente força antidogmática e emancipatória."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "No célebre poema 'Fuga da Morte' (Todesfuge), o poeta Paul Celan escreve: 'Leite negro da madrugada nós o bebemos à noite / nós o bebemos ao meio-dia e pela manhã / nós o bebemos à tarde nós bebemos e bebemos'. A respeito da densidade intertextual e histórica desse poema sobre o Holocausto, assinale a interpretação correta.",
        "alternativas": {
            "a": "O oxímoro 'leite negro' opera uma intertextualidade trágica com a imagem arquetípica do leite materno como fonte de vida, invertendo-o em símbolo de cinzas e extermínio nos campos de concentração nazistas.",
            "b": "O poema é uma canção infantil festiva destinada a ensinar as crianças a beberem leite fresco nas manhãs de inverno.",
            "c": "O autor cometeu um erro de classificação de cores ao não reconhecer que a substância láctea animal é naturalmente esbranquiçada.",
            "d": "O texto descreve um manual de procedimentos técnicos sobre a pasteurização industrial de produtos derivados de laticínios.",
            "e": "A repetição dos verbos decorre da falta de repertório vocabular do poeta para rimar palavras em língua alemã moderna."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o oxímoro e o arquétipo cultural: o 'leite' evoca universalmente a maternidade, a nutrição, a pureza e a vida primordial que acolhe a infância.\n- **Etapa 2:** Interpretar a subversão aterradora da shoah: ao tingir o leite de 'negro' ('Schwarze Milch'), Celan evoca as fumaças dos crematórios de Auschwitz, onde a própria fonte da vida foi envenenada pela barbárie, criando um dos maiores e mais comoventes monumentos da poesia de memória traumática da humanidade."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em 'Dom Quixote de la Mancha', Miguel de Cervantes constrói o primeiro romance moderno do Ocidente mediante a desconstrução paródica das novelas de cavalaria medievais (como Amadis de Gaula). A engrenagem intertextual quixotesca opera:",
        "alternativas": {
            "a": "colidindo a ilusão romanesca dos heróis invencíveis e damas encantadas com a realidade prosaica e crua da Espanha do século dezessete, revelando o abismo entre o ideal cavaleiresco e a vida cotidiana concreta.",
            "b": "celebrando a perfeição militar dos cavaleiros andantes e conclamando a juventude espanhola a invadir novos reinos.",
            "c": "reproduzindo integralmente os manuais de combate de espada sem nenhuma alteração no tom ou no enredo original.",
            "d": "proibindo que camponeses e estalajadeiros participem de narrativas literárias destinadas à nobreza letrada.",
            "e": "afirmando que a leitura de livros de aventuras é uma obrigação cívica prescrita pela inquisição eclesiástica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o hipotexto cavaleiresco: as novelas medievais celebravam cavaleiros sem mácula que venciam gigantes e conquistavam reinos com bravura impecável.\n- **Etapa 2:** Analisar a revolução hipertextual cervantina: Cervantes cria um fidalgo idoso e falido que perde o juízo de tanto ler esses romances e sai pelo mundo: moinhos viram gigantes, estalagens viram castelos e bacias de barbeiro viram elmos dourados. O choque entre a fantasia lida e o mundo real funda a modernidade do gênero romance."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "No álbum clássico 'Sobrevivendo no Inferno' (1997), do grupo Racionais MC's, a faixa 'Gênesis' e as referências ao 'Salmo 23' ('O Senhor é meu pastor, nada me faltará') dialogam com o texto bíblico na periferia de São Paulo. Essa intertextualidade sagrada em um contexto de exclusão social e violência urbana visa a:",
        "alternativas": {
            "a": "ressignificar o texto sagrado como escudo espiritual e instrumento de resistência existencial, humanizando os jovens da periferia e denunciando a barbárie do encarceramento em massa.",
            "b": "converter as letras de rap em hinos litúrgicos para serem cantados exclusivamente em mosteiros medievais isolados.",
            "c": "desqualificar a fé da comunidade periférica em virtude da ausência de citações em latim clássico eclesiástico.",
            "d": "provar que a cultura do hip-hop rejeita qualquer contato com as tradições éticas e espirituais da humanidade.",
            "e": "atender a exigências fiscais para que os discos de rap recebam isenção de impostos concedida a livros de catecismo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a apropriação do texto bíblico pelo rap nacional: Mano Brown e os Racionais não recitam os salmos como obediência cega ao clero tradicional; trazem a Bíblia para dentro da cela do Carandiru e das vielas do Capão Redondo.\n- **Etapa 2:** Analisar a força política da intertextualidade: a Palavra de Deus torna-se arma de sobrevivência ética contra o genocídio da juventude negra, afirmando que a vida na favela tem dignidade sagrada diante da opressão do Estado e do crime."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em ensaios acadêmicos e comitês de integridade científica universitários, a diferenciação entre 'influência formativa legítima' e 'plágio disfarçado' apoia-se no seguinte critério analítico:",
        "alternativas": {
            "a": "A influência legítima assimila conceitos precedentes e constrói nova reflexão autônoma, referenciando as fontes; o plágio disfarçado apropria-se da estrutura lógica e das ideias alheias sem dar crédito ao criador original.",
            "b": "O plágio ocorre somente se o estudante utilizar mais de quinhentas palavras idênticas em uma mesma página impressa.",
            "c": "A influência de outros autores é proibida nas teses de doutorado para garantir que o cientista invente tudo do nada.",
            "d": "O uso de aspas é desnecessário sempre que o autor original do texto pertencer a um país de língua portuguesa estrangeira.",
            "e": "Os detectores de similaridade digital consideram legal qualquer cópia de artigos científicos desde que traduzidos pelo computador."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar as duas atitudes no meio acadêmico: apoiar-se em outros (anões nos ombros de gigantes) é o método sagrado da ciência; apropriação indevida é fraude e crime contra a propriedade intelectual.\n- **Etapa 2:** Estabelecer o imperativo da atribuição: o pesquisador honesto dialoga abertamente com seus mestres, cita-os e expande o conhecimento com originalidade metodológica, ao passo que o plagiador oculta a fonte para obter mérito indevido."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em uma propaganda política na televisão, o candidato apresenta-se diante de uma bandeira nacional com fundo sonoro do Hino da Independência, discursando com tom bíblico de salvação moral. Sob a perspectiva da análise do discurso, essa montagem opera o fenômeno da:",
        "alternativas": {
            "a": "interdiscursividade e intertextualidade intersemiótica, combinando símbolos cívicos e discurso messiânico religioso para transferir a sacralidade da fé para a sua imagem eleitoral.",
            "b": "paródia explícita com o propósito confesso de fazer o eleitor rir da bandeira nacional e dos símbolos pátrios.",
            "c": "anástrofe sintática que torna o texto inteligível apenas para especialistas em heraldica medieval militar.",
            "d": "eliminação de qualquer intenção persuasiva em favor de uma prestação de contas contábil perante a justiça eleitoral.",
            "e": "poesia concreta de vanguarda estruturada pelo silêncio visual e pela fragmentação fonética das palavras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a hibridização de linguagens (semioses): o vídeo conjuga símbolos visuais (a bandeira), musicais (o hino cívico) e verbais (o léxico bíblico-religioso de 'salvação', 'bem contra o mal').\n- **Etapa 2:** Analisar a interdiscursividade política: ao fundir o discurso nacionalista patriótico com a autoridade moral da religião, o candidato constrói um ethos salvacionista carismático, buscando legitimação acima do debate político comum para mobilizar o voto emotivo."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "No romance 'Vidas Secas', de Graciliano Ramos, no célebre capítulo 'Baleia', a cadela moribunda delira antes de morrer: 'Baleia queria dormir. Acordaria num mundo cheio de preás. E lamberia as mãos de Fabiano'. Essa passagem dialoga de modo profundo com a condição humana porque:",
        "alternativas": {
            "a": "opera uma humanização poética do animal que contrasta dolorosamente com a animalização brutal imposta aos seres humanos pela miséria e pela opressão dos coronéis do sertão.",
            "b": "comprova que a literatura regionalista preocupava-se exclusivamente com a catalogação das espécies de cães de caça nordestinos.",
            "c": "demonstra o desprezo de Graciliano Ramos pelos sentimentos das personagens humanas da família de retirantes.",
            "d": "consiste em uma cópia servil de fábulas de Esopo sem nenhuma inovação estética ou densidade psicológica própria.",
            "e": "revela que a cadela Baleia era uma personagem de comédia destinada a fazer rir os leitores nas páginas finais da trama."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a inversão poética graciliânica: ao longo da obra, Fabiano e Sinhá Vitória quase não falam; são silenciados e reduzidos à condição de bestas de carga pela exploração secular da seca e do latifúndio.\n- **Etapa 2:** Interpretar a catarse do capítulo 'Baleia': no momento extremo da morte, é a cadela quem sonha, sente saudade e projeta o paraíso ('mundo cheio de preás'), constituindo um dos momentos mais comoventes e geniais da literatura mundial sobre a dignidade da vida e a denúncia da desumanização social."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em 'O Nome da Rosa', romance de Umberto Eco, o monge Guilherme de Baskerville investiga assassinatos em uma abadia medieval cuja biblioteca labiríntica guarda o segundo livro da 'Poética' de Aristóteles (dedicado ao riso e à comédia). A arquitetura intertextual da obra caracteriza-se como:",
        "alternativas": {
            "a": "um palimpsesto metanarrativo e pastiche erudito que articula a novela policial à filosofia medieval e à semiótica, debatendo o poder libertador e subversivo do riso contra o medo dogmático.",
            "b": "uma bula de remédio para tratar intoxicações por venenos industriais em mosteiros católicos romanos.",
            "c": "um resumo telegráfico dos evangelhos canônicos destinado exclusivamente a crianças da catequese infantil.",
            "d": "uma sátira grosseira desprovida de pesquisa histórica que foi banida das universidades de filosofia europeias.",
            "e": "uma notícia jornalística factual que relata um crime ocorrido na Itália contemporânea durante as eleições gerais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear os hipotextos e homenagens de Eco: o protagonista chama-se 'Guilherme de Baskerville' (fusão de Guilherme de Ockham com Sherlock Holmes de 'O Cão dos Baskervilles'); o bibliotecário cego chama-se 'Jorge de Burgos' (homenagem a Jorge Luis Borges).\n- **Etapa 2:** Revelar a tese filosófica profunda: o assassino mata para esconder o tratado de Aristóteles sobre a comédia, porque o riso elimina o medo, e sem medo a autoridade opressora perde o poder de controlar as consciências. Eco funde romance policial e alta teoria literária com maestria insuperável."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "No célebre conto machadiano 'O Espelho: Esboço de uma Nova Teoria da Alma Humana', a personagem Jacobina defende que cada ser humano possui duas almas: uma interior (que olha de dentro para fora) e uma exterior (que olha de fora para dentro, feita da opinião alheia). Sob a ótica da intertextualidade filosófica, esse conto dialoga com:",
        "alternativas": {
            "a": "as teorias clássicas da identidade e o mito platônico da caverna, desmascarando a vaidade humana e a fragilidade do ego que depende do aplauso da sociedade para existir.",
            "b": "os manuais de oftalmologia e ótica física que estudam o reflexo dos raios solares em espelhos de prata polida.",
            "c": "as leis de trânsito sobre o uso obrigatório de espelhos retrovisores em carruagens da corte imperial do Rio de Janeiro.",
            "d": "a literatura infantil dos irmãos Grimm que relata a história da Branca de Neve e da rainha com a maçã envenenada.",
            "e": "o código comercial de 1850 que regulamentava as feiras livres de tecidos e vidros importados da Grã-Bretanha."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a fábula do Alferes Jacobina: ao ser nomeado alferes da Guarda Nacional, Jacobina passa a ser tratado por todos como militar ilustre; quando fica isolado em um sítio deserto, sem ninguém para admirá-lo, ele olha no espelho e vê sua imagem esmaecer e desaparecer; só recupera a nitidez ao vestir a farda militar de alferes.\n- **Etapa 2:** Compreender a crítica intertextual filosófica: Machado dialoga com o mito do espelho, com Platão e com os moralistas franceses (La Rochefoucauld, Pascal), mostrando que a alma exterior (o status, a aparência, os likes modernos) muitas vezes devora a alma interior, tornando o homem escravo da aprovação social."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Ao orientar estudantes do Ensino Médio sobre a redação do ENEM, professores experientes advertem contra o vício de utilizar 'citações coringa' descontextualizadas (como jogar a frase de Bauman sobre a liquidez moderna em qualquer tema aleatório). A justificativa pedagógica para essa advertência é que:",
        "alternativas": {
            "a": "a banca examinadora exige que o repertório seja efetivamente produtivo, demonstrando que o candidato compreende o pensamento do filósofo e sabe articulá-lo organicamente ao argumento central do parágrafo.",
            "b": "a comissão do Ministério da Educação proibiu a citação de autores que não tenham nascido no território nacional brasileiro.",
            "c": "a filosofia e a sociologia são matérias facultativas que não possuem valor avaliativo na grade de correção oficial do exame.",
            "d": "o uso de citações filosóficas obriga o estudante a traduzir o texto inteiro para a língua inglesa sob pena de anulação.",
            "e": "a nota máxima na Competência 2 só pode ser atribuída a quem utilizar exclusivamente letras de canções de carnaval populares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmistificar a 'fórmula mágica' das citações coringa: decorar três frases de Bauman, Platão ou Hobbes e colá-las sem relação estrita com a tese produz um repertório artificial e meramente legitimado, mas improdutivo.\n- **Etapa 2:** Afirmar a produtividade real: para a nota 200, a banca exige a 'costura textual': o estudante deve explicar como o conceito filosófico ilumina a raiz causal do problema social específico que está sendo debatido na redação."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em 'A Tempestade' de William Shakespeare, a personagem Caliban (o nativo escravizado na ilha pelo nobre europeu Próspero) pronuncia a célebre acusação: 'Ensinaste-me a tua língua; e o proveito que tiro dela é saber praguejar. A peste te devore por ma haveres ensinado!'. No século XX, pensadores pós-coloniais como Aimé Césaire e Roberto Schwarz retomaram essa cena como símbolo de:",
        "alternativas": {
            "a": "a intertextualidade descolonizadora, em que os povos colonizados utilizam a própria língua e os instrumentos intelectuais do colonizador para rebelar-se contra ele e afirmar sua emancipação.",
            "b": "uma prova de que as personagens ficcionais de teatro não devem utilizar termos agressivos no palco das tragédias renascentistas.",
            "c": "um tratado linguístico que prescreve o fim do ensino da gramática da língua inglesa em todas as colônias britânicas ultramarinas.",
            "d": "a superioridade indiscutível da civilização europeia sobre todos os povos originários das ilhas caribenhas e atlânticas.",
            "e": "um equívoco de encenação teatral decorrente da falta de ensaios prévios dos atores no The Globe Theatre de Londres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o arquétipo shakespeariano de Caliban (anagrama de Canibal): Caliban representa o sujeito colonizado a quem a língua do opressor é imposta como ferramenta de dominação.\n- **Etapa 2:** Interpretar a virada intertextual pós-colonial (Césaire, Fanon, Caliban de Retamar): os povos oprimidos subvertem o instrumento: aprendem a língua imperial para praguejar, desmascarar a hipocrisia civilizatória e forjar sua própria libertação e soberania cultural."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Considere a célebre passagem de Guimarães Rosa em 'Primeiras Estórias' no conto 'A Terceira Margem do Rio': 'Nosso pai não voltou. Ele não tinha ido a nenhuma parte. Só executava a invenção de se permanecer naqueles espaços do rio, de meio a meio, sempre dentro da canoa, para dela não saltar, nunca mais'. No diálogo intertextual com a tradição filosófica universal, a 'terceira margem' metaforiza:",
        "alternativas": {
            "a": "a busca existencial e poética por uma dimensão que transcende a lógica das oposições binárias simplórias (vida e morte, loucura e sanidade, o sim e o não), alcançando o mistério profundo da condição humana.",
            "b": "um erro crasso de geografia fluvial cometido pelo autor que ignorava que todos os rios possuem apenas duas margens físicas.",
            "c": "um projeto governamental de construção de hidrelétricas nos afluentes da bacia hidrográfica do rio São Francisco.",
            "d": "a descrição literal de um naufrágio provocado pelo excesso de peso de mercadorias no interior de uma pequena embarcação.",
            "e": "um manifesto cívico contra a poluição das águas doces promovido por pescadores da região central de Minas Gerais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a impossibilidade geográfica física: um rio real só possui duas margens (a de cá e a de lá; a partida e a chegada; o nascimento e a morte).\n- **Etapa 2:** Revelar a epifania da terceira margem: Guimarães Rosa cria uma das metáforas mais luminosas da literatura mundial: a terceira margem é o espaço do silêncio, da transcendência, do amor incondicional e da poesia pura que recusa a mediocridade das polarizações ordinárias do mundo social."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "No conto 'Borges e Eu', o escritor argentino Jorge Luis Borges dialoga sobre a cisão entre o homem de carne e osso ('eu') e o autor consagrado nos livros ('Borges'): 'É ao outro, a Borges, que acontecem as coisas [...] eu vivo, eu me deixo viver, para que Borges possa urdir sua literatura'. Essa confissão metatextual desconstrói a noção de autor individual ao:",
        "alternativas": {
            "a": "evidenciar que a autoria literária é uma construção pública e discursiva que escapa ao controle do próprio indivíduo biográfico, tornando-se patrimônio autônomo da linguagem e do leitor.",
            "b": "provar que o autor sofria de alucinações psiquiátricas graves que o impediam de assinar contratos de edição de livros.",
            "c": "afirmar que todas as suas obras foram escritas por um irmão gêmeo idêntico que vivia escondido em uma biblioteca em Buenos Aires.",
            "d": "propor a extinção definitiva da literatura em prosa e a sua substituição por tratados de contabilidade pública comercial.",
            "e": "declarar que os livros clássicos devem ser lidos apenas por aqueles que possuem sobrenomes de ascendência hispânica clássica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o duplo borgesiano: há o homem comum que gosta de relógios de areia, mapas e café; e há o 'Borges escritor' transformado em verbete de enciclopédia, mitologia literária e patrimônio público dos leitores.\n- **Etapa 2:** Compreender a morte do autor no texto: Borges antecipa Roland Barthes ('A Morte do Autor'): uma vez escrito o texto, o escritor biográfico apaga-se, e quem fala para sempre é o ser de linguagem que habita os livros e a imaginação do mundo."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "A intertextualidade na literatura de Cordel e no Repente nordestino caracteriza-se pela recriação oral de narrativas universais (como o Ciclo Carolíngio da Batalha de Roncesvales no folheto 'A Batalha de Oliveiros com Ferrabrás'). Essa confluência comprova que:",
        "alternativas": {
            "a": "a tradição popular brasileira metabolizou romances de cavalaria medievais europeus, adaptando-os com vigor ao imaginário, à métrica e aos desafios éticos do sertão nordestino.",
            "b": "os poetas populares nordestinos não tinham criatividade e limitavam-se a copiar textos em francês arcaico sem alteração.",
            "c": "o cordel é um gênero exclusivo das classes abastadas que residiam nos palácios do litoral açucareiro colonial.",
            "d": "a poesia popular rejeita qualquer contato com mitologias ou personagens que tenham vivido fora do sertão do Pajeú.",
            "e": "os romances de cavalaria foram escritos originalmente em língua tupi-guarani pelos navegadores portugueses em 1500."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o trânsito da matéria cavaleiresca: as sagas dos doze pares de França (Carlos Magno, Roldão, Oliveiros) chegaram ao Brasil nos folhetos de cordel e nas cantorias de viola.\n- **Etapa 2:** Analisar a deglutição sertaneja: os poetas populares transplantaram os cavaleiros para a caatinga: a valentia, a lealdade, a luta contra os gigantes e o código de honra foram reencarnados nas figuras do vaqueiro, do sertanejo e do cangaceiro, operando uma das mais fascinantes intertextualidades da cultura brasileira."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Em uma análise de linguística aplicada sobre os discursos de ódio disseminados em fóruns anônimos da internet, os pesquisadores constataram que os enunciados operavam por uma complexa rede de memes cifrados (dog whistles / apitos de cachorro). Esse fenômeno caracteriza-se como uma intertextualidade tóxica porque:",
        "alternativas": {
            "a": "utiliza símbolos e códigos aparentemente inofensivos para o público leigo, mas cujo significado discriminatório e violento é perfeitamente decodificado e compartilhado pelos membros da comunidade radicalizada.",
            "b": "apresenta dados científicos auditados por laboratórios de biologia que comprovam a superioridade genética de certas raças humanas.",
            "c": "consiste em poemas de alta literatura romântica destinados a aproximar povos de diferentes continentes em clima de paz.",
            "d": "constitui um desvio involuntário de ortografia que os moderadores de conteúdo corrigem com facilidade através de dicionários.",
            "e": "restringe-se a transmissões de rádio amador que operam em frequências sonoras inaudíveis para o ouvido humano."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a mecânica do 'apito de cachorro' (dog whistle): assim como o apito emite um som que só os cães ouvem e os humanos não, o discurso utiliza palavras ou memes comuns que parecem neutros para quem está de fora.\n- **Etapa 2:** Analisar a intertextualidade clandestina: para os iniciados na bolha extremista, aquele símbolo específico carrega uma carga intertextual de preconceito e convocação ao ódio, permitindo burlar filtros de moderação das plataformas e espalhar discriminação disfarçada."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "No manifesto modernista 'Poesia Pau-Brasil' (1924), Oswald de Andrade proclama: 'A poesia existe nos fatos. Os casebres de açafrão e de ocre nos morros da Favela, sob o azul cabralino, são fatos estéticos'. A expressão 'azul cabralino' opera uma intertextualidade histórica e lírica com:",
        "alternativas": {
            "a": "a frota de Pedro Álvares Cabral e a Carta de Pero Vaz de Caminha, ironizando a inocência do descobrimento oficial para fundar uma nova mirada poética sobre a realidade popular periférica do morro.",
            "b": "a cor do uniforme oficial dos soldados da marinha mercante britânica durante a primeira guerra mundial.",
            "c": "as tintas industriais importadas da Alemanha que os pintores acadêmicos eram obrigados a comprar no porto de Santos.",
            "d": "o céu chuvoso e cinzento da cidade de Londres durante os invernos rigorosos do início do século vinte.",
            "e": "o regulamento municipal de urbanismo que determinava que todas as casas do Rio de Janeiro fossem pintadas de azul."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a alusão histórica: 'cabralino' reporta-se diretamente a Pedro Álvares Cabral e à chegada dos navegadores portugueses em 1500 sob o céu tropical virgem.\n- **Etapa 2:** Analisar a inversão poética oswaldiana: Oswald tira a poesia dos gabinetes dos letrados ricos e a localiza nos casebres pobres da Favela, afirmando que o verdadeiro Brasil estético e vivo mora onde o povo habita sob o céu luminoso e primordial que Cabral contemplou."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "intertextualidade-parodia-parafrase-alusao",
        "enunciado": "Na conclusão do Eixo II do currículo de Língua Portuguesa do Ensino Médio, o domínio integrado da Intertextualidade, do Dialogismo e da Polifonia consagra-se como o ápice da formação cidadã humanística porque:",
        "alternativas": {
            "a": "ensina que nenhum pensamento é uma ilha isolada: nós nos formamos no diálogo constante com as vozes da história, capacitando o jovem a interpretar criticamente a cultura, combater a desinformação e afirmar sua própria autoria com empatia e responsabilidade no mundo.",
            "b": "treina os estudantes para memorizarem mais de dez mil verbetes arcaicos de enciclopédias antigas sem compreenderem o significado.",
            "c": "substitui a necessidade de estudar ciências naturais, matemática e geografia nas séries finais do ensino médio.",
            "d": "garante que todos os concluintes da educação básica tornem-se obrigatoriamente poetas parnasianos laureados por academias de letras.",
            "e": "isenta os futuros cidadãos de cumprirem as obrigações cívicas e eleitorais previstas na legislação federal em vigor."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Sintetizar o sentido maior da teoria discursiva bakhtiniana: a linguagem não é propriedade privada; é a teia viva das relações humanas. Aprender intertextualidade é aprender a ouvir as vozes do passado para poder falar com lucidez no presente.\n- **Etapa 2:** Afirmar a emancipação pelo letramento crítico e ético (BNCC): ao reconhecer como os discursos se constroem, parodiam e dialogam, o estudante liberta-se da alienação, resiste à manipulação dos algoritmos da pós-verdade e torna-se um ser humano pleno, sensível, crítico e capaz de escrever sua própria história na sociedade democrática."
    }
]

# Matriz determinística de gabarito para balanceamento exato (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def rebalancear_gabarito(questoes_lista):
    questoes_rebalanceadas = []
    
    for i, q in enumerate(questoes_lista):
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"].lower()
        if orig == alvo:
            questoes_rebalanceadas.append(q)
            continue
        
        # Troca os textos das alternativas
        novas_alts = q["alternativas"].copy()
        novas_alts[orig], novas_alts[alvo] = novas_alts[alvo], novas_alts[orig]
        
        novo_q = q.copy()
        novo_q["gabarito"] = alvo
        novo_q["alternativas"] = novas_alts
        questoes_rebalanceadas.append(novo_q)
        
    return questoes_rebalanceadas

def validar_e_gerar():
    # 1. Rebalancear
    questoes_finais = rebalancear_gabarito(questoes)

    # 2. Conferir Gabarito
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for q in questoes_finais:
        contagem[q["gabarito"]] += 1
    print(f"Distribuição de Gabarito Cap 25: {contagem}")
    for k, v in contagem.items():
        if v != 12:
            raise ValueError(f"Letra {k} tem {v} questões, esperado exatamente 12!")

    letras = [q["gabarito"] for q in questoes_finais]
    for i in range(len(letras) - 3):
        if letras[i] == letras[i+1] == letras[i+2] == letras[i+3]:
            raise ValueError(f"Gabarito repetido 4 vezes seguidas na posição {i+1} ({letras[i]})")

    # 3. Construir Markdown
    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "Intertextualidade, Polifonia e Dialogismo Discursivo: Paráfrase, Paródia, Alusão e o Repertório no ENEM"')
    linhas.append('ebook_fonte: "em-lp-c25-obj1-intertextualidade-parodia-parafrase-alusao.md"')
    linhas.append('habilidades: "EM13LP03, EM13LP04"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Intertextualidade, Polifonia e Dialogismo Discursivo\n")

    for i, q in enumerate(questoes_finais, 1):
        if i == 1:
            linhas.append("## Nível Básico (Questões 1-20)\n")
        elif i == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)\n")
        elif i == 41:
            linhas.append("## Nível Difícil (Questões 41-60)\n")

        num_str = f"{i:02d}"
        linhas.append(f"<!-- id: q{num_str} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        linhas.append(f"**Questão {i}**")
        linhas.append(q["enunciado"] + "\n")

        for alt in ["a", "b", "c", "d", "e"]:
            linhas.append(f"{alt}) {q['alternativas'][alt]}")
        linhas.append("")

        linhas.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            linhas.append(f"**Resolução Detalhada:**\n{q['resolucao']}\n")
        else:
            linhas.append(f"**Resolução:** {q['resolucao']}\n")

    linhas.append("## Referências\n")
    linhas.append("- BAKHTIN, Mikhail. *Estética da Criação Verbal*. 6. ed. São Paulo: WMF Martins Fontes, 2011.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- FIORIN, José Luiz. *Interdiscursividade e Intertextualidade*. São Paulo: Contexto, 2020.")
    linhas.append("- GENETTE, Gérard. *Palimpsestos: A Literatura de Segunda Mão*. Tradução de Luciene Guimarães e Cibele Braga. Belo Horizonte: Edições Viva Voz, 2010.")
    linhas.append("- KOCH, Ingedore Grunfeld Villaça; BENTES, Anna Christina; CAVALCANTE, Mônica Magalhães. *Intertextualidade: Diálogos Possíveis*. 3. ed. São Paulo: Cortez, 2012.")
    linhas.append("- KRISTEVA, Julia. *Semiótica: Pesquisas para uma Semanálise*. São Paulo: Perspectiva, 2014.")

    conteudo = "\n".join(linhas)

    # 4. Validar Blacklist
    padroes_pedantes = [
        r'\bsupracitad[oa]s?\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se\s+que\s+a\s+assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno\s+tocante\s+a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bhegemônic\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bintrínsec\w*\b',
        r'\bdicotomi\w*\b', r'\bprescind\w*\b', r'\binexor[aá]vel\w*\b', r'\bsubjacente\w*\b',
        r'\befêmer\w*\b', r'\bcorrobor\w*\b', r'\bhermen[eê]utic\w*\b', r'\bperpassa\w*\b',
        r'\bfulcral\b', r'\bestribad\w*\b', r'\bamiúde\b', r'\bcondão\b', r'\bexordial\b',
        r'\bcediço\b', r'\baxiol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b', r'\bademais\b'
    ]

    for padrao in padroes_pedantes:
        ocorrencias = re.findall(padrao, conteudo, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")

    # 5. Validar Proibição de Cifrão R$
    if re.search(r'R\$\s*\d+', conteudo):
        raise ValueError("Violação de Moeda detectada: Proibido usar R$!")

    # 6. Salvar em Arquivo Temporário
    temp_file = "temp_draft_lp_em_c25.md"
    dest_file = "content/medio/volume-unico/lingua-portuguesa/cap-25-intertextualidade-dialogismo-discursivo/ebooks/em-lp-c25-obj1-intertextualidade-parodia-parafrase-alusao-exercicios.md"

    with open(temp_file, "w", encoding="utf-8") as f:
        f.write(conteudo)

    print(f"[OK] Rascunho salvo temporariamente em: {temp_file}")

    # 7. Executar Validador Mandatório
    cmd = ["python", "validador_educamob.py", temp_file, dest_file]
    print(f"Executando validador: {' '.join(cmd)}")
    resultado = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")

    print(resultado.stdout)
    if resultado.stderr:
        print("STDERR:", resultado.stderr)

    if resultado.returncode != 0:
        raise RuntimeError(f"O validador falhou com código {resultado.returncode}")

    print(f"🏆 SUCESSO: Capítulo 25 validado e salvo com sucesso em {dest_file}!")

if __name__ == "__main__":
    validar_e_gerar()

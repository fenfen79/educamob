# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 17
Tema: O Artigo de Divulgação Científica e o Texto Didático-Científico
Habilidades: EF89LP24, EF89LP25, EF89LP26
"""
import re
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-17-estudo-pesquisa-artigo-divulgacao-cientifica/ebooks/ef89lp24-ef89lp26-divulgacao-cientifica-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo das Práticas de Estudo e Pesquisa"
objeto_de_conhecimento: "O Artigo de Divulgação Científica e o Texto Didático-Científico: Transposição Didática, Precisão Terminológica e Recursos Infográficos"
habilidades: "EF89LP24, EF89LP25, EF89LP26"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef89lp24-ef89lp26-divulgacao-cientifica.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: Editora FGV, 2010; KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e Escrever: Estratégias de Produção Textual. 2. ed. São Paulo: Contexto, 2011; MARCUSCHI, Luiz Antônio. Produção Textual, Análise de Gêneros e Compreensão. São Paulo: Parábola Editorial, 2008."
---

# Banco de Exercícios: O Artigo de Divulgação Científica e a Transposição Didática

"""

questions_data = [
    # --- BÁSICOS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a finalidade comunicativa central de um artigo de divulgação científica?",
        "Traduzir conhecimentos acadêmicos complexos para o público amplo com clareza, mantendo o rigor conceitual.",
        "Divulgar preços de produtos eletrônicos para aumentar as vendas em lojas de informática.",
        "Narrar poemas românticos sobre viagens no tempo vividas por personagens de contos de fadas.",
        "Publicar fofocas sobre a vida pessoal e familiar de cientistas que trabalham em laboratórios.",
        "Descrever receitas culinárias para serem preparadas em dias de comemorações cívicas escolares.",
        "A divulgação científica democratiza o saber científico, traduzindo o jargão hermético para a sociedade."
    ),
    (
        2, "basico",
        "O que se entende pelo conceito de 'transposição didática' em textos científicos?",
        "O processo de adaptação de saberes acadêmicos especializados em conteúdos acessíveis e compreensíveis ao leitor.",
        "A troca de professores de ciências entre escolas públicas de municípios vizinhos no início do ano letivo.",
        "A compra compulsória de microscópios eletrônicos importados para equipar salas de aula de alfabetização.",
        "A exigência de que todos os exames escolares sejam redigidos exclusivamente em língua inglesa ou alemã.",
        "O cancelamento das aulas teóricas para que os alunos façam apenas desenhos artísticos nos cadernos.",
        "Transposição didática é a reformulação pedagógica do saber especializado em saber ensinável e público."
    ),
    (
        3, "basico",
        "Qual recurso linguístico é utilizado na frase 'O coração humano atua como uma bomba hidráulica'?",
        "Analogia didática, que aproxima um conceito biológico de um mecanismo mecânico concreto e conhecido.",
        "Ironia cáustica, que ridiculariza o funcionamento do corpo humano em comparação com motores a diesel.",
        "Hipérbole exagerada, que afirma que o corpo humano é feito de peças metálicas soldadas em fábricas.",
        "Onomatopeia, que imita fielmente o som dos passos de um atleta durante uma corrida de atletismo.",
        "Eufemismo, que suaviza uma notícia trágica sobre problemas de saúde pública em hospitais regionais.",
        "Analogias didáticas utilizam relações de semelhança para tornar processos invisíveis ou abstratos compreensíveis."
    ),
    (
        4, "basico",
        "Como a citação de cientistas com discurso direto contribui para o artigo de divulgação?",
        "Confere autoridade ao texto e humaniza a pesquisa ao apresentar o depoimento dos próprios pesquisadores.",
        "Serve para alongar o artigo para que a revista cobre um preço maior nas bancas de jornal da cidade.",
        "Substitui a necessidade de comprovar as afirmações com experimentos laboratoriais realizados.",
        "Garante que o cientista citado receba prêmios em dinheiro concedidos por associações comerciais.",
        "Impede que outros pesquisadores discordem das conclusões apresentadas na reportagem científica.",
        "Citar o especialista em discurso direto aproxima a ciência real do leitor e fundamenta a veracidade da matéria."
    ),
    (
        5, "basico",
        "Qual é a função primordial de um infográfico em uma matéria sobre o sistema solar?",
        "Integrar elementos visuais e textos explicativos curtos para facilitar a compreensão imediata de dados.",
        "Ocupar metade da página para que o jornalista não precise redigir parágrafos sobre astronomia.",
        "Exibir fotografias decorativas que não tenham nenhuma relação com a órbita dos planetas reais.",
        "Proibir que pessoas que não tenham telescópios em casa leiam as informações astronômicas da revista.",
        "Apresentar uma lista com os preços de passagens de foguetes turísticos oferecidos por empresas.",
        "Infográficos conjugam visualidade e síntese verbal, traduzindo relações espaciais e grandezas com clareza."
    ),
    (
        6, "basico",
        "Por que o redator de divulgação científica deve evitar o excesso de jargões técnicos fechados?",
        "Porque o excesso de termos herméticos afasta o público não especialista e prejudica a democratização do saber.",
        "Porque os manuais de gramática proíbem o uso de palavras que tenham mais de quatro sílabas no texto.",
        "Porque os cientistas não sabem o significado dos termos técnicos que utilizam em suas pesquisas diárias.",
        "Porque os jornais cobram tarifas extras por cada palavra técnica impressa nas páginas internas.",
        "Porque o leitor comum prefere ler textos que não ensinem nenhum conceito sobre a natureza física do mundo.",
        "O jargão desnecessário atua como barreira de exclusão; a boa divulgação preserva o rigor com clareza."
    ),
    (
        7, "basico",
        "Qual conectivo de valor explicativo costuma introduzir a definição de uma palavra científica?",
        "Isto é.",
        "Portanto.",
        "Contudo.",
        "Embora.",
        "Conforme.",
        "A locução explicativa 'isto é' atua na reformulação didática, esclarecendo o significado de termos técnicos."
    ),
    (
        8, "basico",
        "Em qual parte da estrutura do artigo de divulgação científica costuma ser apresentado o método da pesquisa?",
        "No corpo do texto, explicando de maneira simplificada como os cientistas chegaram aos resultados obtidos.",
        "No título principal, que deve conter mais de cinquenta palavras técnicas em língua estrangeira antiga.",
        "Na legenda da fotografia de capa, substituindo o nome dos fotógrafos que registraram a imagem.",
        "Na nota fiscal emitida pelos laboratórios para comprovar a compra de tubos de ensaio de vidro.",
        "No cabeçalho catalográfico onde constam apenas o ano de publicação e a editora do volume impresso.",
        "A descrição metodológica acessível demonstra ao leitor que a conclusão científica decorre de rigor empírico."
    ),
    (
        9, "basico",
        "O que diferencia fundamentalmente um artigo de divulgação científica de um artigo acadêmico (paper)?",
        "O artigo de divulgação é voltado ao público amplo e usa linguagem didática; o paper é dirigido a pares especialistas.",
        "O paper é sempre falso e o artigo de divulgação científica traz as únicas verdades comprovadas da história.",
        "O artigo de divulgação científica não pode trazer nomes de cientistas e o paper é anônimo por lei federal.",
        "O paper circula apenas em histórias em quadrinhos infantis e a divulgação em manuais jurídicos de tribunais.",
        "O artigo de divulgação precisa ter quinhentas páginas e o paper nunca passa de um parágrafo digitado.",
        "A esfera de circulação e o perfil do interlocutor determinam a densidade técnica e o vocabulário de cada gênero."
    ),
    (
        10, "basico",
        "Como a precisão terminológica é mantida quando um termo técnico precisa ser citado no texto?",
        "O autor introduz o termo científico e, imediatamente, insere um aposto explicativo ou uma paráfrase clara.",
        "O autor substitui o termo técnico por uma gíria da moda para fazer o leitor rir durante a leitura.",
        "O autor oculta a palavra com asteriscos duplos para que o leitor tente adivinhar as letras da frase.",
        "O autor traduz o termo técnico para o latim arcaico sem fornecer nenhuma explicação sobre seu sentido.",
        "O autor apaga o parágrafo inteiro para evitar que os leitores façam perguntas difíceis aos professores.",
        "A inserção do termo técnico acompanhado de glosa explicativa enriquece o repertório conceitual do leitor."
    ),
    (
        11, "basico",
        "Qual é o papel da contextualização inicial (lide) em um artigo sobre uma vacina recém-desenvolvida?",
        "Apresentar a doença combatida, a relevância da descoberta para a saúde pública e a urgência social da pesquisa.",
        "Contar a história das primeiras fábricas de vidro que produziram frascos de remédios na Europa renascentista.",
        "Listar o salário de todos os médicos que trabalham nos hospitais do município onde a vacina foi testada.",
        "Explicar como os automóveis que transportaram os medicamentos foram abastecidos nos postos da rodovia.",
        "Descrever a cor das paredes dos consultórios médicos para que os pacientes escolham os melhores prédios.",
        "O lide científico situa o leitor sobre a importância sanitária e o impacto social da inovação apresentada."
    ),
    (
        12, "basico",
        "Em qual veículo de comunicação é comum a publicação de artigos de divulgação científica?",
        "Revistas especializadas de divulgação, cadernos de ciência de jornais diários e portais acadêmicos abertos.",
        "Cartazes de sinalização de velocidade máxima permitida instalados em pontes rodoviárias estaduais.",
        "Cardápios de lanchonetes comunitárias que comercializam sucos de frutas e sanduíches naturais no bairro.",
        "Extratos bancários mensais entregues aos clientes em caixas eletrônicos de agências financeiras.",
        "Manuais de instruções para a troca de pneus de caminhões pesados em oficinas mecânicas do litoral.",
        "A divulgação científica circula em veículos jornalísticos e culturais comprometidos com a difusão da ciência."
    ),
    (
        13, "basico",
        "Por que as comparações com elementos do cotidiano facilitam a compreensão de grandezas microscópicas?",
        "Porque relacionam escalas invisíveis a objetos conhecidos, como comparar o diâmetro de um vírus a um fio de cabelo.",
        "Porque os cientistas não sabem utilizar réguas milimétricas para medir o tamanho exato de bactérias em lâminas.",
        "Porque a legislação sobre saúde pública proíbe o uso de números decimais em livros didáticos escolares.",
        "Porque os microscópios modernos funcionam apenas se forem apontados para fios de cabelo humano em salões.",
        "Porque os estudantes preferem estudar sobre cabeleireiros do que aprender sobre microbiologia e células.",
        "A escala comparativa concreta ancora a imaginação do leitor em referências palpáveis de seu próprio mundo."
    ),
    (
        14, "basico",
        "Qual elemento paraverbal complementa a credibilidade de um artigo de divulgação científica?",
        "Legendas explicativas sob fotografias de laboratório, gráficos claros e menção aos institutos responsáveis.",
        "Carimbos coloridos de agências de turismo que vendem pacotes de viagens para praias tropicais famosas.",
        "Desenhos de super-heróis de quadrinhos colados nas margens das folhas para distrair os leitores jovens.",
        "Assinaturas manuais de artistas de televisão que não trabalham na área de pesquisas biomédicas.",
        "Poesias líricas escritas com letras góticas antigas no rodapé de todas as páginas da revista mensal.",
        "Créditos de imagem, legendas informativas e identificação institucional conferem transparência e autoridade."
    ),
    (
        15, "basico",
        "O que expressa a conclusão de um artigo de divulgação científica ao apresentar perspectivas futuras?",
        "Os próximos passos da pesquisa, potenciais aplicações práticas e os desafios que a ciência ainda enfrentará.",
        "A afirmação de que a ciência já descobriu tudo sobre o universo e que não há mais nada para pesquisar.",
        "A lista de compras de materiais que os leitores devem adquirir para montar um acelerador de partículas em casa.",
        "O pedido de desculpas dos autores por terem gastado tempo escrevendo sobre assuntos da biologia moderna.",
        "A decisão de todos os pesquisadores de abandonar a carreira acadêmica para trabalhar no comércio de roupas.",
        "O fechamento prospectivo situa a ciência como um processo dinâmico, investigativo e em permanente construção."
    ),
    (
        16, "basico",
        "Qual é a atitude do redator ético de divulgação científica em relação ao sensacionalismo?",
        "Evita manchetes milagrosas ou promessas infundadas, apresentando as descobertas com equilíbrio e prudência.",
        "Cria manchetes falsas afirmando que a cura definitiva de todas as doenças será lançada amanhã no mercado.",
        "Inventa dados científicos fantasiosos para garantir que a reportagem seja a mais compartilhada na internet.",
        "Publica fotografias de seres extraterrestres para chamar a atenção dos jovens leitores de revistas científicas.",
        "Afirma que os remédios tradicionais devem ser substituídos imediatamente por pós mágicos vendidos na feira.",
        "A ética da divulgação científica exige responsabilidade, recusando o sensacionalismo que gera falsas expectativas."
    ),
    (
        17, "basico",
        "Como a presença de perguntas retóricas no subtítulo de uma matéria atua na interação com o leitor?",
        "Desperta a curiosidade natural, convida à reflexão e instiga o interlocutor a buscar a resposta no texto.",
        "Comprova que o jornalista não sabe nada sobre o assunto e precisa pedir respostas aos leitores nas redes.",
        "Obriga os estudantes a fazer provas escritas antes de poder continuar a leitura das páginas da revista.",
        "Cria dúvidas sobre a competência dos cientistas que trabalharam no projeto de pesquisa divulgado.",
        "Substitui a necessidade de apresentar dados verdadeiros e comprovados ao longo de toda a matéria.",
        "Perguntas retóricas guiam a atenção do leitor, transformando o texto em um percurso investigativo compartilhado."
    ),
    (
        18, "basico",
        "O que representa a 'alfabetização científica' na formação dos estudantes do ensino fundamental?",
        "A capacidade de compreender conceitos científicos fundamentais e utilizá-los na tomada de decisões cidadãs conscientes.",
        "A memorização obrigatória da tabela periódica inteira no primeiro dia de aulas de ciências da turma.",
        "A exigência de que todos os alunos publiquem artigos acadêmicos em revistas internacionais da Europa.",
        "O hábito de comprar livros didáticos usados para revender com desconto para os colegas de classe.",
        "A proibição de conversar sobre temas do meio ambiente fora das dependências do laboratório escolar.",
        "A alfabetização científica empodera o cidadão para avaliar evidências e resistir a enganos e pseudociências."
    ),
    (
        19, "basico",
        "Qual recurso tipográfico costuma destacar termos científicos ou estrangeiros no corpo da matéria?",
        "O uso de itálico ou aspas, sinalizando ao leitor que se trata de um vocábulo especializado ou forâneo.",
        "O emprego de letras gigantescas que ocupam três linhas consecutivas da mesma frase do artigo.",
        "A substituição de todas as letras da palavra por números negativos escritos em ordem decrescente.",
        "A pintura manual de cada letra com canetas de tinta fluorescente antes da entrega aos alunos.",
        "A impressão das palavras de cabeça para baixo para exercitar a visão espacial dos leitores adultos.",
        "O itálico demarca formalmente o termo técnico ou estrangeiro, alertando para seu estatuto linguístico próprio."
    ),
    (
        20, "basico",
        "Por que as descobertas científicas devem ser comunicadas à sociedade em linguagem acessível?",
        "Porque a ciência é financiada prioritariamente por recursos públicos e suas aplicações afetam a vida de todos.",
        "Porque os cientistas precisam provar que são melhores escritores do que os autores de romances ficcionais.",
        "Porque as leis de imprensa obrigam que todas as notícias sejam lidas obrigatoriamente por crianças de dez anos.",
        "Porque as revistas de ciência precisam vender anúncios de brinquedos para cobrir os custos de impressão.",
        "Porque os laboratórios pretendem fechar suas portas e transferir as pesquisas para estudantes do bairro.",
        "O compromisso público da ciência exige prestação de contas, transparência e retorno formativo à sociedade."
    ),

    # --- INTERMEDIÁRIOS (Q21 a Q40) ---
    (
        21, "intermediario",
        "No fragmento 'A camada de ozônio funciona como um protetor solar planetário, filtrando os raios ultravioleta mais nocivos', o recurso mobilizado:",
        "Utiliza uma metáfora cotidiana para tornar imediatamente intuitiva a função vital da atmosfera terrestre.",
        "Informa que as praias brasileiras devem vender produtos cosméticos produzidos a partir de gases nobres.",
        "Critica severamente os banhistas que não compram óculos escuros durante as férias de verão no litoral.",
        "Comprova que a atmosfera da Terra é composta por cremes hidratantes fabricados por indústrias químicas.",
        "Afirma que o planeta Terra foi pintado com tintas de proteção contra tempestades de poeira lunar.",
        "A metáfora didática do protetor solar conecta a física atmosférica a uma prática de saúde pessoal conhecida."
    ),
    (
        22, "intermediario",
        "Considere: 'Os dados foram obtidos por meio de ensaios duplo-cegos com dez mil voluntários'. A menção ao método duplo-cego:",
        "Demonstra que nem os participantes nem os pesquisadores sabiam quem recebia o remédio ou o placebo, garantindo imparcialidade.",
        "Indica que os testes clínicos foram realizados no escuro para economizar energia nas instalações dos laboratórios.",
        "Comprova que todos os voluntários da pesquisa médica tinham problemas graves de visão congênita não tratada.",
        "Significa que os cientistas fecharam os olhos durante a aplicação das injeções para não sentir medo de agulhas.",
        "Revela que o experimento foi cancelado pelos órgãos de fiscalização sanitária por falta de iluminação no prédio.",
        "O padrão duplo-cego elimina vieses cognitivos e expectativas psicológicas, conferindo rigor aos resultados."
    ),
    (
        23, "intermediario",
        "Em 'A mitocôndria, isto é, a usina de energia da célula, converte nutrientes em combustível bioquímico', o termo entre vírgulas atua como:",
        "Aposto explicativo didático que reformula o termo especializado por meio de uma comparação funcional imediata.",
        "Vocativo que chama a atenção do leitor para que ele acorde durante as explicações de citologia na aula.",
        "Adjunto adverbial de tempo que indica que a respiração celular ocorre apenas durante os dias úteis da semana.",
        "Oração subordinada concessiva que desmente a importância das mitocôndrias no organismo humano sadio.",
        "Termo pleonástico vicioso que deve ser eliminado do texto por ferir as normas da redação oficial culta.",
        "O aposto 'isto é, a usina de energia da célula' opera como reformulação didática basilar na popularização científica."
    ),
    (
        24, "intermediario",
        "Qual é a vantagem comunicativa de utilizar um gráfico de barras em vez de um parágrafo longo com trinta números?",
        "Facilitar a visualização comparativa e permitir que o leitor perceba tendências e contrastes de forma rápida e segura.",
        "Impedir que os leitores descubram quais foram os valores reais arrecadados pelas equipes de pesquisa no ano.",
        "Substituir o trabalho de redação dos jornalistas por desenhos coloridos feitos por programas de computador.",
        "Garantir que apenas estudantes de matemática consigam compreender as conclusões apresentadas no artigo.",
        "Aumentar o tempo necessário para que o leitor consiga entender a matéria publicada na revista de ciências.",
        "A visualização gráfica sintetiza dados quantitativos volumosos em representações espaciais de fácil apreensão."
    ),
    (
        25, "intermediario",
        "No trecho 'A despeito do entusiasmo inicial da equipe, os resultados laboratoriais mostraram-se inconclusivos', a oração concessiva:",
        "Registra a honestidade do relato científico ao admitir limitações fáticas, recusando conclusões precipitadas.",
        "Comprova que os pesquisadores cometeram fraudes nos exames para enganar os patrocinadores do projeto.",
        "Afirma que a ciência não serve para explicar fenômenos da natureza e que todos os estudos devem parar.",
        "Critica o entusiasmo dos jovens que escolhem carreiras científicas em faculdades de biologia molecular.",
        "Conclui que os laboratórios modernos deveriam descartar todos os equipamentos de vidro em aterros sanitários.",
        "A sobriedade científica exige o reconhecimento de limites empíricos, afastando o triunfalismo irresponsável."
    ),
    (
        26, "intermediario",
        "Como a inserção do boxe lateral (box) com 'Curiosidades da Ciência' auxilia na experiência de leitura da reportagem?",
        "Fornece informações periféricas complementares e fascinantes sem interromper o fluxo narrativo do texto principal.",
        "Obriga o leitor a recortar o pedaço de papel com tesoura escolar antes de continuar a leitura dos parágrafos.",
        "Cancela a validade de todos os dados estatísticos publicados nas páginas centrais da mesma matéria da revista.",
        "Apresenta anedotas ficcionais que desmentem as conclusões dos cientistas que assinam o trabalho de campo.",
        "Substitui a necessidade de citar os nomes das universidades que financiaram os experimentos de biologia.",
        "O boxe lateral atua como recurso multimodal de dinamização da página, enriquecendo o repertório com leveza."
    ),
    (
        27, "intermediario",
        "Considere: 'O vírus não possui metabolismo próprio: precisa sequestrar a maquinaria celular para se replicar'. A palavra 'sequestrar':",
        "Funciona como metáfora pedagógica vigorosa que expressa a relação de parasitismo intracelular obrigatório do patógeno.",
        "Indica que o vírus cometeu um crime previsto no código penal e deve ser julgado por tribunais de justiça estaduais.",
        "Comprova que as células humanas possuem cofres de segurança onde guardam quantias de moedas estrangeiras.",
        "Afirma que os médicos pediatras devem negociar a libertação das células com os microrganismos invasores.",
        "Revela que o texto foi escrito por um delegado de polícia que não conhece os conceitos básicos da biologia.",
        "O uso metafórico de 'sequestrar' torna palpável a apropriação predatória dos ribossomos celulares pelo genoma viral."
    ),
    (
        28, "intermediario",
        "Por que o artigo de divulgação científica costuma citar cientistas mulheres e pesquisadores de minorias representativas?",
        "Para combater estereótipos históricos que retratam a ciência como atividade exclusiva de homens idosos em jalecos.",
        "Porque as mulheres cientistas cobram honorários profissionais mais baixos para conceder entrevistas a repórteres.",
        "Porque a legislação de imprensa proíbe a publicação de declarações emitidas por pesquisadores do sexo masculino.",
        "Para provar que os experimentos laboratoriais só funcionam quando realizados por equipes formadas por parentes.",
        "Para sortear bolsas de estudos internacionais exclusivamente entre as leitoras que enviarem cartas à redação.",
        "A representatividade na divulgação científica democratiza o imaginário, inspirando novas gerações e refletindo a diversidade real."
    ),
    (
        29, "intermediario",
        "No fragmento 'A hipótese parecia sólida; contudo, os ensaios práticos a refutaram categoricamente', o verbo 'refutar' significa:",
        "Derrubar ou desmentir uma teoria por meio da apresentação de contraprovas e evidências empíricas contrárias.",
        "Confirmar integralmente todas as previsões teóricas formuladas pelos cientistas antes do início dos trabalhos.",
        "Publicar a tese em dez livros didáticos diferentes para comemorar o sucesso incontestável da pesquisa realizada.",
        "Elogiar calorosamente os professores que orientaram os trabalhos de pós-graduação nas dependências do colégio.",
        "Guardar os relatórios em caixas lacradas nos arquivos subterrâneos do hospital para proteger segredos de estado.",
        "Refutar é a operação científica de demonstrar a falsidade ou insuficiência de uma hipótese com base em dados reais."
    ),
    (
        30, "intermediario",
        "Qual é o impacto de utilizar imagens de microscopia eletrônica colorizadas artificialmente em uma matéria didática?",
        "Aumentar o contraste visual e evidenciar estruturas celulares que seriam invisíveis aos olhos na escala original em preto e branco.",
        "Enganar a boa-fé dos leitores fazendo-os acreditar que as bactérias reais possuem cores fluorescentes na natureza.",
        "Cumprir exigências de manuais de desenho técnico sobre a pintura de paisagens marinhas em livros de arte moderna.",
        "Garantir que as revistas de ciências gastem todo o seu estoque de tintas coloridas antes do término do ano letivo.",
        "Proibir que pessoas daltônicas leiam as reportagens de ciências da saúde publicadas nos portais da internet.",
        "A colorização digital é recurso semiótico que diferencia organelas e facilita a decodificação da morfologia celular."
    ),
    (
        31, "intermediario",
        "Considere: 'A teoria da relatividade não apenas revolucionou a física teórica, mas também redefiniu a nossa compreensão do tempo'. A correlação 'não apenas / mas também':",
        "Acumula dois impactos científicos fundamentais, destacando a amplitude transformadora da descoberta de Einstein.",
        "Anula a importância da física teórica em favor de reflexões puramente filosóficas sobre o relógio da cozinha.",
        "Conclui que a física não serve para construir tecnologias modernas como satélites de navegação espacial GPS.",
        "Opõe o trabalho dos físicos alemães ao trabalho desenvolvido pelos pesquisadores de universidades americanas.",
        "Explica a razão de os relógios mecânicos atrasarem alguns segundos durante os dias frios de inverno rigoroso.",
        "A estrutura aditiva enfática ('não apenas... mas também') ressalta o duplo alcance revolucionário da teoria."
    ),
    (
        32, "intermediario",
        "Por que as reportagens de divulgação científica devem citar as fontes de financiamento das pesquisas descritas?",
        "Para assegurar transparência ética, permitindo identificar potenciais conflitos de interesse com indústrias privadas.",
        "Para que os leitores saibam o valor monetário exato pago aos cientistas em moedas estrangeiras a cada mês útil.",
        "Para obrigar os estudantes a comprar produtos fabricados pelas fábricas que doaram dinheiro aos pesquisadores.",
        "Para que as empresas farmacêuticas possam processar jornalistas que publicarem notícias sobre remédios genéricos.",
        "Para impedir que os cientistas utilizem dinheiro público em pesquisas sobre o meio ambiente e a saúde da população.",
        "A transparência quanto ao financiamento protege o escrutínio público e garante a integridade da informação científica."
    ),
    (
        33, "intermediario",
        "No anúncio 'Estudo descobre novo planeta', o emprego do presente do indicativo com valor de passado recente:",
        "Confere dinamismo, atualidade e sensação de notícia viva à revelação astronômica divulgada pelo veículo.",
        "Comprova que a descoberta aconteceu há milhares de anos atrás antes mesmo da invenção dos telescópios espaciais.",
        "Indica que os astrônomos têm dúvidas sobre a existência do planeta e pretendem cancelar as observações noturnas.",
        "Obriga o leitor a esperar mais dez anos para ler as conclusões completas sobre a órbita do corpo celeste.",
        "Equivale a um erro gramatical intolerável que deve ser corrigido imediatamente pelo conselho editorial da revista.",
        "O presente jornalístico aproxima o evento do leitor, conferindo vibração e imediatismo ao anúncio científico."
    ),
    (
        34, "intermediario",
        "Qual é a função sociodiscursiva do glossário ao final de um artigo de divulgação científica infantil?",
        "Consolidar a aprendizagem, fornecendo definições concisas e amigáveis dos termos técnicos encontrados na leitura.",
        "Obrigar as crianças a decorar todas as palavras difíceis para recitar perante os pais nas refeições familiares.",
        "Substituir o dicionário escolar tradicional para que os alunos não precisem comprar livros de língua portuguesa.",
        "Preencher as páginas restantes da edição para que a gráfica não precise descartar folhas de papel em branco.",
        "Publicar mensagens cifradas em código morse para testar a agilidade de inteligência dos jovens leitores.",
        "O glossário didático atua como andaime pedagógico que reforça o vocabulário e a autonomia leitora da criança."
    ),
    (
        35, "intermediario",
        "Em 'A fotossíntese pode ser comparada a uma cozinha solar microscópica', a expressão 'cozinha solar' atua como:",
        "Metáfora conceitual simplificadora que traduz a transformação de luz e água em alimento orgânico pela folha.",
        "Instrução técnica sobre como preparar alimentos saudáveis em panelas de pressão em dias de sol quente no quintal.",
        "Crítica severa às pessoas que não comem vegetais verdes durante os almoços de domingo com seus familiares.",
        "Comprovação química de que as plantas necessitam de sal de cozinha e temperos para realizar suas funções vitais.",
        "Aviso de que as cozinhas domésticas devem ser construídas apenas em locais com janelas voltadas para o norte solar.",
        "A analogia da cozinha traduz a complexidade da bioquímica vegetal em um processo doméstico familiar e acessível."
    ),
    (
        36, "intermediario",
        "Por que as conclusões científicas são frequentemente apresentadas com modalizadores como 'os dados sugerem'?",
        "Porque o método científico é antidogmático e reconhece que novos experimentos podem aprofundar ou revisar teses.",
        "Porque os cientistas não confiam em seus próprios microscópios e preferem expressar incertezas nos relatórios.",
        "Porque as agências de fomento exigem que os artigos científicos usem apenas verbos de dúvida nos parágrafos.",
        "Porque os jornalistas têm medo de processos judiciais caso as descobertas sobre vacinas sejam confirmadas.",
        "Porque a legislação de saúde proíbe afirmações com certeza em pesquisas desenvolvidas em hospitais públicos.",
        "A modalização ('sugerem', 'indicam') reflete a prudência investigativa própria da ciência, que recusa dogmas absolutos."
    ),
    (
        37, "intermediario",
        "No fragmento 'A resistência das bactérias aos antibióticos é uma corrida armamentista invisível', a expressão destaca:",
        "A rápida evolução adaptativa dos microrganismos frente aos medicamentos criados pela farmacologia humana.",
        "A compra de equipamentos bélicos pesados pelo Ministério da Defesa para combater epidemias nos quartéis.",
        "A realização de campeonatos esportivos entre estudantes de medicina em quadras poliesportivas da universidade.",
        "O dever de os médicos receitarem remédios caseiros feitos de ervas para tratar infecções bacterianas graves.",
        "A proposta de destruição de todas as farmácias do país para incentivar o tratamento exclusivamente hospitalar.",
        "A metáfora bélica retrata com densidade o dinamismo da seleção natural e o desafio contínuo da medicina moderna."
    ),
    (
        38, "intermediario",
        "Qual recurso garante a progressão temática ao longo de um artigo sobre energia renovável?",
        "A retomada de conceitos por sinônimos, hiperônimos ('fontes limpas', 'matriz sustentável') e conectivos lógicos.",
        "A repetição contínua do nome da mesma empresa de painéis solares em todas as linhas de cada parágrafo escrito.",
        "O cancelamento de todos os verbos de movimento para deixar o texto estático e sem conexão com o tempo real.",
        "A troca aleatória de assuntos entre parágrafos, falando sobre futebol, astronomia e culinária na mesma matéria.",
        "A exclusão de dados estatísticos para que o leitor não precise fazer contas mentais durante a leitura do texto.",
        "Recursos de coesão lexical e conectores organizam a transição fluida entre ideias, sustentando a coerência global."
    ),
    (
        39, "intermediario",
        "Considere: 'O gráfico demonstra que o desmatamento caiu vinte por cento no último ano'. Esse dado serve para:",
        "Fornecer comprovação numérica empírica que sustenta objetivamente a afirmação apresentada no texto verbal.",
        "Avisar que os fiscais ambientais deixaram de trabalhar nas florestas protegidas durante os meses de estiagem.",
        "Comprovar que as árvores cortadas na Amazônia foram replantadas em vasos decorativos dentro de apartamentos.",
        "Exigir que os fazendeiros comprem tratores novos para acelerar a derrubada de matas nativas no interior do país.",
        "Determinar que os estudantes calculem a raiz quadrada de todos os números impressos nas páginas da revista.",
        "A ancoragem quantitativa confere precisão e autoridade empírica irrefutável ao diagnóstico ambiental formulado."
    ),
    (
        40, "intermediario",
        "O que distingue a postura de um leitor com letramento científico ao ler uma notícia sobre um 'remédio milagroso'?",
        "Verificar se o estudo passou por revisão por pares, se foi testado em ensaios clínicos e se há consenso na comunidade.",
        "Comprar imediatamente cem caixas do medicamento pela internet antes que os estoques das farmácias acabem.",
        "Compartilhar a notícia em todos os grupos de mensagens afirmando que a medicina tradicional cometeu erros graves.",
        "Queimar os remédios prescritos pelos médicos do posto de saúde para utilizar apenas chás de plantas silvestres.",
        "Proibir que seus familiares compareçam a consultas médicas em hospitais durante os próximos dez anos corridos.",
        "O leitor cientificamente letrado exige evidências metodológicas sólidas e recusa promessas fáceis de charlatões."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Ao investigar a transposição didática operada pela divulgação científica, um linguista assevera: 'A boa divulgação não simplifica a ciência até desfigurá-la; ela recria o objeto de saber em uma nova chave semiótica, preservando a coerência do método investigativo'. Essa tese defende:",
        "O equilíbrio virtuoso entre clareza comunicativa para leigos e fidelidade rigorosa à verdade conceitual da pesquisa.",
        "A necessidade de que todos os artigos de divulgação tragam equações de cálculo integral escritas em língua alemã.",
        "A autorização para que os jornalistas inventem conclusões fantásticas desde que o público se sinta emocionado na leitura.",
        "A proibição do uso de metáforas em textos didáticos para garantir que apenas pessoas adultas compreendam os dados.",
        "O fechamento das editoras de revistas científicas em favor de canais de vídeos cômicos de redes sociais digitais.",
        "A transposição didática responsável recusa tanto o elitismo hermético quanto a vulgarização enganosa.\n- **Etapa 1:** Afasta a falsa premissa de que popularizar exige rebaixar o conhecimento a fórmulas rasas ou infantis.\n- **Etapa 2:** Elege a mediação semiótica precisa como ponte de emancipação intelectual e respeito à inteligência do público."
    ),
    (
        42, "dificil",
        "No fragmento 'A ciência não é um edifício de verdades imutáveis, mas uma conversa metódica e permanente da humanidade com a realidade, na qual cada resposta gera dez novas perguntas', a concepção de ciência apresentada é:",
        "Dinâmica, falível, investigativa e em constante aperfeiçoamento por meio do crivo de novas evidências empíricas.",
        "Dogmática e autoritária, afirmando que as leis formuladas pelos cientistas gregos antigos nunca poderão ser revistas.",
        "Fantasiosa e sem compromisso com a verdade fática, equiparando as pesquisas laboratoriais a lendas folclóricas.",
        "Inútil para a resolução de problemas práticos como pandemias virais, poluição hídrica e aquecimento atmosférico.",
        "Exclusiva de nações ricas que possuem satélites de observação espacial em órbita contínua ao redor da Terra.",
        "A visão contemporânea supera o positivismo ingênuo da verdade acabada.\n- **Etapa 1:** Desmistifica a ciência como dogma infalível, reconhecendo sua historicidade e caráter provisório e aberto.\n- **Etapa 2:** Consagra a dúvida metódica e a investigação continuada como os verdadeiros motores do progresso científico."
    ),
    (
        43, "dificil",
        "Considere: 'A imunidade de rebanho não é uma barreira mágica, mas um escudo epidemiológico coletivo construído pela soma de vacinações individuais responsáveis'. O uso da expressão 'escudo coletivo' atua para:",
        "Vincular a decisão individual da vacinação ao impacto sistêmico na proteção dos indivíduos clinicamente vulneráveis.",
        "Defender que apenas as pessoas que moram em fazendas e cuidam de rebanhos de ovelhas devem tomar vacinas anuais.",
        "Criticar o Ministério da Saúde por adquirir vacinas fabricadas por laboratórios farmacêuticos internacionais.",
        "Propor que os hospitais comprem escudos medievais de metal para proteger os médicos durante as consultas da tarde.",
        "Isentar os cidadãos da responsabilidade de tomar vacinas caso prefiram permanecer em suas residências isolados.",
        "A metáfora articula responsabilidade ética individual e solidariedade sanitária sistêmica.\n- **Etapa 1:** Traduz o conceito matemático de limiar epidemiológico em uma imagem acessível de proteção compartilhada.\n- **Etapa 2:** Evidencia que a imunização não é mero ato de preservação pessoal, mas pacto cívico de defesa da comunidade."
    ),
    (
        44, "dificil",
        "Ao examinar a cobertura midiática de uma crise climática, o analista aponta: 'A reportagem pecou ao conceder igual tempo de fala a um climatologista com trinta anos de pesquisa e a um negacionista sem qualquer formação acadêmica'. Essa falha constitui:",
        "Uma falsa equivalência jornalística, que confere aparência de equilíbrio onde há, na verdade, consenso contra o charlatismo.",
        "Uma atitude democrática exemplar que deve ser imitada por todas as emissoras de televisão e portais de jornalismo sério.",
        "A prova incontestável de que o aquecimento do planeta Terra é uma farsa inventada por empresas de aparelhos solares.",
        "O dever legal previsto no código de trânsito brasileiro para garantir que todos os motoristas deem suas opiniões.",
        "A exigência de que os cientistas apresentem diplomas de honra ao mérito antes de conceder entrevistas a repórteres.",
        "O balanceamento cego distorce a verdade científica perante a opinião pública.\n- **Etapa 1:** Identifica o erro ético de nivelar o consenso de milhares de pesquisas revisadas por pares a boatos desprovidos de base.\n- **Etapa 2:** Alerta que a 'neutralidade' acrítica confunde o público e legitima o negacionismo predatório e anticientífico."
    ),
    (
        45, "dificil",
        "Em um artigo sobre inteligência artificial, lê-se: 'A máquina não pensa no sentido biológico; ela opera uma sofisticada interpolação estatística de padrões linguísticos capturados em trilhões de textos humanos'. Essa precisão visa:",
        "Desantropomorfizar a tecnologia, dissipando mitos de senciência ou consciência mágica nos modelos de linguagem computacionais.",
        "Afirmar que os computadores modernos têm sentimentos de raiva e ciúme semelhantes aos personagens de romances dramáticos.",
        "Proibir que os estudantes utilizem a internet para pesquisar sobre tópicos de literatura e história da arte moderna.",
        "Exigir que todos os programadores de software façam cursos universitários de enfermagem hospitalar nas capitais.",
        "Declarar que os computadores devem receber salários mensais e direitos previdenciários de aposentadoria por tempo de uso.",
        "A demarcação científica desfaz ilusões cognitivas perigosas.\n- **Etapa 1:** Recusa a projeção de atributos biológicos humanos (pensar, sentir, desejar) em algoritmos matemáticos.\n- **Etapa 2:** Restabelece a realidade material: processamento estatístico de dados criado e alimentado por inteligência humana."
    ),
    (
        46, "dificil",
        "Considere: 'O ensaio clínico foi submetido à revisão por pares (peer review), na qual pesquisadores independentes e anônimos auditaram os cálculos, a metodologia e os controles éticos'. Essa etapa assegura:",
        "O controle de qualidade interno da ciência, impedindo que erros metodológicos, fraudes ou interesses comerciais cheguem à publicação.",
        "A cobrança de taxas financeiras obrigatórias em dinheiro de todos os cientistas que desejarem registrar patentes médicas.",
        "A entrega compulsória de todos os computadores dos laboratórios para peritos judiciais de tribunais de justiça estaduais.",
        "A censura prévia de pesquisas que contrariem as opiniões religiosas dos diretores das revistas científicas internacionais.",
        "A permissão para que os avaliadores roubem as ideias dos autores e publiquem com seus próprios nomes em livros didáticos.",
        "A revisão por pares é o crivo de validação da ciência moderna.\n- **Etapa 1:** Institui a auditoria cega por especialistas independentes que examinam a solidez dos dados e a lógica das conclusões.\n- **Etapa 2:** Blinda o acervo do conhecimento contra o autoengano, a desatenção metodológica e o embuste corporativo."
    ),
    (
        47, "dificil",
        "Ao redigir sobre a descoberta de uma nova espécie fóssil, o autor usa a frase: 'O fóssil de cento e vinte milhões de anos abre uma janela no tempo para compreendermos a transição dos dinossauros para as aves'. O recurso empregado:",
        "Associa a metáfora visual da 'janela no tempo' à relevância macroevolutiva do espécime na filogenia das espécies vivas.",
        "Afirma que o fóssil continha uma janela de vidro fabricada por civilizações tecnológicas que viveram na pré-história.",
        "Comprova que os dinossauros sabiam construir casas de alvenaria com portas e janelas de madeira nas florestas úmidas.",
        "Determina que os ossos de animais antigos sejam comercializados livremente em feiras de artesanato sem autorização oficial.",
        "Critica os paleontólogos que trabalham em museus por não utilizarem relógios modernos para medir o tempo das rochas.",
        "A metáfora temporal articula poesia e rigor geológico.\n- **Etapa 1:** Torna intuitivo o salto temporal abissal por meio da imagem poética e transparente da 'janela'.\n- **Etapa 2:** Conecta o achado material à grande narrativa biológica da evolução e irradiação adaptativa dos seres."
    ),
    (
        48, "dificil",
        "Em um infográfico sobre o ciclo do carbono, o diagrama apresenta setas azuis para os sumidouros naturais e setas vermelhas para as emissões fósseis. Essa escolha semiótica:",
        "Mobiliza a psicologia das cores para diferenciar intuitivamente os processos de absorção benéfica dos fatores de estresse térmico.",
        "Indica que o carbono emitido por fábricas tem cor vermelha e pode ser enxergado flutuando no ar das cidades grandes.",
        "Tem finalidade exclusivamente decorativa sem nenhuma relação com a temperatura global ou com o equilíbrio dos oceanos.",
        "Significa que os oceanos são azuis porque recebem tintas químicas descartadas por empresas multinacionais de navegação.",
        "Serve para testar se os alunos da escola básica sabem distinguir cores primárias durante as avaliações de química.",
        "A linguagem cromática no design infográfico orienta o julgamento analítico.\n- **Etapa 1:** Utiliza o contraste cromático convencional (azul = equilíbrio/vida; vermelho = perigo/calor) como código visual.\n- **Etapa 2:** Facilita a leitura imediata dos fluxos de carbono, destacando o desequilíbrio causado pelas atividades industriais."
    ),
    (
        49, "dificil",
        "Considere: 'A correlação entre dois eventos não implica necessariamente uma relação de causa e efeito; variáveis ocultas podem produzir falsas impressões de causalidade'. Essa advertência metodológica alerta contra:",
        "A falácia da falsa causa, muito comum em discursos pseudocientíficos que associam coincidências a milagres ou culpas.",
        "A utilização de tabelas e gráficos em artigos de ciências biológicas publicados por centros de pesquisa da Europa.",
        "A realização de pesquisas científicas sobre a eficácia de vacinas durante períodos de inverno rigoroso e chuva intensa.",
        "O hábito de ler livros de ficção científica antes de dormir para exercitar a imaginação e a criatividade literária.",
        "A contratação de professores de matemática para ensinar tópicos de literatura clássica para estudantes do nono ano.",
        "O princípio 'correlação não é causalidade' é escudo contra o engano científico.\n- **Etapa 1:** Desmascara a armadilha cognitiva de deduzir que dois fatos simultâneos têm dependência causal direta.\n- **Etapa 2:** Exige o controle rigoroso de variáveis e experimentos controlados antes de afirmar uma lei científica de causa."
    ),
    (
        50, "dificil",
        "Ao pontuar que 'o efeito estufa é um fenômeno natural essencial à vida na Terra, mas a sua intensificação antrópica desregulou o balanço térmico do planeta', o autor estabelece uma distinção entre:",
        "O processo biofísico originário regulador e a sobrecarga poluente gerada pela queima massiva de combustíveis fósseis pela humanidade.",
        "O calor emitido pelas lâmpadas elétricas das casas e a energia liberada por raios durante tempestades de verão no campo.",
        "O ar respirado pelas crianças nas escolas municipais e o oxigênio consumido por animais marinhos nos recifes de corais.",
        "A água potável distribuída pelas concessionárias públicas e a água salgada que compõe os oceanos do hemisfério norte.",
        "A temperatura média dos desertos de areia e o clima frio registrado nas estações científicas instaladas na Antártica.",
        "A clareza conceitual afasta erros frequentes do senso comum.\n- **Etapa 1:** Desfaz o equívoco de tratar o efeito estufa como vilão em si, resgatando seu papel na manutenção da vida térmica.\n- **Etapa 2:** Localiza a crise na intervenção humana desmedida que quebra o ciclo do carbono e aquece a biosfera."
    ),
    (
        51, "dificil",
        "No fragmento 'A epigenética demonstra que o ambiente e os hábitos de vida modulam a expressão dos genes sem alterar a sequência do DNA', o texto populariza:",
        "A plasticidade biológica e a superação do determinismo genético fatalista, valorizando o impacto das escolhas sociais e ecológicas.",
        "A comprovação de que as crianças herdam os diplomas de graduação e os hábitos esportivos de seus pais biológicos.",
        "A afirmação de que o DNA pode ser reescrito utilizando lápis e borrachas especiais em laboratórios de genética médica.",
        "A tese de que todos os seres vivos têm exatamente o mesmo código genético independente de pertencerem a espécies diferentes.",
        "A proibição do consumo de alimentos orgânicos por pessoas que possuam histórico familiar de doenças respiratórias.",
        "A divulgação da epigenética revoluciona a compreensão da vida humana.\n- **Etapa 1:** Rompe com a visão mecanicista e fatalista que reduzia o ser humano ao destino fixo de suas bases nitrogenadas.\n- **Etapa 2:** Abre espaço para a corresponsabilidade social, mostrando como condições de vida e nutrição afetam a saúde hereditária."
    ),
    (
        52, "dificil",
        "Considere: 'O princípio da parcimônia (Navalha de Ockham) preconiza que, entre hipóteses concorrentes com mesmo poder explicativo, a mais simples tende a ser a mais provável'. Esse critério metodológico atua para:",
        "Eliminar suposições desnecessárias, entidades mágicas e teorias conspiratórias mirabolantes sem sustentação empírica.",
        "Obrigar os cientistas a usar navalhas de metal afiadas para raspar as barbas antes de entrar nos laboratórios de pesquisa.",
        "Determinar que todas as explicações de física nuclear sejam escritas em no máximo cinco palavras de uma única sílaba.",
        "Proibir o desenvolvimento de novas vacinas caso existam remédios caseiros feitos com cascas de árvores na região.",
        "Impedir que os pesquisadores comprem livros caros em livrarias internacionais para economizar as verbas do projeto.",
        "A navalha de Ockham poda o excesso de especulações infundadas.\n- **Etapa 1:** Rejeita invenções arbitrárias de forças invisíveis ou conspirações quando os fatos conhecidos explicam o evento.\n- **Etapa 2:** Orienta a formulação de hipóteses elegantes, testáveis e ancoradas nas evidências mais diretas disponíveis."
    ),
    (
        53, "dificil",
        "Em uma matéria sobre astronomia, o autor esclarece: 'Quando olhamos para as galáxias distantes pelo telescópio espacial, estamos literalmente olhando para o passado do cosmos'. Essa constatação apoia-se em:",
        "Um fato da física relativística: a luz possui velocidade finita no vácuo e leva milhões de anos para cruzar as distâncias cósmicas.",
        "Uma teoria de ficção científica que afirma que os astrônomos construíram máquinas de voltar no tempo em montanhas altas.",
        "Um engano grosseiro de matemática que somou os anos de vida dos pesquisadores ao número de estrelas vistas no céu noturno.",
        "Uma poesia lírica escrita por astronautas que viajaram em naves espaciais para além da órbita do planeta Marte nos anos sessenta.",
        "A comprovação de que as galáxias antigas deixaram de brilhar e funcionam apenas como espelhos que refletem a luz do sol.",
        "A divulgação astronômica transforma um limite físico em experiência contemplativa sublime.\n- **Etapa 1:** Demonstra a premissa óptica concreta: como a velocidade da luz é finita, a imagem que chega é fóssil luminar do passado.\n- **Etapa 2:** Permite ao leitor apreender a imensidão do cosmos e o papel dos telescópios como instrumentos de arqueologia estelar."
    ),
    (
        54, "dificil",
        "Ao analisar a comunicação de riscos durante uma epidemia sanitária, os cientistas recomendam 'falar com transparência sobre as incertezas, em vez de simular certezas dogmáticas que se desfazem com o surgimento de novas variantes'. Essa postura visa:",
        "Preservar a credibilidade da ciência a longo prazo, educando a população sobre a dinâmica mutável e evolutiva dos vírus.",
        "Amedrontar as famílias para que todos comprem medicamentos caros e estoquem alimentos em suas residências por cinco anos.",
        "Desautorizar o trabalho dos médicos de hospitais públicos em favor de curandeiros que vendem raízes medicinais em feiras.",
        "Permitir que as escolas suspendam as aulas presenciais indefinidamente sem prestar contas aos pais e à comunidade local.",
        "Garantir que as emissoras de rádio transmitam apenas notícias engraçadas para evitar que os cidadãos fiquem preocupados.",
        "A transparência na incerteza constrói confiança cívica sólida e madura.\n- **Etapa 1:** Desfaz a expectativa infantilizada de respostas instantâneas perfeitas perante fenômenos biológicos novos.\n- **Etapa 2:** Estabelece um pacto de lealdade com a população, mostrando que a ciência ajusta suas rotas à medida que os dados avançam."
    ),
    (
        55, "dificil",
        "Considere: 'A microbiota intestinal atua como um segundo cérebro metabólico, produzindo neurotransmissores que influenciam o humor e a imunidade'. A expressão 'segundo cérebro' opera como:",
        "Metáfora biológica didática que ressignifica o intestino, superando a visão restrita de mero tubo digestivo de resíduos.",
        "Diagnóstico médico de que os seres humanos possuem dois cérebros idênticos com neurônios pensantes dentro do estômago.",
        "Ordem judicial para que os estudantes façam exames de tomografia computadorizada na barriga antes das provas bimestrais.",
        "Crítica às pessoas que estudam muitas horas por dia sem comer alimentos ricos em açúcares e gorduras saturadas.",
        "Equívoco anatômico cometido por desenhistas que ilustraram livros de ciências com imagens de animais de desenho animado.",
        "A metáfora reconfigura o imaginário sobre a fisiologia humana.\n- **Etapa 1:** Rompe com a visão mecanicista e fragmentada dos órgãos, revelando a teia integrada de comunicação endócrina e neural.\n- **Etapa 2:** Estimula o autocuidado e o consumo alimentar consciente, demonstrando o impacto direto da microbiota na saúde mental."
    ),
    (
        56, "dificil",
        "No fragmento 'A gravidade quântica tenta conciliar a relatividade geral, que rege o cosmos em macroescala, com a mecânica quântica, que descreve as partículas subatômicas'. Esse projeto teórico busca:",
        "Superar a cisão da física moderna formulando uma teoria unificada que descreva a totalidade dos fenômenos da matéria.",
        "Provar que os planetas do sistema solar são compostos unicamente por elétrons e prótons congelados no vácuo espacial.",
        "Encerrar todos os cursos de astronomia do país para que os professores ensinem apenas química orgânica nas faculdades.",
        "Acelerar o movimento dos ponteiros dos relógios mecânicos em dias chuvosos por meio de ímãs de alta potência magnética.",
        "Comprovar que as partículas subatômicas são vivas e possuem sentimentos semelhantes aos animais domésticos das casas.",
        "O texto sintetiza o 'Santo Graal' da física teórica contemporânea.\n- **Etapa 1:** Expõe a tensão dialética entre os dois pilares monumentais da física que usam linguagens matemáticas inconciliáveis.\n- **Etapa 2:** Apresenta a busca de uma teoria do todo com elegância didática, situando o estudante na vanguarda do saber humano."
    ),
    (
        57, "dificil",
        "Ao pontuar que 'o uso de animais em experimentos laboratoriais deve obedecer ao princípio dos 3Rs: Substituição (Replacement), Redução (Reduction) e Refinamento (Refinement)', a bioética estabelece:",
        "A obrigação moral e legal de buscar alternativas viáveis, minimizar o número de sujeitos e abolir o sofrimento na pesquisa.",
        "A ordem expressa de que todos os animais silvestres do país sejam doados para fazendas particulares do interior do estado.",
        "A proibição do consumo de carnes e laticínios por estudantes matriculados em cursos de graduação em ciências biomédicas.",
        "A exigência de que os cientistas criem animais mágicos com três orelhas e três caudas para realizar testes genéticos.",
        "O encerramento imediato de todas as faculdades de medicina veterinária que realizam consultas com cães e gatos feridos.",
        "A bioética civiliza a pesquisa e protege a senciência dos seres vivos.\n- **Etapa 1:** Impõe o dever ético de adotar culturas de células e modelos computacionais sempre que possível (Substituição).\n- **Etapa 2:** Vincula a prática científica ao imperativo humanitário de reduzir ao mínimo o número de animais e evitar qualquer dor."
    ),
    (
        58, "dificil",
        "Considere: 'A transição energética para fontes renováveis não é mero capricho ecológico, mas uma exigência termodinâmica e climática inadiável para a preservação das condições de habitabilidade da biosfera'. Esse argumento situa a ecologia como:",
        "Um imperativo biofísico de sobrevivência planetária, fundamentado nas leis da termodinâmica e na conservação dos sistemas vivos.",
        "Uma moda passageira criada por estilistas de roupas verdes para vender tecidos de algodão orgânico em feiras de artesanato.",
        "Uma teoria de economia agrária que defende que todos os cidadãos devem abandonar as cidades e plantar milho no campo.",
        "Um plano governamental para proibir a circulação de bicicletas em avenidas pavimentadas durante os finais de semana.",
        "A obrigação de que os estudantes passem as férias escolares lavando painéis solares instalados nos telhados do colégio.",
        "A tese afasta o reducionismo que rebaixa o debate ambiental a discurso 'ideológico' ou secundário.\n- **Etapa 1:** Demonstra a base material incontestável: a exaustão de estoques fósseis finitos e o limite de saturação da atmosfera.\n- **Etapa 2:** Elege a sustentabilidade não como escolha estética opcional, mas como condição material de permanência da vida civilizada."
    ),
    (
        59, "dificil",
        "Ao afirmar que 'a ciência precisa de contadores de histórias rigorosos para que seus tesouros intelectuais não fiquem soterrados sob montanhas de papéis acadêmicos indecifráveis', o autor destaca:",
        "A nobreza social e a urgência pedagógica do divulgador científico como mediador indispensável entre a academia e o povo.",
        "A necessidade de que os cientistas contratem autores de peças de teatro cômico para escrever relatórios de química geral.",
        "A decisão das universidades públicas de queimar todos os livros didáticos antigos para economizar espaço em depósitos.",
        "A obrigação de que os estudantes do ensino fundamental escrevam contos de fadas antes de ingressar nas aulas de física.",
        "O dever de os jornais da cidade publicarem notícias sobre medicina apenas nas páginas de entretenimento e horóscopo diário.",
        "A reflexão celebra a arte da mediação cultural e científica.\n- **Etapa 1:** Reconhece que a hiperespecialização acadêmica corre o risco de se isolar em torres de marfim inócuas e elitistas.\n- **Etapa 2:** Consagra o jornalista e o educador científico como pontes vitais de generosidade, partilha e emancipação da sociedade."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a arquitetura discursiva, a transposição didática e o compromisso democrático do artigo de divulgação científica:",
        "O artigo de divulgação científica traduz saberes acadêmicos especializados em linguagem acessível e multissemiótica por meio de analogias, reformulações e infográficos, preservando o rigor do método empírico e capacitando o cidadão para o exercício da crítica e da decisão consciente na sociedade democrática.",
        "O artigo de divulgação científica restringe-se a copiar na íntegra as equações matemáticas e os jargões herméticos de papers acadêmicos estrangeiros sem qualquer tipo de explicação pedagógica ou adaptação vocabular para os estudantes da escola básica.",
        "O artigo de divulgação científica é um gênero puramente comercial que visa apenas divulgar promoções financeiras de remédios milagrosos e cosméticos em catálogos coloridos entregues em domicílio por funcionários de farmácias de manipulação.",
        "O artigo de divulgação científica tem como objetivo exclusivo entreter as crianças com histórias cômicas sobre animais falantes e seres mitológicos, dispensando a necessidade de qualquer embasamento factual ou verificação laboratorial séria.",
        "O artigo de divulgação científica deve omitir os nomes dos pesquisadores, as metodologias empregadas e as fontes de financiamento para evitar que os leitores façam perguntas incômodas sobre a veracidade das teorias expostas nas revistas.",
        "A afirmativa resume com perfeição e precisão técnica a essência do artigo de divulgação científica.\n- **Etapa 1:** Sintetiza a mecânica semiótica: transposição didática precisa, recursos multimodais (infográficos) e clareza analógica.\n- **Etapa 2:** Consagra sua função política e republicana: alfabetização científica cidadã, combate ao obscurantismo e emancipação social."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF89LP24, EF89LP25, EF89LP26 | dificuldade: {dif} | objeto: O Artigo de Divulgação Científica e o Texto Didático-Científico: Transposição Didática, Precisão Terminológica e Recursos Infográficos -->\n"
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
6. MARCUSCHI, Luiz Antônio. *Produção Textual, Análise de Gêneros e Compreensão*. São Paulo: Parábola Editorial, 2008.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 17!")

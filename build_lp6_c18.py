# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 18 de Língua Portuguesa - 6º Ano:
Objeto: Vida Pública e Cidadania: Textos Reivindicatórios (Abaixo-Assinado, Petição Online) e Textos Normativos e Regulamentares
Habilidades: EF67LP15, EF67LP16, EF67LP17, EF67LP18, EF67LP19
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-18-campo-vida-publica-textos-reivindicatorios-normativos/ebooks/ef67lp15-ef67lp17-textos-reivindicatorios-exercicios.md"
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
unidade_temática: "Campo de Atuação na Vida Pública"
objeto_de_conhecimento: "Vida Pública e Cidadania: Textos Reivindicatórios (Abaixo-Assinado, Petição Online) e Textos Normativos e Regulamentares"
habilidades: "EF67LP15, EF67LP16, EF67LP17, EF67LP18, EF67LP19"
ebook_fonte: "ef67lp15-ef67lp17-textos-reivindicatorios.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Textos Reivindicatórios e Normativos na Vida Pública

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Qual é o objetivo principal de um texto reivindicatório na vida pública?",
            [
                "Solicitar a solução de um problema coletivo ou a garantia de um direito a uma autoridade.",
                "Contar uma lenda divertida com personagens folclóricos para distrair as crianças.",
                "Vender produtos importados com desconto especial em feiras comerciais do bairro.",
                "Ensinar receitas culinárias tradicionais com ingredientes típicos da região.",
                "Apresentar poemas românticos rimados para homenagear personalidades históricas."
            ],
            "O texto reivindicatório formaliza uma queixa ou solicitação de providências a um representante do poder público."
        ),
        # Q02 (B)
        (
            "Como se define formalmente o documento denominado abaixo-assinado?",
            [
                "Um bilhete confidencial assinado com pseudônimo e enviado por correio anônimo.",
                "Uma manifestação coletiva escrita por várias pessoas com assinaturas para cobrar melhorias.",
                "Um livro de poesias ilustrado com desenhos feitos por estudantes de artes plásticas.",
                "Um contrato de compra e venda de veículos usados com firma reconhecida em cartório.",
                "Um resumo escolar feito para estudar os capítulos de ciências antes de uma prova."
            ],
            "O abaixo-assinado reúne assinaturas físicas de cidadãos que compartilham uma demanda cívica em comum."
        ),
        # Q03 (C)
        (
            "Em relação ao vocativo inicial de um abaixo-assinado, qual é o seu papel?",
            [
                "Descrever o clima meteorológico da cidade no dia da entrega do documento.",
                "Listar os nomes de todos os moradores que não concordaram em assinar o texto.",
                "Identificar formalmente o cargo e a autoridade pública a quem o documento se dirige.",
                "Explicar o significado de palavras difíceis encontradas em dicionários antigos.",
                "Apresentar uma piada para descontrair a conversa com o prefeito do município."
            ],
            "O vocativo oficial abre o documento nomeando com respeito e precisão a autoridade competente (ex: Excelentíssimo Prefeito)."
        ),
        # Q04 (D)
        (
            "No corpo de um texto reivindicatório, o que representa a justificativa argumentativa?",
            [
                "O valor financeiro cobrado para imprimir as cópias na papelaria central.",
                "A biografia completa do funcionário público que atenderá o cidadão no balcão.",
                "A relação de filmes de cinema que os moradores gostam de assistir aos domingos.",
                "A explicação clara dos fatos, impactos negativos e dados que comprovam a necessidade da medida.",
                "Uma declaração poética sobre as belezas naturais da cidade e seus jardins floridos."
            ],
            "A justificativa expõe a realidade fática e os argumentos que justificam a necessidade urgente da intervenção solicitada."
        ),
        # Q05 (E)
        (
            "Quais informações devem constar na lista de subscritores de um abaixo-assinado físico?",
            [
                "Apenas o primeiro nome e a cor preferida de cada morador da rua.",
                "O apelido de infância e o time de futebol para o qual a pessoa torce.",
                "A comida favorita e o signo do zodíaco de quem assinou a folha de papel.",
                "O modelo do telefone celular e o número de seguidores nas redes sociais.",
                "O nome completo legível, o número do documento oficial de identidade e a assinatura da pessoa."
            ],
            "A identificação completa com RG ou CPF valida legalmente a adesão de cada cidadão e evita assinaturas falsas."
        ),
        # Q06 (B)
        (
            "Qual expressão tradicional é utilizada no fecho de um abaixo-assinado formal?",
            [
                "Até logo e até a próxima semana se nada de grave acontecer na rua.",
                "Nestes termos, pedem e esperam deferimento, acompanhado de data e local.",
                "Um abraço fraterno e mande lembranças carinhosas a todos os seus parentes.",
                "Pedimos desculpas pelo incômodo e prometemos nunca mais enviar cartas.",
                "Que a sorte esteja ao seu lado durante o próximo sorteio da loteria esportiva."
            ],
            "A fórmula protocolar 'Nestes termos, pedem deferimento' formaliza o encerramento do pedido à autoridade."
        ),
        # Q07 (C)
        (
            "O que caracteriza uma petição pública online em plataformas digitais de cidadania?",
            [
                "A necessidade de enviar cartas manuscritas seladas pelo correio postal convencional.",
                "A exigência de que os signatários morem rigorosamente na mesma casa do autor.",
                "A circulação virtual na rede, permitindo coleta rápida de assinaturas e inclusão de fotos e vídeos.",
                "A proibição do uso de imagens, links e textos explicativos sobre o problema denunciado.",
                "O pagamento obrigatório de taxas mensais para cada cidadão que apoiar a causa."
            ],
            "As petições digitais ampliam o alcance comunitário, permitindo apoio ágil e uso de mídias probatórias."
        ),
        # Q08 (D)
        (
            "O que são textos normativos e regulamentares na vida em sociedade?",
            [
                "Histórias de aventura que narram viagens de exploração a ilhas distantes.",
                "Músicas populares cantadas em festivais para animar o público jovem.",
                "Notícias de jornal que relatam eventos esportivos do campeonato escolar.",
                "Conjuntos de normas e leis que estabelecem direitos, deveres, regras e sanções para a coletividade.",
                "Mensagens instantâneas trocadas entre amigos em aplicativos de bate-papo."
            ],
            "Textos normativos delimitam condutas permitidas e proibidas para organizar a vida pacífica em comunidade."
        ),
        # Q09 (E)
        (
            "Qual é a unidade fundamental de organização dos textos legais e regulamentares?",
            [
                "A estrofe poética rimada.",
                "O refrão musical repetido.",
                "O verso métrico decassílabo.",
                "A manchete em destaque gráfico.",
                "O artigo, identificado pela abreviatura Art."
            ],
            "O artigo é o núcleo elementar que contém o enunciado principal da regra jurídica ou institucional."
        ),
        # Q10 (A)
        (
            "De acordo com a técnica legislativa, como se numeram os artigos do primeiro ao nono?",
            [
                "Utilizando números ordinais com o símbolo indicador de grau (Art. 1º até Art. 9º).",
                "Utilizando algarismos romanos em letras minúsculas (Art. i até Art. ix).",
                "Escrevendo apenas o nome do número por extenso com letras coloridas.",
                "Utilizando números cardinais simples sem nenhum símbolo adicional (Art. 1 até Art. 9).",
                "Utilizando códigos binários compostos exclusivamente por zeros e uns."
            ],
            "Pela convenção legislativa brasileira, até o artigo 9º usa-se ordinal (1º, 2º...); do 10 em diante, usa-se cardinal."
        ),
        # Q11 (C)
        (
            "Qual símbolo gráfico tradicional representa o parágrafo em um documento legal?",
            [
                "O ponto de exclamação duplo.",
                "A arroba de endereço eletrônico.",
                "O sinal de parágrafo legal (§).",
                "O asterisco de nota de rodapé.",
                "O sinal de porcentagem matemática."
            ],
            "O símbolo tipográfico § representa o parágrafo, usado para desdobramentos de um artigo legal."
        ),
        # Q12 (D)
        (
            "Quando um artigo de lei possui apenas um parágrafo explicativo, como ele é denominado?",
            [
                "Parágrafo secreto.",
                "Parágrafo preliminar.",
                "Parágrafo transitório.",
                "Parágrafo único.",
                "Parágrafo especial."
            ],
            "Na técnica legislativa, a existência de apenas um parágrafo exige a denominação por extenso 'Parágrafo único'."
        ),
        # Q13 (E)
        (
            "Como são identificados os incisos que desdobram as situações previstas em um artigo?",
            [
                "Por letras maiúsculas entre colchetes.",
                "Por símbolos musicais desenhados na margem.",
                "Por pontuações de reticências sucessivas.",
                "Por datas de calendário civil em ordem decrescente.",
                "Por algarismos romanos sequenciais, como I, II, III e IV."
            ],
            "Os incisos desdobram hipóteses ou enumerações do artigo e são identificados por algarismos romanos."
        ),
        # Q14 (A)
        (
            "Em relação às alíneas em textos jurídicos, como elas costumam ser demarcadas?",
            [
                "Por letras minúsculas seguidas de parêntese, como a), b) e c).",
                "Por desenhos geométricos triangulares e circulares coloridos.",
                "Por números inteiros negativos entre aspas duplas.",
                "Por palavras em latim grafadas em letras maiúsculas.",
                "Por pontos de interrogação posicionados no início da oração."
            ],
            "As alíneas detalham o conteúdo de um inciso e são formalmente identificadas por letras minúsculas seguidas de parêntese."
        ),
        # Q15 (B)
        (
            "O que significa a sigla ECA no ordenamento jurídico brasileiro?",
            [
                "Encontro Cultural de Artistas e Produtores de Cinema.",
                "Estatuto da Criança e do Adolescente, instituído pela Lei 8.069 de 1990.",
                "Escola Comunitária de Atletas Amadores de Futebol de Salão.",
                "Empresa Central de Abastecimento de Alimentos Perecíveis.",
                "Exame Cívico para Acesso ao Ensino Superior e Tecnológico."
            ],
            "O ECA é a legislação federal que assegura os direitos integrais e prioritários da infância e da juventude no Brasil."
        ),
        # Q16 (D)
        (
            "Qual princípio fundamental orienta a proteção aos jovens segundo o ECA?",
            [
                "O dever de trabalhar desde a infância para pagar as contas escolares.",
                "A preferência absoluta aos interesses comerciais de grandes empresas.",
                "A submissão irrestrita das crianças à vontade exclusiva dos adultos sem defesa.",
                "A proteção integral e a prioridade absoluta aos direitos da criança e do adolescente.",
                "A proibição de que jovens frequentem escolas públicas e bibliotecas comunitárias."
            ],
            "O ECA reconhece crianças e adolescentes como sujeitos plenos de direitos com prioridade absoluta no atendimento social."
        ),
        # Q17 (E)
        (
            "Qual é o principal objetivo do Código de Defesa do Consumidor (CDC)?",
            [
                "Permitir que fabricantes vendam produtos vencidos sem sofrer punições judiciais.",
                "Impedir que as pessoas comprem alimentos saudáveis em feiras de produtores locais.",
                "Obrigar os compradores a pagarem o dobro do preço anunciado nas prateleiras das lojas.",
                "Proibir que os cidadãos façam reclamações formais nos órgãos de defesa do consumidor.",
                "Equilibrar as relações de consumo, protegendo o comprador e garantindo transparência e segurança."
            ],
            "O CDC tutela os direitos do consumidor, assegurando clareza de dados, troca de mercadorias defeituosas e reparação."
        ),
        # Q18 (A)
        (
            "O que é o Regimento Escolar de uma unidade de ensino?",
            [
                "O conjunto de normas internas que rege os direitos, deveres e a convivência na comunidade escolar.",
                "O livro de histórias fictícias lido pelos estudantes durante as férias de verão.",
                "A planilha financeira secreta que guarda os comprovantes de despesas da diretoria.",
                "O cardápio alimentar semanal planejado para a distribuição da merenda na cantina.",
                "Um mapa geográfico que mostra as capitais dos países da América do Sul."
            ],
            "O Regimento Escolar é a norma institucional que organiza as relações, direitos e obrigações dentro da escola."
        ),
        # Q19 (B)
        (
            "Por que os verbos nos textos normativos aparecem com frequência no presente do indicativo?",
            [
                "Porque o autor quer expressar que a ação aconteceu na semana passada.",
                "Porque o presente assume valor deôntico, indicando uma obrigação permanente e contínua.",
                "Porque a lei é uma poesia que busca emocionar o leitor com frases de alegria.",
                "Porque as regras jurídicas perdem a validade no momento exato em que são lidas.",
                "Porque a gramática proíbe o uso de verbos no futuro em qualquer texto em língua portuguesa."
            ],
            "O valor deôntico no presente do indicativo institui uma norma atemporal e mandatória (ex: 'É proibido', 'O aluno tem o direito')."
        ),
        # Q20 (C)
        (
            "A quem o cidadão deve encaminhar uma carta de reclamação sobre um produto defeituoso?",
            [
                "Ao autor do livro de literatura que leu durante as aulas de língua portuguesa.",
                "A uma estação de rádio de outro país que toca músicas clássicas estrangeiras.",
                "Ao Serviço de Atendimento ao Consumidor (SAC) da empresa ou a um órgão do Procon.",
                "Ao guarda florestal do parque estadual mais distante do seu município.",
                "Aos colegas de sala que ainda não completaram as lições de casa de matemática."
            ],
            "A reclamação de consumo deve ser remetida à empresa responsável ou aos órgãos de proteção cívica (Procon)."
        )
    ]

    q_data_inter = [
        # Q21 (D)
        (
            "Ao comparar o abaixo-assinado físico com a petição online, qual é uma vantagem da modalidade digital?",
            [
                "A petição digital dispensa a necessidade de apresentar justificativas para a solicitação.",
                "O documento online não precisa ser direcionado a nenhuma autoridade pública real.",
                "A internet permite o uso de termos ofensivos e boatos sem qualquer consequência legal.",
                "A rápida difusão pelas redes sociais e a possibilidade de anexar provas em fotos e vídeos.",
                "A certeza absoluta de que todos os pedidos serão atendidos no mesmo dia do envio."
            ],
            "Petições eletrônicas ganham velocidade na mobilização de apoiadores e enriquecem o pleito com evidências visuais."
        ),
        # Q22 (E)
        (
            "Para que um abaixo-assinado tenha validade perante a administração municipal, o que é indispensável?",
            [
                "Que todas as folhas sejam impressas em papel de presente com estampas florais.",
                "Que os cidadãos enviem caixas de doces de presente para a residência dos secretários.",
                "Que a carta contenha rimas poéticas em todos os parágrafos de encerramento da queixa.",
                "Que o documento seja guardado em uma gaveta trancada sem protocolar na prefeitura.",
                "O protocolo formal do documento no órgão público, acompanhado de identificação verídica dos signatários."
            ],
            "O protocolo oficial gera número de processo administrativo, obrigando a gestão pública a emitir resposta legal."
        ),
        # Q23 (A)
        (
            "Por que os textos reivindicatórios devem adotar linguagem cortês e argumentação fundamentada?",
            [
                "Porque a seriedade dos dados e a civilidade fortalecem a legitimidade do pleito perante as leis.",
                "Porque os funcionários públicos só leem mensagens escritas com palavras em língua estrangeira.",
                "Porque insultar as autoridades garante atendimento mais rápido e eficiente aos pedidos populares.",
                "Porque o uso de gírias e ironias ajuda a convencer os juízes a aprovarem reformas urgentes.",
                "Porque documentos escritos com calma não precisam de assinaturas de apoio dos vizinhos."
            ],
            "A argumentação técnica, embasada em fatos e desprovida de agressividade, confere força e credibilidade ao pedido."
        ),
        # Q24 (B)
        (
            "Qual pronome de tratamento é o indicado para iniciar um abaixo-assinado ao prefeito municipal?",
            [
                "Vossa Alteza Real, representante supremo da cidade.",
                "Excelentíssimo Senhor Prefeito Municipal.",
                "Querido amigo de infância e líder da comunidade.",
                "Ilustre colega de time e nobre governante de bairro.",
                "Magnífico Reitor das Faculdades de Ciências Médicas."
            ],
            "Para chefes do poder executivo municipal (prefeitos), o pronome oficial canônico é 'Excelentíssimo'."
        ),
        # Q25 (C)
        (
            "De acordo com o ECA, qual é a obrigação do poder público em relação à educação fundamental?",
            [
                "Permitir que as crianças escolham se desejam ou não comparecer às aulas na escola.",
                "Cobrar mensalidades obrigatórias de famílias que utilizam serviços públicos de ensino.",
                "Garantir ensino fundamental gratuito e obrigatório com prioridade absoluta de atendimento.",
                "Fechar as salas de leitura para reduzir os custos com compra de livros pedagógicos.",
                "Exigir que os estudantes comprem suas próprias carteiras escolares em marcenarias privadas."
            ],
            "O ECA assegura a gratuidade e a obrigatoriedade da educação básica como direito público subjetivo inalienável."
        ),
        # Q26 (D)
        (
            "Como o Código de Defesa do Consumidor trata a publicidade infantil abusiva que induz a criança ao consumo?",
            [
                "Como uma prática comercial exemplar que estimula o raciocínio matemático dos jovens.",
                "Como uma brincadeira inofensiva criada para promover a diversão dos estudantes na internet.",
                "Como um ato permitido desde que o comercial seja exibido durante os programas noturnos.",
                "Como uma infração ilegal que explora a inexperiência e vulnerabilidade do público jovem.",
                "Como uma atividade pedagógica que deve ser ensinada obrigatoriamente dentro das salas de aula."
            ],
            "O CDC proíbe publicidades que se aproveitam da ingenuidade infantil para compelir ao consumo irracional."
        ),
        # Q27 (E)
        (
            "Em relação ao Regimento Escolar, o que significa assegurar o direito à ampla defesa ao aluno acusado de infração?",
            [
                "Aplicar penalidades imediatas sem ouvir a versão dos envolvidos no episódio ocorrido.",
                "Suspender as aulas de todos os colegas de turma até que alguém confesse o erro cometido.",
                "Chamar a polícia militar imediatamente para aplicar advertências na caderneta escolar.",
                "Proibir que a família do aluno tome conhecimento do que aconteceu no ambiente escolar.",
                "Permitir que o estudante se manifeste, apresente justificativas e tenha seu relato considerado com justiça."
            ],
            "A ampla defesa é princípio constitucional que veda punições sumárias sem oportunidade de exposição da verdade."
        ),
        # Q28 (A)
        (
            "Identifique a opção que expressa um dever dos estudantes consagrado no Regimento Escolar:",
            [
                "Zelar pela preservação do patrimônio da escola, mantendo salas e equipamentos conservados.",
                "Recorrer de notas escolares atribuídas pelos professores quando considerar o critério incorreto.",
                "Votar na eleição de representantes de turma e compor as chapas do Grêmio Estudantil.",
                "Ter acesso a merenda escolar saudável e água potável filtrada em todos os intervalos.",
                "Ser tratado com consideração, respeito e dignidade por toda a equipe docente e funcional."
            ],
            "A preservação do patrimônio público escolar é dever cívico de todo estudante matriculado na instituição."
        ),
        # Q29 (B)
        (
            "Qual é a utilidade prática de subdividir um artigo de regimento escolar em incisos e alíneas?",
            [
                "Tornar o texto confuso para que ninguém consiga compreender as diretrizes estabelecidas.",
                "Discriminar detalhadamente situações específicas de direitos e regras sem gerar dúvidas.",
                "Aumentar o número de páginas do documento para vencer concursos de redação jurídica.",
                "Substituir o uso da pontuação gramatical por letras do alfabeto grego arcaico.",
                "Impedir que os pais leiam os direitos garantidos aos seus filhos no ambiente pedagógico."
            ],
            "Incisos e alíneas conferem clareza analítica, organizando condutas e hipóteses de aplicação da norma."
        ),
        # Q30 (C)
        (
            "Qual é a diferença entre uma carta de reclamação individual e um abaixo-assinado comunitário?",
            [
                "A carta de reclamação só pode ser escrita por advogados formados em universidades públicas.",
                "O abaixo-assinado só pode tratar de temas esportivos e de festas comemorativas populares.",
                "A reclamação defende um interesse pontual do cidadão; o abaixo-assinado expressa uma demanda coletiva.",
                "Nenhum dos dois documentos pode conter datas ou assinaturas de identificação dos autores.",
                "A carta de reclamação deve ser cantada em praça pública para ter efeito legal no município."
            ],
            "A carta atende a litígios específicos (ex: troca de produto); o abaixo-assinado mobiliza o interesse público comum."
        ),
        # Q31 (D)
        (
            "Considere o trecho de um abaixo-assinado:\n'Solicitamos a instalação de redutores de velocidade na Rua das Palmeiras, pois o intenso tráfego de caminhões perto da escola põe em risco centenas de crianças.'\nQue componentes estruturais aparecem no trecho?",
            [
                "O vocativo oficial e a lista de assinaturas com número de documento dos moradores.",
                "A datação oficial do documento e o fecho com pedido de deferimento administrativo.",
                "A descrição de uma partida de futebol realizada pelos alunos na quadra da escola.",
                "A formulação da solicitação precisa e a justificativa fática que ampara o pedido.",
                "Um aviso publicitário comercial promovendo a venda de pneus de automóveis na região."
            ],
            "O excerto combina a solicitação expressa (redutor de velocidade) com o fundamento factual de risco à segurança."
        ),
        # Q32 (E)
        (
            "De que maneira as redes sociais colaboram com as petições online contemporâneas?",
            [
                "Apagando as mensagens que contêm pedidos de melhorias nas ruas das cidades brasileiras.",
                "Impedindo que pessoas jovens acessem documentos que tratam de direitos humanos universais.",
                "Obrigando os usuários a pagarem mensalidades bancárias para visualizarem cartas abertas.",
                "Bloqueando a visualização de fotos e vídeos que mostram problemas reais da comunidade.",
                "Amplificando a visibilidade da causa, engajando voluntários e pressionando os gestores públicos por respostas."
            ],
            "A hiperconectividade das redes acelera a conscientização coletiva e fortalece a pressão cívica sobre autoridades."
        ),
        # Q33 (A)
        (
            "Por que o acervo de fotos de buracos em vias públicas enriquece uma petição digital?",
            [
                "Porque imagens atuam como evidências empíricas multimodais que atestam a veracidade do relato.",
                "Porque fotografias substituem a necessidade de identificar a rua e o bairro atingidos.",
                "Porque o poder público só aceita analisar solicitações se houver pinturas artísticas coloridas.",
                "Porque fotos evitam que o autor precise indicar a qual órgão governamental a carta se destina.",
                "Porque imagens diminuem a velocidade de leitura das mensagens enviadas pelos moradores."
            ],
            "A linguagem visual confirma o texto verbal, comprovando a gravidade e a materialidade da situação denunciada."
        ),
        # Q34 (B)
        (
            "Em uma carta de reclamação enviada a uma concessionária de energia, o que deve constar na exposição do problema?",
            [
                "A relação de filmes de televisão que os moradores não puderam assistir durante a noite.",
                "A data da queda de energia, a duração da interrupção, o endereço e eventuais prejuízos causados.",
                "O relato detalhado das viagens de férias feitas pela família durante o ano anterior.",
                "A lista de compras de mantimentos que a família pretende fazer no próximo fim de semana.",
                "Um poema rimado lamentando a escuridão da noite e a ausência da luz das estrelas."
            ],
            "A exposição factual precisa de data, horário, local e descrição dos danos objetivos sustenta a pretensão de reparação."
        ),
        # Q35 (C)
        (
            "Observe o artigo:\n'Art. 15. A comunidade escolar tem o dever de preservar os livros da biblioteca.'\nQue valor o verbo 'tem' assume nessa norma?",
            [
                "Valor condicional que indica dúvida sobre a conservação das páginas dos livros.",
                "Valor de passado remoto que relata um acontecimento ocorrido há muitos anos.",
                "Valor deôntico que institui uma obrigação contínua e permanente a todos os membros.",
                "Valor poético que expressa um desejo de beleza estética para as prateleiras da sala.",
                "Valor interrogativo que propõe uma reflexão filosófica sem resposta imediata."
            ],
            "No discurso normativo, o presente expressa comando imperativo e obrigação atemporal vinculante."
        ),
        # Q36 (D)
        (
            "Por que o princípio do contraditório é obrigatório na aplicação de medidas disciplinares escolares?",
            [
                "Para garantir que a coordenação pedagógica nunca precise conversar com os responsáveis pelo aluno.",
                "Para impedir que os estudantes conversem com os colegas durante as atividades recreativas do pátio.",
                "Para obrigar os alunos a cumprirem castigos físicos definidos por votação em sala de aula.",
                "Para assegurar justiça, permitindo que a parte acusada apresente argumentos antes de qualquer decisão.",
                "Para atrasar o calendário das provas bimestrais de todas as disciplinas da escola."
            ],
            "O contraditório assegura a equidade processual, ouvindo as razões do estudante antes de qualquer sanção educativa."
        ),
        # Q37 (E)
        (
            "De acordo com o CDC, se um calçado apresentar defeito de costura comprovado após a compra, o consumidor tem direito a:",
            [
                "Comprar outro par de sapatos idêntico pagando o triplo do preço registrado na nota.",
                "Pedir desculpas à loja por ter utilizado o calçado durante os dias de chuva no bairro.",
                "Publicar mensagens agressivas e ofensivas na internet sem procurar a assistência da loja.",
                "Entregar o calçado como doação anônima para bibliotecas públicas da sua cidade.",
                "Exigir o conserto no prazo legal e, caso o defeito persista, requerer a troca ou a devolução do dinheiro."
            ],
            "O CDC tutela a garantia legal: a empresa deve sanar o vício ou restituir a quantia paga pelo comprador."
        ),
        # Q38 (A)
        (
            "Qual é o papel do Grêmio Estudantil na gestão democrática de uma escola pública?",
            [
                "Representar a voz dos estudantes, promovendo debates e defendendo seus interesses perante a direção.",
                "Definir o valor das notas de todas as provas bimestrais aplicadas pelos professores da turma.",
                "Contratar e demitir funcionários dos setores de limpeza e vigilância da unidade escolar.",
                "Substituir o trabalho da diretoria na compra de carteiras e ventiladores para as salas de aula.",
                "Organizar exclusivamente torneios de videogame sem participar de debates sobre cidadania escolar."
            ],
            "O Grêmio é órgão autônomo de representação que articula a participação cidadã e o protagonismo jovem na escola."
        ),
        # Q39 (B)
        (
            "Por que os textos normativos evitam expressamente o uso de metáforas poéticas e adjetivos afetivos?",
            [
                "Porque quem redige textos legais não teve oportunidade de frequentar aulas de arte.",
                "Porque a lei requer máxima precisão e clareza, evitando duplas interpretações que gerem incerteza.",
                "Porque as leis são feitas para serem decoradas em apresentações de teatro infantil nas escolas.",
                "Porque o uso de rimas poéticas é exclusividade de contratos de compra e venda imobiliária.",
                "Porque governantes municipais são impedidos de apreciar versos de autores brasileiros."
            ],
            "A clareza técnica e a univocidade previnem litígios interpretativos na aplicação das normas jurídicas."
        ),
        # Q40 (C)
        (
            "Qual é a função prioritária da Ouvidoria Pública em um município ou estado?",
            [
                "Vender ingressos de teatro e cinema com descontos para estudantes da rede pública.",
                "Consertar aparelhos de ar-condicionado das salas dos vereadores durante o período de recesso.",
                "Receber, processar e cobrar providências dos órgãos responsáveis diante de queixas dos cidadãos.",
                "Fazer a pintura artística dos muros dos cemitérios e praças públicas da cidade.",
                "Publicar anúncios comerciais promovendo marcas de brinquedos eletrônicos em redes sociais."
            ],
            "A Ouvidoria é canal institucional de escuta do cidadão para apuração de falhas nos serviços públicos."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Diante de frequentes atropelamentos na porta da escola, alunos redigiram um abaixo-assinado ao prefeito. Qual formulação apresenta os requisitos de clareza fática e fundamentação legal necessários?",
            [
                "Queremos que o trânsito melhore porque a rua é muito barulhenta e não gostamos de buzinas.",
                "Exigimos que todos os carros da cidade sejam apreendidos imediatamente pelos policiais de trânsito.",
                "Pedimos que o prefeito venha nos visitar para comer um bolo de chocolate na hora do intervalo.",
                "Solicitamos a instalação de faixa elevada e semáforo com botoeira, com base no Artigo 227 da Constituição e no Estatuto da Criança e do Adolescente, para resguardar a integridade física de quinhentos alunos.",
                "Rogamos aos céus que os motoristas tenham mais calma e parem de correr perto dos portões escolares."
            ],
            "Alternativa (D).",
            "Identificar os componentes obrigatórios do texto reivindicatório: medida prática precisa (faixa elevada e semáforo) e fundamentação fática e legal (segurança de 500 alunos, Art. 227 da CF e ECA).",
            "Constatar que as demais alternativas pecam por subjetividade, pedidos descabidos, informalidade ou ausência de rigor legal."
        ),
        # Q42 (E)
        (
            "Um aluno do 6º ano comprou uma mochila escolar que descosturou completamente no terceiro dia de uso normal. A loja recusou a troca alegando que 'produtos promocionais não possuem garantia'. Qual análise orienta o estudante?",
            [
                "A loja agiu corretamente, pois itens em liquidação perdem todas as garantias legais previstas no país.",
                "O estudante deve aceitar o prejuízo financeiro e costurar o tecido com barbante em sua casa.",
                "O aluno deve fazer uma fogueira com a mochila em frente ao estabelecimento comercial do bairro.",
                "O Código de Defesa do Consumidor só atende a clientes adultos que recebem salário em contas bancárias.",
                "A recusa é ilegal, pois o CDC estabelece garantia legal obrigatória contra defeitos de fabricação, não podendo o lojista cancelá-la por promoção."
            ],
            "Alternativa (E).",
            "Mobilizar os preceitos do Código de Defesa do Consumidor (CDC) sobre vícios aparentes de fabricação em produtos duráveis.",
            "Reconhecer que a garantia legal independe de termo contratual ou de condições promocionais, sendo cláusula inegociável."
        ),
        # Q43 (A)
        (
            "Considere a redação hipotética de um artigo do Regimento Escolar:\n'Art. 20. É vedado ao educando utilizar aparelhos eletrônicos em sala sem autorização prévia.\n§ 1º O uso será permitido exclusivamente para fins pedagógicos orientados pelo docente.'\nQual análise é correta?",
            [
                "O artigo estabelece a proibição geral e o parágrafo primeiro introduz uma exceção qualificada para atividades pedagógicas.",
                "O parágrafo primeiro desmente integralmente a proibição do artigo, permitindo jogos livres durante todas as aulas.",
                "O artigo autoriza o uso de celulares em qualquer situação desde que os alunos usem fones de ouvido coloridos.",
                "O regimento proíbe até mesmo que os professores utilizem computadores para registrar as frequências escolares.",
                "A norma é nula porque nenhum regimento de escola tem poder para estabelecer regras sobre aparelhos eletrônicos."
            ],
            "Alternativa (A).",
            "Analisar a arquitetura lógica do texto normativo: o caput enuncia a regra geral proibitiva e o § 1º modula a exceção instrumental.",
            "Concluir que o uso é estritamente condicionado à finalidade educativa coordenada pelo professor em sala."
        ),
        # Q44 (B)
        (
            "Um estudante foi acusado de danificar um computador do laboratório escolar e a direção determinou sua suspensão imediata de cinco dias sem ouvi-lo. Conforme os princípios do ECA e do direito escolar, qual vício ocorreu?",
            [
                "Houve acerto exemplar da direção, pois a autoridade pedagógica não precisa ouvir relatos de crianças.",
                "Houve violação do direito à ampla defesa e ao contraditório, que exige escuta prévia e apuração justa dos fatos antes de qualquer sanção.",
                "O único erro foi suspender por cinco dias em vez de transferir o estudante compulsoriamente de colégio.",
                "A direção deveria ter chamado a equipe de reportagem de televisão para filmar o aluno na secretaria.",
                "O ECA determina que alunos do 6º ano nunca podem ser responsabilizados por qualquer conduta material."
            ],
            "Alternativa (B).",
            "Identificar a garantia fundamental da ampla defesa assegurada pelo ECA e pela Constituição da República.",
            "Constatar que a punição sumária sem oportunizar esclarecimentos é arbitrária e contrária ao direito pedagógico."
        ),
        # Q45 (C)
        (
            "Analise dois modelos de redação de carta aberta de moradores pedindo a reforma de uma praça:\nTexto 1: 'Prefeito inútil, a praça virou um lixão porque sua equipe só dorme no trabalho! Faça alguma coisa urgente!'\nTexto 2: 'Ao Prefeito Municipal: Solicitamos a revitalização da Praça das Flores, onde brinquedos enferrujados oferecem perigo às crianças, anexando laudo fotográfico.'\nQual avaliação é adequada?",
            [
                "O Texto 1 é mais eficiente porque a agressividade verbal demonstra maior indignação popular.",
                "Ambos os textos apresentam os mesmos requisitos de técnica e formalidade documental cidadã.",
                "O Texto 2 possui legitimidade discursiva ao apresentar fatos e provas sem desrespeitar os princípios da urbanidade pública.",
                "Nenhum dos dois textos tem capacidade de mobilizar as secretarias municipais de infraestrutura.",
                "O Texto 1 deveria ter sido publicado em versos com rimas para garantir a aprovação da reforma."
            ],
            "Alternativa (C).",
            "Confrontar a eficácia discursiva: o Texto 1 comete ofensas e perde credibilidade institucional.",
            "Reconhecer que o Texto 2 adota registro formal, expõe risco material concreto e anexa evidências comprobatórias."
        ),
        # Q46 (D)
        (
            "Estudantes desejam criar uma petição online para cobrar a ampliação de linhas de ônibus que passam pela escola. A quem a petição deve ser formalmente endereçada para ter eficácia administrativa?",
            [
                "Ao presidente da associação de moradores de outro bairro distante.",
                "Aos motoristas individuais que operam os veículos no horário matutino.",
                "A uma empresa de comércio de pneus instalada na entrada da cidade.",
                "À Secretaria Municipal de Mobilidade Urbana e Transportes ou à empresa gestora das linhas públicas.",
                "Aos administradores das páginas de humor que compartilham memes nas redes sociais."
            ],
            "Alternativa (D).",
            "Identificar a esfera de atribuição administrativa para alterações de rotas e frotas de transporte público coletivo.",
            "Direcionar o documento ao órgão que detém o poder legal de fiscalização e ordenamento da mobilidade urbana."
        ),
        # Q47 (E)
        (
            "Considere a redação de um artigo hipotético de lei ambiental:\n'Art. 5º Os estabelecimentos comerciais deverão substituir sacolas plásticas comuns por embalagens biodegradáveis no prazo de doze meses.'\nQual é o efeito do emprego da locução 'deverão substituir'?",
            [
                "Apresenta uma mera sugestão que os comerciantes podem ignorar livremente.",
                "Indica que as sacolas comuns só devem ser trocadas em dias de chuva torrencial.",
                "Expressa uma ação de passado que já foi concluída pelas lojas do município.",
                "Permite que cada comprador decida quanto dinheiro deseja pagar pelas embalagens.",
                "Expressa um comando normativo com força obrigatória e termo de cumprimento fixado em doze meses."
            ],
            "Alternativa (E).",
            "Compreender a semântica prescritiva da locução de dever acoplada a prazo estipulado por lei.",
            "Constatar que se trata de obrigação legal incondicional sob pena de sanção ao término da data limite."
        ),
        # Q48 (A)
        (
            "O regimento de uma escola particular criou uma cláusula proibindo o ingresso de alunos que usem óculos de grau durante as aulas. Conforme a hierarquia das leis brasileiras, essa norma é:",
            [
                "Nula e sem validade, pois nenhuma regra institucional pode contrariar a Constituição e as leis federais de igualdade e proteção.",
                "Perfeitamente válida, porque cada escola privada possui autonomia absoluta para ditar qualquer determinação.",
                "Válida temporariamente apenas durante o período bimestral de aplicação de provas escritas.",
                "Uma recomendação de saúde ocular que deve ser seguida por todas as famílias da turma.",
                "Um costume pedagógico tradicional que prevalece sobre as decisões dos tribunais de justiça."
            ],
            "Alternativa (A).",
            "Avaliar o princípio da hierarquia das normas jurídicas no ordenamento nacional.",
            "Concluir que regimentos locais subordinam-se categoricamente aos mandamentos constitucionais e infraconstitucionais de não discriminação."
        ),
        # Q49 (B)
        (
            "A água da escola foi cortada por dois dias consecutivos por falha técnica da empresa distribuidora pública, suspendendo as aulas de quinhentos alunos. A direção protocolou uma representação formal. Qual pedido expressa a exigência cidadã correta?",
            [
                "A doação de quinhentos copos de suco concentrado de maracujá para a festa de formatura.",
                "O restabelecimento imediato do fornecimento contínuo e a apresentação de plano preventivo para evitar novas interrupções.",
                "A demissão de todos os funcionários da empresa de saneamento sem direito a pagamento salarial.",
                "O cancelamento do ano letivo de todas as escolas da região metropolitana do estado.",
                "A instalação de piscinas olímpicas no pátio da escola para os alunos tomarem banho de sol."
            ],
            "Alternativa (B).",
            "Identificar o núcleo da obrigação do prestador de serviço público essencial (continuidade e eficiência).",
            "Formular a demanda cívica proporcional: restabelecimento imediato e plano de ação preventivo."
        ),
        # Q50 (C)
        (
            "Durante a coleta de assinaturas para um abaixo-assinado escolar que pedia livros novos para a biblioteca, alguns estudantes assinaram com apelidos de desenhos animados. O que a comissão organizadora deve fazer?",
            [
                "Deixar as assinaturas falsas porque números altos impressionam qualquer leitor do documento.",
                "Descartar todo o projeto e desistir de solicitar novos livros para o acervo da escola.",
                "Invalidar as assinaturas informais e orientar os alunos a subscreverem com nome civil e dados oficiais verdadeiros.",
                "Traduzir os apelidos dos personagens de desenho para a língua espanhola antes da entrega.",
                "Cobrar uma multa financeira de cada estudante que brincou durante a assinatura da folha."
            ],
            "Alternativa (C).",
            "Compreender o rigor documental necessário para assegurar a autenticidade jurídica de um processo reivindicatório.",
            "Eliminar registros anônimos ou fictícios para manter a clareza e a credibilidade probatória perante a administração."
        ),
        # Q51 (D)
        (
            "No estatuto do Grêmio Estudantil, lê-se:\n'Art. 12. O mandato da diretoria terá a duração de um ano letivo.\nParágrafo único. É vedada a reeleição consecutiva para o cargo de presidente.'\nQual é a finalidade democrática dessa regra?",
            [
                "Impedir que novos estudantes participem das eleições organizadas anualmente na escola.",
                "Garantir que a mesma pessoa permaneça como presidente por dez anos consecutivos.",
                "Obrigar todos os alunos a estudarem direito antes de ingressarem no conselho de classe.",
                "Garantir a alternância democrática de lideranças e dar oportunidade a diferentes estudantes.",
                "Fazer com que a escola funcione sem nenhuma representação de grêmio a partir do segundo ano."
            ],
            "Alternativa (D).",
            "Decodificar a cláusula de vedação de reeleição consecutiva sob a ótica dos valores democráticos.",
            "Reconhecer que o dispositivo fomenta a renovação de lideranças e a formação cívica plural entre os jovens."
        ),
        # Q52 (E)
        (
            "Um anúncio publicitário na internet exibia um brinquedo afirmando: 'Seus pais só amam você de verdade se comprarem este robô hoje mesmo'. À luz do CDC e do ECA, como essa publicidade é tipificada?",
            [
                "Uma excelente estratégia de comunicação que ajuda a fortalecer a união entre pais e filhos.",
                "Um aviso informativo que orienta as famílias a organizarem suas despesas financeiras mensais.",
                "Uma mensagem neutra e poética que não gera nenhum tipo de impacto emocional nas crianças.",
                "Um texto didático que estimula o aprendizado de robótica nas disciplinas de exatas.",
                "Uma publicidade ilícita e abusiva que apela à vulnerabilidade afetiva infantil para forçar o consumo material."
            ],
            "Alternativa (E).",
            "Analisar o teor do anúncio frente às normas protetivas do CDC (Art. 37) e do ECA.",
            "Concluir que a chantagem emocional direcionada ao público infantojuvenil constitui ilícito de consumo grave."
        ),
        # Q53 (A)
        (
            "Alunos detectaram que a comida da merenda escolar vinha sendo servida frequentemente fria e sem legumes frescos. Qual é o caminho institucional mais correto e democrático para buscar a melhoria?",
            [
                "Elaborar relatório fotográfico e apresentar ao Conselho de Alimentação Escolar e à direção com solicitação formal.",
                "Jogar as bandejas de comida no chão do refeitório em sinal de protesto desorganizado.",
                "Gravar vídeos com ofensas pessoais às cozinheiras da escola e divulgar em páginas anônimas.",
                "Pedir que todos os estudantes deixem de se alimentar por três semanas consecutivas.",
                "Pichar as paredes do refeitório com frases de descontentamento durante o intervalo."
            ],
            "Alternativa (A).",
            "Identificar os canais democráticos legítimos de participação e controle social na gestão da merenda (Conselho de Alimentação e Direção).",
            "Superar manifestações desordenadas e optar pela produção de relatórios fundamentados e encaminhamentos oficiais."
        ),
        # Q54 (B)
        (
            "Em uma assembleia estudantil, foi proposta uma regra com o texto: 'Os alunos não podem fazer barulho excessivo no pátio'. Por que essa redação apresenta fragilidade técnica e como torná-la precisa?",
            [
                "Porque o termo 'alunos' deveria ser substituído pelo nome próprio de cada estudante matriculado.",
                "Porque o termo 'barulho excessivo' é subjetivo; uma redação precisa especifica horários e áreas de silêncio delimitadas.",
                "Porque em assembleias de escola não é permitido redigir textos com mais de cinco palavras.",
                "Porque os textos normativos devem conter termos coloquiais e gírias para facilitar a leitura dos jovens.",
                "Porque a frase deveria ter sido redigida na língua inglesa para seguir padrões internacionais."
            ],
            "Alternativa (B).",
            "Identificar a falta de clareza do termo 'excessivo', suscetível a decisões injustas e conflituosas.",
            "Reconhecer que a técnica normativa requer critérios objetivos e circunstanciados de tempo e espaço."
        ),
        # Q55 (C)
        (
            "Moradores criaram uma petição online pela preservação de uma lagoa ameaçada por entulhos. Além do texto explicativo, anexaram mapa de localização, fotos do descarte clandestino e dados da fauna local. Que ganho essa estratégia proporciona?",
            [
                "Transforma a petição em uma revista em quadrinhos para divertir turistas que visitam a cidade.",
                "Obriga os moradores a pagarem taxas ambientais extras para os órgãos de fiscalização do estado.",
                "Confere robustez probatória multimodal, sensibilizando a opinião pública e municiando os órgãos de fiscalização.",
                "Faz com que o documento não precise ser lido por nenhum promotor de justiça do meio ambiente.",
                "Garante que todas as espécies de peixes da lagoa recebam nomes cadastrados em cartório municipal."
            ],
            "Alternativa (C).",
            "Analisar o impacto do texto multimodal com provas visuais (cartografia, fotografia e dados ecológicos).",
            "Constatar que a integração de dados reforça a consistência técnica da denúncia e potencializa a resposta dos órgãos de fiscalização."
        ),
        # Q56 (D)
        (
            "De acordo com a doutrina de proteção integral do ECA, qual é a finalidade primordial das medidas socioeducativas aplicadas a jovens?",
            [
                "Vingar a sociedade praticando atos de humilhação pública contra o adolescente infrator.",
                "Excluir o jovem definitivamente do convívio familiar e do acesso a escolas públicas da cidade.",
                "Cobrar indenizações em dinheiro vivo diretamente dos professores do colégio do aluno.",
                "Promover a reflexão crítica, a responsabilização e a reintegração social e educativa do jovem.",
                "Obrigar o estudante a trabalhar em fábricas de armamentos pesados sem direito a descanso."
            ],
            "Alternativa (D).",
            "Compreender a natureza pedagógica e formativa das medidas disciplinares e socioeducativas no ECA.",
            "Diferenciar a punição vingativa da proposta formativa de conscientização cívica e responsabilidade social."
        ),
        # Q57 (E)
        (
            "Ao concluir a redação de um requerimento administrativo dirigido à Secretaria de Obras, qual fecho atende às normas de redação oficial?",
            [
                "Espero que vocês consertem isso logo porque senão vou reclamar no grupo da família.",
                "Um abraço forte do seu amigo que adora passear de bicicleta pelos canteiros floridos.",
                "Desculpem se fui indelicado mas a rua está realmente cheia de lama e poeira vermelha.",
                "Sem mais para o momento, espero que tudo se resolva como num passe de mágica.",
                "Nestes termos, com respeito e consideração, pede e aguarda deferimento."
            ],
            "Alternativa (E).",
            "Reconhecer as fórmulas consagradas da tradição administrativa e oficial.",
            "Identificar que a fórmula de encerramento cortês com pedido de deferimento preserva o respeito institucional."
        ),
        # Q58 (A)
        (
            "Para uma campanha escolar de respeito às vagas de estacionamento destinadas a pessoas idosas e com deficiência, os alunos usaram o Artigo do Código de Trânsito Brasileiro. Qual estratégia didática garante a eficiência da mensagem?",
            [
                "Traduzir o mandamento legal em cartazes com linguagem clara, ícones visuais universais e justificativa cidadã empática.",
                "Copiar o artigo inteiro com fontes minúsculas que ninguém consegue ler a dois passos de distância.",
                "Desenhar caricaturas zombeteiras dos motoristas para constrangê-los em frente aos portões.",
                "Escrever a lei em latim jurídico para conferir aspecto solene aos panfletos da campanha.",
                "Prender os carros dos pais que estacionarem por cinco minutos na porta do colégio."
            ],
            "Alternativa (A).",
            "Analisar a transposição didático-comunicativa da norma legal para o espaço de circulação comunitária.",
            "Reconhecer que a clareza verbal articulada a recursos visuais acessíveis fomenta a empatia e a conscientização cívica real."
        ),
        # Q59 (B)
        (
            "Ao analisar um contrato de transporte escolar, a família depara-se com a cláusula: 'A empresa não se responsabiliza por acidentes ocorridos durante o trajeto'. À luz do CDC, como avaliar essa estipulação?",
            [
                "Uma cláusula comum e equilibrada, pois acidentes de trânsito acontecem a qualquer momento.",
                "Uma cláusula abusiva e nula de pleno direito, pois o transportador tem dever legal de segurança com o passageiro.",
                "Um acordo excelente que permite aos pais pagarem tarifas menores no transporte dos estudantes.",
                "Uma regra que só perde a validade se o motorista for multado por excesso de velocidade pelos radares.",
                "Uma norma pedagógica aprovada pela secretaria de transportes para incentivar a caminhada a pé."
            ],
            "Alternativa (B).",
            "Identificar o dever de segurança do transportador e a proibição expressa de renúncia prévia a direitos pelo CDC.",
            "Concluir pela nulidade de cláusula que retira a responsabilidade da empresa em serviços essenciais."
        ),
        # Q60 (C)
        (
            "Durante a semana da cidadania, estudantes simularam uma câmara de vereadores para votar um projeto de lei sobre hortas comunitárias. Qual procedimento reflete o aprendizado da cidadania democrática?",
            [
                "Decidir a aprovação do projeto em uma disputa de cara ou coroa com uma moeda prateada.",
                "Aprovar a regra imediatamente sem ler o conteúdo para terminar a sessão mais cedo.",
                "Debater os impactos ecológicos, ouvir diferentes opiniões, propor emendas e votar com respeito às regras regimentais.",
                "Impedir que os alunos contrários à ideia se manifestem ou façam perguntas aos proponentes.",
                "Deixar que o professor de educação física decida sozinho quais frutas serão plantadas na terra."
            ],
            "Alternativa (C).",
            "Reconhecer os fundamentos do processo democrático: debate fundamentado, escuta plural, respeito a emendas e rito regimental.",
            "Constatar que a deliberação coletiva estruturada consagra o verdadeiro exercício da cidadania participativa na vida pública."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF67LP15 | dificuldade: {dif} | objeto: textos-reivindicatorios-normativos -->\n"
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
- BRASIL. **Constituição da República Federativa do Brasil de 1988**. Brasília: Senado Federal, 1988.
- BRASIL. **Lei nº 8.069, de 13 de julho de 1990**. Dispõe sobre o Estatuto da Criança e do Adolescente (ECA). Brasília, 1990.
- BRASIL. **Lei nº 8.078, de 11 de setembro de 1990**. Código de Proteção e Defesa do Consumidor (CDC). Brasília, 1990.
- MARCUSCHI, Luiz Antônio. **Produção Textual, Análise de Gêneros e Compreensão**. São Paulo: Parábola Editorial, 2008.
- ROJO, Roxane; MOURA, Eduardo (Orgs.). **Multiletramentos na Escola**. São Paulo: Parábola Editorial, 2012.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

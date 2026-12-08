# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 37: A Natureza do Fenômeno Literário: Estética, Mímesis, Catarse, Pacto Ficcional e o Direito à Literatura
"""

import os
import sys
import re
import subprocess

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20) - Reconhecimento e Identificação Direta
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Na obra clássica 'Poética', de Aristóteles, o conceito de 'Mímesis' (frequentemente traduzido como imitação ou representação) define a arte literária como:",
        "alternativas": {
            "a": "Uma recriação verossímil e criativa da realidade humana e de suas ações possíveis, não se reduzindo a uma cópia mecânica, fotográfica ou documental do mundo empírico.",
            "b": "Uma reprodução idêntica de certidões cartorárias e documentos jurídicos oficiais sem qualquer alteração estilística.",
            "c": "Uma mentira perversa inventada por poetas com a finalidade exclusiva de enganar os cidadãos honestos de uma cidade.",
            "d": "Um conjunto de regras de engenharia mecânica para a construção de pontes e embarcações de guerra marítima.",
            "e": "Um protocolo governamental que proíbe o uso de metáforas e figuras de linguagem em peças de teatro."
        },
        "gabarito": "a",
        "resolucao": "Para Aristóteles, a mímesis não é cópia servil, mas recriação artística: a literatura retrata não apenas o que aconteceu de fato, mas aquilo que poderia acontecer segundo a verossimilhança e a necessidade estética."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Na teoria da narrativa literária, o conceito de 'Verossimilhança Interna' refere-se ao fato de que os acontecimentos de uma história devem:",
        "alternativas": {
            "a": "Guardar coerência e consistência lógica com as premissas e regras estabelecidas pelo próprio universo ficcional criado pela obra, mesmo que sejam fantásticos na vida real.",
            "b": "Corresponder milimetricamente às leis da física newtoniana e da química inorgânica comprovadas em laboratório.",
            "c": "Ser atestados por testemunhas reais com declarações assinadas e reconhecidas em cartório civil.",
            "d": "Limitar-se a narrar a biografia documentada de governantes e generais que existiram historicamente.",
            "e": "Ocorrer obrigatoriamente dentro das fronteiras geográficas do território do país onde o livro foi impresso."
        },
        "gabarito": "a",
        "resolucao": "A verossimilhança interna diz respeito à coerência do mundo ficcional em si mesmo: em uma fábula, animais falantes são verossímeis porque o pacto narrativo estabeleceu essa premissa como regra legítima do universo da história."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Na tragédia clássica grega descrita por Aristóteles, o conceito de 'Catarse' (katharsis) designa o efeito estético e psicológico de:",
        "alternativas": {
            "a": "Purgação, purificação e alívio emocional despertados no espectador pelo terror e pela piedade vivenciados diante do sofrimento e do destino do herói trágico.",
            "b": "Sono profundo e anestésico provocado pelo cansaço físico em virtude da longa duração dos espetáculos teatrais.",
            "c": "Indiferença absoluta e falta de sentimentos da plateia em relação aos dramas vivenciados pelas personagens em cena.",
            "d": "Revolta violenta dos cidadãos contra os atores, exigindo a demolição física do anfiteatro da cidade.",
            "e": "Cobrança de ingressos adicionais pelos administradores do teatro ao final de cada ato dramático encenado."
        },
        "gabarito": "a",
        "resolucao": "A catarse é a purificação das emoções: ao experimentar o terror e a compaixão pela personagem trágica, o espectador sublima suas próprias tensões interiores e atinge um estado de reconciliação moral e equilíbrio emocional."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O poeta e filósofo Samuel Taylor Coleridge cunhou a célebre expressão 'Suspensão Voluntária da Descrença' (willing suspension of disbelief) para explicar a atitude na qual o leitor:",
        "alternativas": {
            "a": "Aceita deliberadamente colocar de lado o ceticismo cotidiano e acolher as regras da ilusão ficcional durante a leitura, permitindo-se emocionar com a narrativa inventada.",
            "b": "Acredita de forma ingênua que monstros e dragões mágicos de livros infantis habitam o quintal de sua própria casa.",
            "c": "Recusa-se categoricamente a ler qualquer livro que não contenha fotografias coloridas de acontecimentos jornalísticos reais.",
            "d": "Exige que os autores de romances de ficção prestem depoimento formal perante a polícia antes da publicação.",
            "e": "Suspende o pagamento de compras de livros em lojas virtuais de comércio eletrônico por falta de dinheiro."
        },
        "gabarito": "a",
        "resolucao": "A suspensão da descrença é um ato consciente de cooperação poética: o leitor sabe que o texto é ficcional, mas concorda voluntariamente em vivenciar aquela realidade inventada como se fosse verdadeira enquanto durar o ato leitor."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O 'Pacto Ficcional' que se firma entre quem escreve e quem lê uma obra de literatura caracteriza-se como:",
        "alternativas": {
            "a": "Um acordo tácito de leitura no qual ambas as partes reconhecem que a narrativa é inventada, desobrigando o texto de prestar contas à exatidão documental dos fatos reais da história.",
            "b": "Um contrato formal de compra e venda de direitos de transmissão televisiva registrado em tabelionato público.",
            "c": "Uma promessa solene do escritor de que todas as personagens do livro são pessoas vivas de sua família.",
            "d": "Uma cláusula contratual trabalhista que regulamenta os salários dos professores de literatura das escolas.",
            "e": "Um documento diplomático de extradição internacional de escritores foragidos de seus países natais."
        },
        "gabarito": "a",
        "resolucao": "No pacto ficcional, o leitor não processa o autor por mentir: reconhece a autonomia estética da arte e compreende que a verdade da literatura não é factual, mas simbólica e humana."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP47",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Em seu clássico ensaio 'O Direito à Literatura' (1988), o crítico e sociólogo brasileiro Antonio Candido defende categoricamente que a literatura:",
        "alternativas": {
            "a": "Constitui uma necessidade humana fundamental e incompressível, devendo ser garantida a todas as classes sociais como um direito humano indispensável à formação da cidadania e à dignidade.",
            "b": "É um passatempo luxuoso e dispensável que deve ficar restrito às elites econômicas com tempo livre para o ócio.",
            "c": "Deve ser substituída imediatamente pelo ensino de contabilidade bancária e finanças aplicadas nas escolas públicas.",
            "d": "Serve unicamente para ensinar regras gramaticais e ortografia para estudantes em idade de alfabetização.",
            "e": "Não possui qualquer relevância para a reflexão sobre direitos sociais, igualdade ou justiça comunitária."
        },
        "gabarito": "a",
        "resolucao": "Antonio Candido argumenta que assim como ninguém pode viver sem alimento e abrigo (necessidades físicas), ninguém sobrevive sem sonhar, fantasiar e fabular (necessidades espirituais); logo, a literatura é um direito humano básico."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP47",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Segundo a perspectiva humanista de Antonio Candido, a literatura exerce um 'papel humanizador' crucial no ser humano porque:",
        "alternativas": {
            "a": "Organiza o caos interior dos sentimentos, educa a sensibilidade, desperta a empatia e nos torna mais compreensivos e solidários com o sofrimento e a complexidade do outro.",
            "b": "Ensina receitas de remédios caseiros que curam doenças infecciosas sem a necessidade de hospitais públicos.",
            "c": "Obriga todas as pessoas a utilizarem trajes formais e vestidos de gala durante o horário de trabalho diário.",
            "d": "Garante que todos os cidadãos passem a ter as mesmas opiniões políticas e religiosas de forma padronizada.",
            "e": "Extingue todas as disputas judiciais e processos criminais de uma sociedade de maneira automática."
        },
        "gabarito": "a",
        "resolucao": "A força humanizadora da literatura reside em alargar a visão de mundo: ao permitir vivenciar as dores, dilemas e belezas de vidas diferentes da nossa, a arte literária educa nossos sentimentos e combate a barbárie e a insensibilidade."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Um dos erros mais comuns na interpretação de textos literários consiste em confundir o 'Autor' com o 'Narrador' ou com o 'Eu Lírico'. A distinção correta estabelece que:",
        "alternativas": {
            "a": "O autor é o indivíduo biográfico e histórico real que escreveu o texto, enquanto o narrador (na prosa) e o eu lírico (na poesia) são criações fictícias e entidades discursivas de linguagem no interior da obra.",
            "b": "O autor e o eu lírico são sempre exatamente a mesma pessoa, expressando a biografia estrita e sem ficção do escritor.",
            "c": "O narrador de um romance de ficção é sempre o diretor da editora responsável pela impressão do livro.",
            "d": "O eu lírico é um funcionário público concursado responsável pela revisão gramatical de poemas modernos.",
            "e": "O autor de um livro não possui qualquer existência jurídica nem recebe direitos patrimoniais pelas vendas."
        },
        "gabarito": "a",
        "resolucao": "O autor é a pessoa de carne e osso no mundo social; o narrador ou o eu lírico é uma máscara discursiva, uma voz ficcional construída no plano da linguagem que não deve ser confundida com a biografia de quem escreve."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O conceito de 'Literariedade' (literaturnost), proposto pelos formalistas russos e aprofundado por Roman Jakobson, designa especificamente:",
        "alternativas": {
            "a": "O conjunto de procedimentos formais, estilísticos e artísticos que torna um texto literário, diferenciando-o da linguagem utilitária e cotidiana pela ênfase na própria mensagem e na forma verbal.",
            "b": "A quantidade de livros didáticos guardados nas prateleiras de ferro das bibliotecas escolares públicas.",
            "c": "A obrigatoriedade de que todo texto seja impresso com fontes tipográficas douradas em papel de pergaminho.",
            "d": "O preço cobrado pelas livrarias comerciais durante campanhas de queima de estoque de romances antigos.",
            "e": "A lista de matérias obrigatórias que integram os currículos de faculdades de odontologia e medicina."
        },
        "gabarito": "a",
        "resolucao": "A literariedade é a essência do estético na linguagem: o que faz da literatura literatura não é o assunto abordado (que pode ser qualquer um), mas o trabalho consciente sobre as palavras, o ritmo, as imagens e as sonoridades."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A teoria literária distingue 'Estilo Individual' de 'Estilo de Época'. O 'Estilo de Época' é definido conceitualmente como:",
        "alternativas": {
            "a": "O conjunto de convenções temáticas, traços formais, procedimentos expressivos e valores estéticos compartilhados pelos artistas de determinado momento histórico e cultural.",
            "b": "A letra manuscrita particular de um escritor registrada em seu caderno pessoal de rascunhos poéticos.",
            "c": "O calendário oficial de feriados nacionais decretados pelo poder executivo de um país soberano.",
            "d": "A coleção de roupas de inverno comercializada por lojas de moda urbana no hemisfério norte.",
            "e": "O horário de funcionamento dos museus de arte sacra durante os finais de semana festivos."
        },
        "gabarito": "a",
        "resolucao": "O estilo de época engloba os paradigmas estéticos coletivos de uma geração (Barroco, Romantismo, Modernismo); o estilo individual é a modulação particular e única com que cada autor se apropria dessas convenções."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O conceito de 'Estranhamento' (ostranenie), elaborado pelo teórico formalista Viktor Chklovski, explica que a arte literária atua pedagogicamente sobre o leitor ao:",
        "alternativas": {
            "a": "Tornar o objeto comum insólito e desconhecido, quebrando o automatismo da percepção cotidiana e fazendo com que o leitor volte a enxergar a realidade com olhar renovado e atento.",
            "b": "Provocar medo histérico e pânico descontrolado em pessoas que leem livros de contos de fadas infantis.",
            "c": "Impedir os estudantes de utilizarem óculos de grau durante a realização de provas escolares de redação.",
            "d": "Exigir que todas as palavras de um poema sejam escritas de trás para a frente em ordem invertida.",
            "e": "Substituir a escrita de frases por desenhos geométricos abstratos feitos com carvão sobre paredes."
        },
        "gabarito": "a",
        "resolucao": "A rotina cega nossa percepção: vemos as coisas no piloto automático. A literatura utiliza metáforas e recursos expressivos para 'estranhar' o real, arrancando-nos da indiferença e devolvendo a intensidade do olhar."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A 'autonomia estética' da obra literária significa fundamentalmente que o texto artístico:",
        "alternativas": {
            "a": "Possui valor e finalidade em si mesmo, não estando obrigatoriamente subordinado a pregações morais, utilidades práticas imediatas ou à comprovação de fatos da ciência.",
            "b": "Funciona sem a necessidade de energia elétrica ou de baterias em computadores pessoais portáteis.",
            "c": "Pode circular livremente pelas ruas sem necessidade de ser transportado em malas ou mochilas.",
            "d": "Tem personalidade jurídica própria e pode prestar depoimento em audiências de varas de família.",
            "e": "É fabricado com tintas ecológicas que não desbotam mesmo quando expostas a chuvas ácidas intensas."
        },
        "gabarito": "a",
        "resolucao": "A arte é autônoma: não existe para ensinar civilidade nem para ilustrar teses de sociologia; sua beleza e densidade residem na experiência estética e na recriação profunda do sentido existencial humano."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O traço semântico da 'Polissemia' é considerado um dos pilares da linguagem literária porque confere ao texto poético a capacidade de:",
        "alternativas": {
            "a": "Irradiar múltiplos sentidos simultâneos, permitindo camadas plurais de leitura e reinterpretações enriquecedoras por diferentes leitores e em diferentes épocas.",
            "b": "Limitar a interpretação de cada palavra a um único significado estrito tabelado em manuais técnicos.",
            "c": "Eliminar qualquer tipo de dúvida interpretativa por meio de notas explicativas colocadas no rodapé.",
            "d": "Traduzir todas as frases para códigos alfanuméricos utilizados por operadores de tráfego aéreo.",
            "e": "Garantir que cem por cento dos leitores cheguem exatamente à mesma conclusão sobre o livro."
        },
        "gabarito": "a",
        "resolucao": "A polissemia enriquece o texto literário: palavras e imagens abrem-se em constelações de significados simbólicos, desafiando a leitura unívoca e permitindo que a obra se renove a cada novo leitor."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Ao analisar a estrutura de um poema moderno, o estudante identifica o emprego de 'versos livres'. Essa denominação técnica indica que o poema:",
        "alternativas": {
            "a": "Não segue um esquema fixo de métrica regular (contagem silábica padronizada), organizando seu ritmo a partir das modulações do sentido e da expressividade das pausas.",
            "b": "Pode ser lido gratuitamente por qualquer pessoa sem necessidade de comprar o livro impresso.",
            "c": "Foi redigido por prisioneiros que receberam indulto humanitário concedido pelo poder judiciário.",
            "d": "Exclui totalmente a utilização de letras maiúsculas e sinais de pontuação gramatical.",
            "e": "Deve ser recitado exclusivamente durante caminhadas ao ar livre em parques municipais."
        },
        "gabarito": "a",
        "resolucao": "O verso livre recusa a fôrma rígida dos decassílabos ou alexandrinos clássicos, construindo uma cadência rítmica interna própria ajustada à respiração e à emoção do pensamento poético moderno."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O vício de interpretação conhecido como 'Anacronismo' manifesta-se nos estudos literários quando o leitor comete o equívoco de:",
        "alternativas": {
            "a": "Julgar e condenar atitudes, pensamentos e condutas de personagens e autores de séculos passados a partir das normas, valores morais e sensibilidades do tempo presente.",
            "b": "Consultar relógios analógicos antigos para verificar a hora exata em que o poema foi redigido.",
            "c": "Estudar a literatura medieval consultando textos históricos produzidos por pesquisadores contemporâneos.",
            "d": "Comparar as obras literárias de dois autores que viveram exatamente na mesma década histórica.",
            "e": "Identificar a data de nascimento e o signo astrológico de escritores consagrados do romantismo."
        },
        "gabarito": "a",
        "resolucao": "O anacronismo projeta o presente sobre o passado: ignora que cada época histórica possui seus próprios horizontes de pensamento e valores, cometendo julgamentos precipitados que empobrecem a análise histórica da arte."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP47",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A leitura literária desempenha papel basilar na infância e na juventude porque atua na formação psicológica ao:",
        "alternativas": {
            "a": "Nutrir a imaginação simbólica, fornecer repertório metafórico para elaborar medos e conflitos e estimular a capacidade de colocar-se no lugar do semelhante.",
            "b": "Obrigar as crianças a permanecerem em silêncio absoluto sem brincar nos pátios das escolas.",
            "c": "Treinar a velocidade dos olhos para ler contratos de seguros residenciais com rapidez mecânica.",
            "d": "Substituir a convivência comunitária real pelo isolamento permanente em bibliotecas escuras.",
            "e": "Ensinar técnicas de memorização de números de contas bancárias e senhas de internet."
        },
        "gabarito": "a",
        "resolucao": "A ficção oferece um espelho simbólico da condição humana: ao acompanhar os desafios das personagens nos contos e sagas, os jovens aprendem a nomear suas próprias emoções e a desenvolver maturidade ética."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O termo 'Cânone Literário' (do grego 'kanon', que significa régua ou padrão de medida) designa na história da cultura:",
        "alternativas": {
            "a": "O conjunto seletivo de obras e autores consagrados por tradições críticas, acadêmicas e editoriais como paradigmáticos do patrimônio estético de uma civilização ou comunidade linguística.",
            "b": "Um tipo de canhão militar de artilharia pesada utilizado durante as guerras napoleônicas.",
            "c": "A lista de livros didáticos que foram descartados e destruídos por conterem erros de ortografia.",
            "d": "O regulamento interno de segurança dos edifícios onde funcionam as academias de letras estaduais.",
            "e": "A tabela periódica de elementos químicos utilizada nas aulas práticas de ciências da natureza."
        },
        "gabarito": "a",
        "resolucao": "O cânone reúne as obras de referência formativa de uma cultura; os estudos contemporâneos mostram que o cânone é histórico e dinâmico, sendo permanentemente revisto para incluir vozes antes silenciadas."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A relação entre literatura e realidade não é de fuga alienada nem de cópia passiva. O escritor e crítico Terry Eagleton aponta que a literatura se relaciona com o real ao:",
        "alternativas": {
            "a": "Reconfigurar a experiência concreta por meio da linguagem simbólica, iluminando aspectos invisíveis, conflitos éticos e contradições sociais que os relatórios factuais não conseguem capturar.",
            "b": "Ignorar solenemente a existência do sofrimento humano e retratar apenas paraísos celestiais perfeitos.",
            "c": "Substituir os livros de medicina e os diagnósticos clínicos realizados por médicos em hospitais.",
            "d": "Copiar artigos de jornais diários sem alterar nenhuma palavra para demonstrar lealdade à imprensa.",
            "e": "Proibir que pessoas que vivem em comunidades pobres leiam obras sobre viagens espaciais."
        },
        "gabarito": "a",
        "resolucao": "A literatura penetra onde o dado bruto não alcança: ela capta a dor oculta, a aspereza do cotidiano e a interioridade humana, oferecendo uma compreensão mais profunda e pungente da realidade concreta."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP47",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Ao analisar a recepção das obras literárias, a teoria reconhece que a literatura cumpre uma pluralidade de funções psíquicas e sociais, podendo operar tanto como:",
        "alternativas": {
            "a": "Refúgio estético e alívio das pressões rotineiras (função lúdica e evasiva) quanto como instrumento de desvelamento crítico de injustiças e conscientização política (função formadora e transformadora).",
            "b": "Manual de instruções de aparelhos de micro-ondas ou tabela de pontuação de campeonatos esportivos.",
            "c": "Receituário médico hospitalar obrigatório para concessão de licenças médicas no trabalho.",
            "d": "Comprovante de pagamento de impostos municipais sobre a propriedade de veículos automotores.",
            "e": "Atestado oficial de bons antecedentes criminais fornecido por secretarias de segurança pública."
        },
        "gabarito": "a",
        "resolucao": "A literatura não tem uma função única: ela pode encantar e entreter em um dia e provocar espanto, desconforto e reflexão política e existencial em outro, residindo aí sua riqueza inesgotável."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Na Base Nacional Comum Curricular (BNCC), o trabalho pedagógico com o texto literário no Ensino Médio tem como meta emancipatória assegurar ao estudante:",
        "alternativas": {
            "a": "A fruição da experiência estética, o alargamento de sua imaginação criadora, o contato com o patrimônio literário lusófono e mundial e a formação de sua consciência cidadã crítica.",
            "b": "O treinamento exaustivo para ser aprovado em concursos de datilografia mecânica rápida em escritórios.",
            "c": "A obrigação de decorar de cor todas as datas de nascimento dos poetas do quinhentismo português.",
            "d": "A proibição de manifestar opiniões próprias sobre os livros indicados pelos professores em sala de aula.",
            "e": "O cancelamento do certificado de conclusão do ensino médio caso não decore os dez cantos de Os Lusíadas."
        },
        "gabarito": "a",
        "resolucao": "A BNCC compreende a literatura como direito à beleza e à reflexão crítica: formar o leitor literário é capacitá-lo a decodificar metáforas, sentir empatia pelo outro e intervir criticamente na história."
    },
    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Aplicação Prática e Análise Contextual
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No romance 'Vidas Secas' (1938), Graciliano Ramos constrói uma linguagem enxuta, desprovida de adjetivos supérfluos e marcada por períodos curtos e secos. Sob a perspectiva da mímesis aristotélica, essa escolha estilística justifica-se porque:",
        "alternativas": {
            "a": "A secura da linguagem mimetiza a aridez física da caatinga e a mudez forçada de Fabiano e sua família diante da opressão social, unindo perfeitamente forma e conteúdo dramático.",
            "b": "O autor não possuía vocabulário suficiente para escrever frases longas e complexas em língua portuguesa.",
            "c": "A gráfica exigia economia extrema de tinta preta durante a impressão da primeira edição do livro.",
            "d": "As leis da época proibiam o uso de palavras com mais de três sílabas em obras de ficção regionalista.",
            "e": "O narrador pretendia redigir um manual técnico de agricultura voltado para o cultivo de palmas forrageiras."
        },
        "gabarito": "a",
        "resolucao": "Em Graciliano, a mímesis atinge o nível estrutural da frase: a linguagem despojada, áspera e contida espelha a própria condição desumanizada dos retirantes silenciados pela miséria do sertão."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Em 'Memórias Póstumas de Brás Cubas' (1881), Machado de Assis inaugura o Realismo brasileiro ao colocar um defunto autor para narrar suas memórias além-túmulo. Ao conversar diretamente com o leitor e rir de suas próprias contradições, o narrador promove:",
        "alternativas": {
            "a": "Uma subversão irônica do pacto ficcional tradicional, expondo os artifícios da própria narrativa e desmascarando a hipocrisia moral e social da elite burguesa escravocrata.",
            "b": "Uma aula de medicina legal demonstrando as fases químicas de decomposição do corpo humano no cemitério.",
            "c": "Uma confirmação ingênua e sentimental das virtudes puras e heroicas dos personagens românticos.",
            "d": "Um manifesto religioso em defesa da reencarnação biológica de animais de fazendas coloniais.",
            "e": "Uma tentativa comercial de assustar crianças com relatos de assombrações e fantasmas em noites de chuva."
        },
        "gabarito": "a",
        "resolucao": "Machado dinamita o pacto ficcional ilusionista: como já morreu, Brás Cubas não precisa agradar ninguém, utilizando sua liberdade póstuma para expor as misérias e vaidades podres da sociedade patriarcal de sua época."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Ao ler um poema ultrarromântico de Álvares de Azevedo em que o eu lírico chora a perda da amada e deseja morrer aos vinte anos de tuberculose, um estudante supõe que o poeta passava o dia inteiro deitado chorando em seu quarto. O equívoco do estudante consiste em:",
        "alternativas": {
            "a": "Confundir o eu lírico (voz poética imaginária criada no texto para encenar a sensibilidade do mal do século) com a pessoa biográfica do autor (que era estudante de direito e participava de debates sociais).",
            "b": "Achar que a tuberculose foi uma enfermidade real que atingiu pessoas durante o século dezenove no Brasil.",
            "c": "Desconhecer que os poemas românticos eram escritos obrigatoriamente por computadores de faculdades.",
            "d": "Ignorar que a língua portuguesa do século dezenove utilizava apenas palavras de origem germânica medieval.",
            "e": "Acreditar que os poetas do romantismo recebiam salários fixos pagos pelo tesouro nacional do Império."
        },
        "gabarito": "a",
        "resolucao": "O eu lírico não é o autor: mesmo na poesia mais confessional, a voz poética é uma elaboração artística, um papel dramático construído segundo as convenções e o imaginário de uma escola literária."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP47",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Quando uma cidade inaugura bibliotecas comunitárias, saraus de poesia e clubes de leitura gratuitos em bairros periféricos, essa política pública concretiza a tese de Antonio Candido porque:",
        "alternativas": {
            "a": "Garante a democratização do direito à literatura como bem cultural inalienável, promovendo a cidadania, o acesso à beleza simbólica e a emancipação crítica dos moradores.",
            "b": "Obriga os cidadãos a comprarem livros didáticos caros em lojas virtuais de comércio internacional.",
            "c": "Tem como única finalidade preparar os jovens para serem corretores da bolsa de valores oficial.",
            "d": "Impede a circulação de manifestações de cultura popular e proíbe o canto de músicas folclóricas.",
            "e": "Exige que os moradores apresentem atestados de renda elevada para poderem retirar romances emprestados."
        },
        "gabarito": "a",
        "resolucao": "Ao estender a literatura às classes populares, o poder público cumpre o mandamento de Antonio Candido: democratizar os bens simbólicos é condição básica para combater a desigualdade e humanizar a sociedade."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Na novela 'A Metamorfose' (1915), de Franz Kafka, a personagem Gregor Samsa acorda certa manhã metamorfoseado em um inseto monstruoso. Sob a ótica da teoria literária, essa transformação é:",
        "alternativas": {
            "a": "Fisicamente inverossímil na biologia cotidiana, mas perfeitamente verossímil e coerente no plano da lógica interna da narrativa, funcionando como potente metáfora da alienação do trabalho humano.",
            "b": "Um erro grosseiro de redação que demonstra a ignorância do escritor tcheco em matérias de zoologia aplicada.",
            "c": "Um relatório médico científico que atesta uma nova doença contagiosa descoberta em hospitais europeus.",
            "d": "Uma tentativa comercial de vender pesticidas e venenos para fazendeiros de regiões agrícolas vizinhas.",
            "e": "Um conto de fadas infantil que visa apenas a divertir crianças pequenas antes do horário de dormir."
        },
        "gabarito": "a",
        "resolucao": "A verossimilhança ficcional opera por coerência simbólica: no mundo kafkiano, a mutação é aceita sem espanto biológico pelas personagens, revelando de forma alegórica a desumanização do homem moderno na sociedade burocrática."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Ao comparar a prosa de Graciliano Ramos em 'Vidas Secas' com a de Guimarães Rosa em 'Grande Sertão: Veredas', o leitor percebe dois 'Estilos Individuais' contrastantes sobre o mesmo sertão brasileiro. A dicção roseana distingue-se fundamentalmente pela:",
        "alternativas": {
            "a": "Recriação poética e filosófica da oralidade sertaneja, repleta de neologismos inventivos, arcaísmos expressivos e profunda reflexão metafísica sobre o bem e o mal na existência humana.",
            "b": "Escrita seca e minimalista que evita qualquer tipo de invenção vocabular ou metáfora em suas frases.",
            "c": "Cópia literal de reportagens policiais publicadas em jornais matutinos da capital mineira.",
            "d": "Ausência total de personagens humanos na narrativa, que é protagonizada unicamente por árvores do cerrado.",
            "e": "Tradução de sonetos italianos medievais com rimas perfeitas e métrica fixa em decassílabos heroicos."
        },
        "gabarito": "a",
        "resolucao": "Enquanto Graciliano aposta na concisão quase mineral, Guimarães Rosa forja uma linguagem monumental e lírica: reinventa a língua portuguesa para transformar a travessia do sertão em travessia da alma humana."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No célebre poema 'O Bicho' (1947), Manuel Bandeira descreve um homem catando restos de comida no lixo e conclui estarrecido: 'O bicho, meu Deus, era um homem'. Sob a perspectiva do 'Estranhamento' poético, o efeito do texto resulta de:",
        "alternativas": {
            "a": "Desautomatizar a visão do leitor, que habitualmente passa indiferente pela miséria extrema das ruas, convertendo a cena corriqueira em um choque ético inesquecível sobre a perda da dignidade humana.",
            "b": "Ensinar regras de higiene sanitária sobre a coleta seletiva de resíduos sólidos urbanos.",
            "c": "Comprovar que os seres humanos e os animais possuem exatamente a mesma anatomia esquelética interna.",
            "d": "Criticar o trabalho dos garis municipais que realizam a limpeza de praças e avenidas públicas.",
            "e": "Descrever com precisão técnica a composição química dos alimentos descartados em feiras livres."
        },
        "gabarito": "a",
        "resolucao": "Bandeira opera o estranhamento formal: ao descrever o ser faminto como 'bicho' até o verso final, força o leitor a olhar a miséria como escândalo intolerável e não como fato natural da paisagem urbana."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Um leitor contemporâneo afirma que o romance 'Iracema' (1865), de José de Alencar, 'deveria ser proibido nas escolas porque retrata a submissão voluntária da indígena ao colonizador português Martim'. Esse leitor incorre no erro do anacronismo histórico porque:",
        "alternativas": {
            "a": "Desconsidera o projeto estético do Romantismo do século dezenove, que buscava criar um mito de fundação da nacionalidade brasileira pela união simbólica e idealizada entre o indígena nativo e o europeu.",
            "b": "Ignora que o romance foi redigido originalmente em língua tupi antiga e nunca foi traduzido para o português.",
            "c": "Acredita de forma ingênua que Martim e Iracema foram pessoas reais registradas no cartório de Fortaleza.",
            "d": "Desconhece que o livro pertence ao gênero de ficção científica do modernismo de 1922.",
            "e": "Supõe que José de Alencar era um médico legista que trabalhava no necrotério municipal da corte."
        },
        "gabarito": "a",
        "resolucao": "Analisar Alencar exige compreender a poética romântica: o autor construía uma alegoria fundacional da pátria ('o fruto desse amor é Moacir, o primeiro brasileiro'), e não um relatório de sociologia contemporânea."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Ao ler poemas de Carlos Drummond de Andrade como 'No Meio do Caminho' ou 'A Flor e a Náusea', nota-se a presença expressiva de 'versos brancos' (versos sem rima). A opção deliberada por não rimar expressa na lírica moderna:",
        "alternativas": {
            "a": "A libertação das amarras sonoras artificiais da poesia tradicional, priorizando a força dramática do pensamento, a cadência da oralidade e a densidade das imagens poéticas.",
            "b": "A incapacidade de Drummond de encontrar palavras no dicionário que terminassem com as mesmas letras finais.",
            "c": "Uma determinação das leis trabalhistas de 1930 que proibiu o uso de rimas em publicações do funcionalismo público.",
            "d": "A exigência das gráficas de Belo Horizonte de economizar espaço de papel nas margens dos livretos.",
            "e": "Um defeito nos teclados das máquinas de escrever utilizadas pelos poetas do modernismo brasileiro."
        },
        "gabarito": "a",
        "resolucao": "O verso branco e livre na poesia modernista rejeita a musicalidade fácil do rascunho rimado em favor da verdade do sentimento e da reflexão filosófica e social áspera, condizente com as fraturas do século vinte."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP47",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Durante os regimes autoritários da história brasileira (como o Estado Novo e a Ditadura Militar de 1964), obras literárias como os poemas de Ferreira Gullar ('Poema Sujo') ou romances de Érico Veríssimo cumpriram a função de:",
        "alternativas": {
            "a": "Espaço de resistência ética e política, dando voz aos silenciados pela censura e denunciando metaforicamente as violências, o exílio e a supressão das liberdades civis.",
            "b": "Documentos burocráticos oficiais que apoiavam irrestritamente as decisões dos comitês de censura governamental.",
            "c": "Panfletos comerciais que divulgavam os preços de terrenos em novos bairros residenciais de Brasília.",
            "d": "Manuais técnicos de contabilidade pública destinados aos funcionários do ministério da fazenda.",
            "e": "Relatórios esportivos cobrindo os treinamentos da seleção brasileira para torneios internacionais."
        },
        "gabarito": "a",
        "resolucao": "Em tempos sombrios, a literatura converte-se em trincheira da liberdade: por meio de metáforas, alusões e denúncia poética, escritores enfrentaram a mordaça da censura e preservaram a dignidade cidadã."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A 'Estética da Recepção', formulada por Hans Robert Jauss, sustenta que uma obra literária não é um monumento estático e imutável, mas um diálogo contínuo no tempo. Isso significa que o sentido da obra:",
        "alternativas": {
            "a": "Completa-se na leitura de cada geração, sendo reconfigurado conforme o 'horizonte de expectativas', as dores e as indagações históricas dos novos leitores.",
            "b": "Fica eternamente congelado no exato instante em que o autor depositou a pena de tinta sobre a folha de papel.",
            "c": "Depende exclusivamente da assinatura do revisor ortográfico que corrigiu a primeira edição do livro.",
            "d": "É determinado por sorteios eletrônicos realizados por computadores de agências de publicidade.",
            "e": "Deixa de existir assim que a primeira edição impressa do romance se esgota nas livrarias."
        },
        "gabarito": "a",
        "resolucao": "Para Jauss, o leitor não é mero receptor passivo: cada época lê o texto com seus próprios olhos e perguntas; uma obra vive na história porque continua a fazer sentido e a provocar respostas novas a cada século."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Ao assistir a uma encenação de 'Édipo Rei', de Sófocles, os espectadores acompanham o desespero do rei tebano que descobre ter matado o pai e desposado a mãe sem o saber, culminando na autocegueira. O efeito catártico desse clímax trágico opera ao:",
        "alternativas": {
            "a": "Mobilizar os sentimentos de terror perante o destino implacável e compaixão pela fragilidade humana de Édipo, pacificando e purificando a sensibilidade moral da plateia.",
            "b": "Incentivar os cidadãos a cometerem crimes semelhantes em suas próprias casas e comunidades familiares.",
            "c": "Ensinar técnicas de cirurgia oftalmológica para os estudantes de medicina presentes no anfiteatro.",
            "d": "Comprovar que os governantes de cidades antigas não possuíam qualquer inteligência política ou militar.",
            "e": "Provocar o encerramento das apresentações teatrais em toda a Grécia por determinação do tribunal dos deuses."
        },
        "gabarito": "a",
        "resolucao": "A tragédia atinge seu cume na catarse: comovidos pelo sofrimento de um herói nobre que caiu por ignorância de seu fado, os espectadores sentem a fragilidade da vida humana e alcançam a purificação ética das paixões."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP47",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Críticos literários costumam advertir contra os perigos do 'panfletarismo' ou do 'didatismo excessivo' na literatura. Essa advertência fundamenta-se no argumento de que, ao transformar a obra em mero instrumento de propaganda ideológica ou moralizante, o autor:",
        "alternativas": {
            "a": "Sacrifica a complexidade estética, a polissemia e a densidade psicológica das personagens em nome de lições de moral simplistas e previsíveis que empobrecem o texto artístico.",
            "b": "Garante que o livro receba prêmios internacionais de literatura em todos os festivais mundiais.",
            "c": "Obriga os leitores a pagarem preços mais elevados pela aquisição do exemplar em livrarias físicas.",
            "d": "Substitui as ilustrações do livro por fotografias coloridas de competições esportivas olímpicas.",
            "e": "Elimina qualquer possibilidade de que os estudantes compreendam o vocabulário da língua portuguesa."
        },
        "gabarito": "a",
        "resolucao": "A grande literatura não prega nem entrega respostas fáceis: quando a obra se rebaixa a panfleto moralista, perde sua autonomia e seu poder de estranhamento, reduzindo a imaginação livre a um catecismo raso."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A historiografia literária contemporânea no Brasil tem passado por um processo urgente de 'descolonização do cânone', que consiste essencialmente em:",
        "alternativas": {
            "a": "Resgatar e valorizar as produções literárias de autoria negra, indígena e feminina historicamente excluídas ou apagadas pela tradição crítica eurocêntrica e patriarcal dominante.",
            "b": "Destruir todos os exemplares físicos de livros impressos antes da promulgação da Constituição de 1988.",
            "c": "Proibir que autores europeus de séculos passados sejam lidos ou citados em universidades nacionais.",
            "d": "Substituir a literatura brasileira pelo estudo exclusivo de romances policiais em língua inglesa contemporânea.",
            "e": "Exigir que todas as obras literárias sejam escritas exclusivamente em linguagem técnica de programação de softwares."
        },
        "gabarito": "a",
        "resolucao": "Descolonizar o cânone é ampliar a roda: reconhecer autoras pioneiras como Maria Firmina dos Reis e Carolina Maria de Jesus, bem como a cosmologia viva dos autores indígenas, enriquecendo o patrimônio estético comum."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No 'Auto da Barca do Inferno' (1517), de Gil Vicente, as almas dos falecidos chegam a um porto onde duas barcas as aguardam: a do Diabo e a do Anjo. A verossimilhança dessa peça apoia-se no fato de que:",
        "alternativas": {
            "a": "Opera no registro da alegoria moral e religiosa da época, utilizando a metáfora do julgamento póstumo para satirizar criticamente os vícios e a corrupção de todas as camadas sociais de Portugal.",
            "b": "Descreve um acidente náutico real ocorrido na foz do rio Tejo noticiado em diários de bordo de caravelas.",
            "c": "Constitui um código de normas fiscais sobre o recolhimento de impostos alfandegários portuários.",
            "d": "Narra a vida biográfica documentada de pescadores de bacalhau do litoral atlântico norte.",
            "e": "Foi escrita com a intenção explícita de desmentir todas as doutrinas da fé cristã ocidental."
        },
        "gabarito": "a",
        "resolucao": "Em Gil Vicente, o porto mítico é perfeitamente verossímil dentro do imaginário cristão humanista da época: o palco do além funciona como tribunal satírico da sociedade portuguesa quinhentista."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No poema 'A Máquina do Mundo', de Drummond, a metáfora da máquina que se abre no caminho pedregoso de Minas Gerais não representa um motor de fábrica, mas sim:",
        "alternativas": {
            "a": "O enigma da totalidade do universo e o sentido da existência que se oferece ao homem, o qual, contudo, recusa a revelação transcendental e prossegue sua marcha terrena.",
            "b": "Um trator a vapor importado da Inglaterra para pavimentar a estrada de ferro de Itabira.",
            "c": "Um computador mecânico inventado por cientistas da universidade federal para prever eclipses solares.",
            "d": "Um relógio de bolso quebrado encontrado pelo poeta na soleira de uma igreja colonial barroca.",
            "e": "Um moinho de farinha de milho movido pela força das águas de um córrego municipal."
        },
        "gabarito": "a",
        "resolucao": "A metáfora drummondiana dialoga com Camões e Dante: a máquina do mundo é a chave metafísica do cosmos; o poeta moderno admira o mistério, mas abaixa os olhos e segue sua solidão humana na poeira da estrada."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No romance 'A Hora da Estrela' (1977), de Clarice Lispector, o narrador fictício Rodrigo S.M. interrompe frequentemente a história da alagoana Macabéa para expressar sua própria angústia diante da pobreza e da dor da protagonista. Esse recurso da 'metaficção' atua para:",
        "alternativas": {
            "a": "Expor os dilemas éticos da criação artística perante a miséria humana, demonstrando que escrever sobre a exclusão social exige desconforto, humildade e autocrítica constante do escritor burguês.",
            "b": "Comprovar que Clarice Lispector esqueceu o enredo da história e precisou improvisar diálogos desconexos.",
            "c": "Ensinar datilografia e regras de concordância verbal para jovens migrantes que chegam ao Rio de Janeiro.",
            "d": "Substituir a narrativa ficcional por um boletim meteorológico oficial sobre a estiagem no Nordeste brasileiro.",
            "e": "Proibir que pessoas humildes sejam tema de romances de ficção publicados por grandes editoras."
        },
        "gabarito": "a",
        "resolucao": "Clarice cria um narrador em crise (Rodrigo S.M.) para questionar o próprio ato de narrar a miséria: a metaficção clariceana impede a condescendência e faz do livro um doloroso espelho ético da exclusão social."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A distinção entre 'representação artística da violência' e 'apologia ao crime' é um princípio essencial para a defesa da liberdade de expressão na arte. Essa distinção reside no fato de que a obra literária:",
        "alternativas": {
            "a": "Problematiza, contextualiza e expõe a crueza da violência como tragédia ou sintoma social (mímesis crítica), não se confundindo com o incentivo deliberado à prática de delitos no mundo real.",
            "b": "É obrigada a punir com a morte todos os personagens que cometerem pequenas infrações no primeiro capítulo.",
            "c": "Só pode ser publicada se receber o selo de aprovação moral expedido por autoridades policiais do município.",
            "d": "Deve omitir qualquer menção a conflitos, guerras, brigas ou desavenças entre os seres humanos.",
            "e": "Transforma automaticamente todos os seus leitores em infratores das normas do código penal brasileiro."
        },
        "gabarito": "a",
        "resolucao": "A arte representa a vida humana em suas luzes e trevas: retratar a violência (como em 'Capitães da Areia' ou 'Cidade de Deus') é trazer à tona fraturas sociais reais para provocar a consciência, não apologia."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Na teoria da literatura de Umberto Eco em 'Lector in Fabula', o conceito de 'Leitor Modelo' (Model Reader) não se refere a um indivíduo físico real de carne e osso, mas sim a:",
        "alternativas": {
            "a": "Uma estratégia textual inscrita na própria obra, isto é, o perfil de leitor previsto e construído pelo texto para cooperar ativamente na atualização de seus sentidos e lacunas.",
            "b": "Um modelo fotográfico profissional contratado para estampar a capa externa do livro em papel couchê.",
            "c": "Um estudante que obteve nota dez em todas as avaliações de língua portuguesa do ano letivo anterior.",
            "d": "Um software de inteligência artificial programado para ler cem páginas de texto por segundo sem falhas.",
            "e": "Um funcionário da gráfica que confere se todas as páginas estão encadernadas em ordem crescente."
        },
        "gabarito": "a",
        "resolucao": "O texto é um mecanismo preguiçoso que exige a colaboração do leitor: o autor projeta um 'leitor modelo' idealizando as competências linguísticas, enciclopédicas e afetivas necessárias para decifrar suas entrelinhas."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP47",
        "dificuldade": "intermediario",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A 'Literatura de Testemunho' (como o diário 'Quarto de Despejo', de Carolina Maria de Jesus, ou 'É Isto um Homem?', de Primo Levi) situa-se na fronteira entre o documento biográfico e a elaboração literária, destacando-se pelo compromisso ético de:",
        "alternativas": {
            "a": "Dar voz à dor inesquecível de traumas coletivos e exclusões históricas, transformando a vivência do sobrevivente em denúncia viva para que a barbárie não se repita no futuro.",
            "b": "Inventar relatos ficcionais sobre outros planetas para desviar a atenção dos problemas reais da favela.",
            "c": "Comprovar que a literatura só possui valor quando redigida de acordo com os manuais parnasianos clássicos.",
            "d": "Exigir que todas as pessoas leiam os livros de testemunho no prazo máximo de quarenta e oito horas.",
            "e": "Substituir os relatórios periciais de processos judiciais de falência comercial corporativa."
        },
        "gabarito": "a",
        "resolucao": "O testemunho literário é o dever da memória: Carolina e Primo Levi utilizam a palavra escrita para arrancar a dor humana do esquecimento, afirmando a literatura como instrumento supremo de dignidade contra o horror."
    },
    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Análise Crítica e Situações-Problema
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O debate sobre o valor da arte na Grécia clássica contrapôs dois gigantes do pensamento: Platão, na 'República', propôs expulsar os poetas da cidade ideal por criarem simulacros enganosos das coisas reais; já Aristóteles, na 'Poética', defendeu a poesia como superior e mais filosófica do que a própria história. A tese aristotélica apoia-se no argumento de que:",
        "alternativas": {
            "a": "A história relata fatos particulares ocorridos no passado, enquanto a poesia trata do universal humano, articulando o que é verossímil e provável na essência da conduta de qualquer pessoa.",
            "b": "Os poetas conheciam pessoalmente todos os deuses do Olimpo e recebiam ordens divinas diretas para escrever peças teatrais.",
            "c": "A literatura antiga era financiada unicamente por comitês de generais militares interessados em propagandas de guerra.",
            "d": "Os textos poéticos continham fórmulas matemáticas exatas para a previsão de eclipses solares no mar Egeu.",
            "e": "Os historiadores clássicos não sabiam ler nem escrever e inventavam relatos históricos sem qualquer base empírica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a crítica platônica: para Platão, a arte é imitação da imitação (cópia do mundo sensível, que já é cópia do mundo das ideias), afastando o homem da verdade.\n- **Etapa 2:** Analisar a resposta aristotélica: Aristóteles reabilita a mímesis; ao representar o que 'poderia acontecer' segundo a verossimilhança, a poesia ganha dimensão filosófica universal, ensinando verdades profundas sobre a condição humana que a crônica factual isolada não revela."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP47",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Ao formular a tese de que a literatura possui uma força humanizadora incompressível, Antonio Candido adverte expressamente contra o risco de convertê-la em mera 'ferramenta de catequese ou pedagogismo moralista'. Essa distinção crítica fundamenta-se no princípio de que:",
        "alternativas": {
            "a": "A literatura humaniza justamente por sua liberdade estética e por não confirmar certezas dogmáticas, provocando o leitor a encarar as contradições, fraturas e ambiguidades éticas da vida humana.",
            "b": "Todo romance deve conter obrigatoriamente um resumo moralizante no último parágrafo ensinando boas maneiras.",
            "c": "Os livros didáticos devem censurar qualquer passagem literária que contenha conflitos ou dores humanas.",
            "d": "A literatura só cumpre seu papel quando serve como propaganda partidária para governos em exercício.",
            "e": "Os escritores devem assinar termos de lealdade moral com comissões religiosas antes de publicarem poemas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir o moralismo instrumental: a arte que se curva à moral oficial torna-se propaganda rasa e perde sua potência formativa profunda.\n- **Etapa 2:** Afirmar a humanização autêntica: a literatura educa a alma ao expor o desconcerto do mundo, a fragilidade humana e o contraditório; ela alarga a sensibilidade sem impor um catecismo pré-fabricado."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O recurso da 'metaficção' (a ficção que reflete e teoriza sobre os próprios mecanismos de sua criação no interior do romance) tem presença marcante na prosa de Machado de Assis, Guimarães Rosa e Clarice Lispector. A função estética desse procedimento moderno consiste em:",
        "alternativas": {
            "a": "Quebrar o ilusionismo ingênuo da narrativa tradicional, convidando o leitor a participar conscientemente do jogo da linguagem e a refletir sobre os limites entre o real e o inventado.",
            "b": "Comprovar que o escritor não tinha ideias originais para criar personagens e precisou preencher folhas em branco.",
            "c": "Substituir a literatura de ficção por apostilas burocráticas de treinamento de redatores comerciais.",
            "d": "Avisar os leitores de que o livro foi impresso com erros de paginação causados por falhas gráficas industriais.",
            "e": "Proibir que outras pessoas leiam a obra literária sem autorização prévia por escrito da família do autor."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o ilusionismo clássico: no romance realista tradicional, o narrador tenta fazer de conta que a história é um pedaço real da vida, escondendo o artifício da escrita.\n- **Etapa 2:** Analisar a ruptura metaficcional: ao expor os andaimes da narrativa ('Tu que me lês, tens pressa...'), o autor transforma a leitura em um ato crítico de cumplicidade intelectual e desmascaramento estético."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Em obras canônicas como 'Otelo' de Shakespeare (com o vilão Iago) ou 'O Cortiço' de Aluísio Azevedo (com João Romão), os autores constroem personagens moralmente reprováveis, egoístas ou cruéis. A leitura crítica dessas obras exige a compreensão teórica de que:",
        "alternativas": {
            "a": "A representação da baixeza moral ou da vilania na ficção faz parte da investigação da totalidade humana, não significando de modo algum que o autor compactue, elogie ou promova tais condutas no mundo real.",
            "b": "Os escritores devem ser processados penalmente por crimes cometidos pelas personagens fictícias que inventaram.",
            "c": "Toda obra literária que contém personagens desonestas deve ser retirada de circulação e incinerada publicamente.",
            "d": "Os leitores são obrigados por lei a imitar o comportamento das personagens mais violentas das tragédias clássicas.",
            "e": "A arte só possui valor estético legítimo quando todos os seres ficcionais são anjos imaculados e perfeitos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Separar autor e representação estética: a literatura é o palco onde as paixões humanas (inveja, avareza, ciúme) são dissecadas sem disfarces para que possamos compreendê-las criticamente.\n- **Etapa 2:** Rejeitar a censura moralista: confundir a personagem maléfica com o posicionamento ético do autor é um analfabetismo interpretativo que anula a própria natureza da investigação literária."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP47",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No contexto da indústria cultural contemporânea e da sociedade do espetáculo, teóricos como Antoine Compagnon e Terry Eagleton discutem a tensão entre a 'literatura de vanguarda que desafia a linguagem' e o 'mercado editorial de best-sellers padronizados'. Essa tensão revela que:",
        "alternativas": {
            "a": "A grande indústria tende a pasteurizar a narrativa em fórmulas previsíveis de consumo rápido, ao passo que a literatura de invenção preserva a densidade crítica ao estranhar o senso comum e resistir à digestão fácil.",
            "b": "Todas as obras que vendem muitos exemplares são obrigatoriamente lixo cultural desprovido de qualquer leitor inteligente.",
            "c": "Os livros difíceis devem ser proibidos de circular para não constranger pessoas que não possuem diplomas acadêmicos.",
            "d": "O mercado editorial brasileiro é inteiramente financiado por instituições de caridade e abrigos municipais.",
            "e": "Nenhum livro de ficção contemporânea conseguiu ser traduzido para idiomas falados fora da América Latina."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a lógica mercadológica: best-sellers industriais utilizam clichês testados para assegurar retorno financeiro garantido aos investidores editoriais.\n- **Etapa 2:** Defender a literatura inventiva: a arte autêntica recusa a comodidade; ela desestabiliza clichês, inventa sintaxes novas e exige esforço leitor, mantendo viva a chama da inquietação crítica humana."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No teatro do século vinte, o dramaturgo alemão Bertolt Brecht rompeu deliberadamente com a tradição da catarse aristotélica clássica e propôs o 'Efeito de Distanciamento' (Verfremdungseffekt). O propósito revolucionário desse método brechtiano consiste em:",
        "alternativas": {
            "a": "Impedir a ilusão hipnótica e a comoção passiva do público, lembrando constantemente ao espectador de que está diante de uma peça teatral para instigá-lo a pensar criticamente e agir politicamente sobre a realidade.",
            "b": "Aumentar a distância física entre as cadeiras do teatro e o palco em pelo menos cinquenta metros lineares.",
            "c": "Fazer com que todos os atores usem máscaras de animais aquáticos e cantem apenas em idioma latim eclesiástico.",
            "d": "Obrigar a plateia a dormir durante o segundo ato para economizar a iluminação elétrica do auditório cênico.",
            "e": "Substituir a apresentação ao vivo por gravações de rádio transmitidas exclusivamente para fones de ouvido."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Criticar a catarse passiva: para Brecht, a catarse tradicional purga as emoções e acalma o público, mandando o cidadão para casa resignado e satisfeito com o mundo injusto.\n- **Etapa 2:** Analisar o distanciamento crítico: com cartazes, quebras de cena e luz clara, Brecht impede a hipnose sentimental; o espectador chocado não se contenta em chorar, mas é impelido a querer transformar a ordem social."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O debate teórico entre a 'Crítica Imanente' (que analisa o texto literário fechado em suas relações linguísticas internas) e a 'Crítica Sociológica' (que o analisa como mediação histórica) é superado dialeticamente na obra de Antonio Candido pela constatação de que:",
        "alternativas": {
            "a": "O elemento social não age como mero conteúdo externo colado à obra, mas torna-se elemento de composição interna da própria estrutura estética e da forma verbal do texto literário.",
            "b": "O texto literário deve ser julgado exclusivamente pela quantidade de páginas impressas em cada volume de luxo.",
            "c": "A sociologia e a literatura são campos do saber absolutamente incompatíveis que jamais devem dialogar entre si.",
            "d": "Os poemas líricos não sofrem qualquer tipo de influência do tempo histórico ou das línguas faladas na sociedade.",
            "e": "Os críticos literários devem utilizar métodos exclusivamente matemáticos de contabilidade bancária nas análises."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Superar falsos binarismos: nem o formalismo puro que ignora o mundo nem o sociologismo vulgar que reduz a obra a panfleto dão conta do fenômeno literário.\n- **Etapa 2:** Consagrar o método de Candido: a grandeza de um texto reside em ver como a história e as tensões sociais viram fatura artística, matéria de estilo e ritmo nas próprias frases da obra."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A redescoberta e a consagração crítica do romance 'Úrsula' (1859), da maranhense Maria Firmina dos Reis, revolucionou a historiografia literária brasileira ao comprovar que:",
        "alternativas": {
            "a": "A literatura abolicionista e a fundação do romance afro-brasileiro foram pioneiramente inauguradas por uma mulher negra no século dezenove, desafiando a narrativa de que o cânone inicial era exclusivamente masculino e branco.",
            "b": "Não existiram escravizados no território do Maranhão durante o período em que vigorou o Segundo Reinado no Brasil.",
            "c": "O romance foi redigido originalmente na França e traduzido clandestinamente para o português por marinheiros mercantes.",
            "d": "As mulheres do século dezenove eram proibidas de aprender a ler e escrever em todas as províncias do império.",
            "e": "O livro é um manual didático de gramática histórica que não possui nenhum tipo de personagem ficcional inventada."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o apagamento histórico: o cânone tradicional silenciou 'Úrsula' por mais de um século em virtude do racismo e do machismo estruturais da sociedade patriarcal.\n- **Etapa 2:** Fazer justiça historiográfica: Maria Firmina antecipou Castro Alves e Alencar, dando voz humana e dolorosa a personagens escravizados com pioneirismo estético e coragem ética inestimáveis."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Em 'Quarto de Despejo: Diário de uma Favelada' (1960), Carolina Maria de Jesus escreve frases como 'O Brasil precisa ser dirigido por uma pessoa que já passou fome. A fome também é professora'. A força estética dessa linguagem reside precisamente no fato de que:",
        "alternativas": {
            "a": "Subverte os padrões acadêmicos assépticos da norma padrão purista, forjando uma poética crua e contundente nascida da experiência direta da miséria, que atinge o ápice da literariedade testemunhal.",
            "b": "Constitui uma cópia defeituosa de tratados de economia política que foram traduzidos com erros gramaticais.",
            "c": "Deveria ter sido corrigida integralmente por professores para transformar o diário em um soneto clássico rimado.",
            "d": "Comprova que pessoas de classes populares não conseguem comunicar ideias compreensíveis na sociedade letrada.",
            "e": "Foi escrita com o objetivo de divulgar marcas de alimentos enlatados que patrocinaram o lançamento da obra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir o preconceito linguístico: a potência de Carolina não depende de polimento gramatical rebuscado; reside na contundência de sua dicção única e na verdade lancinante de suas metáforas.\n- **Etapa 2:** Reconhecer a literariedade de vanguarda: transformar a fome em 'professora' e a favela em 'quarto de despejo' da cidade são criações simbólicas magistrais que inscreveram Carolina no cânone mundial."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A 'poética do silêncio e da elipse' (o que não é dito expressamente no texto, mas sugerido pelas lacunas da narrativa) exige do leitor literário maduro a habilidade interpretativa de:",
        "alternativas": {
            "a": "Preencher ativamente os vazios e as reticências do texto a partir de pistas contextuais e inferências reflexivas, tornando a experiência de leitura um ato de cocriação fecundo.",
            "b": "Exigir que a editora envie um documento complementar por e-mail com todas as respostas explicadas em detalhes.",
            "c": "Interromper a leitura na primeira linha pontuada por reticências e descartar o exemplar no lixo reciclável.",
            "d": "Acreditar que o escritor cometeu um esquecimento involuntário ao não escrever o final da frase iniciada.",
            "e": "Consultar a polícia para investigar as personagens cujos pensamentos não foram totalmente revelados no enredo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a elipse como recurso expressivo: o grande escritor sabe o que ocultar; a sutileza do não dito (como a dúvida sobre Capitu em 'Dom Casmurro') é onde a inteligência da arte mais brilha.\n- **Etapa 2:** Confirmar a parceria com o leitor: a obra não entrega tudo mastigado; convoca a sensibilidade e a inteligência do leitor para dar sentido aos silêncios prenhes de significado humano."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No Realismo machadiano, a ironia não funciona como mero deboche bem-humorado de superfície, mas como um poderoso dispositivo de desmascaramento social. Em romances como 'Dom Casmurro' e 'Quincas Borba', essa ironia atua para:",
        "alternativas": {
            "a": "Desvelar o abismo entre o discurso moral edificante proclamado pelas elites patriarcais e escravocratas e as suas práticas reais de favoritismo, crueldade, capricho e violência cotidiana velada.",
            "b": "Elogiar publicamente a honestidade pura e a generosidade de todos os fazendeiros e banqueiros do Segundo Reinado.",
            "c": "Fazer rir crianças de creches infantis com palhaçadas circenses e anedotas populares de festas juninas.",
            "d": "Ensinar o cálculo da taxa de câmbio entre a moeda brasileira e a libra esterlina no século dezenove.",
            "e": "Proibir que a imprensa livre da corte publicasse charges e caricaturas de ministros do Império."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a sociedade escravocrata do Segundo Reinado: professava ideias liberais e cristãs nas conversas de salão enquanto mantinha seres humanos sob chibata nas senzalas.\n- **Etapa 2:** Desvelar a corrosão machadiana: a ironia oblíqua e refinada de Machado expõe esse cinismo estrutural; ao fazer o leitor desconfiar do narrador, desmascara a ideologia da classe dominante com genialidade ímpar."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No panorama literário contemporâneo, o gênero da 'Autoficção' (praticado por autores como Tatiana Salem Levy, Chico Buarque e Michel Laub) desconstrói as fronteiras rígidas da narrativa ao:",
        "alternativas": {
            "a": "Cruzar elementos confessionais da biografia real do autor com invenções fabulares e fabulações ficcionais declaradas, instaurando um jogo deliberado e instigante de ambiguidade com o leitor.",
            "b": "Copiar prontuários médicos de hospitais públicos sem qualquer tipo de alteração textual poética.",
            "c": "Publicar certidões de nascimento e atestados de óbito de parentes no lugar de capítulos de romance.",
            "d": "Exigir que todos os fatos narrados sejam comprovados por gravações em vídeo feitas por câmeras de segurança.",
            "e": "Proibir que o escritor utilize pronomes de primeira pessoa em qualquer passagem de seus livros de ficção."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a crise do pacto autobiográfico: na autobiografia tradicional, o autor jura dizer a verdade factual; na ficção pura, cria um mundo inventado.\n- **Etapa 2:** Definir a autoficção: ela habita a zona de fronteira; o autor usa seu próprio nome e dados biográficos, mas os contamina deliberadamente com a fantasia poética, testando os limites da memória e da imaginação."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP47",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Obras contemporâneas de pensadores indígenas brasileiros, como 'Ideias para Adiar o Fim do Mundo', de Ailton Krenak, e 'A Queda do Céu', de Davi Kopenawa e Bruce Albert, alargam a própria concepção ocidental de literatura ao:",
        "alternativas": {
            "a": "Articular a oralidade milenar ancestral, a defesa da floresta viva e a denúncia da catástrofe ecológica, demonstrando que a palavra poética é tecnologia de sobrevivência espiritual e resistência coletiva do planeta.",
            "b": "Renunciar ao uso da língua portuguesa e proibir que não indígenas tenham acesso aos seus livros impressos.",
            "c": "Defender a derrubada de florestas nativas e a queima de madeira para a instalação de indústrias poluentes.",
            "d": "Tratar a literatura como mera mercadoria descartável sem qualquer vínculo com a terra ou com a ancestralidade.",
            "e": "Exigir que todos os estudantes do ensino médio aprendam a operar tratores e motosserras industriais de desmatamento."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Superar o eurocentrismo literário: a literatura ocidental tradicional frequentemente separou o homem da natureza e o texto escrito da vida comunitária oral.\n- **Etapa 2:** Reconhecer a cosmopolítica indígena: Krenak e Kopenawa mostram que a palavra ancestral é canto de cura e resistência ecológica; sonhar o mundo pela narrativa é o caminho supremo para adiar o fim da humanidade."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No célebre soneto 'Amor é fogo que arde sem se ver', de Luís de Camões, a proliferação vertiginosa de figuras de oposição (paradoxos e antíteses: 'ferida que dói e não se sente', 'contentamento descontente') tem a função estética de:",
        "alternativas": {
            "a": "Espelhar na própria estrutura linguística a natureza contraditória, inefável e misteriosa do sentimento amoroso, que desafia a razão humana ao reunir simultaneamente a dor e o êxtase.",
            "b": "Comprovar que o poeta renascentista não tinha domínio das regras elementares de lógica e coerência textual.",
            "c": "Ensinar física mecânica sobre o ponto de combustão do fogo e o congelamento dos corpos gasosos na atmosfera.",
            "d": "Avisar os leitores de que o poema contém erros de impressão tipográfica cometidos pelas oficinas gráficas de Lisboa.",
            "e": "Substituir a poesia lírica amorosa por um manifesto político em defesa da monarquia absolutista portuguesa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a arquitetura do paradoxo camoniano: unir polos inconciliáveis ('dor que não se sente') não é erro lógico, mas o único procedimento capaz de expressar o inexprimível.\n- **Etapa 2:** Confirmar a genialidade renascentista: a contradição da forma mimetiza a própria contradição da alma apaixonada, alcançando uma universalidade sublime que ecoa há séculos."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "O filósofo Paul Ricoeur, na obra 'Tempo e Narrativa', reformula a teoria da mímesis ao dividi-la em três momentos: Mímesis I (pré-compreensão do mundo), Mímesis II (configuração e invenção da intriga narrativa) e Mímesis III (refiguração do mundo pelo leitor). Essa dinâmica triádica demonstra que a literatura:",
        "alternativas": {
            "a": "Parte do mundo da ação real, é transfigurada pela arquitetura poética do texto e retorna ao leitor para enriquecer e transformar sua própria compreensão da existência concreta no mundo.",
            "b": "Fica confinada para sempre dentro das páginas do livro sem qualquer relação com a vida real dos seres humanos.",
            "c": "Exige que o leitor memorize as três fórmulas matemáticas em que os contos de fadas foram programados.",
            "d": "Substitui os hospitais e postos de saúde de todas as cidades por auditórios de leitura de poesia romântica.",
            "e": "Proíbe expressamente que os leitores reflitam sobre suas próprias vivências durante o ato da leitura."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Acompanhar o ciclo interpretativo e formativo de Ricoeur: a literatura nasce da vida vivida (Mímesis I) e ganha forma inventiva na trama do escritor (Mímesis II).\n- **Etapa 2:** Concluir pelo impacto na vida: na Mímesis III, o leitor lê e não é mais o mesmo; a ficção retorna ao mundo real como luz compreensiva, transformando nossa sensibilidade ética e nossa visão da história."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP47",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "Episódios contemporâneos em que grupos obscurantistas tentam censurar e recolher clássicos da literatura brasileira das bibliotecas escolares (sob alegações moralistas simplistas contra temas de racismo, sexualidade ou violência) ameaçam o patrimônio educacional porque:",
        "alternativas": {
            "a": "Negam o direito à literatura e amputam o pensamento crítico dos estudantes, impedindo que os jovens debatam conflitos históricos reais com o amparo mediador da ficção e a orientação dos professores.",
            "b": "Garantem a paz perpétua e a ausência definitiva de quaisquer crimes em todas as cidades do país.",
            "c": "Obrigam as editoras a doarem todos os seus estoques comerciais para instituições de fiscalização fazendária.",
            "d": "Aumentam a velocidade de carregamento dos arquivos eletrônicos em navegadores de computadores públicos.",
            "e": "São medidas democráticas aprovadas por aclamação unânime de todas as universidades federais do Brasil."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmascarar o autoritarismo da censura moralista: tentar esconder a literatura que incomoda é tapar o sol com a peneira, querendo apagar da sala de aula as dores e contradições do país.\n- **Etapa 2:** Afirmar a escola como espaço de mediação: o livro clássico não deve ser censurado, mas lido criticamente e contextualizado pelo professor; é pela leitura reflexiva que os estudantes desenvolvem defesas éticas contra o preconceito e a barbárie."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A construção da 'identidade nacional' brasileira passou por dois momentos estéticos contrastantes: a idealização patriótica e harmoniosa no Romantismo do século dezenove (Alencar, Gonçalves Dias) e a deglutição crítica da herança colonial no Modernismo de 1922 (Oswald de Andrade, Mário de Andrade). O movimento modernista inovou ao:",
        "alternativas": {
            "a": "Propor a 'Antropofagia cultural', isto é, devorar criticamente as influências estrangeiras e reelaborá-las a partir da riqueza híbrida e contraditória da cultura popular e da fala viva brasileira.",
            "b": "Exigir que todos os autores brasileiros copiassem fielmente os sonetos clássicos do parnasianismo francês.",
            "c": "Proibir que a língua portuguesa falada nas ruas do Brasil fosse utilizada em obras de ficção moderna.",
            "d": "Recomendar a destruição de instrumentos musicais folclóricos como o berimbau e o tambor de crioula.",
            "e": "Substituir a literatura brasileira pela importação exclusiva de romances românticos da corte real britânica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar com a ingenuidade romântica: o Romantismo inventou um índio estilizado à moda dos cavaleiros medievais europeus para forjar um passado heroico harmonioso.\n- **Etapa 2:** Celebrar a audácia antropofágica de 1922: Oswald e Mário devoraram a vanguarda europeia e a cultura das ruas, assumindo o Brasil mestiço, irônico e desobediente como matéria-prima de uma arte verdadeiramente emancipada."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP47",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A filósofa Martha Nussbaum, em 'Justiça Poética', defende que a imaginação literária é um ingrediente indispensável para a formação de juízes, legisladores e cidadãos éticos em uma democracia. Essa defesa ancora-se no fato de que o leitor de romances desenvolve a capacidade de:",
        "alternativas": {
            "a": "Enxergar a humanidade concreta de pessoas invisibilizadas, percebendo como as circunstâncias sociais, históricas e econômicas moldam escolhas e sofrimentos que a frieza técnica das leis abstratas ignora.",
            "b": "Decorar todas as penas de reclusão e detenção previstas no código penal militar em ordem alfabética.",
            "c": "Proibir que cidadãos de baixa renda tenham acesso a advogados e defensores públicos nos tribunais de justiça.",
            "d": "Substituir o direito constitucional por adivinhações astrológicas formuladas em noites de lua cheia.",
            "e": "Cobrar tarifas pecuniárias de réus antes de autorizar o início das audiências judiciais públicas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Criticar a frieza tecnocrática pura: juízes e cidadãos que olham apenas planilhas e artigos de lei secos tornam-se insensíveis à complexidade dolorosa da vida real.\n- **Etapa 2:** Afirmar a imaginação compassiva: ao mergulhar na intimidade de quem sofre, a literatura nos ensina que o outro não é um número estatístico, mas um ser humano completo dotado de dignidade e sentimentos."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "No processo de 'Transposição Intersemiótica' (adaptação de um romance clássico para o cinema ou os quadrinhos), analistas semióticos afirmam que a adaptação não deve ser julgada pela 'fidelidade mecânica' ao livro original. Esse princípio teórico decorre do fato de que:",
        "alternativas": {
            "a": "Cada meio semiótico possui sua própria linguagem, sintaxe e recursos expressivos autônomos (imagens, cortes, sons, enquadramentos), constituindo a adaptação uma nova obra de arte e uma recriação dialógica legítima.",
            "b": "Os diretores de cinema não sabem ler romances em língua portuguesa e inventam roteiros aleatórios durante as filmagens.",
            "c": "O cinema é uma arte inferior que deve subordinar-se obrigatoriamente às instruções dos conselhos de letras.",
            "d": "As histórias em quadrinhos foram proibidas pelo Ministério da Educação por conterem desenhos coloridos.",
            "e": "A leitura de um romance impresso torna-se completamente desnecessária assim que o filme estreia nas salas de cinema."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Superar o dogma da fidelidade servil: pretender que um filme de duas horas repita todas as palavras de um livro de quinhentas páginas é ignorar a natureza da linguagem audiovisual.\n- **Etapa 2:** Celebrar a recriação intersemiótica: o diretor ou quadrinista traduz a alma da obra literária para signos visuais e sonoros próprios; uma grande adaptação ilumina o texto de partida com a luz de uma nova linguagem autônoma."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP47",
        "dificuldade": "dificil",
        "objeto": "conceito-literatura-estetica-catarse-mimese",
        "enunciado": "A síntese fundante da BNCC e da teoria de Antonio Candido converge para uma convicção ética inegociável sobre a literatura na Educação Básica: assegurar a todas as juventudes o pleno direito à experiência literária constitui:",
        "alternativas": {
            "a": "Um dever democrático de justiça social e humanização da sociedade, garantindo que o estudante desenvolva sua sensibilidade estética, expanda sua consciência crítica e atue como sujeito livre, lúcido e solidário no mundo.",
            "b": "Um capricho de burocratas educacionais voltado exclusivamente a manter altos os lucros de grandes conglomerados de mídia.",
            "c": "Um treinamento de memorização de rimas e figuras de estilo para atender a concursos públicos de datilografia.",
            "d": "Uma imposição autoritária que visa a retirar os estudantes do convívio familiar durante os finais de semana.",
            "e": "Uma estratégia para extinguir o ensino de matemática, ciências e tecnologia da grade curricular do ensino médio."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Consagrar o pacto pedagógico e humano: a literatura não é mero adereço de luxo para enfeitar o currículo escolar; é oxigênio espiritual que alimenta a dignidade e a cidadania.\n- **Etapa 2:** Afirmar o horizonte emancipador: o jovem que lê e frui da grande arte adquire anticorpos contra a mentira, aprende a chorar e a lutar pelo outro e descobre em sua própria voz a força transformadora para reinventar a história com esperança e liberdade."
    }
]


def rebalancear_gabarito(questoes):
    """
    Rebalanceia deterministicamente o gabarito para exatamente:
    12 A, 12 B, 12 C, 12 D, 12 E (4 de cada por bloco de 20).
    """
    PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
    GABARITO_ALVO = PADRAO_20 * 3
    
    assert len(GABARITO_ALVO) == 60
    
    from collections import Counter
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 37: {dict(contagem)}")
    
    questoes_balanceadas = []
    
    for i, q in enumerate(questoes):
        nova_q = dict(q)
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"]
        
        if alvo != orig:
            novas_alt = dict(q["alternativas"])
            texto_correto = q["alternativas"][orig]
            texto_alvo = q["alternativas"][alvo]
            
            novas_alt[alvo] = texto_correto
            novas_alt[orig] = texto_alvo
            
            nova_q["alternativas"] = novas_alt
            nova_q["gabarito"] = alvo
        else:
            nova_q["alternativas"] = dict(q["alternativas"])
            nova_q["gabarito"] = orig
            
        questoes_balanceadas.append(nova_q)
        
    return questoes_balanceadas


def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "A Natureza do Fenômeno Literário: Estética, Mímesis, Catarse, Pacto Ficcional e o Direito à Literatura"')
    md.append('ebook_fonte: "em-lp-c37-obj1-conceito-literatura-estetica-catarse-mimese.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP47"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: A Natureza do Fenômeno Literário: Estética, Mímesis, Catarse, Pacto Ficcional e o Direito à Literatura")
    md.append("")
    
    for i, q in enumerate(questoes, 1):
        if i == 1:
            md.append("## Nível Básico (Questões 1-20)")
            md.append("")
        elif i == 21:
            md.append("## Nível Intermediário (Questões 21-40)")
            md.append("")
        elif i == 41:
            md.append("## Nível Difícil (Questões 41-60)")
            md.append("")
            
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"### Questão {i}")
        md.append("")
        md.append(q["enunciado"])
        md.append("")
        for opt in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt}) {q['alternativas'][opt]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            md.append(f"**Resolução Detalhada:**")
            md.append(q["resolucao"])
        else:
            md.append(f"**Resolução:** {q['resolucao']}")
        md.append("")
        
    md.append("## Referências")
    md.append("")
    md.append("- ARISTÓTELES. *Poética*. Tradução, prefácio e notas de Eudoro de Sousa. São Paulo: Abril Cultural, 1984.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *O Direito à Literatura*. In: *Vários Escritos*. 4. ed. São Paulo: Duas Cidades; Rio de Janeiro: Ouro sobre Azul, 2004.")
    md.append("- COMPAGNON, Antoine. *O Demônio da Teoria: Literatura e Senso Comum*. Tradução de Cleonice Paes Barreto Mourão. Belo Horizonte: Editora UFMG, 2001.")
    md.append("- EAGLETON, Terry. *Teoria da Literatura: Uma Introdução*. Tradução de Waltensir Dutra. 6. ed. São Paulo: Martins Fontes, 2006.")
    md.append("")
    
    return "\n".join(md)


def validar_e_gerar():
    questoes = rebalancear_gabarito(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # Validação rigorosa de Blacklist no corpo das questões (antes das Referências)
    corpo_questoes = conteudo_md.split("## Referências")[0]
    
    blacklist = [
        r'\bdicotomi\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bhegem[oó]nic\w*\b',
        r'\bprerrogativ\w*\b', r'\bsupracitad\w*\b', r'\boutrossim\b',
        r'\bdestarte\b', r'\bmormente\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bontol[oó]gic\w*\b',
        r'\baxiol[oó]gic\w*\b', r'\bvern[aá]cul\w*\b', r'\bintr[ií]nsec\w*\b',
        r'\bprescind\w*\b', r'\binexor[aá]vel\w*\b', r'\bsubjacente\w*\b',
        r'\bef[eê]mer\w*\b', r'\benseja\w*\b', r'\bcorrobor\w*\b',
        r'\bhermen[eê]utic\w*\b', r'\bperpass\w*\b', r'\bfulcral\b',
        r'\bestribad\w*\b', r'\bami[uú]de\b', r'\bcond[aã]o\b',
        r'\bexordial\b', r'\bcedi[cç]o\b', r'\bademais\b',
        r'\bidiossincrasi\w*\b', r'\bauferir\b', r'\bassertiva\b',
        r'\bmitig\w*\b', r'\bteleol[oó]gic\w*\b'
    ]
    
    for padrao in blacklist:
        ocorrencias = re.findall(padrao, corpo_questoes, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada no corpo das questões: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c37.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-37-teoria-literaria-estetica-ficcao/ebooks/em-lp-c37-obj1-conceito-literatura-estetica-catarse-mimese-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 37 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

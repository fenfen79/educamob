# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 17 de Língua Portuguesa - 6º Ano:
Objeto: Campo de Estudo e Pesquisa: Textos de Divulgação Científica, a Técnica do Resumo Acadêmico e Leitura de Infográficos
Habilidades: EF67LP20, EF67LP21, EF69LP32
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-17-estudo-pesquisa-resumo-infografico/ebooks/ef67lp20-ef67lp21-divulgacao-cientifica-infografico-exercicios.md"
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
unidade_temática: "Campo das Práticas de Estudo e Pesquisa"
objeto_de_conhecimento: "Campo de Estudo e Pesquisa: Textos de Divulgação Científica, a Técnica do Resumo Acadêmico e Leitura de Infográficos"
habilidades: "EF67LP20, EF67LP21, EF69LP32"
ebook_fonte: "ef67lp20-ef67lp21-divulgacao-cientifica-infografico.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Divulgação Científica, Resumo e Infografia

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Qual é o objetivo principal de um texto de divulgação científica?",
            [
                "Traduzir descobertas da ciência para o público geral com linguagem clara e didática.",
                "Ensinar fórmulas matemáticas avançadas que só pesquisadores universitários entendem.",
                "Publicar fofocas sobre a vida pessoal de cientistas famosos da história.",
                "Vender remédios e equipamentos hospitalares importados em sites comerciais.",
                "Narrar histórias de contos de fadas com seres mágicos que vivem em florestas."
            ],
            "A divulgação científica democratiza o saber acadêmico, tornando conceitos complexos compreensíveis a todos."
        ),
        # Q02 (B)
        (
            "Como os textos de divulgação científica explicam termos técnicos difíceis para os estudantes?",
            [
                "Apagando as palavras complexas e substituindo por pontos de interrogação.",
                "Utilizando definições acessíveis, analogias cotidianas e comparações didáticas.",
                "Escrevendo os conceitos apenas em língua inglesa sem nenhuma tradução.",
                "Obrigando os alunos a decorarem o dicionário antes de começarem a leitura.",
                "Eliminando todos os dados científicos e substituindo por piadas infantis."
            ],
            "Estratégias de transposição didática (analogias, metáforas e glosas) aproximam a ciência da vivência do leitor."
        ),
        # Q03 (C)
        (
            "O que é uma analogia didática em um texto científico?",
            [
                "Uma frase com duplo sentido intencional para promover risos.",
                "Um erro grave de concordância entre o sujeito composto e o verbo.",
                "A comparação de um fenômeno complexo ou microscópico com algo familiar do cotidiano.",
                "Uma citação direta de um poema clássico do século dezesseis.",
                "Uma fórmula química que calcula a pressão do ar nos oceanos."
            ],
            "A analogia associa processos abstratos a objetos concretos conhecidos do leitor para facilitar a compreensão."
        ),
        # Q04 (D)
        (
            "O que caracteriza formalmente o gênero textual resumo acadêmico?",
            [
                "A cópia fiel da primeira linha de cada parágrafo com caneta marca-texto.",
                "Um texto longo com mais páginas do que o documento original consultado.",
                "Uma poesia em versos livres que elogia o talento de quem escreveu o livro.",
                "A condensação fiel e objetiva das ideias centrais de um texto-fonte com palavras próprias.",
                "Uma coleção de comentários pessoais dizendo se o estudante gostou ou não da matéria."
            ],
            "O resumo sintetiza a macroestrutura informacional do texto-fonte com concisão, clareza e fidelidade."
        ),
        # Q05 (E)
        (
            "Em relação à emissão de opiniões pessoais em um resumo acadêmico, o estudante deve saber que:",
            [
                "É obrigatório colocar pelo menos três críticas pessoais em cada parágrafo.",
                "O resumo deve conter apenas as opiniões dos colegas de turma da escola.",
                "O autor do resumo pode inventar dados que não estavam no texto original.",
                "É permitido xingar o autor do texto caso as conclusões sejam difíceis.",
                "É terminantemente proibido emitir juízos de valor pessoais, devendo manter total neutralidade."
            ],
            "O resumo é estritamente neutro e informativo; comentários valorativos pertencem à resenha crítica."
        ),
        # Q06 (B)
        (
            "De acordo com Teun van Dijk, o que é a macrorregra do Apagamento (Supressão) no ato de resumir?",
            [
                "Substituir todos os verbos da frase por substantivos abstratos derivados.",
                "Eliminar detalhes secundários, descrições redundantes e exemplos periféricos desnecessários.",
                "Apagar as páginas que possuem números ímpares para encurtar a leitura.",
                "Trocar o nome dos cientistas por apelidos inventados pelo leitor.",
                "Tirar os sinais de pontuação para fazer o texto parecer mais moderno."
            ],
            "O apagamento descarta o supérfluo e o puramente circunstancial, retendo apenas o núcleo temático essencial."
        ),
        # Q07 (C)
        (
            "O que prescreve a macrorregra da Generalização na elaboração de um resumo?",
            [
                "Inventar que todos os seres humanos pensam rigorosamente da mesma forma.",
                "Copiar parágrafos inteiros de enciclopédias sem citar as fontes originais.",
                "Substituir uma série de termos específicos por um conceito mais amplo que os englobe.",
                "Fazer com que todas as frases comecem com a mesma letra do alfabeto.",
                "Escrever o texto com letras maiúsculas para que todos consigam ler de longe."
            ],
            "A generalização agrupa hipônimos (itens específicos) sob um hiperônimo (conceito amplo unificador)."
        ),
        # Q08 (D)
        (
            "Como funciona a macrorregra da Construção (ou Seleção) no resumo de textos?",
            [
                "Constrói-se uma maquete de gesso da biblioteca municipal da cidade.",
                "Reúnem-se dez livros diferentes para montar uma pilha alta na mesa de estudos.",
                "Criam-se novos personagens mágicos para tornar a explicação mais emocionante.",
                "Substitui-se uma sequência de microações preparatórias pelo fato principal resultante.",
                "Escreve-se o texto em ordem alfabética para facilitar a memorização escolar."
            ],
            "A construção funde passos intermediários interligados em uma única proposição macro que sintetiza o evento."
        ),
        # Q09 (E)
        (
            "O que é um infográfico no campo dos textos de estudo e pesquisa?",
            [
                "Um tipo de computador portátil que não precisa de bateria elétrica.",
                "Um vírus de computador que ataca gráficos e imagens digitais na rede.",
                "Um aparelho de laboratório utilizado para pesar pedras preciosas.",
                "Uma máquina fotográfica antiga que só funciona com filmes de plástico.",
                "Um gênero textual multimodal que integra textos verbais concisos e recursos visuais e gráficos explicativos."
            ],
            "O infográfico orquestra linguagem verbal, dados estatísticos, diagramas e ilustrações para comunicar com rapidez."
        ),
        # Q10 (A)
        (
            "Qual é a característica de um infográfico do tipo Anatômico (em corte estrutural)?",
            [
                "Revelar o interior invisível de corpos biológicos, órgãos, planetas ou máquinas.",
                "Contar histórias de ficção científica sobre viagens no tempo para o passado.",
                "Apresentar uma tabela com a lista de preços de alimentos em supermercados.",
                "Ensinar passos de dança de quadrilha tradicional para festas juninas.",
                "Mostrar exclusivamente fotos da fachada externa de edifícios antigos."
            ],
            "O infográfico anatômico expõe a anatomia interna de estruturas (célula, vulcão, olho) por meio de fatias e cortes."
        ),
        # Q11 (C)
        (
            "O que apresenta um infográfico do tipo Processual (ou Fluxograma)?",
            [
                "A árvore genealógica completa de reis e rainhas da idade média europeia.",
                "Uma lista de números de telefone de secretarias municipais de educação.",
                "A sequência ordenada de etapas de um ciclo ou processo contínuo com setas direcionais.",
                "O mapa rodoviário que indica a distância entre duas capitais vizinhas.",
                "Uma comparação de preços de ingressos de cinema em diferentes bairros."
            ],
            "O modelo processual guia o leitor pelas fases sucessivas de um fenômeno (como o ciclo da água ou a fotossíntese)."
        ),
        # Q12 (D)
        (
            "Em relação a um infográfico com Linha do Tempo (Cronológico), sua finalidade primordial é:",
            [
                "Calcular quanto tempo falta para o sinal do recreio tocar na escola.",
                "Medir a velocidade com que as tartarugas marinhas nadam nos recifes.",
                "Mostrar o cardápio da merenda escolar para cada dia da semana.",
                "Organizar a evolução histórica de um acontecimento em um eixo temporal ordenado.",
                "Exibir fotografias de relógios de pulso antigos fabricados na Suíça."
            ],
            "A linha do tempo organiza marcos cronológicos sucessivos ao longo de uma régua temporal clara."
        ),
        # Q13 (E)
        (
            "Ao ler um infográfico, por que é fundamental verificar a proporção visual dos gráficos?",
            [
                "Para saber quantas cores diferentes foram gastas na impressão do cartaz.",
                "Para descobrir qual é o signo astrológico do desenhista da matéria.",
                "Para conferir se o papel da revista é macio ao toque dos dedos das mãos.",
                "Para calcular a quantidade de tinta preta necessária para pintar o quadro da sala.",
                "Para garantir que a escala do desenho corresponde com exatidão aos dados numéricos reais informados."
            ],
            "Gráficos desproporcionais distorcem a realidade numérica; o leitor atento confere se a barra expressa a escala exata."
        ),
        # Q14 (A)
        (
            "Qual é o objetivo de incluir a fonte das informações no rodapé de um infográfico?",
            [
                "Para conferir credibilidade, permitindo ao leitor auditar a procedência das estatísticas.",
                "Para preencher as margens inferiores da folha que estavam vazias e sem cor.",
                "Para obrigar os estudantes a visitarem a biblioteca todos os dias da semana.",
                "Para fazer propaganda comercial de empresas que vendem papéis de desenho.",
                "Para evitar que as pessoas leiam o título que está colocado no topo da página."
            ],
            "A citação da fonte comprova que as evidências visuais derivam de instituições idôneas e auditáveis."
        ),
        # Q15 (B)
        (
            "Considere a frase: 'As mitocôndrias atuam como verdadeiras usinas de energia das células'. Que recurso didático foi mobilizado?",
            [
                "Um erro conceitual de biologia que deve ser descartado pelo estudante.",
                "Uma metáfora didática que compara a organela celular a uma usina elétrica produtora de energia.",
                "Um poema barroco que elogia as máquinas industriais da revolução inglesa.",
                "Uma oração interrogativa indireta formal com ponto final no encerramento.",
                "Um caso de homonímia perfeita entre mitocôndria e usina de eletricidade."
            ],
            "Comparar a mitocôndria a uma usina traduz visualmente a função biológica de síntese de energia (ATP) para a célula."
        ),
        # Q16 (D)
        (
            "Qual das opções abaixo diferencia um resumo de uma resenha crítica?",
            [
                "O resumo fala sobre astronomia e a resenha crítica só trata de futebol.",
                "O resumo é sempre escrito em versos rimados e a resenha em capítulos compridos.",
                "A resenha crítica não pode ser lida por estudantes menores de doze anos de idade.",
                "O resumo limita-se a sintetizar fielmente o texto-fonte; a resenha inclui uma avaliação crítica do autor.",
                "Nenhum dos dois gêneros textuais pode ser publicado em revistas escolares."
            ],
            "O resumo sintetiza com isenção; a resenha compõe-se de síntese acrescida de julgamento crítico fundamentado."
        ),
        # Q17 (E)
        (
            "O que significa dizer que o infográfico é um gênero de leitura não estritamente linear?",
            [
                "Que o leitor deve fechar os olhos e adivinhar o que está escrito nos desenhos.",
                "Que a página só pode ser lida por duas pessoas ao mesmo tempo no mesmo computador.",
                "Que os textos foram impressos de cabeça para baixo para desafiar os alunos.",
                "Que a leitura só pode ser realizada em dias pares do calendário solar.",
                "Que o leitor pode explorar o conteúdo visual por múltiplos caminhos, guiado por setas, ícones ou blocos informativos."
            ],
            "Diferente da linha de texto contínua, o infográfico convida a uma exploração visual multidirecional e modular."
        ),
        # Q18 (A)
        (
            "Qual é o papel das legendas e notas explicativas em um diagrama científico?",
            [
                "Ancorar a leitura das imagens, esclarecendo termos técnicos e direcionando a compreensão correta dos elementos visuais.",
                "Obrigar o leitor a consultar dicionários estrangeiros antes de ver as fotos.",
                "Contar piadas engraçadas sobre animais para tornar a ciência mais divertida.",
                "Esconder o que aconteceu para que o leitor precise comprar outra revista.",
                "Aumentar o número de palavras para fazer a matéria parecer mais comprida."
            ],
            "A legenda articula texto e imagem, identificando componentes e evitando interpretações errôneas do gráfico."
        ),
        # Q19 (B)
        (
            "Na frase 'Os glóbulos brancos protegem o organismo contra invasores bacterianos', que termo exemplifica o uso de metáfora didática?",
            [
                "organismo",
                "invasores",
                "glóbulos",
                "protegem",
                "bacterianos"
            ],
            "'Invasores' metaforiza bactérias como soldados inimigos, facilitando a visualização do papel do sistema imune."
        ),
        # Q20 (C)
        (
            "Assinale o elemento essencial que NÃO pode faltar em um resumo acadêmico padrão:",
            [
                "Comentários pessoais dizendo se a matéria foi fácil ou difícil de entender.",
                "Desenhos coloridos de animais fantásticos em todas as margens da folha.",
                "A fidelidade rigorosa às teses, argumentos e conclusões do texto original.",
                "A inclusão de versos rimados com métrica clássica no início do parágrafo.",
                "A assinatura de pelo menos três testemunhas que viram o aluno resumir."
            ],
            "A fidelidade ao conteúdo e ao pensamento do autor do texto-fonte é o critério reitor de todo resumo científico."
        )
    ]

    q_data_int = [
        # Q21 (E)
        (
            "Considere o texto original:\n'No laboratório de botânica, os pesquisadores analisaram margaridas, orquídeas, rosas, violetas e cravos vermelhos.'\nAo aplicar a macrorregra da Generalização, qual resumo é o mais adequado?",
            [
                "No laboratório, os cientistas analisaram sementes de árvores frutíferas da mata.",
                "No laboratório de botânica, os pesquisadores analisaram apenas as violetas roxas.",
                "Os cientistas compraram vasos de flores na feira da praça da cidade.",
                "As flores foram colhidas sob uma chuva torrencial por biólogos de botas pesadas.",
                "No laboratório de botânica, os pesquisadores analisaram diversas flores."
            ],
            "A lista de espécies florais específicas (hipônimos) é perfeitamente sintetizada pelo hiperônimo 'flores'."
        ),
        # Q22 (A)
        (
            "Analise a sentença original:\n'O arqueólogo comprou a passagem aérea, organizou as malas, dirigiu até o aeroporto, embarcou na aeronave e pousou na cidade histórica.'\nQual opção aplica a macrorregra da Construção?",
            [
                "O arqueólogo viajou para a cidade histórica.",
                "O arqueólogo comprou uma passagem aérea barata na internet.",
                "O arqueólogo esqueceu as malas no aeroporto internacional.",
                "O arqueólogo dirigiu um carro novo pela rodovia da capital.",
                "O arqueólogo pousou na cidade histórica sem levar nenhuma mala."
            ],
            "A cadeia de ações preparatórias (mala, trajeto, embarque) funde-se na macroproposição 'viajou para a cidade histórica'."
        ),
        # Q23 (B)
        (
            "Observe o trecho original:\n'O veloz e brilhante satélite artificial, que custou milhões de moedas e foi pintado de prata brilhante, fotografou a calota polar no inverno.'\nAplicando a macrorregra do Apagamento, temos:",
            [
                "O satélite de prata brilhante custou muitos recursos para a empresa espacial.",
                "O satélite fotografou a calota polar no inverno.",
                "A calota polar derreteu antes de o satélite ser lançado ao espaço.",
                "O inverno foi rigoroso e os cientistas usavam casacos de lã no observatório.",
                "O satélite veloz viajou por todos os planetas do sistema solar."
            ],
            "Adjetivos e dados periféricos (custo, cor da tinta, brilho) são suprimidos, preservando o fato nuclear da ação."
        ),
        # Q24 (C)
        (
            "Por que os textos de divulgação científica utilizam frequentemente comparações de tamanho com objetos cotidianos (ex.: 'do tamanho de uma moeda', 'da altura de um prédio de três andares')?",
            [
                "Porque os cientistas não sabem utilizar réguas nem fitas métricas de precisão.",
                "Porque os leitores menores de idade não aprenderam a contar números até dez.",
                "Porque unidades abstratas (como nanômetros ou anos-luz) ganham concretude imaginável quando comparadas a referências familiares.",
                "Porque a lei de trânsito exige que todas as medidas sejam expressas em andares de prédios.",
                "Porque os computadores não conseguem imprimir números decimais em artigos de jornal."
            ],
            "Metrificar conceitos abstratos por meio de referências cotidianas tangibiliza a escala real para o leitor leigo."
        ),
        # Q25 (D)
        (
            "Considere um infográfico sobre o interior da Terra com quatro camadas concêntricas (crosta, manto superior, manto inferior e núcleo). Esse modelo classifica-se como:",
            [
                "Infográfico Processual de ciclo da água potável.",
                "Infográfico de Linha do Tempo sobre guerras históricas.",
                "Infográfico Comparativo de preços de passagens de avião.",
                "Infográfico Anatômico (em corte estrutural), que revela as camadas internas ocultas do planeta.",
                "Infográfico de Opinião que critica o calor do núcleo terrestre."
            ],
            "O desenho em corte que expõe a anatomia interna do planeta é um clássico exemplo do modelo anatômico."
        ),
        # Q26 (A)
        (
            "Em um artigo de divulgação sobre o sistema solar, lê-se: 'Se o Sol fosse do tamanho de uma bola de basquete, a Terra seria do tamanho de uma semente de gergelim a trinta metros de distância'. Qual é a finalidade dessa analogia?",
            [
                "Demonstrar visualmente a colossal desproporção de tamanho e a imensidão das distâncias espaciais de forma tangível para o leitor.",
                "Explicar como cultivar sementes de gergelim em hortas escolares da comunidade.",
                "Ensinar as regras oficiais de jogos de basquete para estudantes do ensino fundamental.",
                "Afirmar que a Terra e o Sol foram fabricados com materiais comestíveis no passado.",
                "Provar que os astrônomos utilizam bolas esportivas para medir a gravidade dos planetas."
            ],
            "A analogia da bola de basquete e da semente tangibiliza de forma imediata a escala astronômica do sistema solar."
        ),
        # Q27 (B)
        (
            "Ao elaborar o resumo de um capítulo de ciências sobre vírus e bactérias, um aluno escreveu: 'Achei o capítulo muito interessante, mas acho que os cientistas exageram na gravidade das doenças'. Qual é o erro metodológico cometido?",
            [
                "O aluno usou palavras compridas demais que dificultam a leitura do professor.",
                "O aluno violou a neutralidade do resumo acadêmico ao inserir comentários e juízos de valor pessoais.",
                "O aluno deveria ter escrito o texto em versos de poema barroco com rimas ricas.",
                "O aluno esqueceu de desenhar um infográfico no verso da folha de papel.",
                "O aluno usou verbos no modo indicativo em vez do modo subjuntivo de dúvida."
            ],
            "Inserir 'achei interessante' ou 'acho que exageram' transgride a regra basilar da impessoalidade e fidelidade do resumo."
        ),
        # Q28 (C)
        (
            "Em um infográfico sobre o desmatamento, uma barra de 10% é desenhada com o mesmo comprimento de uma barra de 50%. Que problema crítico essa inconsistência revela?",
            [
                "Um avanço no design gráfico moderno que dispensa o uso de linhas retas.",
                "Uma excelente técnica de economia de tinta nas oficinas de impressão gráfica.",
                "Distorção e manipulação visual da informação, induzindo o leitor a uma falsa percepção das proporções matemáticas reais.",
                "Uma comprovação de que números porcentuais nunca devem ser representados por desenhos.",
                "Um exemplo perfeito de infográfico comparativo certificado pelo ministério do meio ambiente."
            ],
            "A desproporção entre a grandeza geométrica e o número matemático configura distorção visual inaceitável na infografia séria."
        ),
        # Q29 (D)
        (
            "Considere a afirmação: 'O resumo deve ser autônomo, permitindo ao leitor compreender as teses essenciais sem necessidade de consultar imediatamente o texto integral'. O que isso exige de quem resume?",
            [
                "Copiar parágrafos inteiros do original entre aspas duplas de discurso direto.",
                "Escrever um texto tão curto que contenha apenas três palavras soltas no papel.",
                "Substituir todos os conceitos científicos por opiniões políticas particulares.",
                "Construir um texto coeso e articulado que apresente introdução ao tema, desenvolvimento lógico e conclusões centrais do autor.",
                "Omitir o tema principal para deixar o leitor curioso em buscar o original na biblioteca."
            ],
            "A autonomia textual do resumo decorre da presença harmoniosa de início, meio e fim das teses originais articuladas."
        ),
        # Q30 (E)
        (
            "Em um infográfico que ensina a reciclagem de lixo, as setas direcionais apontam das lixeiras coloridas para os centros de triagem e depois para as indústrias de transformação. Essas setas representam:",
            [
                "a velocidade do vento durante as tempestades de verão",
                "o caminho que os pedestres devem percorrer para chegar ao shopping",
                "a direção para onde os pássaros migram durante a estação fria",
                "os nomes das cidades vizinhas que possuem usinas de energia",
                "a trajetória ordenada do fluxo processual, orientando a sequência lógica da leitura do ciclo"
            ],
            "Setas e vetores em infográficos processuais conduzem o olhar do leitor pela ordem cronológica das etapas."
        ),
        # Q31 (B)
        (
            "Por que os textos de divulgação científica evitam apresentar a ciência como um conjunto de certezas absolutas e imutáveis?",
            [
                "Porque os cientistas não confiam em seus próprios instrumentos de medição.",
                "Porque o método científico é um processo histórico contínuo de testes, descobertas, retificações e aprimoramento constante do saber.",
                "Porque as leis da física mudam de acordo com a vontade dos presidentes de cada país.",
                "Porque os livros escolares de ciências são reescritos toda semana por computadores.",
                "Porque o conhecimento humano parou de evoluir após a invenção da roda na antiguidade."
            ],
            "Apresentar a ciência como processo humano aberto reflete com rigor a natureza investigativa do método científico."
        ),
        # Q32 (C)
        (
            "Em relação ao uso de gráficos de barras em infográficos, qual é a principal vantagem cognitiva para o leitor?",
            [
                "Substituir a necessidade de aprender a somar e subtrair na escola fundamental.",
                "Tornar o texto mais longo para que o leitor passe horas folheando as páginas.",
                "Facilitar a comparação imediata de grandezas quantitativas entre diferentes categorias por meio da altura visual das barras.",
                "Impedir que pessoas sem óculos consigam ver as informações estatísticas do governo.",
                "Fazer propaganda de marcas de réguas plásticas fabricadas pela indústria gráfica."
            ],
            "A visão espacial das barras permite apreender contrastes numéricos e grandezas relativas com rapidez instantânea."
        ),
        # Q33 (D)
        (
            "Observe o trecho: 'O coração humano pulsa cerca de cem mil vezes por dia, bombeando o sangue por uma rede de vasos que, se esticada, daria duas voltas completas na Terra'. Qual estratégia de didatização foi utilizada?",
            [
                "Uma fórmula química complexa que calcula a pressão arterial sistólica.",
                "Um poema lírico sobre o amor romântico na juventude de poetas barrocos.",
                "Um erro grave de anatomia que deve ser corrigido por cirurgiões cardíacos.",
                "Uma imagem hiperbólica e concreta que tangibiliza a surpreendente extensão microscópica dos capilares sanguíneos.",
                "Uma frase ambígua que deixa em dúvida se o coração é um órgão biológico ou uma máquina."
            ],
            "A imagem de 'dar duas voltas na Terra' traduz a extensão da microcirculação em uma escala planetária memorável."
        ),
        # Q34 (E)
        (
            "Qual das opções abaixo demonstra a aplicação correta da macrorregra de Generalização em um resumo sobre animais em extinção?",
            [
                "A onça-pintada, o mico-leão-dourado e o lobo-guará vivem em florestas com árvores altas.",
                "Os cientistas fotografaram muitos animais bonitos que correm velozmente pela mata.",
                "O biólogo comprou botas novas e viajou de avião para a reserva biológica do estado.",
                "A preservação de árvores é uma atividade muito cansativa para os guardas florestais.",
                "Diversas espécies de mamíferos ameaçados de extinção habitam os biomas brasileiros."
            ],
            "Substitui-se a enumeração de animais específicos pelo hiperônimo abrangente 'espécies de mamíferos ameaçados'."
        ),
        # Q35 (A)
        (
            "Considere a anatomia de um infográfico. Por que o título principal deve ser sintético e vir acompanhado de subtítulo explicativo?",
            [
                "Para situar o leitor de forma rápida no tema investigado e delimitar o recorte conceitual das ilustrações e dados apresentados.",
                "Para fazer com que a página pareça um anúncio comercial de venda de livros infantis.",
                "Para evitar que as pessoas precisem ler os dados estatísticos colocados no centro da folha.",
                "Para cumprir uma regra de trânsito que exige títulos curtos em placas de rodovias.",
                "Para esconder o assunto principal dos estudantes que não fizeram a tarefa escolar."
            ],
            "Título e subtítulo definem o escopo do infográfico, orientando a decodificação da complexidade visual subsequente."
        ),
        # Q36 (C)
        (
            "Em um infográfico sobre o ciclo de vida do mosquito da dengue, vemos ilustrações numeradas de 1 a 4 mostrando: ovos, larva, pupa e mosquito adulto. Esse infográfico é:",
            [
                "um infográfico puramente anatômico sobre o estômago dos insetos",
                "um infográfico comparativo que calcula o preço de inseticidas nas lojas",
                "um infográfico processual cronológico que ensina a metamorfose do vetor em etapas sucessivas",
                "uma linha do tempo histórica sobre a fundação de cidades coloniais brasileiras",
                "um anúncio comercial de roupas compridas para usar em dias de calor"
            ],
            "A numeração sequencial das fases de desenvolvimento biológico caracteriza com exatidão o infográfico processual."
        ),
        # Q37 (D)
        (
            "Ao resumir um texto que traz cinco exemplos repetitivos sobre a mesma tese, o que a macrorregra do Apagamento recomenda?",
            [
                "Copiar todos os cinco exemplos com letras maiúsculas para não perder nenhum detalhe.",
                "Inventar mais cinco exemplos para tornar o resumo mais completo e longo.",
                "Descartar a tese principal e ficar apenas com os nomes das pessoas citadas nos exemplos.",
                "Preservar a tese principal e suprimir os exemplos redundantes, ou manter no máximo uma menção genérica.",
                "Transformar os exemplos em um poema comemorativo rimado ao final da página."
            ],
            "Exemplos redundantes são os primeiros alvos do apagamento, pois servem apenas para ilustrar o que a tese já afirma."
        ),
        # Q38 (E)
        (
            "Por que os textos de divulgação científica costumam contextualizar as dificuldades e tentativas antes de uma grande descoberta?",
            [
                "Para que o leitor sinta pena dos pesquisadores e doe dinheiro para os laboratórios.",
                "Para demonstrar que a ciência comete tantos erros que ninguém deveria tomar remédios.",
                "Para aumentar o número de páginas do artigo e cobrar mais caro pela revista.",
                "Para provar que cientistas do passado eram menos inteligentes do que os alunos de hoje.",
                "Para humanizar o trabalho científico, mostrando que a ciência avança por esforço coletivo, métodos rigorosos e superação de hipóteses."
            ],
            "Narrar a trajetória investigativa desmistifica o mito do 'gênio solitário', revelando a ciência como construção social colaborativa."
        ),
        # Q39 (A)
        (
            "Na leitura crítica de um infográfico, qual é o papel da convenção cromática (uso de cores)?",
            [
                "Orientar a interpretação imediata, associando cores convencionadas a intensidades, alertas ou categorias específicas de dados.",
                "Garantir que a página fique tão colorida que o leitor não consiga ler as palavras escritas.",
                "Obrigar as gráficas a comprarem tintas estrangeiras mais caras para imprimir cartazes.",
                "Divertir as crianças com desenhos que parecem personagens de histórias em quadrinhos.",
                "Substituir o uso de números e porcentagens nas pesquisas de biologia celular."
            ],
            "Cores funcionam como códigos semióticos (vermelho = alerta/calor; azul = frio/hídrico; verde = vegetação/preservação)."
        ),
        # Q40 (B)
        (
            "Identifique a opção que expressa uma atitude metodológica CORRETA ao resumir um texto denso:",
            [
                "Sublinhar o texto inteiro com caneta marca-texto amarela e copiar tudo no caderno.",
                "Fazer uma primeira leitura global, identificar as ideias-força em cada seção, aplicar as macrorregras e redigir o resumo com autoria própria e neutralidade.",
                "Copiar apenas as palavras que estão escritas em negrito e ignorar o restante do parágrafo.",
                "Pedir para um colega contar a história por áudio de celular e anotar três palavras soltas.",
                "Mudar o título do texto e afirmar que o conteúdo foi inventado por cientistas espaciais."
            ],
            "O resumo consistente requer leitura analítica preliminar, hierarquização de tópicos e reescrita autoral isenta."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise os dois resumos de um texto original:\nTexto: 'Astrônomos usaram lentes, espelhos e sensores para registrar o cometa.'\nSíntese 1: 'Astrônomos usaram lentes, espelhos e sensores para ver o cometa.'\nSíntese 2: 'Astrônomos usaram instrumentos astronômicos para registrar o cometa.'\nQual análise é correta?",
            [
                "A Síntese 1 é um resumo melhor porque manteve o nome de todos os aparelhos técnicos da lista.",
                "Ambas as sínteses cometeram erros graves de concordância nominal e pontuação da frase.",
                "A Síntese 2 inventou informações que não constavam no documento original da pesquisa.",
                "A Síntese 1 apenas copiou a lista de hipônimos; a Síntese 2 aplicou com maestria a macrorregra da Generalização ao usar o hiperônimo 'instrumentos astronômicos avançados'.",
                "Nenhuma das duas sínteses tem valor para o estudo de linguagens no ensino fundamental."
            ],
            "Alternativa (D).",
            "Identificar que a Síntese 1 limitou-se à transcrição quase integral dos elementos específicos.",
            "Reconhecer que a Síntese 2 exerceu a autêntica generalização conceitual, condensando a série instrumental sob o termo hiperonímico adequado."
        ),
        # Q42 (E)
        (
            "Considere a analogia em um artigo sobre imunologia:\n'O sistema imunológico opera como uma fortaleza medieval: a pele é a muralha impenetrável; os anticorpos são as sentinelas que patrulham os corredores; e os glóbulos brancos são os cavaleiros que combatem os invasores.'\nPor que essa analogia é pedagogicamente poderosa?",
            [
                "Porque prova que as batalhas medievais aconteciam dentro do corpo de reis e rainhas do passado.",
                "Porque ensina história da Europa antiga em vez de explicar o funcionamento biológico do corpo humano.",
                "Porque obriga os estudantes a usarem espadas de brinquedo durante as aulas práticas de ciências.",
                "Porque demonstra que doenças bacterianas só existiram durante a época dos castelos de pedra.",
                "Porque projeta uma narrativa dinâmica e espacialmente organizada sobre um processo microscópico abstrato, tornando palpável a dinâmica defensiva do organismo."
            ],
            "Alternativa (E).",
            "Analisar a transposição didática: a analogia do castelo e sentinelas ancora o invisível celular na imagética lúdica e estruturada da fortaleza.",
            "Constatar que essa representação mental facilita a retenção mnemônica e o entendimento das funções orgânicas interdependentes."
        ),
        # Q43 (A)
        (
            "Em uma avaliação de infográfico sobre a pegada de carbono, o estudante depara-se com um gráfico de pizza onde uma fatia de 25% foi desenhada ocupando metade (50%) do círculo visual. O que o estudante crítico deve apontar?",
            [
                "A ocorrência de uma manipulação geométrica visual que distorce a leitura matemática dos dados, devendo a fatia de 25% ocupar rigorosamente um quarto do círculo.",
                "A excelência artística do infográfico, pois desenhar círculos exige muita habilidade do ilustrador.",
                "A necessidade de pintar a fatia de cor verde escura para representar florestas nativas preservadas.",
                "O fato de que porcentagens em gráficos de pizza nunca precisam coincidir com ângulos geométricos.",
                "A exigência de que todos os gráficos de pizza sejam comidos durante o intervalo das aulas escolares."
            ],
            "Alternativa (A).",
            "Confrontar a proporção geométrica da fatia com a porcentagem aritmética declarada.",
            "Concluir que desenhar 25% ocupando 50% constitui falha grave de representação ou artifício ardiloso de distorção de impacto visual."
        ),
        # Q44 (B)
        (
            "Observe as três etapas da produção de um resumo científico:\n1. Leitura atenta para captar o sentido global;\n2. Seleção das palavras-chave e sublinhamento das ideias-força centrais com aplicação das macrorregras;\n3. Redação autoral autônoma e checagem de fidelidade ao texto-fonte sem opiniões pessoais.\nQual é a importância da etapa 3?",
            [
                "Permite que o estudante adicione versos de poesia no final para impressionar o professor da turma.",
                "Garante que o resumo não seja uma colcha de retalhos mecânica, assegurando coesão textual, clareza própria e isenção valorativa.",
                "Faz com que o texto original seja permanentemente apagado dos arquivos da biblioteca escolar.",
                "Obriga o aluno a traduzir o resumo para o grego antigo antes de entregar a folha.",
                "Evita que o estudante precise ler o texto original durante as aulas presenciais da semana."
            ],
            "Alternativa (B).",
            "Compreender a redação autoral da síntese como ato de apropriação cognitiva genuína.",
            "Reconhecer que reescrever com as próprias palavras mantendo fidelidade e isenção transforma o resumo em instrumento autônomo de estudo."
        ),
        # Q45 (C)
        (
            "Considere o texto original de uma expedição:\n'O cientista separou os fósseis coletados, colocou cada exemplar em caixas acolchoadas, catalogou as etiquetas com números de série, fechou os recipientes com fita reforçada e despachou a carga para o museu nacional da capital.'\nAplicando a macrorregra da Construção, qual proposição sintetiza com máxima precisão essa cadeia de atos?",
            [
                "O cientista comprou fita adesiva reforçada na papelaria do bairro.",
                "O cientista jogou os fósseis no chão da caverna antes de viajar.",
                "O cientista preparou e enviou os fósseis catalogados para o museu nacional.",
                "O museu nacional da capital abriu as portas às dez horas da manhã.",
                "Os fósseis da caverna eram muito pesados para serem carregados por um homem."
            ],
            "Alternativa (C).",
            "Identificar que 'separar, acolchoar, catalogar, fechar e despachar' compõem o macroprocesso de preparação e envio de acervo.",
            "Constatar que a proposição C absorve todos os microatos em uma declaração executiva concisa e completa."
        ),
        # Q46 (D)
        (
            "Em relação à leitura de um infográfico processual sobre a geração de energia em uma hidrelétrica, qual percurso de leitura o estudante deve seguir para compreender o funcionamento?",
            [
                "Começar pela leitura dos créditos no rodapé e pular direto para as fotos decorativas das árvores.",
                "Ler as palavras de trás para frente para descobrir se há mensagens poéticas secretas no texto.",
                "Olhar apenas para a cor da água do reservatório sem prestar atenção nas turbinas geradoras.",
                "Seguir a numeração e as setas de fluxo: do represamento da água, passando pela descida nos dutos, giro das turbinas e geração até a rede de transmissão.",
                "Fechar os olhos e tentar adivinhar quantos megawatts de energia a usina produz em dias de chuva."
            ],
            "Alternativa (D).",
            "Decodificar a sintaxe visual do infográfico processual: respeitar a trajetória orientada pelas setas mecânicas.",
            "Compreender o encadeamento físico de causa e efeito da transformação de energia potencial em energia elétrica."
        ),
        # Q47 (E)
        (
            "Analise o trecho de divulgação científica sobre a velocidade da luz:\n'A luz viaja a trezentos mil quilômetros por segundo. Para se ter uma ideia dessa rapidez inconcebível, um raio de luz daria sete voltas e meia ao redor de toda a Terra em apenas um piscar de olhos.'\nComo essa didatização opera na mente do leitor?",
            [
                "Obriga o leitor a piscar os olhos sete vezes seguidas para conseguir enxergar a página da revista.",
                "Afirma que os planetas do sistema solar foram fabricados com lanternas de alta potência.",
                "Comprova que a Terra gira ao redor da Lua em menos de vinte e quatro horas de relógio.",
                "Ensina que os cientistas utilizam relógios de areia para medir a velocidade das galáxias.",
                "Converte uma grandeza numérica abstrata e inimaginável em uma imagem temporal concreta e familiar ('dar voltas na Terra no tempo de um piscar de olhos')."
            ],
            "Alternativa (E).",
            "Analisar o poder da metáfora temporal concreta ('piscar de olhos') combinada com a escala geográfica planetária.",
            "Reconhecer que essa transposição didática materializa a velocidade da luz em uma experiência sensorial acessível à imaginação."
        ),
        # Q48 (A)
        (
            "Considere o texto original:\n'O médico infectologista examinou o paciente febril, verificou a frequência cardíaca com o estetoscópio, observou as manchas avermelhadas na pele e concluiu que se tratava de uma reação alérgica temporária.'\nQual resumo demonstra a aplicação combinada de Apagamento e Construção?",
            [
                "O infectologista avaliou o paciente e diagnosticou uma reação alérgica temporária.",
                "O médico usava um jaleco branco muito limpo e um relógio suíço de pulso prateado.",
                "O paciente estava com febre alta e tinha tomado remédios caseiros antes da consulta.",
                "O estetoscópio é um instrumento médico inventado no século dezenove na França.",
                "As manchas da pele eram vermelhas como maçãs colhidas em pomares ensolarados."
            ],
            "Alternativa (A).",
            "Identificar a supressão dos atos instrumentais pontuais (ausculta, exame dérmico) e a fusão na proposição clínica 'avaliou e diagnosticou'.",
            "Constatar a preservação do diagnóstico central e do agente médico com concisão exemplar."
        ),
        # Q49 (B)
        (
            "Em um infográfico cronológico sobre a exploração espacial, uma barra horizontal estende-se de 1957 (lançamento do Sputnik) até 2024 (missões a Marte). Qual é o benefício dessa representação gráfica vetorial?",
            [
                "Obrigar o leitor a comprar lunetas astronômicas em lojas especializadas da cidade.",
                "Visualizar a evolução linear dos marcos tecnológicos ao longo do tempo, percebendo a aceleração dos avanços históricos em um único relance de olho.",
                "Demonstrar que antes de 1957 não existiam cientistas nem engenheiros no planeta Terra.",
                "Fazer com que a página pareça um mapa rodoviário de estradas asfaltadas do interior.",
                "Eliminar o uso de linguagem verbal em matérias publicadas por agências aeroespaciais."
            ],
            "Alternativa (B).",
            "Examinar a função da linha do tempo espacializada na visualização de processos históricos cumulativos.",
            "Reconhecer que o eixo vetorial permite cotejar intervalos temporais e apreender o ritmo evolutivo das conquistas científicas."
        ),
        # Q50 (C)
        (
            "Considere a afirmação: 'O resumo acadêmico deve ser redigido em discurso indireto e na 3ª pessoa, mantendo distância crítica e fidelidade ao autor do texto-fonte'. O que essa diretriz prescreve na prática?",
            [
                "O estudante deve escrever: 'Eu acho que o texto foi mal escrito pelo autor'.",
                "O estudante deve inventar um diálogo teatral fictício entre ele e o cientista.",
                "O estudante deve utilizar fórmulas como: 'O autor analisa...', 'A pesquisa demonstra que...', 'O artigo conclui que...', sem se colocar em 1ª pessoa.",
                "O estudante deve falar apenas na 2ª pessoa do plural utilizando pronomes arcaicos.",
                "O estudante deve omitir todas as conclusões do texto para que os colegas fiquem curiosos."
            ],
            "Alternativa (C).",
            "Aplicar as normas da ABNT e da linguística textual relativas à enunciação em 3ª pessoa nos resumos informativos.",
            "Constatar que verbos de elocução acadêmica em 3ª pessoa sustentam a impessoalidade e a objetividade devidas ao gênero."
        ),
        # Q51 (D)
        (
            "Em relação ao uso de ícones universais em infográficos (como uma torneira pingando para representar água, ou uma árvore cortada para desmatamento), qual é a sua vantagem semiótica?",
            [
                "Fazer com que a página pareça um caderno de caligrafia para crianças pequenas.",
                "Ocultar o significado real para que apenas especialistas compreendam a mensagem.",
                "Substituir o trabalho de impressão por desenhos feitos com lápis de cera colorido.",
                "Atuar como signos visuais de rápida decodificação, acelerando a identificação temática e economizando espaço de texto verbal.",
                "Eliminar a necessidade de colocar títulos e legendas no topo do cartaz."
            ],
            "Alternativa (D).",
            "Analisar a função ideográfica e a economia semiótica dos ícones visuais padronizados.",
            "Reconhecer que a iconografia universal sintetiza conceitos imediatos, otimizando o processamento cognitivo do leitor."
        ),
        # Q52 (E)
        (
            "Considere o texto original de uma pesquisa:\n'A equipe colheu amostras de água em dez pontos diferentes do rio durante a primavera, o verão, o outono e o inverno. Em todas as coletas, constatou-se a presença de microplásticos.'\nAplicando as macrorregras de Generalização e Construção, qual resumo é o ideal?",
            [
                "A equipe viajou de barco pelo rio em dias de primavera ensolarada.",
                "A água do rio era límpida e os pescadores pescavam peixes grandes com anzóis.",
                "O microplástico é um material que foi inventado por químicos no século vinte.",
                "As quatro estações do ano ocorrem em virtude da inclinação do eixo da Terra.",
                "Análises realizadas ao longo de todo o ano em múltiplos pontos do rio confirmaram a contaminação contínua por microplásticos."
            ],
            "Alternativa (E).",
            "Identificar a generalização temporal ('as quatro estações' $\rightarrow$ 'ao longo de todo o ano') e espacial ('dez pontos' $\rightarrow$ 'múltiplos pontos').",
            "Fundir os dados na conclusão macro da contaminação persistente por microplásticos com fidelidade absoluta."
        ),
        # Q53 (A)
        (
            "Ao planejar um infográfico científico, por que a equipe deve deixar espaços vazios de respiro visual na diagramação?",
            [
                "Para evitar a poluição visual e a sobrecarga cognitiva do leitor, garantindo que o olhar respire e encontre a hierarquia lógica dos dados.",
                "Para fazer a empresa de jornal gastar menos tinta colorida na impressão do papel.",
                "Para deixar espaço livre para que os estudantes desenhem caricaturas durante a aula.",
                "Para obrigar os leitores a utilizarem réguas para medir o tamanho dos espaços em branco.",
                "Para demonstrar que os pesquisadores não tinham dados suficientes para preencher a folha."
            ],
            "Alternativa (A).",
            "Compreender os princípios de design da informação e ergonomia visual na infografia contemporânea.",
            "Constatar que espaços de respiro visual são elementos funcionais que delimitam módulos e hierarquizam a leitura."
        ),
        # Q54 (B)
        (
            "Considere o texto: 'O telescópio James Webb captou imagens de galáxias formadas há treze bilhões de anos. Essa proeza permite aos astrofísicos olhar para o passado remoto do cosmos, como se utilizassem uma máquina do tempo cósmica'. Que recurso de divulgação se destaca?",
            [
                "Uma frase nominal sem nenhum verbo conjugado no modo indicativo.",
                "A metáfora da 'máquina do tempo cósmica', que traduz de modo poético e intuitivo a física da propagação da luz no espaço astronômico.",
                "Um erro grave de história que confunde galáxias antigas com civilizações terrestres.",
                "Um ataque pessoal aos astrônomos do passado que utilizavam telescópios menores.",
                "Uma fórmula matemática que calcula a velocidade do espelho de berílio do observatório."
            ],
            "Alternativa (B).",
            "Analisar a metáfora da 'máquina do tempo cósmica' à luz do tempo de viagem da luz no vácuo.",
            "Reconhecer a elegância pedagógica do recurso ao conectar a física relativística à imaginação especulativa do leitor."
        ),
        # Q55 (C)
        (
            "Em relação ao uso de gráficos comparativos de linhas (evolução temporal), qual é a sua principal utilidade na divulgação de dados de saúde pública?",
            [
                "Calcular quantas enfermeiras trabalham em hospitais durante os fins de semana.",
                "Ensinar os pacientes a desenharem linhas retas em cadernos escolares pautados.",
                "Evidenciar tendências de alta, queda ou estabilidade de casos de uma doença ao longo dos meses com clareza visual contínua.",
                "Fazer com que o gráfico pareça a cordilheira dos Andes em dias de tempestade.",
                "Substituir o trabalho de vacinação realizado pelas equipes de atendimento básico."
            ],
            "Alternativa (C).",
            "Avaliar a gramática visual dos gráficos de linhas contínuas em séries temporais epidemiológicas.",
            "Constatar que a declividade da curva sinaliza instantaneamente a dinâmica de aceleração, pico ou declínio dos contágios."
        ),
        # Q56 (D)
        (
            "Considere a afirmação: 'Um resumo não pode conter citações longas nem paráfrases literais copiadas do texto original'. O que justifica essa exigência metodológica?",
            [
                "O fato de as aspas duplas serem proibidas em qualquer texto escrito em língua portuguesa.",
                "A exigência de que os resumos sejam escritos exclusivamente com letras maiúsculas.",
                "A proibição legal de citar nomes de autores que já faleceram há mais de cem anos.",
                "A necessidade de que o resumo demonstre a capacidade de síntese autoral e processamento cognitivo próprio do estudante, e não mera colagem mecânica.",
                "O receio de que o computador desligue a tela quando encontrar citações diretas longas."
            ],
            "Alternativa (D).",
            "Compreender o resumo como exercício de metacognição e apropriação conceitual reflexiva.",
            "Reconhecer que recorrer a citações extensas mascara a falta de síntese autoral, subvertendo a função formativa do gênero."
        ),
        # Q57 (E)
        (
            "Analise a relação entre o texto verbal e o corte anatômico em um infográfico sobre o coração humano. Por que o texto isolado seria insuficiente para a plena aprendizagem?",
            [
                "Porque os estudantes esquecem como se lê palavras quando entram em laboratórios de biologia.",
                "Porque o coração é um órgão tão simples que não precisa de nenhuma explicação médica.",
                "Porque as palavras em português não possuem letras suficientes para descrever válvulas cardíacas.",
                "Porque os médicos proíbem a leitura de textos que tratam de anatomia fora das faculdades.",
                "Porque a visualização espacial das câmaras cardíacas (átrios e ventrículos) e o fluxo das artérias exigem a ancoragem visual que palavras sozinhas não conseguem traduzir com a mesma precisão."
            ],
            "Alternativa (E).",
            "Avaliar a insuficiência descritiva da linguagem verbal pura diante de geometrias anatômicas tridimensionais complexas.",
            "Concluir que o corte anatômico fornece o mapa espacial indispensável para compreender a dinâmica biomecânica do bombeamento."
        ),
        # Q58 (A)
        (
            "Observe o trecho de um resumo sobre a fotossíntese: 'O texto explica que a fotossíntese é o processo pelo qual os vegetais convertem energia luminosa em energia química, produzindo glicose e oxigênio a partir de água e gás carbônico'. Que virtude acadêmica esse resumo demonstra?",
            [
                "Capacidade de síntese precisa, concisão estrutural, fidelidade ao núcleo científico e uso adequado da enunciação em 3ª pessoa.",
                "Uso de gírias modernas da internet que tornam a biologia mais engraçada para os jovens.",
                "Inclusão de opiniões pessoais criticando o fato de as plantas precisarem de luz solar.",
                "Presença de rimas ricas que transformam a reação bioquímica em uma canção de ninar.",
                "Ausência total de termos científicos para evitar que o leitor precise pensar no assunto."
            ],
            "Alternativa (A).",
            "Identificar a concisão exemplar, a precisão terminológica e a ausência de digressões no resumo da fotossíntese.",
            "Reconhecer o padrão-ouro de fidelidade e clareza informativa exigido nas práticas de estudo e pesquisa escolar."
        ),
        # Q59 (B)
        (
            "Em uma pesquisa científica escolar, por que a triangulação entre um artigo de divulgação científica, um infográfico institucional e uma tabela de dados é altamente recomendável?",
            [
                "Para fazer o trabalho escolar pesar mais de dois quilos e ganhar nota máxima por tamanho.",
                "Porque diferentes linguagens e fontes complementam-se, permitindo checar a consistência dos dados e construir uma compreensão multidimensional sólida do objeto de estudo.",
                "Para demonstrar que o aluno sabe usar impressoras coloridas em cartolinas de papelão.",
                "Porque a lei brasileira de diretrizes e bases proíbe o uso de uma única folha de caderno.",
                "Para evitar que o professor descubra qual era o tema inicial da pesquisa do estudante."
            ],
            "Alternativa (B).",
            "Compreender a complementaridade semiótica e metodológica da triangulação de formatos na pesquisa acadêmica.",
            "Constatar que confrontar o texto verbal, a infografia e os dados brutos consolida o letramento científico pleno e afasta distorções."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão o impacto formativo do domínio da divulgação científica, do resumo e da infografia para o aluno de 6º ano?",
            [
                "Serve apenas para aprender a copiar textos com caneta esferográfica azul e recortar figuras de revistas.",
                "Prepara o estudante exclusivamente para prestar exames de admissão em academias militares de aviação.",
                "Desenvolve a autonomia investigativa, a capacidade de síntese autoral e o letramento científico-visual, capacitando o jovem a estudar com rigor e atuar criticamente na sociedade do conhecimento.",
                "Substitui a necessidade de estudar os conteúdos de história, geografia e ciências no ensino fundamental.",
                "Garante que todos os estudantes devam seguir a carreira de ilustradores profissionais de livros didáticos."
            ],
            "Alternativa (C).",
            "Sintetizar as competências da BNCC relativas ao campo das práticas de estudo e pesquisa, letramento informacional e multiletramentos.",
            "Reconhecer que dominar a síntese autônoma e a leitura crítica da infografia emancipa o estudante para a aprendizagem contínua e a cidadania científica."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF67LP20 | dificuldade: {dif} | objeto: estudo-pesquisa-resumo-infografico -->\n"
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
- KINTSCH, Walter; VAN DIJK, Teun A. **Toward a Model of Text Comprehension and Production**. Psychological Review, v. 85, n. 5, p. 363-394, 1978.
- MOTTA-ROTH, Désirée; HENDGES, Graciela Rabuske. **Produção Textual na Universidade**. São Paulo: Parábola Editorial, 2010.
- ROJO, Roxane; BARBOSA, Jacqueline Peixoto. **Hipermodernidade, Multiletramentos e Gêneros Discursivos**. São Paulo: Parábola Editorial, 2015.
- ZAMBONI, Lilian. **Cientistas, Jornalistas e a Divulgação Científica**. Campinas: Autores Associados, 2001.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

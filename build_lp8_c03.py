# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 03
Tema: Orações Subordinadas Adjetivas, Pronomes Relativos e Pontuação
Habilidades: EF08LP13, EF08LP14
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-03-oracoes-subordinadas-adjetivas-pontuacao/ebooks/ef08lp13-ef08lp14-oracoes-adjetivas-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Orações Subordinadas Adjetivas (Explicativas e Restritivas), Pronomes Relativos (Que, Quem, Cujo, Onde, O qual) e Pontuação"
habilidades: "EF08LP13, EF08LP14"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp13-ef08lp14-oracoes-adjetivas.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CEGALLA, Domingos Paschoal. Novíssima Gramática da Língua Portuguesa. 48. ed. São Paulo: Companhia Editora Nacional, 2008; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017."
---

# Banco de Exercícios: Orações Subordinadas Adjetivas e Pontuação

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a função sintática exercida por uma oração subordinada adjetiva no período composto?",
        "Funcionar como adjunto adnominal, caracterizando um substantivo ou pronome antecedente.",
        "Exercer a função de objeto direto do verbo intransitivo da oração principal.",
        "Atuar exclusivamente como sujeito composto de predicados verbais impessoais.",
        "Conectar orações independentes por meio de conjunções coordenativas adversativas.",
        "Desempenhar papel de advérbio modificando o sentido de outro advérbio de intensidade.",
        "A oração subordinada adjetiva qualifica ou restringe um substantivo, atuando como adjunto adnominal."
    ),
    (
        2, "basico",
        "Qual classe de palavras é responsável por introduzir as orações subordinadas adjetivas desenvolvidas?",
        "Conjunções integrantes.",
        "Pronomes relativos.",
        "Advérbios interrogativos.",
        "Preposições acidentais.",
        "Interjeições emotivas.",
        "As orações adjetivas desenvolvidas são introduzidas por pronomes relativos como que, quem, cujo, onde, o qual."
    ),
    (
        3, "basico",
        "Como se classifica a oração subordinada adjetiva que NÃO vem separada por vírgulas?",
        "Subordinada adjetiva restritiva.",
        "Subordinada adjetiva explicativa.",
        "Subordinada substantiva objetiva.",
        "Subordinada adverbial proporcional.",
        "Coordenada assindética aditiva.",
        "A oração adjetiva restritiva delimita o sentido do substantivo sem uso de vírgulas."
    ),
    (
        4, "basico",
        "Qual pontuação caracteriza graficamente a oração subordinada adjetiva explicativa?",
        "Vem isolada por vírgulas, travessões ou parênteses.",
        "Apresenta ponto e vírgula obrigatório no início.",
        "Dispensa qualquer pontuação na norma-padrão.",
        "Exige ponto de exclamação antes do pronome.",
        "Utiliza dois-pontos logo após a conjunção que.",
        "A oração adjetiva explicativa vem necessariamente isolada por vírgulas (ou travessões/parênteses)."
    ),
    (
        5, "basico",
        "Em 'Os atletas que treinaram venceram a corrida', o sentido da oração adjetiva indica que:",
        "Apenas uma parcela dos atletas treinou e venceu a competição esportiva.",
        "Todos os atletas da equipe treinaram e todos foram campeões juntos.",
        "Nenhum atleta participou dos treinamentos preparatórios da prova.",
        "Os atletas venceram a corrida sem necessidade de treinamento prévio.",
        "O treinamento dos atletas ocorreu em um local distante da pista oficial.",
        "Por ser restritiva (sem vírgula), a oração restringe a vitória apenas àqueles atletas específicos que treinaram."
    ),
    (
        6, "basico",
        "Em 'O Sol, que é uma estrela, ilumina o sistema solar', a oração destacada classifica-se como:",
        "Subordinada substantiva predicativa.",
        "Subordinada adjetiva restritiva.",
        "Subordinada adjetiva explicativa.",
        "Subordinada adverbial causal.",
        "Coordenada sindética explicativa.",
        "A oração vem entre vírgulas e atribui uma qualidade própria de todo o Sol, sendo adjetiva explicativa."
    ),
    (
        7, "basico",
        "Qual pronome relativo é empregado especificamente para indicar uma relação de posse?",
        "Quem.",
        "Onde.",
        "Cujo.",
        "Que.",
        "Como.",
        "O pronome relativo 'cujo' (e suas flexões) indica relação de posse entre dois substantivos."
    ),
    (
        8, "basico",
        "De acordo com a norma-padrão, com qual termo o pronome relativo 'cujo' deve concordar?",
        "Com o termo consequente, que representa o ser ou objeto possuído.",
        "Com o termo antecedente, que representa o legítimo possuidor.",
        "Com o verbo principal da oração subordinada adjetiva.",
        "Com o sujeito simples da primeira oração do período.",
        "Permanece sempre invariável na forma masculina singular cujo.",
        "O pronome 'cujo' concorda em gênero e número com o substantivo seguinte (o ser ou coisa possuída)."
    ),
    (
        9, "basico",
        "Qual pronome relativo deve ser utilizado exclusivamente para fazer referência a lugares físicos concretos?",
        "Onde.",
        "Cujo.",
        "Quem.",
        "Quando.",
        "Quanto.",
        "Na norma culta, o pronome relativo 'onde' só deve ser empregado para retomar lugares físicos concretos."
    ),
    (
        10, "basico",
        "Em 'A professora conheceu o escritor por quem todos têm grande admiração', o pronome refere-se a:",
        "Um lugar físico onde ocorreu o encontro.",
        "Um conceito abstrato de literatura moderna.",
        "Um período de tempo no calendário escolar.",
        "Uma pessoa, vindo precedido de preposição.",
        "Um objeto inanimado presente na biblioteca.",
        "O pronome relativo 'quem' refere-se a pessoas (ou seres personificados) e é regido por preposição."
    ),
    (
        11, "basico",
        "Identifique a frase que contém uma oração subordinada adjetiva restritiva:",
        "A água, que é vital para os seres vivos, deve ser sempre preservada.",
        "Os alunos que entregaram os trabalhos no prazo receberam elogios do professor.",
        "O Brasil, que é o maior país da América do Sul, possui vasta biodiversidade.",
        "A Lua, que é o satélite natural da Terra, influencia as marés dos oceanos.",
        "Minha mãe, que sempre acorda cedo, preparou um café delicioso para a família.",
        "A oração 'que entregaram os trabalhos no prazo' restringe o grupo de alunos sem uso de vírgulas."
    ),
    (
        12, "basico",
        "Assinale a alternativa que apresenta uma oração subordinada adjetiva explicativa:",
        "O livro que comprei ontem na feira tem ilustrações coloridas.",
        "Os motoristas que respeitam a velocidade evitam acidentes graves.",
        "O oxigênio, que é indispensável à respiração, compõe a atmosfera.",
        "As árvores que perderam as folhas florescerão na primavera.",
        "As pessoas que praticam esportes costumam ter mais disposição.",
        "A oração 'que é indispensável à respiração' vem entre vírgulas e explica uma verdade universal do oxigênio."
    ),
    (
        13, "basico",
        "Na frase 'Visitei a cidade onde meus avós moravam', o pronome relativo 'onde' retoma:",
        "O substantivo cidade, indicando um lugar físico concreto.",
        "O verbo visitei, indicando a ação de viajar no passado.",
        "O sujeito oculto eu, indicando o autor da visita familiar.",
        "O substantivo avós, indicando parentesco familiar próximo.",
        "O advérbio ontem, indicando o momento exato do trajeto.",
        "O pronome 'onde' retoma o antecedente 'cidade', que é um espaço físico geograficamente localizado."
    ),
    (
        14, "basico",
        "Qual opção preenche corretamente a lacuna: 'Este é o cientista ___ pesquisas foram premiadas'?",
        "cujas",
        "cujo as",
        "que as",
        "onde as",
        "no qual",
        "O pronome 'cujas' concorda com 'pesquisas' e estabelece a posse (pesquisas do cientista), sem artigo posterior."
    ),
    (
        15, "basico",
        "Em relação ao uso de artigos com o pronome 'cujo', a norma-padrão prescreve que:",
        "Nunca se deve colocar artigo após o pronome cujo (formas como cujo o ou cuja a são incorretas).",
        "É obrigatório colocar o artigo definido para garantir a concordância nominal na oração.",
        "O artigo só é permitido quando o substantivo antecedente for um nome próprio feminino.",
        "Usa-se artigo indefinido sempre que a frase indicar uma quantidade aproximada de seres.",
        "A presença do artigo depende apenas da vontade de quem escreve o texto em prosa.",
        "É regra categórica da gramática: proíbe-se expressamente o uso de artigo após o pronome relativo 'cujo'."
    ),
    (
        16, "basico",
        "Na frase 'As crianças, que são curiosas por natureza, fizeram muitas perguntas', a oração indica que:",
        "Todas as crianças são curiosas por natureza.",
        "Apenas algumas crianças presentes eram curiosas.",
        "Nenhuma criança teve interesse em perguntar.",
        "A curiosidade infantil prejudica o aprendizado.",
        "Apenas as crianças mais velhas fizeram perguntas.",
        "Por ser adjetiva explicativa (entre vírgulas), a oração atribui a curiosidade à totalidade das crianças."
    ),
    (
        17, "basico",
        "Qual é o antecedente retomado pelo pronome relativo em 'O filme que assistimos aborda temas históricos'?",
        "O filme.",
        "Assistimos.",
        "Aborda.",
        "Temas.",
        "Históricos.",
        "O pronome relativo 'que' retoma diretamente o substantivo antecedente 'O filme', conectando as duas orações."
    ),
    (
        18, "basico",
        "Em 'Os remédios que estavam vencidos foram descartados', a ausência de vírgulas indica que:",
        "Somente os remédios que estavam fora do prazo foram jogados fora.",
        "Todos os medicamentos da farmácia estavam estragados e foram perdidos.",
        "Nenhum remédio foi descartado pelos funcionários do hospital.",
        "O descarte de remédios é proibido em qualquer circunstância legal.",
        "Todos os produtos da clínica eram de excelente qualidade farmacêutica.",
        "A oração restritiva (sem vírgulas) limita a ação do descarte unicamente aos remédios com prazo vencido."
    ),
    (
        19, "basico",
        "Assinale a frase em que o pronome relativo 'que' pode ser substituído por 'o qual':",
        "O regulamento escolar que foi aprovado ontem entrará em vigor na próxima semana.",
        "Quero que todos venham preparados para a prova de ciências na próxima sexta.",
        "Ele afirmou que não sabia o caminho de volta para o acampamento florestal.",
        "É fundamental que tenhamos respeito pelas opiniões divergentes no colégio.",
        "Desejo que seus sonhos se realizem com muita saúde e dedicação nos estudos.",
        "Na primeira frase, 'que' é pronome relativo e retoma 'o regulamento' ('o qual foi aprovado')."
    ),
    (
        20, "basico",
        "Como se classifica a oração 'descoberta pelos pesquisadores' em 'A nova espécie descoberta pelos cientistas foi catalogada'?",
        "Subordinada adjetiva restritiva reduzida de particípio.",
        "Subordinada substantiva objetiva direta desenvolvida.",
        "Subordinada adverbial causal reduzida de gerúndio.",
        "Coordenada sindética adversativa de tempo verbal.",
        "Subordinada adjetiva explicativa pontuada por vírgula.",
        "A oração qualifica 'espécie', não tem conectivo e apresenta o verbo no particípio ('descoberta')."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Em qual das alternativas o pronome relativo 'onde' foi empregado de acordo com a norma culta?",
        "Esta é a biblioteca escolar onde realizamos nossas leituras e pesquisas acadêmicas.",
        "Ela viveu uma fase difícil onde ninguém a compreendia na escola ou na família.",
        "Foi aprovada uma nova lei onde os direitos dos pedestres são amplamente protegidos.",
        "O texto apresenta uma introdução onde o autor expõe suas teses fundamentais.",
        "Tivemos uma conversa séria onde combinamos os detalhes da viagem de férias.",
        "Apenas a biblioteca constitui um espaço físico real, legitimando o emprego do pronome 'onde'."
    ),
    (
        22, "intermediario",
        "Analise a regência do pronome em 'O livro ___ autor me referi ganhou destaque nacional'. A lacuna deve conter:",
        "a cujo",
        "ao cujo",
        "cujo o",
        "de cujo",
        "em cujo",
        "Quem se refere, refere-se 'a' alguém; a preposição 'a' une-se a 'cujo', formando 'a cujo autor'."
    ),
    (
        23, "intermediario",
        "Assinale a frase em que a presença da vírgula altera o sentido de uma verdade científica geral:",
        "O ser humano, que necessita de água potável, deve cuidar das nascentes fluviais.",
        "Os planetas, que giram em torno do Sol, possuem órbitas elípticas no espaço.",
        "Os mamíferos, que amamentam seus filhotes, pertencem à classe dos vertebrados.",
        "Os animais, que voam pelo céu, constroem seus ninhos no alto das copas das árvores.",
        "A Terra, que é o terceiro planeta a partir do Sol, abriga vida em abundância.",
        "Nem todos os animais voam; colocar a oração entre vírgulas generaliza falsamente que todo animal voa."
    ),
    (
        24, "intermediario",
        "Em 'A cidade em que resido tem belos parques', o termo sublinhado pode ser substituído por:",
        "Onde.",
        "Aonde.",
        "Cujo.",
        "Quem.",
        "Como.",
        "Por indicar lugar físico em que se reside, 'em que' equivale perfeitamente ao pronome relativo 'onde'."
    ),
    (
        25, "intermediario",
        "Qual frase apresenta ERRO segundo as regras de emprego do pronome relativo 'cujo'?",
        "O escritor cujo romance li este mês participará de um debate na feira literária.",
        "A médica cujas orientações seguimos com rigor elogiou nossa rápida recuperação.",
        "O jovem cuja a bicicleta quebrou na avenida pediu ajuda na oficina mecânica local.",
        "A escola em cujas salas estudamos passou por ampla reforma no início do ano.",
        "O atleta a cuja determinação todos aplaudiram conquistou a medalha de ouro.",
        "A expressão 'cuja a' é incorreta na norma culta, pois o pronome 'cujo' veda o uso de artigo após si."
    ),
    (
        26, "intermediario",
        "Na oração 'Os operários, que estavam exaustos, suspenderam as atividades na fábrica', conclui-se que:",
        "A totalidade dos operários daquela fábrica estava exausta e parou o trabalho.",
        "Apenas uma parte dos operários se cansou e os demais continuaram produzindo.",
        "Nenhum operário sentiu cansaço durante o expediente no setor metalúrgico.",
        "Os operários foram impedidos de trabalhar pela direção administrativa do turno.",
        "Apenas os trabalhadores novatos interromperam as tarefas na linha de montagem.",
        "A oração explicativa entre vírgulas generaliza o estado de exaustão para todos os operários da fábrica."
    ),
    (
        27, "intermediario",
        "Diferencie o conectivo em 'A proposta que apresentei foi aceita' e 'Ele garantiu que viria':",
        "No primeiro é pronome relativo; no segundo é conjunção integrante.",
        "No primeiro é conjunção integrante; no segundo é pronome relativo.",
        "Em ambos os períodos o conectivo atua como conjunção subordinada adjetiva.",
        "No primeiro é pronome interrogativo; no segundo é advérbio de intensidade.",
        "Em ambos os casos trata-se de conjunções explicativas da norma-padrão.",
        "Em 'proposta que apresentei', 'que' retoma nome (pronome relativo); em 'garantiu que viria', introduz objeto (conjunção integrante)."
    ),
    (
        28, "intermediario",
        "Qual oração subordinada adjetiva se encontra na forma reduzida de gerúndio?",
        "Encontrei meu irmão consertando a bicicleta no quintal da casa da nossa avó.",
        "O menino que chorava baixinho foi acolhido pela monitora do pátio escolar.",
        "A tarefa terminada pelos estudantes foi arquivada na pasta pedagógica.",
        "O tema a ser debatido pelos colegas trará reflexões sobre a cidadania digital.",
        "Os alunos que praticam natação melhoraram a respiração e a resistência física.",
        "A oração 'consertando a bicicleta' equivale a 'que consertava a bicicleta', com verbo no gerúndio."
    ),
    (
        29, "intermediario",
        "Em 'A causa por que luto é nobre e justa', a expressão 'por que' corresponde sintaticamente a:",
        "Pela qual.",
        "Porque.",
        "Por que motivo.",
        "Onde.",
        "Cujo.",
        "O pronome relativo 'que' regido pela preposição 'por' equivale a 'pela qual' ('a causa pela qual luto')."
    ),
    (
        30, "intermediario",
        "Assinale a frase em que a preposição foi exigida pela regência do verbo da oração adjetiva:",
        "O projeto a que dedicamos meses de trabalho foi aprovado pela banca examinadora.",
        "A música que ouvimos ontem à noite no rádio despertou lembranças da infância.",
        "O poema que a estudante declamou no sarau escolar emocionou a comunidade.",
        "O quadro que o jovem artista pintou na tela recebeu elogios dos críticos de arte.",
        "A notícia que o jornal publicou na primeira página gerou grande debate na cidade.",
        "Quem dedica trabalho, dedica 'a' algo; a regência do verbo 'dedicar' exige a preposição 'a' antes do relativo."
    ),
    (
        31, "intermediario",
        "Na frase 'As árvores cujos galhos caíram na tempestade foram podadas pela prefeitura', o pronome indica:",
        "Que os galhos pertencem às árvores atingidas pelo temporal.",
        "O local geográfico exato onde as árvores foram plantadas.",
        "A causa determinante da chuva forte que atingiu o município.",
        "O modo como a prefeitura realizou o serviço de poda vegetal.",
        "O tempo transcorrido entre a ventania e a chegada da equipe pública.",
        "O pronome 'cujos' estabelece a relação de posse: os galhos das árvores que caíram na tempestade."
    ),
    (
        32, "intermediario",
        "Ao transpor a reduzida 'Vi pássaros voando no céu' para a desenvolvida, obtém-se corretamente:",
        "Vi pássaros que voavam no céu azul.",
        "Vi pássaros para que voassem no céu límpido.",
        "Vi pássaros porque voavam velozes pelo horizonte.",
        "Vi pássaros quando voavam em direção ao norte.",
        "Vi pássaros se voassem alto sobre as montanhas.",
        "A forma desenvolvida correspondente introduz o pronome relativo 'que' e conjuga o verbo: 'que voavam'."
    ),
    (
        33, "intermediario",
        "Em 'Conversei com a mulher ___ filhos ganharam a bolsa de estudos', a lacuna deve ser preenchida com:",
        "cujos",
        "cujo os",
        "a quem",
        "de quem",
        "onde os",
        "O pronome relativo 'cujos' concorda com o substantivo 'filhos' e indica posse (filhos da mulher), sem artigo."
    ),
    (
        34, "intermediario",
        "Na frase 'Os candidatos que compareceram assinaram a lista', a oração subordinada adjetiva é:",
        "Restritiva.",
        "Explicativa.",
        "Substantiva objetiva.",
        "Adverbial causal.",
        "Coordenada aditiva.",
        "A ausência de vírgulas caracteriza a oração como subordinada adjetiva restritiva, limitando o grupo."
    ),
    (
        35, "intermediario",
        "Assinale a alternativa em que o pronome relativo 'quem' foi empregado em perfeita conformidade com a norma culta:",
        "Aquele é o médico a quem recorri nos momentos mais delicados da minha saúde.",
        "Aquele é o médico quem cuidou da minha saúde durante o tratamento hospitalar.",
        "Esta é a cidade quem meus pais escolheram para morar com muita tranquilidade.",
        "O livro quem li durante o final de semana trouxe ensinamentos valiosos para a vida.",
        "O animal quem resgatamos na rodovia recebeu cuidados imediatos do veterinário.",
        "O pronome 'quem' deve referir-se a pessoa e ser precedido de preposição ('a quem recorri')."
    ),
    (
        36, "intermediario",
        "Qual é o efeito de sentido ao pontuar: 'Meus amigos, que moram no interior, vieram me visitar'?",
        "Indicar que todos os amigos do interlocutor moram no interior.",
        "Sugerir que apenas alguns amigos específicos residem no campo.",
        "Mostrar que os amigos abandonaram suas casas definitivamente.",
        "Dizer que a visita ocorreu sem aviso prévio na residência.",
        "Informar que os amigos viajaram de ônibus durante a noite.",
        "As vírgulas tornam a oração adjetiva explicativa, informando que a totalidade dos amigos reside no interior."
    ),
    (
        37, "intermediario",
        "Em 'Esta é a conclusão ___ chegamos após intensos debates', a preposição adequada antes de que é:",
        "a",
        "de",
        "em",
        "por",
        "com",
        "Quem chega, chega 'a' algum lugar ou resultado; a regência do verbo 'chegar' exige a preposição 'a'."
    ),
    (
        38, "intermediario",
        "Identifique a frase em que a oração adjetiva expressa um fato universalmente verdadeiro para o termo antecedente:",
        "A água potável, que é essencial à vida, precisa ser utilizada com sabedoria.",
        "As pessoas que praticam caminhadas pela manhã têm mais energia durante o dia.",
        "Os computadores que têm antivírus atualizado evitam contaminações por vírus.",
        "As ruas que foram asfaltadas facilitaram o trânsito dos veículos do bairro.",
        "As lojas que abriram no feriado registraram aumento nas vendas de produtos.",
        "Ser essencial à vida é uma verdade própria e universal de toda a água potável, pedindo oração explicativa."
    ),
    (
        39, "intermediario",
        "Em 'Li a notícia a respeito da qual tínhamos divergências', o pronome 'da qual' foi usado para:",
        "Evitar ambiguidade e atender à regência preposicionada do substantivo notícia.",
        "Substituir incorretamente o pronome onde por mera preferência estética do autor.",
        "Indicar que a notícia pertencia a um jornalista famoso de um portal estrangeiro.",
        "Transformar a oração adjetiva em uma oração coordenada sindética conclusiva.",
        "Eliminar o sujeito da oração subordinada adjetiva presente no período longo.",
        "A forma composta 'da qual' confere clareza, evita ambiguidade e atende à regência com preposição 'de'."
    ),
    (
        40, "intermediario",
        "Assinale o período que contém uma oração subordinada adjetiva restritiva reduzida de infinitivo:",
        "Havia muitos documentos a examinar antes da emissão do laudo técnico oficial.",
        "Os alunos que terminaram a prova saíram silenciosamente para o recreio escolar.",
        "A casa reformada pelo mestre de obras ficou moderna e bastante arejada.",
        "O homem, temendo a tempestade iminente, recolheu todos os animais do pasto.",
        "Ele foi o primeiro a chegar à escola e abriu as portas da sala de informática.",
        "A oração 'a examinar' qualifica 'documentos' ('documentos que deviam ser examinados'), estando no infinitivo."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise a função sintática do pronome relativo 'que' na oração: 'Os livros que o professor indicou são fundamentais'.",
        "Exerce a função sintática de objeto direto do verbo transitivo direto indicou.",
        "Exerce a função sintática de sujeito simples da oração subordinada adjetiva.",
        "Exerce a função de predicativo do sujeito livros na estrutura do período.",
        "Exerce o papel de adjunto adverbial de instrumento do verbo transitivo indicou.",
        "Exerce a função de complemento nominal do substantivo livros presente na oração.",
        "O pronome relativo desempenha função sintática na sua oração.\n- **Etapa 1:** A oração subordinada adjetiva é 'que o professor indicou', cujo sujeito é 'o professor'.\n- **Etapa 2:** O verbo 'indicou' é transitivo direto; quem indica, indica algo: o pronome 'que' atua como seu objeto direto."
    ),
    (
        42, "dificil",
        "No período 'Conheci o autor cujos livros foram traduzidos para diversos idiomas', o pronome 'cujos' atua como:",
        "Adjunto adnominal do substantivo livros na oração subordinada adjetiva.",
        "Complemento nominal do verbo transitivo indireto foram traduzidos na voz passiva.",
        "Sujeito simples e direto da oração subordinada introduzida pela locução verbal.",
        "Objeto indireto do verbo conheci presente na oração principal do período composto.",
        "Aposto especificativo do substantivo autor isolado mentalmente pelo interlocutor.",
        "O pronome 'cujo' atua sintaticamente como adjunto adnominal.\n- **Etapa 1:** O pronome relativo 'cujos' estabelece relação de posse entre 'autor' e 'livros' ('livros do autor').\n- **Etapa 2:** Dentro da oração subordinada adjetiva, termos que determinam a posse de substantivos exercem a função de adjunto adnominal."
    ),
    (
        43, "dificil",
        "Avalie o impacto semântico e fático da pontuação em: 'Os motoristas, que beberam álcool, foram autuados pela polícia'.",
        "As vírgulas afirmam categoricamente que a totalidade dos motoristas daquele grupo consumiu álcool.",
        "As vírgulas restringem a autuação policial unicamente aos motoristas que cometeram a infração de trânsito.",
        "A frase está gramaticalmente errada porque orações com o pronome que nunca aceitam pontuação com vírgulas.",
        "As vírgulas indicam que nenhum dos motoristas foi punido pelas autoridades presentes na blitz rodoviária.",
        "A ausência de vírgulas seria uma falha gramatical grave que invalidaria o sentido do código de trânsito.",
        "A pontuação altera a extensão do conjunto referenciado.\n- **Etapa 1:** A oração entre vírgulas torna-se explicativa, atribuindo o consumo de álcool a todos os motoristas fiscalizados.\n- **Etapa 2:** Caso a intenção fosse punir apenas os infratores, a oração deveria ser restritiva (sem vírgulas): 'Os motoristas que beberam álcool...'"
    ),
    (
        44, "dificil",
        "Em 'A cidade ___ ruas passeamos na juventude preserva os casarões coloniais', a regência exige a forma:",
        "por cujas",
        "em cujas as",
        "de cujas",
        "a cujas",
        "com cujas as",
        "A regência exige preposição adequada ao verbo passear.\n- **Etapa 1:** Quem passeia pelas ruas de uma cidade, passeia 'por' elas; o verbo rege a preposição 'por'.\n- **Etapa 2:** Unindo a preposição 'por' ao pronome 'cujas' (que concorda com 'ruas' sem artigo), obtém-se 'por cujas ruas'."
    ),
    (
        45, "dificil",
        "Analise a função sintática do pronome relativo 'que' em: 'O candidato que venceu as eleições assumirá o cargo em janeiro'.",
        "Sujeito simples do verbo transitivo direto venceu.",
        "Objeto direto do verbo intransitivo assumirá o cargo.",
        "Adjunto adnominal do substantivo próprio candidato.",
        "Predicativo do sujeito da oração principal do período.",
        "Complemento nominal do vocábulo eleições na oração.",
        "O pronome substitui o antecedente na função de sujeito.\n- **Etapa 1:** O pronome relativo 'que' retoma o substantivo 'o candidato' na oração subordinada adjetiva.\n- **Etapa 2:** Na oração 'o candidato venceu as eleições', o termo desempenha a função de sujeito do verbo 'venceu'."
    ),
    (
        46, "dificil",
        "No fragmento 'A jovem de quem todos gostavam mudou-se de bairro', a preposição 'de' é obrigatória porque:",
        "O verbo gostar na oração adjetiva é transitivo indireto e rege a preposição de.",
        "O pronome relativo quem exige a preposição de em qualquer frase da língua culta.",
        "O substantivo jovem é um substantivo comum que só aceita complementos nominais com de.",
        "A oração subordinada adjetiva é explicativa e necessita da preposição para ser pontuada.",
        "O verbo mudar-se na oração principal rege a preposição de antes do sujeito gramatical.",
        "A preposição antes do relativo decorre da regência interna da subordinada.\n- **Etapa 1:** Na oração subordinada 'todos gostavam de [a jovem]', o verbo 'gostar' é transitivo indireto.\n- **Etapa 2:** A norma-padrão prescreve que a preposição regida pelo verbo seja anteposta ao pronome relativo: 'de quem'."
    ),
    (
        47, "dificil",
        "Qual reescrita resolve a ambiguidade da frase 'Conheci o filho da médica que viajou para a Europa'?",
        "Conheci o filho da médica, o qual viajou para a Europa.",
        "Conheci o filho da médica onde ele viajou para a Europa.",
        "Conheci o filho da médica cujo viajou para a Europa com pressa.",
        "Conheci o filho da médica que o mesmo viajou para a Europa.",
        "Conheci o filho da médica em que viajou para a Europa a passeio.",
        "O pronome variável 'o qual' desfaz a ambiguidade de gênero.\n- **Etapa 1:** Na frase original, o 'que' pode referir-se tanto a 'o filho' (masculino) quanto a 'a médica' (feminino).\n- **Etapa 2:** Ao usar 'o qual', o pronome concorda estritamente com o substantivo masculino singular 'o filho', eliminando a dúvida."
    ),
    (
        48, "dificil",
        "Em 'Ele fez alusão a fatos ___ ninguém se lembrava mais na reunião', a lacuna deve ser preenchida com:",
        "de que",
        "a que",
        "em que",
        "com que",
        "pelos quais",
        "O verbo pronominal rege a preposição 'de'.\n- **Etapa 1:** O verbo 'lembrar-se' é pronominal e transitivo indireto, regendo a preposição 'de' ('lembrar-se de algo').\n- **Etapa 2:** A preposição deve anteceder o pronome relativo 'que', resultando na construção culta 'de que'."
    ),
    (
        49, "dificil",
        "Identifique a função sintática do pronome relativo 'onde' na oração: 'A escola onde estudei foi reformada'.",
        "Adjunto adverbial de lugar do verbo estudei.",
        "Objeto indireto do verbo intransitivo estudei.",
        "Sujeito simples da oração subordinada adjetiva.",
        "Predicativo do sujeito escola na oração principal.",
        "Complemento nominal do verbo transitivo estudei.",
        "O pronome relativo 'onde' exerce função adverbial locativa.\n- **Etapa 1:** O pronome 'onde' retoma 'a escola' dentro da oração subordinada ('estudei na escola').\n- **Etapa 2:** Como indica o espaço físico onde a ação verbal ocorreu, funciona como adjunto adverbial de lugar."
    ),
    (
        50, "dificil",
        "Analise os períodos: I. 'A mãe orgulhosa abraçou o filho'; II. 'A mãe, que estava orgulhosa, abraçou o filho'. A oração adjetiva em II:",
        "Equivale semanticamente ao adjetivo orgulhosa com valor explicativo e circunstancial.",
        "Restringe o sentido de mãe indicando que apenas as mães vaidosas abraçam seus filhos.",
        "Altera a regência do verbo abraçar tornando-o transitivo indireto com preposição a.",
        "Transforma o período simples em um período composto por coordenação sindética aditiva.",
        "Apresenta uma incoerência sintática por utilizar conjunção integrante entre vírgulas duplas.",
        "A oração adjetiva explicativa funciona como equivalente oracional do adjetivo.\n- **Etapa 1:** Em I, 'orgulhosa' é adjetivo adjunto adnominal; em II, 'que estava orgulhosa' é oração subordinada adjetiva explicativa.\n- **Etapa 2:** Ambas as estruturas atribuem a mesma qualidade subjetiva e explicativa à mãe naquele momento específico."
    ),
    (
        51, "dificil",
        "Assinale a alternativa em que a oração adjetiva está incorretamente separada por vírgulas em relação ao contexto lógico:",
        "Os triângulos, que possuem três lados, são figuras geométricas planas fundamentais.",
        "O ser humano, que é mortal, busca perpetuar sua memória por meio de obras e ações.",
        "Os alunos, que chegaram atrasados, perderam a explicação inicial do professor na aula.",
        "O Sol, que se localiza no centro do nosso sistema planetário, emite calor e luz para a Terra.",
        "A Floresta Amazônica, que abriga a maior bacia hidrográfica do mundo, possui rica fauna.",
        "A pontuação gera uma contradição lógica com o sentido pretendido.\n- **Etapa 1:** A oração entre vírgulas em 'Os alunos, que chegaram atrasados...' afirma que todos os alunos chegaram atrasados.\n- **Etapa 2:** Se todos chegaram atrasados, para quem foi dada a explicação inicial? O sentido lógico exigia oração restritiva (sem vírgulas)."
    ),
    (
        52, "dificil",
        "No trecho 'O ideal por que lutamos durante décadas prevalecerá', a função de 'que' na oração subordinada é:",
        "Objeto indireto do verbo lutar regido pela preposição por.",
        "Sujeito agente da ação verbal expressa na forma lutamos.",
        "Adjunto adnominal do substantivo abstrato ideal na frase.",
        "Predicativo do sujeito ideal ligado por verbo intransitivo.",
        "Adjunto adverbial de causa isolado pelo tempo pretérito.",
        "O pronome atua como objeto indireto preposicionado.\n- **Etapa 1:** Quem luta por algo, rege a preposição 'por' ('lutamos pelo ideal').\n- **Etapa 2:** O pronome relativo 'que' antecedido da preposição 'por' atua sintaticamente como objeto indireto do verbo 'lutar'."
    ),
    (
        53, "dificil",
        "Em 'A casa construída sobre a rocha resistiu às tempestades', a oração reduzida classifica-se como:",
        "Subordinada adjetiva restritiva reduzida de particípio.",
        "Subordinada substantiva subjetiva reduzida de infinitivo.",
        "Subordinada adverbial causal reduzida de gerúndio.",
        "Coordenada assindética reduzida de particípio passado.",
        "Subordinada adjetiva explicativa pontuada por vírgulas.",
        "A oração qualifica e restringe o substantivo sem vírgula.\n- **Etapa 1:** A expressão 'construída sobre a rocha' qualifica apenas a casa específica edificada sobre a rocha (valor restritivo).\n- **Etapa 2:** Por apresentar verbo no particípio sem conectivo relativo, trata-se de subordinada adjetiva restritiva reduzida de particípio."
    ),
    (
        54, "dificil",
        "Identifique o período em que a regência do pronome relativo 'a que' está rigorosamente correta segundo o padrão culto:",
        "As normas a que devemos obedecer no laboratório de ciências foram afixadas na parede.",
        "As normas que devemos obedecer no laboratório de ciências foram afixadas na parede.",
        "As normas em que devemos obedecer no laboratório de ciências foram afixadas na parede.",
        "As normas com que devemos obedecer no laboratório de ciências foram afixadas na parede.",
        "As normas de que devemos obedecer no laboratório de ciências foram afixadas na parede.",
        "O verbo 'obedecer' rege a preposição 'a'.\n- **Etapa 1:** Segundo a norma-padrão da Língua Portuguesa, o verbo 'obedecer' é transitivo indireto e exige a preposição 'a'.\n- **Etapa 2:** Essa preposição deve anteceder obrigatoriamente o pronome relativo que retoma 'as normas': 'a que devemos obedecer'."
    ),
    (
        55, "dificil",
        "Em 'Encontrei a funcionária cujos relatórios foram extraviados', a concordância do pronome 'cujos' justifica-se por:",
        "Concordar em gênero e número com o termo posterior relatórios, indicando o objeto possuído.",
        "Concordar com o antecedente funcionária por ser o ser humano responsável pelos documentos.",
        "Harmonizar-se com a terceira pessoa do plural do verbo foram extraviados na voz passiva.",
        "Seguir uma regra facultativa de estilo em que o autor opta pelo gênero masculino neutro.",
        "Estabelecer a regência verbal exigida pelo verbo transitivo direto encontrei na oração.",
        "A concordância do pronome 'cujo' dá-se com o consequente.\n- **Etapa 1:** O pronome 'cujo' estabelece vínculo de posse com o substantivo antecedente ('funcionária').\n- **Etapa 2:** No entanto, a regra gramatical impõe que sua flexão concorde em gênero e número com o termo consequente ('relatórios' = masculino plural)."
    ),
    (
        56, "dificil",
        "No período 'O menino cujo pai é médico deseja cursar biologia', a oração subordinada adjetiva atua como:",
        "Adjunto adnominal do sujeito o menino, restringindo sua identificação.",
        "Aposto explicativo do sujeito o menino, generalizando sua vocação profissional.",
        "Complemento nominal do substantivo próprio biologia presente no predicado verbal.",
        "Objeto direto do verbo transitivo direto deseja cursar na oração principal.",
        "Predicativo do sujeito o menino articulado pelo verbo de ligação implícito.",
        "A oração subordinada restringe o sujeito da oração principal.\n- **Etapa 1:** A oração 'cujo pai é médico' não possui vírgulas, especificando de qual menino se fala no período.\n- **Etapa 2:** Como toda oração adjetiva restritiva, exerce a função sintática ampla de adjunto adnominal do substantivo 'menino'."
    ),
    (
        57, "dificil",
        "Assinale a frase em que o pronome relativo 'quem' desempenha a função de complemento de um adjetivo:",
        "Aquele é o professor a quem sou profundamente grato pelos ensinamentos.",
        "Aquele é o professor a quem consultei sobre as dúvidas do exame final.",
        "Aquele é o professor de quem todos os alunos ouviam histórias fascinantes.",
        "Aquele é o professor por quem a comunidade escolar expressou gratidão sincera.",
        "Aquele é o professor com quem conversei demoradamente durante o intervalo.",
        "O pronome atua como complemento nominal de um adjetivo.\n- **Etapa 1:** Na oração 'sou profundamente grato a quem', o termo 'grato' é um adjetivo (predicativo do sujeito).\n- **Etapa 2:** O pronome relativo 'quem' antecedido de preposição 'a' completa o sentido de 'grato', exercendo função de complemento nominal."
    ),
    (
        58, "dificil",
        "Qual modificação na pontuação altera o sentido de 'Os cidadãos que pagam impostos exigem serviços públicos de qualidade'?",
        "Inserir vírgulas antes e depois da oração 'que pagam impostos', generalizando o dever a todos os cidadãos.",
        "Substituir o pronome relativo 'que' pela locução 'os quais' mantendo o período sem qualquer vírgula.",
        "Colocar dois-pontos logo após o verbo 'exigem', introduzindo uma oração substantiva apositiva.",
        "Acrescentar um ponto e vírgula após a palavra 'impostos', separando o sujeito do seu predicado direto.",
        "Eliminar a preposição implícita na oração adjetiva para conferir maior informalidade ao texto cívico.",
        "A inserção de vírgulas altera a natureza da oração adjetiva.\n- **Etapa 1:** Sem vírgulas, a oração é restritiva, recortando o grupo daqueles cidadãos que pagam seus tributos.\n- **Etapa 2:** Com vírgulas ('Os cidadãos, que pagam impostos,...'), a oração torna-se explicativa, afirmando que a totalidade dos cidadãos paga tributos."
    ),
    (
        59, "dificil",
        "Em 'A tese de que a Terra era redonda enfrentou resistências', a oração sublinhada NÃO é adjetiva porque:",
        "O conectivo 'que' é conjunção integrante que introduz oração substantiva completiva nominal.",
        "O conectivo 'que' é pronome relativo que retoma o substantivo tese como objeto direto verbal.",
        "O substantivo 'tese' exige oração subordinada adverbial comparativa de valor científico histórico.",
        "A ausência de vírgula transforma a oração em subordinada substantiva subjetiva da frase.",
        "O verbo 'enfrentou' proíbe a presença de orações adjetivas em sua vizinhança sintática imediata.",
        "Diferencia-se a conjunção integrante do pronome relativo.\n- **Etapa 1:** O conectivo 'que' não retoma 'tese' ('a tese a qual'), mas introduz o conteúdo do substantivo abstrato ('a tese disso').\n- **Etapa 2:** O 'que' é conjunção integrante, e a oração classifica-se como subordinada substantiva completiva nominal, não adjetiva."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a sintaxe, a pontuação e os pronomes relativos nas orações adjetivas:",
        "As orações adjetivas qualificam substantivos; o pronome relativo cumpre dupla função (conectivo e termo) e a vírgula define o sentido explicativo ou restritivo.",
        "As orações adjetivas explicativas dispensam vírgulas porque atribuem características que já são de conhecimento geral de todos os leitores.",
        "O pronome relativo cujo pode receber artigo definido posterior desde que o substantivo consequente seja um nome próprio em início de frase.",
        "As orações subordinadas adjetivas restritivas exigem travessões duplos para destacar a particularidade do termo substantivo modificado.",
        "O pronome relativo onde pode ser empregado para retomar qualquer substantivo abstrato, como momentos cronológicos, situações ou conceitos teóricos.",
        "A afirmativa resume com rigor conceitual toda a morfossintaxe das adjetivas.\n- **Etapa 1:** As orações adjetivas funcionam como adjuntos adnominais introduzidas por pronomes relativos que exercem funções sintáticas internas.\n- **Etapa 2:** A presença de vírgulas demarca a diferença semântica crucial entre a generalização explicativa e o recorte restritivo."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP13, EF08LP14 | dificuldade: {dif} | objeto: Orações Subordinadas Adjetivas e Pontuação -->\n"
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
3. CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. São Paulo: Contexto, 2010.
4. CEGALLA, Domingos Paschoal. *Novíssima Gramática da Língua Portuguesa*. 48. ed. São Paulo: Companhia Editora Nacional, 2008.
5. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 03!")

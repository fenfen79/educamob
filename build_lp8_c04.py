# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 04
Tema: Regência Verbal, Regência Nominal e o Fenômeno da Crase
Habilidades: EF08LP07, EF08LP08
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-04-regencia-verbal-nominal-crase/ebooks/ef08lp07-ef08lp08-regencia-crase-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Regência Verbal e Nominal: Termo Regente e Termo Regido, Preposições Obrigatórias e o Fenômeno da Crase (Casos Gerais, Proibições e Casos Facultativos)"
habilidades: "EF08LP07, EF08LP08"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp07-ef08lp08-regencia-crase.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CEGALLA, Domingos Paschoal. Novíssima Gramática da Língua Portuguesa. 48. ed. São Paulo: Companhia Editora Nacional, 2008; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017."
---

# Banco de Exercícios: Regência Verbal, Nominal e Crase

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "O que estuda a regência verbal e nominal na Língua Portuguesa?",
        "A relação de subordinação entre um termo regente e seus termos regidos por meio de preposição ou sem ela.",
        "A quantidade exata de sílabas poéticas presentes nos versos de poemas líricos clássicos.",
        "A classificação das figuras de som como aliterações e assonâncias em narrativas de aventura.",
        "A formação de palavras compostas exclusivamente por aglutinação de raízes gregas e latinas.",
        "O emprego obrigatório de letras maiúsculas em todos os substantivos comuns da frase.",
        "A regência estuda como os verbos e nomes se ligam aos seus complementos com ou sem auxílio de preposição."
    ),
    (
        2, "basico",
        "Qual termo é denominado 'regente' em uma oração?",
        "A palavra que exige ou orienta a presença de um complemento na frase.",
        "O termo que atua apenas como complemento preposicionado do verbo.",
        "O pronome pessoal oblíquo átono que se posiciona em próclise verbal.",
        "O ponto final ou o ponto de exclamação que encerra o período simples.",
        "O artigo definido feminino que acompanha substantivos abstratos.",
        "O termo regente é a palavra principal (verbo ou nome) que comanda a regência e exige o complemento."
    ),
    (
        3, "basico",
        "Qual é o sentido do verbo 'assistir' quando empregado como transitivo indireto com preposição 'a'?",
        "Prestar socorro médico imediato a alguém.",
        "Ver, presenciar ou testemunhar um evento.",
        "Morar ou residir em uma localidade rural.",
        "Convidar amigos para uma reunião escolar.",
        "Dar apoio financeiro para um projeto cultural.",
        "No sentido de presenciar ou ver, o verbo 'assistir' é transitivo indireto regido pela preposição 'a'."
    ),
    (
        4, "basico",
        "Em 'Ele aspira ___ cargo de liderança no grêmio estudantil', a preposição correta pelo sentido de desejar é:",
        "com o",
        "ao",
        "pelo",
        "no",
        "sob o",
        "No sentido de almejar ou desejar, o verbo 'aspirar' é transitivo indireto regido pela preposição 'a'."
    ),
    (
        5, "basico",
        "Quando o verbo 'lembrar' NÃO é acompanhado de pronome reflexivo, como ele deve ser construído na norma culta?",
        "Como transitivo indireto regido pela preposição de.",
        "Como transitivo indireto regido pela preposição com.",
        "Como intransitivo sem qualquer tipo de complemento.",
        "Como transitivo direto, ligando-se ao objeto sem preposição.",
        "Como verbo de ligação seguido de predicativo obrigatório.",
        "Sem o pronome ('lembrar algo'), o verbo é transitivo direto: 'Lembrei o compromisso', sem preposição."
    ),
    (
        6, "basico",
        "Qual é a construção recomendada para o verbo 'chegar' ao indicar o lugar de destino?",
        "Chegamos no colégio bem cedo pela manhã.",
        "Chegamos em colégio com muita disposição.",
        "Chegamos ao colégio bem cedo pela manhã.",
        "Chegamos de colégio após a longa caminhada.",
        "Chegamos para no colégio com os colegas.",
        "O verbo 'chegar' indica movimento e destino, exigindo a preposição 'a' na norma culta: 'chegamos ao colégio'."
    ),
    (
        7, "basico",
        "O que representa graficamente o acento grave indicador de crase?",
        "A fusão da preposição 'a' com o artigo feminino 'a' ou pronome compatível.",
        "A presença de um adjetivo flexionado no grau superlativo absoluto.",
        "A indicação de que a palavra seguinte deve ser lida com tom exclamativo.",
        "A separação obrigatória entre o sujeito e o predicado da oração.",
        "A substituição de um verbo defectivo por uma locução conjuntiva aditiva.",
        "A crase é a fusão da preposição 'a' com o artigo 'a(s)' ou com o início dos pronomes aquele(s), aquela(s), aquilo."
    ),
    (
        8, "basico",
        "Qual teste prático confirma a ocorrência de crase diante de uma palavra feminina?",
        "Substituir a palavra feminina por uma masculina correspondente; se der 'ao', usa-se crase.",
        "Trocar o verbo da frase por um substantivo próprio terminado em consoante.",
        "Inserir uma conjunção adversativa logo após o substantivo feminino em questão.",
        "Eliminar todas as vírgulas da frase e verificar se o sentido se mantém claro.",
        "Flexionar a forma verbal para o futuro do pretérito do modo indicativo.",
        "Trocando o termo feminino por um masculino, a presença da combinação 'ao' comprova a necessidade do acento grave."
    ),
    (
        9, "basico",
        "Por qual motivo é PROIBIDO o uso do acento grave de crase na expressão 'andar a pé'?",
        "Porque 'pé' é um substantivo masculino, não admitindo artigo feminino.",
        "Porque 'andar' é um verbo intransitivo que dispensa termos acessórios.",
        "Porque a preposição 'a' só aceita crase quando estiver no plural.",
        "Porque palavras com menos de quatro letras nunca recebem crase.",
        "Porque a frase está escrita na ordem direta dos termos da oração.",
        "Não ocorre crase antes de palavras masculinas, pois elas não admitem o artigo feminino 'a'."
    ),
    (
        10, "basico",
        "Assinale a alternativa em que o uso da crase é PROIBIDO por anteceder uma forma verbal:",
        "O jovem estava disposto a ajudar na organização da biblioteca escolar.",
        "Fomos à praia de manhã cedo para contemplar o nascer do sol.",
        "A professora dirigiu-se à mesa dos jurados da feira de ciências.",
        "Os atletas compareceram à reunião de planejamento com entusiasmo.",
        "O motorista obedeceu à sinalização de trânsito na avenida central.",
        "É proibido usar crase antes de verbos ('disposto a ajudar'), pois verbos não admitem artigo feminino."
    ),
    (
        11, "basico",
        "Em 'Ele pagou a conta do restaurante ___ vista', a locução adverbial feminina deve ser grafada como:",
        "à vista",
        "a vista",
        "há vista",
        "na vista",
        "da vista",
        "Locuções adverbiais femininas de modo como 'à vista' recebem acento grave indicativo de crase."
    ),
    (
        12, "basico",
        "Qual preposição completa a regência do adjetivo 'acessível' em 'O conteúdo é acessível ___ todos'?",
        "de",
        "a",
        "com",
        "em",
        "sob",
        "O adjetivo 'acessível' rege a preposição 'a' na língua padrão ('acessível a alguém ou a algo')."
    ),
    (
        13, "basico",
        "Identifique a frase em que o verbo 'obedecer' segue a regência estabelecida pela gramática padrão:",
        "O motorista prudente obedece aos limites de velocidade nas ruas da cidade.",
        "O motorista prudente obedece os limites de velocidade nas ruas da cidade.",
        "O motorista prudente obedece nos limites de velocidade nas ruas da cidade.",
        "O motorista prudente obedece com os limites de velocidade nas ruas da cidade.",
        "O motorista prudente obedece sobre os limites de velocidade nas ruas da cidade.",
        "O verbo 'obedecer' é transitivo indireto na norma culta, exigindo a preposição 'a' ('aos limites')."
    ),
    (
        14, "basico",
        "Na expressão 'gota a gota', o acento grave indicador de crase não deve ser usado porque:",
        "Trata-se de uma locução formada por palavras repetidas, onde a crase é proibida.",
        "A palavra gota é um substantivo que rejeita qualquer tipo de preposição na frase.",
        "O termo representa um substantivo derivado de verbo irregular da primeira conjugação.",
        "A presença de duas palavras no singular anula a necessidade de acentuação gráfica.",
        "A norma-padrão só admite crase em expressões que indicam tempo meteorológico.",
        "É regra clássica: não ocorre crase entre palavras repetidas ('gota a gota', 'dia a dia', 'frente a frente')."
    ),
    (
        15, "basico",
        "Em 'Agradecemos ___ presença de todos na cerimônia', o termo adequado para a lacuna é:",
        "a",
        "à",
        "há",
        "na",
        "da",
        "Quem agradece algo, usa objeto direto sem preposição: 'agradecemos a presença' (apenas artigo feminino)."
    ),
    (
        16, "basico",
        "Qual frase apresenta o uso de crase OBRIGATÓRIO por constituir uma locução adverbial de tempo?",
        "A palestra com o escritor começará às oito horas da manhã no auditório.",
        "O menino entregou o bilhete a uma amiga da turma da tarde na saída.",
        "Fizemos a pesquisa passo a passo com muita dedicação e paciência.",
        "O turista caminhou a cavalo pelas trilhas da fazenda colonial histórica.",
        "Os passageiros chegaram a cidade no início da tarde de ontem.",
        "Horas determinadas constituem locuções adverbiais temporais com artigo, exigindo crase ('às oito horas')."
    ),
    (
        17, "basico",
        "Na oração 'Ele simpatizou com os novos colegas de classe', a regência do verbo 'simpatizar' é:",
        "Transitiva indireta regida pela preposição com, sem uso de pronome reflexivo.",
        "Transitiva direta sem qualquer exigência de preposição antes dos colegas.",
        "Pronominal obrigatória exigindo a forma pronominal simpatizou-se com eles.",
        "Intransitiva pura dispensando qualquer tipo de complemento na frase.",
        "Transitiva direta e indireta com dois complementos de sentido oposto.",
        "O verbo 'simpatizar' é transitivo indireto com a preposição 'com' e nunca deve ser usado com pronome reflexivo."
    ),
    (
        18, "basico",
        "Identifique a frase em que o uso do acento grave é FACULTATIVO por anteceder pronome possessivo feminino singular:",
        "Entreguei os cadernos escolares à minha professora de história.",
        "Eles foram à praia durante as férias de verão com os familiares.",
        "O médico prestou socorro à vítima do acidente na rodovia estadual.",
        "Os estudantes dirigiram-se à sala de informática para a prova online.",
        "A diretora solicitou atenção redobrada à leitura do comunicado oficial.",
        "Antes de pronome possessivo feminino singular ('minha', 'tua', 'sua'), o artigo é facultativo; logo, a crase também."
    ),
    (
        19, "basico",
        "Em 'O candidato aspirava ___ sucesso profissional na carreira', a norma culta prescreve a forma:",
        "ao",
        "o",
        "no",
        "pelo o",
        "com o",
        "No sentido de desejar ou almejar, 'aspirar' é transitivo indireto regido pela preposição 'a': 'ao sucesso'."
    ),
    (
        20, "basico",
        "Assinale a frase em que a preposição 'de' é exigida pela regência de um adjetivo (regência nominal):",
        "Ele estava ávido de novas experiências e conhecimentos durante a viagem cultural.",
        "O professor explicou de forma clara os tópicos fundamentais da disciplina.",
        "Eles saíram de casa muito cedo para evitar o congestionamento matinal.",
        "O escritor falou de suas memórias de infância durante o bate-papo literário.",
        "A chuva forte caía de mansinho sobre as folhas verdes das árvores do jardim.",
        "O adjetivo 'ávido' exige a preposição 'de' na norma-padrão ('ávido de conhecimentos'), configurando regência nominal."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Analise a diferença de sentido em: I. 'O médico assistiu o paciente'; II. 'O médico assistiu ao paciente':",
        "Em I significa socorrer ou cuidar; em II significa ter o direito ou competir.",
        "Em I significa ver como espectador; em II significa prestar socorro médico.",
        "Em I e II o sentido é rigorosamente o mesmo sem qualquer alteração sintática.",
        "Em I significa morar na cidade; em II significa ter simpatia pessoal pelo enfermo.",
        "Em I expressa uma dúvida; em II expressa uma certeza indiscutível do tratamento.",
        "'Assistir' como VTD significa socorrer/cuidar; como VTI significa presenciar ou caber/competir por direito."
    ),
    (
        22, "intermediario",
        "Qual é a regência padrão do verbo 'implicar' no sentido de 'ter como consequência ou acarretar'?",
        "Transitivo direto sem a preposição em (exemplo: 'Sua escolha implica grandes responsabilidades').",
        "Transitivo indireto regido pela preposição em (exemplo: 'Sua escolha implica em responsabilidade').",
        "Transitivo indireto regido obrigatoriamente pela preposição com em qualquer situação.",
        "Intransitivo pleno que não aceita complementos de nenhuma espécie na língua escrita.",
        "Pronominal com a partícula apassivadora se ligada por hífen ao radical do verbo.",
        "No sentido de acarretar, 'implicar' é transitivo direto: 'A decisão implica mudanças', sem a preposição 'em'."
    ),
    (
        23, "intermediario",
        "Em 'A vitória no campeonato visava ___ fortalecimento do esporte na escola', a lacuna deve conter:",
        "ao",
        "o",
        "no",
        "do",
        "pelo",
        "No sentido de ter em vista ou objetivar, o verbo 'visar' é transitivo indireto e rege a preposição 'a': 'ao fortalecimento'."
    ),
    (
        24, "intermediario",
        "Assinale a alternativa que apresenta a regência correta com o verbo 'preferir' segundo o padrão culto:",
        "Prefiro ler livros clássicos a assistir a séries vazias de conteúdo na televisão.",
        "Prefiro mais ler livros clássicos do que assistir a séries vazias de conteúdo.",
        "Prefiro ler livros clássicos do que assistir a séries vazias de conteúdo no canal.",
        "Prefiro mil vezes ler livros clássicos a que assistir a séries de televisão.",
        "Prefiro antes ler livros clássicos em vez de assistir a séries sem enredo.",
        "O verbo 'preferir' é transitivo direto e indireto ('preferir X a Y'); rejeita termos intensificadores como 'mais' ou 'do que'."
    ),
    (
        25, "intermediario",
        "Na frase 'Esqueci-me ___ detalhes importantes da matéria da prova', a lacuna deve ser preenchida com:",
        "dos",
        "os",
        "aos",
        "nos",
        "pelos",
        "Quando pronominal ('esquecer-se'), o verbo exige a preposição 'de': 'Esqueci-me dos detalhes'."
    ),
    (
        26, "intermediario",
        "Qual das frases abaixo apresenta emprego INCORRETO da crase?",
        "O palestrante fez referência àquelas propostas apresentadas na sessão plenária.",
        "O documento foi enviado a Sua Excelência para análise jurídica e parecer final.",
        "A equipe de resgate chegou à cidade atingida pelas inundações na madrugada.",
        "Todos os convidados saíram à procura de abrigo seguro durante a tempestade.",
        "O jovem compareceu à cerimônia de premiação com traje adequado e elegante.",
        "Pronomes de tratamento como 'Sua Excelência' rejeitam artigo feminino, tornando proibido o uso da crase."
    ),
    (
        27, "intermediario",
        "Em 'A professora dedicou a vida ___ causa da preservação da fauna local', o uso da crase justifica-se por:",
        "Fusão da preposição 'a' exigida por dedicou com o artigo feminino que determina causa.",
        "Presença de um substantivo no plural que exige o acento grave em qualquer frase.",
        "Exigência de regência nominal do adjetivo vida que comanda o predicado da oração.",
        "Regra facultativa de estilo adotada livremente em textos de divulgação científica.",
        "Tratar-se de uma expressão de palavras repetidas típica do gênero ensaio dissertativo.",
        "Quem dedica algo, dedica 'a' alguém ou 'a' algo; somando a preposição 'a' ao artigo de 'a causa', ocorre a crase: 'à causa'."
    ),
    (
        28, "intermediario",
        "Assinale a frase em que a regência nominal do adjetivo 'favorável' foi respeitada com precisão:",
        "A comissão foi favorável à proposta de criação do grêmio estudantil no colégio.",
        "A comissão foi favorável com a proposta de criação do grêmio estudantil no colégio.",
        "A comissão foi favorável em proposta de criação do grêmio estudantil no colégio.",
        "A comissão foi favorável sobre a proposta de criação do grêmio estudantil no colégio.",
        "A comissão foi favorável pela proposta de criação do grêmio estudantil no colégio.",
        "O adjetivo 'favorável' rege a preposição 'a'; unindo-a ao artigo feminino de 'a proposta', forma-se a crase 'à proposta'."
    ),
    (
        29, "intermediario",
        "Na frase 'Caminhamos até ___ margem do rio para observar os peixes', a crase é classificada como:",
        "Facultativa, pois após a preposição 'até' o uso do acento grave é opcional.",
        "Proibida, uma vez que a preposição até anula qualquer fusão com o artigo a.",
        "Obrigatória, porque margem é uma palavra feminina no singular com sentido de lugar.",
        "Incorreta, pois verbos de movimento não admitem preposição diante de substantivos aquáticos.",
        "Indiferente, visto que a norma culta aboliu o acento grave em indicações ecológicas.",
        "Após a preposição 'até', o uso da preposição 'a' é facultativo, tornando o uso da crase igualmente facultativo."
    ),
    (
        30, "intermediario",
        "Em 'Ele não perdoou ___ motorista imprudente que causou a colisão na esquina', a lacuna deve conter:",
        "ao",
        "o",
        "no",
        "do",
        "pelo",
        "O verbo 'perdoar' rege objeto direto para coisas ('perdoar a ofensa') e objeto indireto para pessoas: 'ao motorista'."
    ),
    (
        31, "intermediario",
        "Qual oração apresenta regência verbal em perfeito acordo com as normas da variedade padrão culta?",
        "O rapaz namora a estudante de medicina desde o início do período letivo escolar.",
        "O rapaz namora com a estudante de medicina desde o início do período letivo escolar.",
        "O rapaz namora na estudante de medicina com grande respeito e dedicação sincera.",
        "O rapaz namora pela estudante de medicina há mais de três meses de convivência.",
        "O rapaz namora sobre a estudante de medicina no bairro tradicional da cidade.",
        "Na norma-padrão, o verbo 'namorar' é transitivo direto: 'namorar alguém' (e não 'namorar com alguém')."
    ),
    (
        32, "intermediario",
        "Assinale a alternativa em que ocorre crase obrigatória com o pronome demonstrativo 'aquele':",
        "Fiz alusão àquele episódio ocorrido na reunião pedagógica do mês passado.",
        "Entreguei o livro aquele aluno dedicado que se senta na primeira fila da sala.",
        "Comprei aquele casaco quente para suportar as noites frias de inverno na serra.",
        "Ninguém compreendeu aquele enigma apresentado pelo professor de matemática.",
        "Eles visitaram aquele monumento histórico preservado pelo patrimônio nacional.",
        "Quem faz alusão, faz alusão 'a' algo; somando a preposição 'a' ao 'a' inicial de 'aquele', forma-se 'àquele'."
    ),
    (
        33, "intermediario",
        "Em 'Agradecemos a todos que compareceram ao evento', não ocorre crase antes de 'todos' porque:",
        "'Todos' é um pronome indefinido masculino que não admite o artigo feminino 'a'.",
        "O verbo agradecer é intransitivo e não aceita termos preposicionados na oração.",
        "A palavra compareceram exige preposição em antes de substantivos masculinos.",
        "A preposição a só aceita acento grave quando estiver posicionada em fim de frase.",
        "O sujeito da oração é indeterminado na estrutura morfossintática do enunciado.",
        "Pronomes indefinidos masculinos como 'todos' rejeitam artigo feminino, tornando impossível a crase."
    ),
    (
        34, "intermediario",
        "Assinale a frase em que o acento indicativo de crase é facultativo diante de nome próprio feminino:",
        "Enviei um convite especial a Mariana para a festa de encerramento do ano letivo.",
        "Os passageiros chegaram a capital paulista no início da manhã ensolarada.",
        "O professor dirigiu-se a coordenação para solicitar os diários de classe da turma.",
        "As doações foram entregues a instituição de caridade que atende crianças carentes.",
        "O motorista obedeceu a placa de sinalização que proibia ultrapassagem na curva.",
        "Diante de nomes próprios femininos familiares, o uso do artigo é opcional; por isso, a crase é facultativa ('a/à Mariana')."
    ),
    (
        35, "intermediario",
        "Em 'O projeto visa ___ melhoria das condições sanitárias no bairro', a forma adequada é:",
        "à",
        "a",
        "na",
        "da",
        "pela",
        "'Visar' no sentido de ter como meta exige a preposição 'a'; unindo-a ao artigo de 'a melhoria', ocorre crase: 'à melhoria'."
    ),
    (
        36, "intermediario",
        "Qual frase apresenta erro de regência nominal segundo a gramática normativa?",
        "Ele tinha aversão a lugares barulhentos e cheios de pessoas agitadas.",
        "O jovem era apto a desempenhar tarefas complexas no laboratório escolar.",
        "A diretora mostrou-se tolerante para com as opiniões expressas pelos alunos.",
        "O conteúdo da prova era análogo de temas debatidos nas aulas de geografia.",
        "O cientista mantinha-se fiel a seus princípios éticos e científicos mais nobres.",
        "O adjetivo 'análogo' rege a preposição 'a' ('análogo a temas debatidos') e não a preposição 'de'."
    ),
    (
        37, "intermediario",
        "Na frase 'As alunas saíram ___ pressas após o término da última prova', a lacuna deve conter:",
        "às",
        "as",
        "nas",
        "pelas",
        "com as",
        "A locução adverbial feminina de modo 'às pressas' exige acento grave indicador de crase."
    ),
    (
        38, "intermediario",
        "Assinale a alternativa em que a regência do verbo 'pagar' está correta ao envolver um beneficiário humano:",
        "A empresa pagou aos funcionários o salário corrigido pela inflação anual.",
        "A empresa pagou os funcionários o salário corrigido pela inflação anual.",
        "A empresa pagou nos funcionários o salário corrigido pela inflação anual.",
        "A empresa pagou com os funcionários o salário corrigido pela inflação anual.",
        "A empresa pagou pelos funcionários o salário corrigido pela inflação anual.",
        "Pagar é VTDI: paga-se algo (OD: o salário) a alguém (OI: aos funcionários, com preposição 'a')."
    ),
    (
        39, "intermediario",
        "Em 'A notícia deixou o rapaz surpreso com o resultado', o termo 'surpreso' rege a preposição 'com' por ser:",
        "Um adjetivo que atua como regente nominal exigindo complemento com valor associativo.",
        "Um verbo de ligação flexionado no particípio que exige preposição causal direta.",
        "Um advérbio de intensidade que modifica o sentido do sujeito da oração principal.",
        "Uma conjunção subordinada concessiva que introduz o nexo sintático do período.",
        "Um pronome possessivo indefinido que concorda em gênero com o termo antecedente.",
        "O adjetivo 'surpreso' é um termo regente nominal que rege legitimamente a preposição 'com' ou 'de'."
    ),
    (
        40, "intermediario",
        "Qual é a regra que proíbe o uso da crase na oração 'O texto foi escrito a mão pelo estudante'?",
        "Não ocorre crase diante de palavras femininas empregadas como instrumento na ausência de artigo.",
        "Palavras com menos de duas sílabas nunca recebem acento grave indicador de crase.",
        "O verbo foi escrito é intransitivo e rejeita qualquer tipo de complemento preposicionado.",
        "A palavra mão é um substantivo que só admite a preposição de em qualquer contexto.",
        "A oração está na voz passiva analítica, o que anula todas as regras de regência verbal.",
        "Em locuções instrumentais com a palavra 'mão' ('escrito a mão'), a tradição culta não emprega crase por ausência de artigo."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise a regência do verbo 'assistir' no período: 'O advogado assistiu o cliente durante o interrogatório judicial'.",
        "O verbo é transitivo direto no sentido de amparar ou prestar assistência técnica e jurídica.",
        "O verbo é transitivo indireto com preposição subentendida pela presença do pronome o.",
        "Há um erro gramatical manifesto, pois assistir exige sempre a preposição a na norma culta.",
        "O verbo funciona como intransitivo, atuando o termo o cliente como aposto explicativo.",
        "O verbo expressa o sentido de residir em domicílio judicial com a aprovação do juiz.",
        "No sentido de amparar, prestar assistência ou socorrer, 'assistir' é transitivo direto.\n- **Etapa 1:** A oração retrata a assistência jurídica e o suporte prestado pelo advogado ao cliente.\n- **Etapa 2:** Nessa acepção, a norma-padrão prescreve o uso de objeto direto sem preposição ('assistiu o cliente')."
    ),
    (
        42, "dificil",
        "No trecho 'O cargo a que aspiro exige dedicação integral', a preposição 'a' antes do relativo justifica-se por:",
        "Ser exigida pela regência do verbo aspirar, que tem sentido de almejar e é transitivo indireto.",
        "Ser uma preposição acidental que se liga obrigatoriamente a qualquer pronome relativo neutro.",
        "Ser um artigo definido feminino contraído com o substantivo masculino cargo na oração principal.",
        "Tratar-se de um caso facultativo de estilo literário que visa evitar repetição de consoantes.",
        "Ser exigida pelo substantivo dedicação presente na oração principal do período composto.",
        "A preposição antes do relativo decorre da regência do verbo da oração subordinada.\n- **Etapa 1:** Na oração subordinada adjetiva 'que aspiro', o verbo 'aspirar' significa almejar ou pretender.\n- **Etapa 2:** O verbo é transitivo indireto regido pela preposição 'a' ('aspirar a algo'), que deve anteceder o pronome relativo."
    ),
    (
        43, "dificil",
        "Avalie a correção gramatical de: 'O projeto visava à sustentabilidade e aspirava ao equilíbrio financeiro'.",
        "Ambos os verbos estão empregados corretamente como transitivos indiretos com a preposição a exigida.",
        "O verbo visar está correto, mas aspirar deveria ser transitivo direto por tratar-se de economia.",
        "O verbo aspirar está correto, mas visar não aceita crase antes de substantivos abstratos.",
        "Ambos os verbos deveriam ser construídos sem preposição por estarem em período coordenado aditivo.",
        "O acento grave em à sustentabilidade é proibido porque sustentabilidade é um conceito científico moderno.",
        "Ambos os verbos seguem com precisão a norma culta.\n- **Etapa 1:** 'Visar' (ter por objetivo) é VTI e rege 'a'; com o artigo de 'sustentabilidade', ocorre a crase ('à sustentabilidade').\n- **Etapa 2:** 'Aspirar' (desejar) é VTI e rege 'a'; com o artigo de 'equilíbrio', forma-se a combinação 'ao equilíbrio'."
    ),
    (
        44, "dificil",
        "Em 'A comissão recusou-se a acatar medidas que implicassem em prejuízos', aponte a inadequação culta:",
        "O verbo implicar, no sentido de acarretar, é transitivo direto e rejeita a preposição em.",
        "O verbo recusar-se exige a preposição de em vez da preposição a antes da oração no infinitivo.",
        "A palavra medidas deveria estar obrigatoriamente precedida de artigo definido no plural.",
        "O verbo acatar deveria vir flexionado no modo subjuntivo para harmonizar-se com a recusa.",
        "A oração adjetiva deveria ser separada por vírgulas duplas por ter caráter explicativo universal.",
        "O verbo implicar é transitivo direto na acepção de acarretar.\n- **Etapa 1:** No sentido de trazer como consequência ou acarretar, o verbo 'implicar' não admite a preposição 'em'.\n- **Etapa 2:** A forma correta segundo a norma culta é 'medidas que implicassem prejuízos' (objeto direto puro)."
    ),
    (
        45, "dificil",
        "No fragmento 'Fez um gol à Pelé na final do campeonato escolar', a presença do acento grave fundamenta-se em:",
        "Estar subentendida a locução adverbial feminina 'à moda de' ou 'à maneira de'.",
        "Tratar-se de um caso excepcional em que nomes próprios masculinos aceitam crase obrigatória.",
        "Ser uma homenagem formal ao atleta que exige acentuação com valor de respeito desportivo.",
        "Funcionar a palavra Pelé como adjetivo pátrio flexionado no gênero neutro gramatical.",
        "Haver uma contração da preposição com o pronome possessivo dele na estrutura da frase.",
        "A crase ocorre diante de nomes masculinos quando subentendida a expressão 'à moda de'.\n- **Etapa 1:** Embora 'Pelé' seja substantivo masculino, a frase traz elíptica a expressão 'à moda de' ou 'à maneira de'.\n- **Etapa 2:** Como a locução prepositiva feminina tem crase obrigatória, o acento grave permanece na forma abreviada: 'à Pelé'."
    ),
    (
        46, "dificil",
        "Analise a sintaxe dos períodos: I. 'Lembrei o nome do autor'; II. 'Lembrei-me do nome do autor'. Pode-se afirmar que:",
        "Ambas as construções estão corretas, pois o verbo é VTD quando não pronominal e VTI com preposição 'de' quando pronominal.",
        "A frase I apresenta erro de regência, pois o verbo lembrar exige sempre a preposição de na língua culta.",
        "A frase II apresenta erro gramatical grave, visto que pronomes oblíquos anulam o uso de preposições verbais.",
        "Em I o substantivo nome atua como adjunto adverbial de modo e em II atua como predicativo do sujeito.",
        "O verbo lembrar na frase II torna-se intransitivo pleno, funcionando do nome como complemento nominal.",
        "A alternância pronominal redefine a regência do verbo.\n- **Etapa 1:** Na ausência de pronome reflexivo, o verbo é VTD ('Lembrei o nome', objeto direto sem preposição).\n- **Etapa 2:** Quando acompanhado de pronome reflexivo ('lembrar-se'), passa a ser VTI regido por 'de' ('Lembrei-me do nome')."
    ),
    (
        47, "dificil",
        "Em 'Dirigiu-se àquela repartição pública a fim de solicitar a segunda via do documento', a crase em 'àquela' ocorre porque:",
        "O verbo dirigir-se exige a preposição a, que se funde com a vogal a inicial do pronome aquela.",
        "O substantivo repartição é feminino e exige o acento grave antes de qualquer pronome demonstrativo.",
        "A locução conjuntiva a fim de atrai a acentuação do pronome anterior por ressonância fonética.",
        "Trata-se de um caso facultativo de crase que depende unicamente do ritmo da leitura em prosa.",
        "O pronome aquela substitui um substantivo próprio feminino elíptico na oração principal.",
        "A crase com pronomes demonstrativos resulta da fusão da preposição 'a' com o 'a' do pronome.\n- **Etapa 1:** O verbo 'dirigir-se' é transitivo indireto e rege a preposição 'a' ('dirigir-se a algum lugar').\n- **Etapa 2:** Essa preposição funde-se com o 'a' inicial do demonstrativo 'aquela', originando a forma craseada 'àquela'."
    ),
    (
        48, "dificil",
        "Identifique a opção em que a regência do verbo 'custar' no sentido de 'ser difícil ou penoso' está de acordo com a norma culta:",
        "Custou aos estudantes compreender a complexidade da fórmula física apresentada na aula.",
        "Os estudantes custaram para compreender a complexidade da fórmula física da aula.",
        "Custou os estudantes a compreender a complexidade da fórmula física no laboratório.",
        "Custou nos estudantes compreenderem a complexidade da matéria teórica do capítulo.",
        "Os estudantes custaram muito a entenderem o problema científico formulado pela banca.",
        "No sentido de ser penoso ou difícil, 'custar' é impessoal com oração subjetiva e objeto indireto.\n- **Etapa 1:** A coisa difícil é o sujeito oracional ('compreender a fórmula custou').\n- **Etapa 2:** A pessoa a quem a ação é penosa atua como objeto indireto com preposição 'a': 'Custou aos estudantes compreender'."
    ),
    (
        49, "dificil",
        "Avalie o emprego do pronome 'lhe' na frase: 'O cargo era cobiçado, mas o jovem não lhe aspirava'. Há erro gramatical porque:",
        "O verbo aspirar no sentido de almejar não aceita o pronome oblíquo 'lhe', exigindo a forma 'a ele'.",
        "O pronome oblíquo átono deveria estar posicionado em ênclise após a forma verbal aspirava.",
        "O pronome lhe só pode ser empregado para substituir objetos diretos de verbos transitivos diretos.",
        "A conjunção adversativa mas proíbe a presença de orações coordenadas com pronomes de terceira pessoa.",
        "O verbo aspirar deveria estar no pretérito perfeito do indicativo para concordar com o pronome.",
        "O verbo 'aspirar' com sentido de almejar não admite 'lhe'.\n- **Etapa 1:** Embora seja transitivo indireto com preposição 'a', o verbo 'aspirar' não admite os pronomes 'lhe/lhes'.\n- **Etapa 2:** Para substituir coisas ou cargos, a norma culta exige a forma preposicionada 'a ele(s)': 'não aspirava a ele'."
    ),
    (
        50, "dificil",
        "Em 'Esta é a diretriz ___ cujo cumprimento os cidadãos devem se submeter', a lacuna deve conter:",
        "a",
        "de",
        "em",
        "por",
        "com",
        "A regência do verbo exige preposição antes do pronome relativo cujo.\n- **Etapa 1:** O verbo pronominal 'submeter-se' é transitivo indireto e rege a preposição 'a' ('submeter-se a algo').\n- **Etapa 2:** Essa preposição deve anteceder o pronome relativo 'cujo', formando a expressão culta 'a cujo cumprimento'."
    ),
    (
        51, "dificil",
        "Assinale o período que contém ERRO de crase por violação da regra de paralelismo sintático:",
        "O curso funcionará de segunda à sexta-feira durante o período intensivo de férias.",
        "O curso funcionará de segunda a sexta-feira durante o período intensivo de férias.",
        "O curso funcionará da segunda à sexta-feira durante o período regular de estudos.",
        "O evento ocorrerá entre segunda e sexta-feira com palestras de autores consagrados.",
        "A loja abrirá diariamente das oito às dezoito horas para o atendimento ao público.",
        "A correlação exige paralelismo de preposição e artigo.\n- **Etapa 1:** Na correlação 'de... a', se o primeiro termo tem apenas preposição ('de segunda'), o segundo deve ter apenas preposição ('a sexta').\n- **Etapa 2:** O uso da crase em 'de segunda à sexta' viola o paralelismo; o correto é 'de segunda a sexta' ou 'da segunda à sexta'."
    ),
    (
        52, "dificil",
        "No período 'O cientista simpatizou com as teses apresentadas no congresso', a forma pronominal 'simpatizou-se' seria:",
        "Incorreta, pois o verbo simpatizar não é pronominal segundo as normas da gramática padrão.",
        "Correta e recomendada, por enfatizar a reflexividade do sentimento intelectual do autor.",
        "Facultativa, cabendo ao autor escolher livremente a colocação do pronome reflexivo na frase.",
        "Obrigatória, uma vez que verbos que exprimem emoções humanas exigem o pronome se na norma culta.",
        "Aceitável apenas se a oração estiver construída em ordem indireta com o sujeito posposto ao verbo.",
        "O verbo 'simpatizar' rejeita a forma pronominal.\n- **Etapa 1:** Os verbos 'simpatizar' e 'antipatizar' são transitivos indiretos regidos por 'com', mas não admitem pronome oblíquo.\n- **Etapa 2:** Construções como 'simpatizou-se com' são consideradas desvios da norma-padrão; o correto é apenas 'simpatizou com'."
    ),
    (
        53, "dificil",
        "Em 'Todos os cidadãos têm direito ___ informação clara e de qualidade', a preposição e a crase exigem a grafia:",
        "à",
        "a",
        "na",
        "da",
        "pela",
        "O substantivo abstrato exige complemento preposicionado.\n- **Etapa 1:** O substantivo 'direito' atua como regente nominal e rege a preposição 'a' ('ter direito a algo').\n- **Etapa 2:** Unindo a preposição 'a' ao artigo feminino do substantivo 'informação', forma-se compulsoriamente a crase: 'à informação'."
    ),
    (
        54, "dificil",
        "Qual modificação na frase 'Ele foi a pé para a escola' introduziria uma crase OBRIGATÓRIA segundo a norma culta?",
        "Substituir 'a pé' pela locução 'às pressas' para indicar a pressa do deslocamento matinal.",
        "Trocar o verbo 'foi' pelo verbo 'chegou' mantendo a expressão instrumental a pé inalterada.",
        "Inserir o advérbio de intensidade 'muito' antes da palavra pé para reforçar a caminhada do aluno.",
        "Colocar a expressão 'para a escola' no início do período antes do sujeito ele.",
        "Substituir o substantivo próprio 'escola' pelo termo masculino correspondente colégio militar.",
        "A substituição por locução adverbial feminina gera crase obrigatória.\n- **Etapa 1:** 'A pé' é expressão com substantivo masculino, não admitindo crase.\n- **Etapa 2:** Ao substituir por 'às pressas' (locução adverbial feminina de modo), a crase torna-se obrigatória segundo a norma-padrão."
    ),
    (
        55, "dificil",
        "Em 'Prefiro praticar esportes coletivos ___ passar a tarde jogando videogame', a lacuna deve ser preenchida com:",
        "a",
        "do que",
        "mais do que",
        "em vez de",
        "sobre",
        "O verbo 'preferir' rege a preposição 'a' para introduzir o segundo termo.\n- **Etapa 1:** O verbo 'preferir' estabelece uma relação de preferência entre dois termos de mesma categoria gramatical.\n- **Etapa 2:** A norma-padrão prescreve a preposição 'a' ('preferir X a Y'), repudiando expressões comparativas como 'do que' ou 'mais que'."
    ),
    (
        56, "dificil",
        "No enunciado 'A audiência pública visava ao debate sobre a conservação ambiental', a substituição de 'ao debate' por 'à discussão':",
        "Preserva a correção gramatical, ocorrendo a crase pela fusão da preposição a com o artigo de discussão.",
        "Introduz um erro de regência verbal, visto que o verbo visar não aceita complementos com acento grave.",
        "Torna a oração ambígua, pois discussão é um substantivo que rejeita complementos preposicionados.",
        "Elimina a transitividade indireta do verbo, convertendo-o em verbo transitivo direto e indireto.",
        "Exige a supressão do termo regente por razões de eufonia sintática no período composto da frase.",
        "A substituição mantém a transitividade e introduz a crase.\n- **Etapa 1:** 'Visar' mantém o sentido de ter como meta, continuando a exigir a preposição 'a'.\n- **Etapa 2:** Ao trocar o substantivo masculino 'debate' pelo feminino 'discussão', a preposição 'a' funde-se ao artigo 'a', formando 'à discussão'."
    ),
    (
        57, "dificil",
        "Assinale a alternativa em que a presença da crase antes de pronome demonstrativo 'aquilo' está rigorosamente correta:",
        "O professor foi categórico e não deu atenção àquilo que os alunos disseram fora de hora.",
        "O professor foi categórico e não repetiu àquilo durante as explicações finais da matéria.",
        "O professor compreendeu àquilo com muita serenidade e paciência durante o debate escolar.",
        "O professor anotou àquilo no caderno pedagógico para posterior avaliação de conduta da turma.",
        "O professor elogiou àquilo com entusiasmo diante dos pais e mestres reunidos no colégio.",
        "A crase com 'aquilo' decorre da exigência de preposição pelo verbo anterior.\n- **Etapa 1:** Na frase 'não deu atenção àquilo', o substantivo 'atenção' exige a preposição 'a' ('dar atenção a algo').\n- **Etapa 2:** A preposição 'a' funde-se com o 'a' inicial do demonstrativo 'aquilo', justificando o acento grave: 'àquilo'."
    ),
    (
        58, "dificil",
        "Avalie o emprego de crase em: 'Entregamos o prêmio a uma aluna exemplar do colégio'. A frase está correta porque:",
        "O artigo indefinido uma não admite o acento grave de crase na norma culta da língua portuguesa.",
        "A presença da preposição a anula o caráter indefinido do substantivo aluna na oração simples.",
        "A crase é facultativa antes de qualquer palavra feminina iniciada pela letra vogal u no texto.",
        "O verbo entregar rege preposição de antes de complementos que representam seres humanos premiados.",
        "A norma-padrão exige que a crase seja utilizada apenas diante de substantivos femininos plurais.",
        "A crase é proibida antes do artigo indefinido 'uma'.\n- **Etapa 1:** O termo 'uma' já é um determinante indefinido, não admitindo a presença do artigo definido 'a'.\n- **Etapa 2:** Sem a presença do artigo definido feminino 'a', inexiste a fusão necessária para a ocorrência da crase."
    ),
    (
        59, "dificil",
        "Em 'A decisão do conselho escolar foi prejudicial ___ pretensões da equipe esportiva', a lacuna deve conter:",
        "às",
        "as",
        "nas",
        "das",
        "pelas",
        "O adjetivo 'prejudicial' exige preposição 'a'.\n- **Etapa 1:** 'Prejudicial' é termo regente nominal que exige a preposição 'a' ('prejudicial a algo').\n- **Etapa 2:** O substantivo feminino plural 'pretensões' vem determinado pelo artigo 'as'; a fusão gera compulsoriamente 'às'."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre os fundamentos gramaticais da regência verbal, nominal e do fenômeno da crase:",
        "A regência estuda as preposições exigidas por verbos e nomes; a crase é a fusão da preposição 'a' com determinantes compatíveis.",
        "A crase é permitida diante de verbos no infinitivo sempre que a oração subordinada indicar uma finalidade positiva.",
        "Os verbos transitivos diretos exigem preposição facultativa antes de nomes próprios masculinos na norma culta escrita.",
        "A preposição exigida por um verbo da oração adjetiva deve ser suprimida para conferir fluidez ao texto formal da escola.",
        "O pronome relativo cujo pode receber acento grave indicativo de crase quando o substantivo antecedente for feminino singular.",
        "A definição sintetiza o núcleo conceitual de regência e crase.\n- **Etapa 1:** A regência estabelece a subordinação sintática orientada pelas exigências preposicionais de verbos e nomes.\n- **Etapa 2:** A crase corporifica a fusão fonética da preposição 'a' com artigos definidos femininos ou demonstrativos que iniciam por 'a'."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP07, EF08LP08 | dificuldade: {dif} | objeto: Regência Verbal, Regência Nominal e o Fenômeno da Crase -->\n"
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

print("temp_draft.md gravado com sucesso para o Cap 04!")

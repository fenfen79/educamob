# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 13
Tema: O Estatuto da Criança e do Adolescente (ECA): Leitura Crítica de Textos Legais
Habilidades: EF89LP17, EF89LP18
"""
import re
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-13-campo-vida-publica-estatuto-crianca-adolescente/ebooks/ef89lp17-ef89lp18-estatuto-crianca-adolescente-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo de Atuação na Vida Pública"
objeto_de_conhecimento: "O Estatuto da Criança e do Adolescente (ECA): Leitura Crítica de Textos Legais, Direitos Fundamentais, Deveres e a Linguagem Normativo-Jurídica"
habilidades: "EF89LP17, EF89LP18"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef89lp17-ef89lp18-estatuto-crianca-adolescente.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Lei nº 8.069, de 13 de julho de 1990. Dispõe sobre o Estatuto da Criança e do Adolescente e dá outras providências. Brasília: Diário Oficial da União, 1990; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017; GARCIA, Othon Moacyr. Comunicação em Prosa Moderna. 27. ed. Rio de Janeiro: Editora FGV, 2010; MARCUSCHI, Luiz Antônio. Produção Textual, Análise de Gêneros e Compreensão. São Paulo: Parábola Editorial, 2008."
---

# Banco de Exercícios: O Estatuto da Criança e do Adolescente e a Linguagem Legal

"""

questions_data = [
    # --- BÁSICOS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a finalidade sociocomunicativa de um texto de lei como o ECA?",
        "Prescrever condutas obrigatórias, fixar direitos fundamentais e regular as relações sociais.",
        "Narrar histórias fictícias de aventura para divertir os jovens durante as férias escolares.",
        "Publicar fofocas sobre a vida pessoal de celebridades e artistas de cinema do país.",
        "Descrever receitas culinárias saudáveis para merendas escolares preparadas pelas prefeituras.",
        "Anunciar promoções comerciais de brinquedos e livros infantis em catálogos de lojas.",
        "O gênero normativo-jurídico tem função prescritiva e reguladora das condutas e dos direitos dos cidadãos."
    ),
    (
        2, "basico",
        "Segundo o artigo 2º do ECA, quem é legalmente considerado criança no Brasil?",
        "A pessoa de até doze anos de idade incompletos.",
        "Todo jovem que ainda não aprendeu a ler e escrever fluentemente.",
        "Qualquer cidadão que tenha menos de dezesseis anos de idade completos.",
        "Apenas bebês recém-nascidos que frequentam berçários municipais públicos.",
        "A pessoa com até dezoito anos que more com os pais biológicos.",
        "O ECA define categoricamente como criança o indivíduo de até doze anos de idade incompletos."
    ),
    (
        3, "basico",
        "Qual faixa etária define o adolescente perante os termos do Estatuto da Criança e do Adolescente?",
        "A pessoa entre doze e dezoito anos de idade.",
        "A pessoa entre dez e quinze anos de idade completos.",
        "O indivíduo com mais de dezoito e menos de vinte e cinco anos.",
        "Apenas jovens que já concluíram o nono ano do ensino fundamental.",
        "Qualquer pessoa com carteira de trabalho assinada por empresa privada.",
        "Nos termos do Art. 2º do ECA, considera-se adolescente a pessoa entre 12 e 18 anos de idade."
    ),
    (
        4, "basico",
        "O que estabelece a Doutrina da Proteção Integral consagrada pelo ECA?",
        "Reconhece crianças e adolescentes como sujeitos plenos de direitos em condição peculiar de desenvolvimento.",
        "Trata os menores de idade como propriedades exclusivas e inquestionáveis de seus pais biológicos.",
        "Autoriza a prisão imediata de qualquer estudante que chegue atrasado às aulas da escola pública.",
        "Determina que jovens não precisam estudar caso prefiram trabalhar em indústrias automotivas.",
        "Impede que os filhos recebam vacinas gratuitas disponibilizadas nos postos de saúde pública.",
        "A Doutrina da Proteção Integral confere cidadania e proteção prioritária à infância e à adolescência."
    ),
    (
        5, "basico",
        "Como se lê formalmente a indicação do dispositivo legal 'Art. 8º' em um texto de lei?",
        "Artigo oitavo.",
        "Artigo oito.",
        "Artigo número oitenta.",
        "Artigo grau oito.",
        "Artigo oitavo inciso primeiro.",
        "Do 1º ao 9º artigo de uma lei a numeração é lida como número ordinal (artigo primeiro ao nono)."
    ),
    (
        6, "basico",
        "Como deve ser lida a indicação do dispositivo legal 'Art. 15' segundo as regras da técnica legislativa?",
        "Artigo quinze.",
        "Artigo décimo quinto.",
        "Artigo quinze graus.",
        "Artigo número cinquenta.",
        "Artigo decimal cinco.",
        "A partir do artigo 10 inclusive, a numeração das leis deve ser lida com numerais cardinais."
    ),
    (
        7, "basico",
        "O que representa o símbolo tipográfico '§' na divisão interna de um texto de lei?",
        "Um parágrafo da lei.",
        "Um artigo principal.",
        "Uma alínea do texto.",
        "Um inciso de número romano.",
        "Uma nota de rodapé do juiz.",
        "O símbolo tipográfico '§' representa parágrafo em textos jurídicos e normativos."
    ),
    (
        8, "basico",
        "Como são numerados os incisos que detalham as hipóteses de um artigo de lei?",
        "Por meio de algarismos romanos (I, II, III).",
        "Por meio de letras maiúsculas entre parênteses.",
        "Por meio de números ordinais escritos por extenso.",
        "Por desenhos geométricos em preto e branco.",
        "Por números negativos com vírgula decimal.",
        "Na técnica legislativa brasileira, os incisos de um artigo são sempre indicados por algarismos romanos."
    ),
    (
        9, "basico",
        "Qual símbolo ou letra identifica uma alínea dentro de um inciso legal?",
        "Letras minúsculas do alfabeto seguidas de parêntese, como a), b) e c).",
        "Números ordinais em negrito como primeiro e segundo.",
        "Estrelas e asteriscos duplos colocados após as frases.",
        "Algarismos romanos em caixa alta entre colchetes.",
        "Símbolos de porcentagem ao final de cada linha da página.",
        "As alíneas representam desdobramentos de incisos e são identificadas por letras minúsculas (a, b, c)."
    ),
    (
        10, "basico",
        "O que significa a palavra 'caput' na leitura de um artigo de lei?",
        "A cabeça ou enunciado principal do artigo, que antecede seus parágrafos e incisos.",
        "A assinatura do presidente da república ao final do documento oficial da união.",
        "O carimbo de autenticação emitido pelo cartório eleitoral da comarca estadual.",
        "A lista de deputados federais que votaram contra o projeto de lei na câmara.",
        "O título do livro onde a lei foi impressa em papel especial para colecionadores.",
        "Caput é termo em latim que significa cabeça e designa o enunciado inicial e principal de um artigo."
    ),
    (
        11, "basico",
        "Qual é a função central do Conselho Tutelar em um município brasileiro?",
        "Zelar pelo cumprimento dos direitos da criança e do adolescente estabelecidos em lei.",
        "Prender pessoas adultas que cometeram crimes financeiros na administração municipal.",
        "Julgar processos judiciais de herança e definir a partilha de bens entre famílias.",
        "Aplicar multas de trânsito em motoristas que estacionarem em locais proibidos na cidade.",
        "Elaborar o orçamento anual da prefeitura definindo impostos cobrados aos moradores.",
        "O Conselho Tutelar é órgão autônomo encarregado de zelar pela garantia efetiva dos direitos da infância."
    ),
    (
        12, "basico",
        "O que garante o Princípio da Prioridade Absoluta previsto no artigo 4º do ECA?",
        "Primazia de socorro, precedência de atendimento e preferência na formulação de políticas públicas para crianças.",
        "O direito de os estudantes escolherem os dias em que pretendem ir às aulas na escola municipal.",
        "A permissão para que menores de dezoito anos dirijam automóveis em rodovias federais sem carteira.",
        "O fornecimento obrigatório de videogames de última geração para todos os estudantes do país.",
        "A isenção de pagamento de passagens aéreas internacionais para famílias com filhos menores.",
        "A prioridade absoluta garante socorro em primeiro lugar e preferência total em recursos e políticas públicas."
    ),
    (
        13, "basico",
        "Qual verbo modalizador típico da linguagem legal expressa obrigatoriedade estrita?",
        "Dever.",
        "Poder.",
        "Sugerir.",
        "Supor.",
        "Desejar.",
        "O verbo dever expressa imposição deôntica irrenunciável, própria do caráter imperativo dos textos de lei."
    ),
    (
        14, "basico",
        "Qual direito fundamental garante que crianças convivam com sua família e sua comunidade?",
        "Direito à convivência familiar e comunitária.",
        "Direito à imunidade tributária comercial.",
        "Direito ao porte de documentos cartorários.",
        "Direito ao voto secreto em clubes recreativos.",
        "Direito à isenção de tarifas de pedágio urbano.",
        "O direito à convivência familiar e comunitária é pilar fundamental da proteção e do afeto à criança."
    ),
    (
        15, "basico",
        "Como a linguagem jurídica busca garantir que as normas sejam cumpridas sem dúvidas interpretativas?",
        "Utilizando termos técnicos precisos, impessoais e com sentido objetivo bem delimitado.",
        "Empregando gírias regionais passageiras para deixar o texto divertido e descontraído.",
        "Inserindo poesias com rimas ricas ao final de cada artigo para emocionar o leitor cívico.",
        "Omitindo palavras importantes para que cada pessoa interprete a lei da forma que quiser.",
        "Usando letras em cores variadas para indicar quais leis são obrigatórias ou facultativas.",
        "A clareza, a impessoalidade e a precisão terminológica reduzem ambiguidades e garantem segurança jurídica."
    ),
    (
        16, "basico",
        "O que o ECA determina sobre o trabalho infantil para pessoas com menos de quatorze anos?",
        "É terminantemente proibido qualquer trabalho a menores de quatorze anos de idade, salvo na condição de aprendiz a partir dessa idade.",
        "É permitido caso a criança trabalhe apenas nos finais de semana para ajudar no comércio local.",
        "É obrigatório para todos os jovens que morem em cidades com mais de cem mil habitantes.",
        "É autorizado desde que o jovem trabalhe no período noturno em indústrias automobilísticas.",
        "É incentivado para substituir o estudo formal nas escolas de ensino fundamental do estado.",
        "O trabalho infantil é vedado antes dos quatorze anos; a partir dos quatorze é permitido unicamente como aprendiz."
    ),
    (
        17, "basico",
        "A quem cabe o dever de assegurar a efetivação dos direitos da criança segundo o artigo 4º do ECA?",
        "À família, à comunidade, à sociedade em geral e ao poder público.",
        "Exclusivamente aos diretores de escolas particulares de grandes capitais.",
        "Apenas aos policiais militares durante as rondas noturnas nas periferias.",
        "Somente aos juízes federais lotados nos tribunais superiores de Brasília.",
        "Aos vizinhos que tenham filhos matriculados na mesma turma do colégio.",
        "O ECA estabelece responsabilidade compartilhada e solidária entre família, sociedade e Estado."
    ),
    (
        18, "basico",
        "O que significa a expressão 'parágrafo único' quando consta em um artigo de lei?",
        "Que o artigo possui apenas um parágrafo que complementa ou excepciona o caput.",
        "Que a lei inteira só tem um único artigo válido para todo o território do país.",
        "Que o texto foi escrito por um único autor sem auxílio de nenhum assistente técnico.",
        "Que a lei só pode ser lida uma única vez por cada cidadão nos postos policiais.",
        "Que o dispositivo legal foi revogado imediatamente após sua publicação no diário oficial.",
        "Usa-se a denominação Parágrafo único quando o artigo possui apenas um único parágrafo regulamentador."
    ),
    (
        19, "basico",
        "Qual é o objetivo primordial das medidas de proteção aplicadas a crianças e adolescentes?",
        "Garantir a salvaguarda e a integridade do jovem quando seus direitos forem ameaçados ou violados.",
        "Punir a criança com trabalhos forçados para que ela aprenda a respeitar as ordens de adultos.",
        "Cobrar mensalidades atrasadas de famílias que não pagaram o condomínio residencial no prazo.",
        "Cancelar a certidão de nascimento de estudantes que tirarem notas baixas nas avaliações bimestrais.",
        "Transferir os jovens compulsoriamente para quartéis do exército em regiões de fronteira nacional.",
        "As medidas de proteção têm natureza exclusivamente tutelar e protetiva, visando sanar a violação de direitos."
    ),
    (
        20, "basico",
        "Em qual tempo verbal os textos legais costumam formular seus mandamentos e deveres?",
        "Presente do indicativo, conferindo caráter permanente, atual e impositivo à regra legal.",
        "Futuro do pretérito, indicando que as normas só valerão se os cidadãos concordarem.",
        "Pretérito mais-que-perfeito, referindo-se a ordens que deixaram de existir no passado distante.",
        "Imperativo afirmativo poético, empregando rimas musicais para seduzir os leitores leigos.",
        "Infinitivo pessoal no modo subjuntivo, criando dúvidas se o mandamento deve ser cumprido.",
        "O presente do indicativo na legislação opera com força prescritiva atemporal de comando vinculante."
    ),

    # --- INTERMEDIÁRIOS (Q21 a Q40) ---
    (
        21, "intermediario",
        "No artigo 53 do ECA, 'A criança e o adolescente têm direito à educação, visando ao pleno desenvolvimento de sua pessoa'. O termo 'visando ao' atua gramaticalmente como:",
        "Locução com regência que exige preposição 'a', expressando a finalidade essencial do direito educacional.",
        "Operador de oposição que desvaloriza o papel da educação na formação da personalidade cidadã.",
        "Conjunção concessiva que dispensa o Estado de garantir vagas em escolas públicas próximas à moradia.",
        "Advérbio de intensidade que significa que o desenvolvimento do estudante deve ser rápido e superficial.",
        "Pronome indefinido que transfere a responsabilidade pedagógica unicamente para os próprios jovens.",
        "O verbo visar no sentido de ter como meta rege preposição 'a' e introduz o propósito emancipador do ensino."
    ),
    (
        22, "intermediario",
        "Qual é a diferença fundamental entre as medidas de proteção e as medidas socioeducativas no ECA?",
        "Medidas de proteção socorrem direitos ameaçados; socioeducativas responsabilizam adolescentes por ato infracional.",
        "Medidas de proteção aplicam-se a adultos criminosos e socioeducativas são destinadas apenas a bebês de berçário.",
        "Medidas socioeducativas são decididas pelo diretor da escola e de proteção são votadas em plebiscito popular.",
        "Medidas de proteção exigem pagamento de multas em dinheiro e socioeducativas concedem viagens internacionais.",
        "Medidas socioeducativas prendem o jovem em presídios comuns e as de proteção cancelam sua matrícula escolar.",
        "A distinção é basilar: proteção foca na salvaguarda contra abusos; socioeducação responsabiliza com caráter educativo."
    ),
    (
        23, "intermediario",
        "Analise o texto: 'É assegurado a todas as crianças o acesso à escola pública e gratuita próxima de sua residência'. O adjetivo 'gratuita':",
        "Garante o caráter de gratuidade incondicional do ensino público como dever indeclinável do Estado.",
        "Permite que as secretarias de educação cobrem mensalidades reduzidas de famílias com renda baixa.",
        "Indica que as escolas públicas devem fechar durante o turno da tarde para economizar energia elétrica.",
        "Significa que os livros didáticos só serão entregues aos alunos que pagarem uma taxa extra no início do ano.",
        "Autoriza a contratação de professores sem concurso público para ministrar aulas em praças comunitárias.",
        "A gratuidade é requisito essencial do direito público subjetivo à educação básica obrigatória."
    ),
    (
        24, "intermediario",
        "Por que o ECA substituiu a terminologia 'menor abandonado' por 'criança e adolescente'?",
        "Para afastar a conotação preconceituosa e consagrar o estatuto de pessoas em pleno desenvolvimento de direitos.",
        "Porque a palavra menor era muito curta e dificultava a contagem de caracteres nos sistemas digitais de tribunais.",
        "Porque os juristas decidiram adotar apenas expressões de origem alemã para modernizar a legislação civil.",
        "Para impedir que pessoas com menos de dezoito anos fossem atendidas gratuitamente nos postos de saúde da rede pública.",
        "Para transferir as crianças das escolas públicas para abrigos rurais isolados do convívio das cidades grandes.",
        "A mudança vocabular reflete a transição da doutrina da menoridade irregular para a cidadania plena e universal."
    ),
    (
        25, "intermediario",
        "O que tipifica a conduta de um 'ato infracional' praticado por um adolescente perante a lei brasileira?",
        "Conduta descrita na lei como crime ou contravenção penal praticada por pessoa menor de dezoito anos.",
        "O ato de tirar notas abaixo da média bimestral na disciplina de língua portuguesa no colégio.",
        "A recusa em lavar os pratos do jantar após solicitação expressa formulada pelos responsáveis familiares.",
        "O esquecimento do uniforme escolar durante uma atividade física realizada na quadra esportiva comunitária.",
        "A publicação de desenhos artísticos autorais em cadernos escolares durante o horário de intervalo de recreio.",
        "Ato infracional é o conceito legal que designa a conduta análoga a crime ou contravenção praticada por menor."
    ),
    (
        26, "intermediario",
        "Qual recurso coesivo evita a repetição no texto: 'Os pais têm o dever de educar os filhos; cabe a eles orientá-los com afeto'?",
        "Emprego de pronomes pessoais retos e oblíquos ('eles' e 'los') funcionando como anáforas gramaticais.",
        "Substituição de substantivos por números ordinais escritos em algarismos arábicos nos períodos da frase.",
        "Uso de termos arcaicos da língua clássica para elevar o nível formal da redação do artigo normativo.",
        "Inserção de adjetivos pejorativos que constrangem os familiares a cumprir suas obrigações residenciais.",
        "Criação de novos artigos que anulam completamente as garantias fundamentais previstas no caput da lei.",
        "Os pronomes atuam como recursos anafóricos de coesão textual, referenciando os termos 'pais' e 'filhos'."
    ),
    (
        27, "intermediario",
        "Em 'A internação constitui medida privativa da liberdade, sujeita aos princípios de brevidade e excepcionalidade', a palavra 'brevidade' impõe que:",
        "A privação de liberdade do adolescente dure o menor tempo possível, visando à sua rápida reintegração social.",
        "O jovem deva cumprir pena perpétua sem direito a visitas familiares durante todo o período de custódia.",
        "A medida só possa durar exatamente quinze minutos corridos contados no relógio oficial do tribunal.",
        "O processo de julgamento seja realizado sem a presença obrigatória de advogados ou defensores públicos.",
        "Os juízes decidam o caso por meio de sorteio eletrônico em sessões virtuais transmitidas na televisão.",
        "O princípio da brevidade exige a duração estritamente necessária da medida de internação extrema."
    ),
    (
        28, "intermediario",
        "Na expressão 'condição peculiar de pessoa em desenvolvimento', a palavra 'peculiar' indica:",
        "Uma característica especial, singular e transitória que exige proteção reforçada e cuidados pedagógicos próprios.",
        "Um defeito genético incurável que impede o adolescente de compreender as regras de convivência cívica.",
        "Um privilégio financeiro concedido exclusivamente a estudantes que cursam escolas de tempo integral.",
        "Uma condição provisória que dispensa o respeito aos direitos humanos dos cidadãos menores de idade.",
        "A exigência de que os jovens vivam isolados da sociedade até completarem vinte e um anos de idade civil.",
        "A condição peculiar reconhece a plasticidade biopsicossocial da fase infantil e juvenil demandando tutela protetiva."
    ),
    (
        29, "intermediario",
        "Qual é o papel dos operadores argumentativos de adição como 'bem como' e 'além de' em artigos normativos?",
        "Acumular garantias, direitos ou responsabilidades de forma que nenhum elemento legal seja excluído.",
        "Eliminar todas as obrigações anteriores tornando facultativo o cumprimento das diretrizes de segurança.",
        "Sugerir que o poder público escolha apenas uma das medidas para economizar receitas orçamentárias.",
        "Indicar que a lei deve ser aplicada somente em situações excepcionais de emergência epidemiológica nacional.",
        "Dividir os cidadãos entre aqueles que têm direito à educação e aqueles que devem trabalhar desde a infância.",
        "Operadores aditivos agregam direitos cumulativos essenciais sem admitir exclusões arbitrárias pelo Estado."
    ),
    (
        30, "intermediario",
        "O que estabelece a lei sobre a destinação privilegiada de recursos públicos prevista na Prioridade Absoluta?",
        "Garante preferência na alocação orçamentária dos governos em programas de proteção e educação da infância.",
        "Obriga a doação compulsória de todos os salários dos professores para reformar prédios de prefeituras.",
        "Proíbe a construção de hospitais para adultos enquanto houver uma única criança gripada no município.",
        "Determina que metade do dinheiro público arrecadado seja entregue em espécie aos pais de alunos no início do ano.",
        "Permite que prefeitos gastem todo o dinheiro da merenda escolar na contratação de shows de entretenimento.",
        "A destinação privilegiada vincula o orçamento público à priorização orçamentária de áreas essenciais à infância."
    ),
    (
        31, "intermediario",
        "Em um processo socioeducativo, a garantia do 'contraditório e da ampla defesa' assegura que o adolescente:",
        "Tenha o direito de se manifestar, ser assistido por advogado e apresentar suas versões e provas no processo.",
        "Possa escolher qual juiz prefere que analise sua conduta nas dependências da vara da infância da comarca.",
        "Fique livre de qualquer tipo de responsabilização mesmo que tenha agredido gravemente outro estudante.",
        "Pague os honorários do tribunal por meio de trabalhos manuais executados no jardim do fórum de justiça.",
        "Tenha seus dados pessoais e fotos divulgados em programas sensacionalistas de televisão no mesmo dia.",
        "O contraditório e a ampla defesa são garantias constitucionais que evitam arbitrariedades e asseguram justiça."
    ),
    (
        32, "intermediario",
        "Considere: 'Os dirigentes de estabelecimentos de ensino fundamental comunicarão ao Conselho Tutelar os casos de reiteração de faltas injustificadas'. O verbo 'comunicarão':",
        "Expressa um dever imperativo e cogente imposto aos gestores escolares, e não uma mera sugestão opcional.",
        "Indica uma ação futura incerta que depende exclusivamente da simpatia do diretor pelo estudante infrator.",
        "Autoriza a expulsão imediata do aluno de todas as escolas públicas do território estadual no mesmo dia.",
        "Concede aos professores o direito de cobrar mensalidades de alunos que faltarem às provas bimestrais.",
        "Determina que a escola realize um julgamento judicial com condenação a prisão nas dependências do colégio.",
        "O futuro do indicativo na redação legal possui força prescritiva obrigatória inafastável para autoridades."
    ),
    (
        33, "intermediario",
        "Qual é a função sociopolítica das conferências municipais e dos conselhos de direitos (CMDCA)?",
        "Permitir a participação cidadã paritária da sociedade civil na formulação e fiscalização de políticas públicas.",
        "Organizar desfiles cívicos pelas ruas principais das cidades durante os feriados nacionais comemorativos.",
        "Substituir o trabalho da polícia civil na investigação de furtos de veículos ocorridos nas rodovias.",
        "Sortear casas populares entre os funcionários municipais que não têm filhos em idade de alfabetização.",
        "Fiscalizar o cumprimento das tabelas de preços de refeições rápidas cobradas pelas lanchonetes da cidade.",
        "Os conselhos de direitos viabilizam o controle social e a gestão democrática participativa das políticas para infância."
    ),
    (
        34, "intermediario",
        "Por que as medidas socioeducativas proíbem a imposição de castigos corporais ou tratamento degradante?",
        "Porque o propósito da medida é estritamente pedagógico e orientado pelo respeito intransigente aos direitos humanos.",
        "Porque a legislação sobre saúde proíbe que adolescentes fiquem cansados durante os exercícios físicos da tarde.",
        "Porque os funcionários de unidades socioeducativas não recebem uniformes apropriados para aplicar castigos.",
        "Porque os tratados internacionais só autorizam castigos físicos se aplicados por médicos concursados da união.",
        "Porque os pais dos jovens exigem o pagamento de indenizações financeiras imediatas em tribunais internacionais.",
        "A integridade física e psíquica e a dignidade humana são garantias intocáveis mesmo em regime de internação."
    ),
    (
        35, "intermediario",
        "No trecho 'O direito ao respeito consiste na inviolabilidade da integridade física, psíquica e moral', os três adjetivos:",
        "Abrangem integralmente a proteção do corpo, da mente e da dignidade social da criança contra abusos.",
        "Referem-se exclusivamente a regras de higiene corporal que os jovens devem praticar diariamente nas escolas.",
        "Servem apenas como figuras poéticas sem nenhum valor jurídico prático na atuação do Ministério Público.",
        "Limitam a proteção da criança unicamente aos momentos em que ela se encontra dentro da sala de aula do colégio.",
        "Autorizam a aplicação de penas de isolamento solitário para estudantes que cometerem indisciplina nas aulas.",
        "A tríade de adjetivos blinda o ser humano integralmente contra qualquer violência física, emocional ou moral."
    ),
    (
        36, "intermediario",
        "Como a clareza textual dos dispositivos legais atende ao Princípio Republicano da Publicidade?",
        "Permite que os cidadãos comuns compreendam suas normas, direitos e deveres sem depender de advogados particulares.",
        "Garante que os textos das leis sejam lidos diariamente em alto-falantes instalados nos postes de bairros rurais.",
        "Obriga as emissoras de rádio a interromper as músicas a cada dez minutos para ler os artigos do código civil.",
        "Impede que novos livros de ficção literária sejam comercializados antes que todos conheçam o ECA de cor.",
        "Determina que o presidente da república responda pessoalmente a cartas de leitores com dúvidas legislativas.",
        "A transparência e a inteligibilidade da lei democratizam o acesso à justiça e viabilizam o exercício da cidadania."
    ),
    (
        37, "intermediario",
        "Assinale a frase em que o termo 'inviolabilidade' foi utilizado com precisão técnico-jurídica:",
        "A inviolabilidade do domicílio e da correspondência protege a intimidade dos cidadãos contra invasões ilegais.",
        "A inviolabilidade do bolo de aniversário foi garantida pelas crianças que comeram os doces antes da festa.",
        "O motorista cometeu uma infração gravíssima devido à inviolabilidade da velocidade máxima da rodovia.",
        "Os estudantes comemoraram a inviolabilidade do intervalo de recreio que durou o dobro do tempo habitual.",
        "A inviolabilidade das roupas dos atletas foi rasgada durante a disputa acirrada da partida de futebol de salão.",
        "Inviolabilidade é garantia jurídica de intangibilidade que proíbe transgressão ou afronta a direitos protegidos."
    ),
    (
        38, "intermediario",
        "Qual é a relação lógica estabelecida pela locução 'salvo na condição de aprendiz' no texto do artigo sobre trabalho?",
        "Estabelece uma ressalva restritiva que abre uma única e controlada exceção à proibição geral da norma.",
        "Conclui que qualquer tipo de trabalho é liberado desde que o adolescente não frequente as aulas escolares.",
        "Acrescenta uma lista de outras dez profissões industriais liberadas para pessoas com menos de dez anos.",
        "Justifica o atraso na entrega de salários aos trabalhadores rurais que atuam na colheita de café no interior.",
        "Indica que as empresas de tecnologia estão dispensadas de assinar carteira de trabalho para jovens da cidade.",
        "A locução 'salvo' opera como marcador de exceção que delimita rigidamente a única via permitida pela lei."
    ),
    (
        39, "intermediario",
        "Em relação à convivência familiar, o que o ECA prevê quando a família biológica passa por dificuldades econômicas?",
        "A carência de recursos materiais não constitui motivo suficiente para a perda ou suspensão do poder familiar.",
        "Os filhos devem ser imediatamente transferidos para adoção internacional definitiva sem aviso prévio aos pais.",
        "A família é obrigada a entregar os filhos a famílias ricas do mesmo bairro até que as dívidas sejam pagas.",
        "O poder público cancela o registro civil de nascimento das crianças até que a família consiga um emprego formal.",
        "Os pais perdem o direito de morar na mesma casa que os filhos e devem se mudar para abrigos em outro município.",
        "A pobreza não é causa de destituição familiar; o Estado tem o dever de incluir a família em programas sociais de apoio."
    ),
    (
        40, "intermediario",
        "O que tipifica a redação de um texto normativo que respeita a Lei Complementar 95 de 1998 (Técnica Legislativa)?",
        "Artigos concisos, cada parágrafo com uma única ideia central, clareza vocabular e ausência de termos poéticos.",
        "Uso abundante de adjetivos subjetivos, metáforas emotivas e rimas para sensibilizar os deputados votantes.",
        "Textos com mais de cem páginas para cada artigo a fim de garantir que nenhum caso da vida fique sem resposta.",
        "Emprego de palavras estrangeiras sem tradução para que apenas diplomatas de outros países consigam entender.",
        "Parágrafos desprovidos de numeração com desenhos artísticos substituindo os números dos artigos federais.",
        "A técnica legislativa oficial exige precisão, sobriedade, frases diretas e estrutura lógica sem floreios retóricos."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Ao examinar a transição do Código de Menores de 1979 para o ECA de 1990, um analista pontua que 'a nova lei retirou as crianças da condição de objeto de intervenção estatal para consagrá-las como sujeitos titulares de direitos fundamentais'. Essa transformação paradigmática significa:",
        "A superação do modelo tutelar repressivo que punia a pobreza, instituindo a cidadania universal e a dignidade infantil.",
        "A proibição definitiva de que a polícia investigue crimes graves que tenham sido cometidos em escolas municipais.",
        "A transferência do poder de julgamento dos juízes para os líderes comunitários das associações de moradores de bairro.",
        "A autorização expressa para que crianças com mais de dez anos possam votar para presidente em eleições gerais.",
        "O fim de todas as responsabilidades dos pais sobre a criação e a manutenção alimentar de seus descendentes diretos.",
        "A mudança paradigmática reflete a adoção da Doutrina da Proteção Integral da ONU.\n- **Etapa 1:** Rompe com a visão correcional que tratava jovens marginalizados como 'menores em situação irregular'.\n- **Etapa 2:** Consagra crianças e adolescentes como sujeitos plenos de cidadania amparados pelo Estado e pela sociedade."
    ),
    (
        42, "dificil",
        "Considere o texto: 'Nenhuma criança ou adolescente será objeto de qualquer forma de negligência, discriminação, exploração, violência, crueldade e opressão, punido na forma da lei qualquer atentado aos seus direitos'. Os substantivos reunidos revelam:",
        "A enumeração taxativa e abrangente de condutas ilícitas que visa blindar a dignidade da pessoa humana infantil contra abusos.",
        "Uma recomendação facultativa aos pais que podem optar por aplicar castigos corporais leves aos finais de semana.",
        "A lista de matérias escolares que devem ser ensinadas exclusivamente pelos professores das escolas particulares.",
        "Uma declaração de princípios morais que não possui eficácia jurídica nem autoriza sanções legais pelo Ministério Público.",
        "A definição de que apenas violências físicas evidentes podem ser investigadas pelos membros do Conselho Tutelar local.",
        "O artigo opera uma proteção integral e rigorosa.\n- **Etapa 1:** A cadeia substantiva cobre todas as manifestações de vulneração à dignidade humana (omissão, abuso, violência).\n- **Etapa 2:** Vincula imperativamente o dever punitivo do Estado ('punido na forma da lei') a qualquer violação constatada."
    ),
    (
        43, "dificil",
        "Na análise do Art. 16 do ECA, que assegura a liberdade de 'ir, vir e estar nos logradouros públicos e espaços comunitários, ressalvadas as restrições legais', a ressalva restritiva visa:",
        "Harmonizar o direito de circulação com as medidas protetivas de horário e segurança física ditadas pelas autoridades competentes.",
        "Proibir que jovens e crianças frequentem praças e parques públicos durante a semana sem pagamento de ingressos municipais.",
        "Permitir que guardas civis prendam qualquer estudante que esteja conversando com colegas nas calçadas do bairro residencial.",
        "Exigir que todas as crianças circulem nas ruas portando crachás de identificação com endereço e telefone dos responsáveis.",
        "Cancelar o transporte público gratuito aos finais de semana para impedir aglomerações esportivas de estudantes menores.",
        "A coexistência de liberdades exige harmonização regulatória.\n- **Etapa 1:** Afirma o direito universal de livre locomoção da criança e do adolescente como cidadão pleno.\n- **Etapa 2:** Estabelece a salvaguarda de restrições legítimas (como normas de proteção noturna em locais de risco)."
    ),
    (
        44, "dificil",
        "Ao interpretar a regra de que 'a aplicação de medidas socioeducativas levará em conta a capacidade de cumpri-la e as circunstâncias do fato', a autoridade judiciária deve:",
        "Individualizar a medida pedagógica considerando o contexto social e a maturidade do jovem, vedando padronizações mecânicas.",
        "Aplicar a pena de internação máxima a todos os atos infracionais para demonstrar severidade e força aos moradores locais.",
        "Delegar aos membros do grêmio estudantil da escola a decisão final sobre o tempo de cumprimento da punição educativa.",
        "Cobrar o pagamento das despesas judiciais diretamente da poupança que os avós abriram para o jovem na infância.",
        "Publicar a foto e o endereço do adolescente em redes sociais para permitir a vigilância direta pelos vizinhos do bairro.",
        "A individualização da resposta estatal é pedra basilar do direito socioeducativo.\n- **Etapa 1:** Rejeita punições automáticas ou puramente vingativas, priorizando a avaliação das condições reais do indivíduo.\n- **Etapa 2:** Garante que a medida tenha eficácia pedagógica restaurativa e favoreça a reinserção social saudável."
    ),
    (
        45, "dificil",
        "Em um parecer técnico sobre a evasão escolar, o jurista destaca: 'O direito à educação pública e de qualidade não é mera concessão benevolente do governante, mas direito público subjetivo exigível judicialmente'. Essa qualificação estabelece que:",
        "O cidadão pode acionar o Poder Judiciário para obrigar o Estado a fornecer vaga escolar próxima de sua moradia sob pena de sanções.",
        "O prefeito tem o direito de decidir se prefere investir em escolas ou construir pistas de corrida de cavalos na cidade.",
        "A educação é um favor voluntário que as famílias devem agradecer enviando cartas aos gabinetes de deputados da bancada.",
        "As famílias ricas podem proibir que crianças de bairros periféricos frequentem as escolas públicas centrais do município.",
        "O Ministério Público só pode cobrar melhorias nas salas de aula se os pais dos alunos pagarem uma taxa extra mensal.",
        "O direito público subjetivo confere poder de exigibilidade cívica imediata.\n- **Etapa 1:** Eleva a educação a dever estatal indeclinável, afastando a ideia patrimonialista de favor governamental.\n- **Etapa 2:** Autoriza o cidadão ou a Defensoria Pública a acionar a Justiça exigindo a oferta de vagas e estrutura adequada."
    ),
    (
        46, "dificil",
        "Considere a garantia do 'direito de ser respeitado por seus educadores' prevista no ECA. Na prática escolar, esse mandamento impõe:",
        "A proibição de humilhações verbais, deboches públicos ou discriminações pedagógicas contra o aluno no ambiente escolar.",
        "A permissão para que o estudante nunca faça tarefas de casa ou ignore as orientações dadas pelos mestres em aula.",
        "A proibição de que os professores apliquem provas bimestrais ou corrijam erros gramaticais nas redações dos alunos.",
        "A substituição de todos os coordenadores pedagógicos por alunos representantes eleitos pelo conselho escolar mirim.",
        "O cancelamento do diário de classe e das chamadas presenciais para que os alunos compareçam apenas quando desejarem.",
        "O respeito mútuo no ambiente educativo estrutura a relação pedagógica cidadã.\n- **Etapa 1:** Proíbe qualquer forma de violência psicológica, ridicularização ou assédio moral no espaço de ensino.\n- **Etapa 2:** Mantém a autoridade pedagógica do professor pautada no diálogo ético e na promoção da autoestima do educando."
    ),
    (
        47, "dificil",
        "No exame do artigo que prevê 'o acesso aos níveis mais elevados do ensino, da pesquisa e da criação artística, segundo a capacidade de cada um', a locução final:",
        "Valoriza o mérito e o esforço acadêmico sem condicionar a progressão escolar a privilégios sociais, de raça ou de renda.",
        "Determina que apenas filhos de governantes possam ingressar em cursos superiores de medicina e direito no país.",
        "Exige que os estudantes do ensino fundamental passem por testes de força física para poder estudar na biblioteca.",
        "Impede que pessoas que estudaram em escolas do campo tenham acesso a cursos técnicos gratuitos nas universidades.",
        "Autoriza as universidades públicas a cobrar mensalidades de alunos que não tirarem nota máxima em todos os exames.",
        "O princípio do acesso meritório fundamenta a democratização da ciência e da cultura.\n- **Etapa 1:** Rejeita barreiras censitárias, econômicas ou estamentais para o prosseguimento dos estudos acadêmicos.\n- **Etapa 2:** Vincula a progressão ao desenvolvimento individual das potencialidades e habilidades intelectuais do aluno."
    ),
    (
        48, "dificil",
        "Ao pontuar que 'a colocação em família substituta far-se-á mediante guarda, tutela ou adoção, sempre no superior interesse do menor', o legislador consagra:",
        "A primazia do bem-estar biopsicossocial da criança sobre conveniências financeiras ou vontades egoístas de candidatos a guardiões.",
        "O direito de os pais adotivos devolverem a criança ao abrigo se ela não demonstrar vocação para esportes de alta renda.",
        "A preferência por famílias que morem fora do Brasil para economizar despesas do sistema judiciário estadual com certidões.",
        "A realização de leilões judiciais onde as crianças são entregues a quem oferecer a maior quantia em dinheiro ao tribunal.",
        "A exigência de que os adotantes sejam parentes consanguíneos de quarto grau mesmo que tenham cometido abusos graves.",
        "O princípio do melhor interesse da criança norteia todo o direito das famílias contemporâneo.\n- **Etapa 1:** Estabelece que o foco de qualquer medida colocatória é a proteção afetiva e material do menor adotando.\n- **Etapa 2:** Subordina as pretensões e expectativas dos adultos às necessidades de afeto, estabilidade e segurança do jovem."
    ),
    (
        49, "dificil",
        "Em 'O Ministério Público atuará como fiscal da ordem jurídica na defesa dos direitos individuais indisponíveis da infância e juventude', o termo 'indisponíveis' significa:",
        "Direitos que não podem ser renunciados, vendidos, negociados ou abandonados nem mesmo pelos próprios titulares ou pais.",
        "Bens materiais que se encontram temporariamente esgotados nos estoques dos órgãos de assistência do município.",
        "Leis que perderam a validade porque os deputados federais não aprovaram o novo plano orçamentário anual da nação.",
        "Processos que foram arquivados em caixas de papelão nas garagens subterrâneas dos tribunais de justiça estaduais.",
        "Recursos financeiros que foram bloqueados pela receita federal em razão de sonegação de tributos aduaneiros.",
        "A indisponibilidade é atributo dos direitos existenciais primordiais.\n- **Etapa 1:** Identifica que bens jurídicos como a vida, a saúde e a dignidade não estão no comércio nem admitem renúncia.\n- **Etapa 2:** Confere ao Ministério Público legitimidade de agir em juízo para restaurar direitos violados mesmo sem queixa."
    ),
    (
        50, "dificil",
        "Considere: 'A competência do Conselho Tutelar não possui caráter jurisdicional; logo, suas decisões têm natureza executivo-protetiva e subordinam-se à revisão dos juízes'. Isso evidencia:",
        "A separação funcional entre zelar pela proteção com medidas administrativas imediatas e julgar conflitos em última instância.",
        "Que o Conselho Tutelar não tem autoridade nenhuma e seus membros podem ser demitidos sumariamente pelo prefeito da cidade.",
        "Que os juízes da comarca devem comparecer aos plantões noturnos do conselho para redigir atas de comparecimento em cartório.",
        "Que a polícia civil deve pedir autorização ao Conselho Tutelar antes de patrulhar as rodovias federais com viaturas armadas.",
        "Que as decisões tomadas pelos conselheiros têm validade máxima e nunca podem ser questionadas em nenhum tribunal do país.",
        "A distinção entre função administrativa e jurisdicional equilibra o sistema de garantias.\n- **Etapa 1:** O Conselho Tutelar atua com rapidez na ponta aplicando medidas de proteção emergenciais cabíveis.\n- **Etapa 2:** O Poder Judiciário mantém a exclusividade da tutela jurisdicional e a palavra final em caso de controvérsia."
    ),
    (
        51, "dificil",
        "Na redação legislativa do ECA, a regra de que 'o acolhimento institucional é medida provisória e excepcional, utilizável como última opção', reflete:",
        "A preferência absoluta pela manutenção do jovem em sua família biológica ou extensa antes de afastá-lo do convívio do lar.",
        "O encerramento imediato de todos os abrigos públicos municipais para cortar custos da administração governamental local.",
        "A obrigação de os adolescentes dormirem na rua caso a prefeitura não tenha prédios disponíveis para o serviço de acolhimento.",
        "A proibição de que jovens órfãos recebam alimentação ou assistência médica enquanto não forem adotados definitivamente.",
        "A transferência automática de qualquer jovem que cometa desobediência doméstica para instituições de reeducação no exterior.",
        "A excepcionalidade da institucionalização preserva os vínculos familiares fundamentais.\n- **Etapa 1:** Reconhece o lar e a família extensa como o ambiente natural e saudável para o crescimento emocional infantil.\n- **Etapa 2:** Trata o abrigo temporário como medida de proteção emergencial, exigindo esforços rápidos para a reintegração."
    ),
    (
        52, "dificil",
        "Ao prever que 'a autoridade judiciária poderá aplicar ao adolescente medidas de liberdade assistida com acompanhamento de orientador pedagógico', a lei prioriza:",
        "O modelo educativo de ressocialização comunitária em meio aberto em detrimento do encarceramento estéril do jovem infrator.",
        "A vigilância ostensiva por seguranças armados que devem escoltar o adolescente até o portão de sua residência particular.",
        "O isolamento do estudante em seu próprio quarto residencial impedindo-o de acessar computadores e falar com familiares.",
        "A imposição de trabalhos exaustivos de capina em terrenos baldios da prefeitura durante os dias de chuva intensa no bairro.",
        "O envio do adolescente para missões diplomáticas no exterior para representar os programas culturais da juventude do país.",
        "A liberdade assistida fortalece vínculos comunitários e a responsabilização cívica positiva.\n- **Etapa 1:** Favorece o acompanhamento multiprofissional contínuo sem privar o jovem de seus laços sociais e familiares.\n- **Etapa 2:** Estimula a reconstrução de seu projeto de vida e o engajamento saudável na vida escolar e no mercado de trabalho."
    ),
    (
        53, "dificil",
        "Considere a afirmação: 'O anonimato de crianças e adolescentes envolvidos em apurações de atos infracionais deve ser preservado pelos meios de comunicação'. Essa diretriz protege:",
        "A dignidade, a integridade moral e a viabilidade de ressocialização do jovem, impedindo a estigmatização pública perene.",
        "A impunidade total de infratores permitindo que eles continuem praticando atos graves sem qualquer processo formal.",
        "O faturamento publicitário dos jornais que preferem publicar fotos de animais silvestres no lugar de notícias locais.",
        "A segurança patrimonial dos donos de emissoras de rádio contra processos trabalhistas ajuizados por repórteres de campo.",
        "A divulgação de dados falsos pelos policiais para evitar que os pais dos jovens descubram as notas obtidas no colégio.",
        "O sigilo de identidade visa à não revitimização e à reintegração social.\n- **Etapa 1:** Protege o jovem do linchamento midiático e do rótulo social destrutivo que aniquila suas chances de futuro.\n- **Etapa 2:** Garante que a apuração ocorra na esfera da legalidade institucional, preservando a intimidade e a dignidade humana."
    ),
    (
        54, "dificil",
        "No artigo 17 do ECA, 'O direito ao respeito consiste na preservação da imagem, da identidade, da autonomia e dos valores'. O termo 'autonomia' refere-se:",
        "Ao reconhecimento progressivo da capacidade do jovem de expressar vontade, participar de decisões e agir como sujeito ético.",
        "À permissão para que as crianças façam o que quiserem sem prestar contas aos pais ou aos professores nas salas de aula.",
        "À obrigação de os estudantes comprarem seus próprios alimentos com salários conquistados em oficinas mecânicas pesadas.",
        "À extinção da autoridade parental assim que o jovem completa onze anos e seis meses de idade em cidades litorâneas.",
        "À isenção total de qualquer regra de trânsito para motoristas que transportam estudantes até as dependências da faculdade.",
        "A autonomia é construída progressivamente na formação moral do indivíduo.\n- **Etapa 1:** Reconhece o jovem como sujeito ativo capaz de emitir opiniões fundamentadas e formular juízos valorativos.\n- **Etapa 2:** Afasta o paternalismo autoritário que silencia a voz da juventude nas deliberações sobre seu próprio destino."
    ),
    (
        55, "dificil",
        "Ao examinar a proibição de 'venda de bebidas alcoólicas, armas e fogos de estampido a menores de dezoito anos', a redação legal atua por meio de:",
        "Normas imperativas de ordem pública e tutela preventiva voltadas a proteger a incolumidade física e a saúde da juventude.",
        "Sugestões comerciais facultativas que os comerciantes podem ignorar quando as vendas mensais estiverem muito fracas.",
        "Regras que visam exclusivamente aumentar os impostos cobrados sobre as mercadorias vendidas nas mercearias dos bairros.",
        "Diretrizes ecológicas voltadas para evitar a fumaça de explosivos em reservas florestais protegidas por leis municipais.",
        "Proibições temporárias que só valem durante o período eleitoral de escolha de prefeitos e vereadores da câmara municipal.",
        "Normas cogentes de segurança e saúde pública têm caráter inderrogável.\n- **Etapa 1:** Fixa interdições absolutas motivadas pela vulnerabilidade biológica e psicológica de indivíduos em desenvolvimento.\n- **Etapa 2:** Criminaliza a conduta do fornecedor para coibir práticas comerciais predatórias que ameaçam a infância."
    ),
    (
        56, "dificil",
        "Em 'A garantia de prioridade compreende a precedência de atendimento nos serviços públicos de relevância pública'. O termo 'precedência' impõe:",
        "O direito de crianças e adolescentes serem atendidos com preferência absoluta em hospitais e repartições sociais governamentais.",
        "Que as crianças devem pagar o dobro do valor cobrado aos adultos para ter acesso rápido às consultas em postos médicos.",
        "A obrigação de os adultos deixarem as salas de espera imediatamente assim que qualquer jovem entrar pela porta principal.",
        "A permissão para que o poder público atenda os jovens apenas nos meses de férias escolares com agendamento pela internet.",
        "Que os diretores de hospitais atendam primeiro seus próprios familiares antes de prestar socorro aos cidadãos da comarca.",
        "A precedência é comando operacional direto de prioridade de socorro.\n- **Etapa 1:** Estabelece prioridade cronológica no acolhimento de urgências e na prestação contínua de serviços essenciais.\n- **Etapa 2:** Obriga os gestores públicos a organizar a infraestrutura administrativa para conferir agilidade à infância."
    ),
    (
        57, "dificil",
        "Considere a afirmação: 'Os direitos proclamados no ECA aplicam-se a todas as crianças sem qualquer discriminação fundada em raça, gênero, crença ou classe social'. Isso consagra:",
        "O Princípio da Igualdade e da Não Discriminação, estabelecendo a universalidade inegociável dos direitos fundamentais da infância.",
        "A obrigatoriedade de todas as crianças frequentarem a mesma congregação religiosa escolhida pela direção da escola municipal.",
        "A permissão para que escolas particulares criem turmas separadas para alunos com base no salário recebido por seus pais.",
        "A exclusão de jovens indígenas das garantias protetivas previstas no estatuto nacional para preservar seus costumes tribais.",
        "A transferência do dever de cuidado unicamente para empresas de segurança privada contratadas pelos condomínios de luxo.",
        "A universalidade é o pilar fundamental dos direitos humanos.\n- **Etapa 1:** Afasta privilégios de berço e veda preconceitos raciais, de credo, sexo ou condição financeira familiar.\n- **Etapa 2:** Garante a idêntica dignidade e a exigibilidade das proteções legais para cada menino e menina no país."
    ),
    (
        58, "dificil",
        "Ao prever que 'a remuneração que o adolescente aprendiz recebe pelo seu trabalho não descaracteriza a sua condição de estudante', a lei garante:",
        "A subordinação da jornada de trabalho à formação escolar, impedindo que o emprego comprometa os estudos e o descanso.",
        "O direito de a empresa pagar apenas metade do salário mínimo e exigir que o jovem trabalhe catorze horas por dia na fábrica.",
        "Que todo o dinheiro do jovem seja recolhido pelo Ministério da Educação para financiar reformas nas faculdades federais.",
        "A proibição de que jovens aprendizes comprem cadernos e livros escolares com os recursos financeiros de seu próprio trabalho.",
        "A dispensa do jovem de comparecer às aulas presenciais caso a empresa precise de mais funcionários na linha de produção.",
        "A aprendizagem profissional tem função primordialmente formativa e emancipatória.\n- **Etapa 1:** Assegura remuneração justa e direitos trabalhistas sem permitir a evasão ou o prejuízo ao rendimento escolar.\n- **Etapa 2:** Submete a atividade produtiva às exigências pedagógicas e ao pleno desenvolvimento intelectual do jovem."
    ),
    (
        59, "dificil",
        "No exame do dispositivo que veda 'qualquer tratamento cruel ou degradante que cause humilhação grave ou ameaça severa', a técnica legislativa emprega adjetivos intensificadores para:",
        "Qualificar o tipo de abuso vedado, delimitando a gravidade da conduta que autoriza a imediata intervenção do Conselho Tutelar.",
        "Permitir que os pais apliquem castigos moderados desde que não deixem hematomas visíveis nos braços dos estudantes da turma.",
        "Sugerir que a humilhação só é punida se for filmada por câmeras digitais profissionais e publicada em portais de notícia.",
        "Autorizar os coordenadores escolares a aplicar suspensões pedagógicas públicas no pátio do colégio com uso de megafones.",
        "Indicar que as humilhações cometidas por colegas de turma não devem ser comunicadas às autoridades da vara da infância.",
        "A adjetivação precisa delimita o tipo penal e administrativo de ilicitude.\n- **Etapa 1:** Identifica a fronteira intransponível da dignidade psíquica, repudiando agressões verbais ou coerções aterrorizantes.\n- **Etapa 2:** Instrumentaliza os órgãos de proteção para agir com rigor protetivo quando houver violação da integridade moral."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a linguagem normativo-jurídica, a arquitetura legal e a relevância cívica do ECA na democracia:",
        "O ECA emprega linguagem prescritiva e impessoal para consagrar a Doutrina da Proteção Integral, tornando a juventude sujeito de direitos inalienáveis amparada com prioridade absoluta.",
        "O ECA é um conjunto de orientações poéticas e informais que os cidadãos podem escolher se desejam ou não seguir no convívio familiar e nas escolas.",
        "O ECA foi criado exclusivamente para punir com prisões rigorosas adolescentes que cometem indisciplinas no interior das salas de aula municipais.",
        "O ECA restringe a responsabilidade pelos direitos da juventude exclusivamente aos diretores de escolas particulares e aos policiais militares da comarca.",
        "O ECA utiliza linguagem com múltiplos sentidos e metáforas literárias para permitir que cada juiz interprete as leis da forma que achar mais lucrativa.",
        "A afirmativa resume com perfeição e precisão técnica a essência do Estatuto da Criança e do Adolescente.\n- **Etapa 1:** Destaca a linguagem técnica: clareza prescritiva, impessoalidade e ancoragem na Doutrina da Proteção Integral.\n- **Etapa 2:** Reafirma a centralidade democrática da lei: consagração de sujeitos de direitos e dever compartilhado com prioridade absoluta."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF89LP17, EF89LP18 | dificuldade: {dif} | objeto: O Estatuto da Criança e do Adolescente (ECA): Leitura Crítica de Textos Legais, Direitos Fundamentais, Deveres e a Linguagem Normativo-Jurídica -->\n"
    q_str += f"**Questão {num:02d}** ({dif.capitalize()}): {stem}\n\n"
    for k in ["a", "b", "c", "d", "e"]:
        q_str += f"{k}) {options[k]}\n"
    q_str += f"\n> **Gabarito:** {target_key.upper()}\n"
    q_str += f">\n> **Resolução:** {res}\n\n---\n"
    formatted_questions.append(q_str)

full_content = header + "\n".join(formatted_questions) + """
## Referências Bibliográficas

1. BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. Lei nº 8.069, de 13 de julho de 1990. Dispõe sobre o Estatuto da Criança e do Adolescente e dá outras providências. Brasília: Diário Oficial da União, 1990.
3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Brasília: MEC, 2018.
4. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
5. GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.
6. MARCUSCHI, Luiz Antônio. *Produção Textual, Análise de Gêneros e Compreensão*. São Paulo: Parábola Editorial, 2008.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 13!")

# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 02
Objeto: Sociolinguística e as Dimensões da Variação Linguística: Variedades de Prestígio e Preconceito Linguístico
Habilidades: EM13LP09, EM13LP10, EM13LGG401, EM13LGG402
Destino: content/medio/volume-unico/lingua-portuguesa/cap-02-sociolinguistica-variacao-linguistica/ebooks/em-lp-c02-obj1-variacao-sociolinguistica-preconceito-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-02-sociolinguistica-variacao-linguistica\ebooks\em-lp-c02-obj1-variacao-sociolinguistica-preconceito-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c02.md"
habilidade = "EM13LP09"
slug_objeto = "sociolinguistica-variacao-linguistica"
ebook_fonte = "em-lp-c02-obj1-variacao-sociolinguistica-preconceito.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Como a Sociolinguística Variacionista, fundada por William Labov, define a variação natural nas línguas humanas?",
        [
            "Como uma heterogeneidade ordenada governada por regras sistemáticas.",
            "Como uma sucessão caótica de falhas causadas pela falta de estudo escolar.",
            "Como uma degeneração moral que destrói a identidade dos povos antigos.",
            "Como um defeito acústico restrito aos falantes de regiões rurais isoladas.",
            "Como um acidente sem nenhuma relação com a sociedade ou com a história."
        ],
        "A",
        "Labov demonstrou que a língua é marcada pela heterogeneidade ordenada: a variação é sistemática, regular e condicionada por fatores linguísticos e sociais."
    ),
    # q02 - B
    (
        "Qual dimensão da variação linguística está associada às diferenças geográficas e regionais entre os falantes?",
        [
            "Variação diacrônica ou histórica.",
            "Variação diatópica ou regional.",
            "Variação diafásica ou estilística.",
            "Variação diastrática ou sociocultural.",
            "Variação morfofonêmica pura."
        ],
        "B",
        "A variação diatópica (do grego dia = através; topos = lugar) refere-se às diferenças espaciais e geográficas da língua."
    ),
    # q03 - C
    (
        "O emprego de termos como 'mandioca', 'aipim' e 'macaxeira' para nomear a mesma raiz no Brasil exemplifica qual fenômeno?",
        [
            "Variação diacrônica de termos arcaicos do latim.",
            "Erro de vocabulário que deve ser combatido pela escola.",
            "Variação diatópica lexical entre regiões do país.",
            "Gíria passageira criada por jovens em redes sociais.",
            "Jargão profissional exclusivo de médicos legistas."
        ],
        "C",
        "A alternância lexical de nomes para o mesmo referente em diferentes regiões do Brasil constitui variação diatópica (geográfica)."
    ),
    # q04 - D
    (
        "A modulação de estilo que um indivíduo realiza entre uma entrevista de emprego e uma conversa com amigos denomina-se:",
        [
            "Variação diatópica territorial.",
            "Variação diacrônica secular.",
            "Variação biológica inata.",
            "Variação diafásica ou situacional.",
            "Variação diastrática involuntária."
        ],
        "D",
        "A variação diafásica é a adaptação estilística que o próprio falante realiza de acordo com a situação comunicativa e o grau de formalidade."
    ),
    # q05 - E
    (
        "As transformações pelas quais a forma cerimoniosa 'Vossa Mercê' evoluiu até o pronome 'você' e 'cê' representam qual dimensão?",
        [
            "Variação diatópica entre capitais do Nordeste.",
            "Variação diafásica restrita ao ambiente médico.",
            "Variação diastrática ligada ao gênero feminino.",
            "Erro gramatical recente das plataformas digitais.",
            "Variação diacrônica ou histórica ao longo dos séculos."
        ],
        "E",
        "A evolução e desgaste fonético de formas linguísticas no decorrer das épocas históricas constitui a variação diacrônica (temporal)."
    ),
    # q06 - B
    (
        "Qual fator social é o principal determinante da chamada variação diastrática da linguagem?",
        [
            "A altitude geográfica da cidade onde o falante reside.",
            "O estrato socioeconômico, a escolarização e o grupo social.",
            "A quantidade de chuva anual registrada na região do país.",
            "O tipo de aparelho de telefone celular utilizado pelo usuário.",
            "A estação do ano em que o ato comunicativo ocorre."
        ],
        "B",
        "A variação diastrática vincula-se à estratificação social: escolaridade, nível de renda, profissão, faixa etária e grupo social."
    ),
    # q07 - C
    (
        "Segundo o sociólogo Pierre Bourdieu, por que determinadas variedades linguísticas recebem o rótulo de prestígio social?",
        [
            "Porque são variedades matematicamente mais lógicas e perfeitas que as outras.",
            "Porque foram reveladas por inspiração divina aos primeiros reis europeus.",
            "Porque pertencem às classes sociais detentoras do poder econômico e político.",
            "Porque possuem um número menor de vogais e consoantes na fala cotidiana.",
            "Porque são faladas exclusivamente por pessoas que vivem no litoral brasileiro."
        ],
        "C",
        "O prestígio de uma variedade decorre de relações históricas de poder: a classe dominante impõe seu modo de falar como padrão legítimo."
    ),
    # q08 - D
    (
        "O linguista Marcos Bagno demonstrou que o preconceito linguístico constitui, em sua essência profunda, qual forma de atitude?",
        [
            "Uma preocupação legítima e nobre com a beleza das artes sonoras.",
            "Um método pedagógico moderno para acelerar a alfabetização de crianças.",
            "Uma exigência da biologia humana para preservar a audição dos jovens.",
            "Uma forma sutil e perversa de discriminação social e regional.",
            "Um conjunto de exercícios de fonoaudiologia para melhorar a dicção."
        ],
        "D",
        "O preconceito linguístico mascara o preconceito social: discrimina-se o falante pobre, periférico ou migrante sob o pretexto de criticar sua gramática."
    ),
    # q09 - E
    (
        "A crença ingênua de que existe um lugar no Brasil onde todos falam o português sem nenhum sotaque corresponde a qual mito?",
        [
            "Ao mito de que os poetas clássicos não conheciam a gramática.",
            "Ao mito da escrita espontânea sem regras de pontuação.",
            "Ao mito de que a língua francesa não possui variação oral.",
            "Ao mito da gramática natural adquirida na infância escolar.",
            "Ao mito da unidade homogênea da língua nacional."
        ],
        "E",
        "Trata-se do mito da unidade: nenhuma língua é homogênea, e todo falante nativo possui sotaque e marcas de sua região e grupo social."
    ),
    # q10 - A
    (
        "Na sociolinguística, qual conceito substitui com rigor científico os julgamentos morais e arbitrários de 'certo' e 'errado'?",
        [
            "O conceito de adequação linguística à situação comunicativa.",
            "A exigência de falar em latim clássico em todos os ambientes.",
            "A proibição de conversar com pessoas de outras regiões do país.",
            "A obrigação de utilizar gírias em audiências solenes da justiça.",
            "A eliminação da norma-padrão de todos os livros didáticos da escola."
        ],
        "A",
        "A linguística moderna substitui a divisão rígida entre 'certo' e 'errado' pelo critério de adequação ao contexto, ao interlocutor e ao gênero do discurso."
    ),
    # q11 - C
    (
        "A célebre 'Metáfora do Guarda-Roupa', formulada pelo linguista Ataliba de Castilho, ensina qual princípio pedagógico?",
        [
            "Que as pessoas devem usar a mesma roupa e a mesma linguagem sempre.",
            "Que a língua formal deve ser jogada fora como roupa velha e rasgada.",
            "Que o falante deve saber escolher o registro adequado para cada ocasião social.",
            "Que os estudantes devem se vestir como gramáticos antigos para ir à escola.",
            "Que a linguagem popular é uma roupa suja que envergonha a família."
        ],
        "C",
        "A metáfora ensina que, assim como escolhemos roupas diferentes para a praia ou para uma cerimônia, devemos modular o registro conforme o ambiente."
    ),
    # q12 - D
    (
        "Na frase popular 'Os menino comeu maçã', qual princípio linguístico universal explica a ausência do 's' em 'menino' e 'comeu'?",
        [
            "Incapacidade do aparelho fonador humano de pronunciar a consoante s.",
            "Falta total de raciocínio lógico no pensamento do falante comum.",
            "Tentativa deliberada de desobedecer às leis do governo republicano.",
            "Aplicação espontânea do princípio de economia e não redundância morfológica.",
            "Imitação involuntária da pronúncia de animais silvestres da floresta."
        ],
        "D",
        "Uma vez marcado o plural no artigo ('Os'), a variedade popular aplica o princípio de economia, tornando dispensável a repetição nos outros termos."
    ),
    # q13 - E
    (
        "O fenômeno fonético popular que transforma 'chiclete' em 'chicrete' ou 'planta' em 'pranta' denomina-se:",
        [
            "Desnasalização vocálica plena.",
            "Palatalização das consoantes dentais.",
            "Aglutinação de radicais nominais.",
            "Hipercorreção da norma culta formal.",
            "Rotacismo fonético histórico."
        ],
        "E",
        "O rotacismo é a troca da lateral /l/ pela vibrante /r/ em encontros consonantais, processo histórico que formou palavras cultas como cravo e brando."
    ),
    # q14 - A
    (
        "Por que o domínio da norma-padrão da escrita é considerado pelos linguistas críticos como um direito de cidadania?",
        [
            "Porque permite o acesso a esferas públicas de poder, concursos e produção acadêmica.",
            "Porque transforma os estudantes em pessoas moralmente superiores aos seus familiares.",
            "Porque impede que o cidadão seja multado pela polícia por falar de modo coloquial.",
            "Porque garante que o indivíduo nunca mais sinta dores de cabeça ao ler livros.",
            "Porque anula todas as diferenças salariais existentes no mercado de trabalho."
        ],
        "A",
        "A norma-padrão é a chave de acesso a recursos administrativos, exames vestibulares, profissões valorizadas e participação política ativa."
    ),
    # q15 - B
    (
        "Como a sociolinguística classifica os vocabulários especializados utilizados por médicos, marinheiros ou advogados?",
        [
            "Como erros lexicográficos que devem ser eliminados da medicina.",
            "Como jargões profissionais ou linguagens técnicas diastráticas.",
            "Como arcaísmos medievais que ninguém mais consegue compreender.",
            "Como gírias infantis que servem apenas para brincadeiras nas ruas.",
            "Como dialetos secretos de grupos criminosos internacionais."
        ],
        "B",
        "Jargões profissionais são subsistemas lexicais técnicos criados para conferir precisão e agilidade à comunicação dentro de uma área de atuação."
    ),
    # q16 - D
    (
        "Qual é o papel da escola republicana perante a variedade linguística materna trazida pelo aluno de sua comunidade?",
        [
            "Ridicularizar a fala comunitária para que o aluno sinta vergonha de sua família.",
            "Ignorar completamente a norma-padrão e ensinar apenas a gíria dos alunos.",
            "Obrigar o estudante a falar em sala de aula imitando locutores de rádio antigos.",
            "Acolher e respeitar a variedade de origem, ampliando seu repertório com a norma culta.",
            "Proibir conversas informais nos horários de recreio e de merenda escolar."
        ],
        "D",
        "A postura pedagógica democrática respeita a identidade cultural do aluno e agrega o domínio da norma-padrão ao seu guarda-roupa verbal."
    ),
    # q17 - E
    (
        "A variação que ocorre entre o sotaque chiado do carioca e o sotaque com 'r' retroflexo do interior paulista é de natureza:",
        [
            "Diacrônica temporal.",
            "Diafásica estilística.",
            "Diastrática profissional.",
            "Sintática estrutural.",
            "Diatópica fonético-fonológica."
        ],
        "E",
        "Diferenças de sotaque e pronúncia vinculadas à região geográfica de nascimento ou moradia do falante são variações diatópicas fonológicas."
    ),
    # q18 - A
    (
        "A ideia preconceituosa de que o português de Portugal é 'puro' e o do Brasil é 'corrompido' ignora qual fato histórico?",
        [
            "Que as línguas indígenas e africanas enriqueceram a identidade do português brasileiro.",
            "Que Portugal proibiu a circulação de livros gramaticais durante todo o período colonial.",
            "Que os brasileiros foram os inventores originais de todos os sons consonantais do latim.",
            "Que os portugueses esqueceram como conjugar verbos após o Tratado de Tordesilhas.",
            "Que a língua falada na Europa nunca passou por nenhuma mudança nos últimos mil anos."
        ],
        "A",
        "O português brasileiro é fruto legítimo da evolução histórica e do contato com matrizes indígenas e africanas, constituindo variedade autônoma e rica."
    ),
    # q19 - B
    (
        "Em uma conversa com amigos pelo celular, usar 'blz' e 'vc' constitui qual tipo de procedimento discursivo?",
        [
            "Um crime de falsificação documental previsto no código penal brasileiro.",
            "Um uso funcional e adequado ao suporte digital e à velocidade da interação informal.",
            "Uma prova irrefutável de que o jovem perdeu a capacidade de raciocinar com lógica.",
            "Uma exigência da Academia Brasileira de Letras para economizar energia da bateria.",
            "Um arcaísmo medieval que era utilizado pelos cavaleiros nas cruzadas antigas."
        ],
        "B",
        "Abreviações e reduções na escrita instantânea digital são plenamente adequadas ao canal e à agilidade exigida pela interação coloquial entre pares."
    ),
    # q20 - C
    (
        "Quando um falante urbano instruído usa a concordância culta na prova e usa gírias no futebol com colegas, ele demonstra:",
        [
            "Dupla personalidade patológica que exige tratamento psicológico imediato.",
            "Falta de caráter por não sustentar a mesma fala em todas as horas do dia.",
            "Alta competência sociolinguística e flexibilidade de adequação contextual.",
            "Desconhecimento completo das regras de acentuação do novo acordo ortográfico.",
            "Incapacidade de se fixar em uma única classe socioeconômica estável."
        ],
        "C",
        "Transitar com naturalidade entre diferentes registros de acordo com a situação de uso é a maior demonstração de maturidade linguística."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Um candidato a emprego responde a uma pergunta técnica em uma entrevista solene usando vocabulário informal e muitas gírias de rua. Qual é a avaliação sociolinguística adequada dessa conduta?",
        [
            "O candidato cometeu um crime contra a pátria que anula seus direitos civis imediatos.",
            "A resposta atesta que o candidato é biologicamente incapaz de exercer qualquer função na empresa.",
            "O candidato falou perfeitamente porque a norma-padrão já não existe no mercado de trabalho.",
            "A empresa deve demitir todos os funcionários que utilizam gírias durante o horário de almoço.",
            "O candidato incorreu em inadequação diafásica, pois a situação formal exigia registro monitorado."
        ],
        "E",
        "A conduta foi inadequada ao contexto institucional (falha diafásica), que cobra autocensura formal e vocabulário monitorado."
    ),
    # q22 - A
    (
        "Analise a seguinte afirmação comum no senso comum: 'O povo brasileiro fala tudo errado porque não lê gramática'. Sob a perspectiva científica da sociolinguística, como se refuta essa tese?",
        [
            "Demonstrando que todo falante nativo domina uma gramática internalizada funcional e coerente.",
            "Argumentando que o português do Brasil foi substituído oficialmente pela língua inglesa no século XIX.",
            "Provando que a leitura de compêndios gramaticais é proibida pelo Ministério da Educação.",
            "Confirmando que apenas os professores universitários possuem a faculdade da linguagem humana.",
            "Afirmando que a gramática normativa não possui nenhuma utilidade em nenhum setor da sociedade."
        ],
        "A",
        "Todo falante nativo possui gramática internalizada plena. O que muitos não tiveram oportunidade de adquirir foi a convenção da norma culta letrada."
    ),
    # q23 - B
    (
        "Considere a fala de um morador rural: 'Nóis vai na roça colhê as espiga de mio'. Qual análise desmonta a visão preconceituosa de que se trata de 'fala sem regras'?",
        [
            "A frase é um exemplo de francês arcaico falado pelos nobres do século dezessete no interior paulista.",
            "A sentença obedece a regras fonéticas e morfológicas regulares e partilhadas pela comunidade de fala.",
            "O locutor cometeu erros aleatórios que nenhuma outra pessoa do mundo conseguiria repetir igual.",
            "A oração comprova que os moradores de zonas rurais não conseguem aprender nomes de plantas.",
            "O enunciado foi inventado por humoristas de televisão para zombar da população do campo."
        ],
        "B",
        "Variedades populares rurais possuem regras morfológicas e fonológicas perfeitamente regulares (simplificação silábica, concordância de núcleo)."
    ),
    # q24 - C
    (
        "Em um romance regionalista do Nordeste, o autor transcreve a fala sertaneja com construções como 'arrespeito de', 'fio' e 'adevogado'. Qual é a função estética e sociolinguística desse recurso?",
        [
            "Comprovar que o autor da obra literária desconhecia as regras ortográficas do idioma nacional.",
            "Ridicularizar a população do sertão para divertir os leitores ricos da capital da república.",
            "Conferir verossimilhança cultural, voz autêntica e representatividade à personagem retratada.",
            "Substituir todos os livros didáticos de gramática por romances de ficção nas escolas públicas.",
            "Eliminar a necessidade de estudar concordância nominal nas aulas de redação do ensino médio."
        ],
        "C",
        "A reprodução literária de variedades populares e regionais confere verossimilhança artística e confere protagonismo à identidade dos sujeitos reais."
    ),
    # q25 - D
    (
        "Ao comparar o latim clássico com a evolução do português, nota-se que o termo latino 'aurum' virou 'ouro', e 'noctem' virou 'noite'. O que essa comparação revela sobre a variação diacrônica?",
        [
            "Que os romanos falavam uma língua defeituosa que os portugueses consertaram séculos depois.",
            "Que a língua portuguesa é a única língua do mundo que sofreu mutações sonoras ao longo do tempo.",
            "Que as transformações fonéticas destroem a capacidade dos seres humanos de pensarem com clareza.",
            "Que a mutação e a simplificação fônica são processos naturais e contínuos de vitalidade linguística.",
            "Que o latim clássico deve ser restabelecido como língua obrigatória no comércio internacional."
        ],
        "D",
        "A história das línguas românicas comprova que a transformação e o desgaste fônico ao longo dos séculos (diacronia) são a regra da vida dos idiomas."
    ),
    # q26 - A
    (
        "Observe o anúncio de vestibular: 'O curso que você precisa para conquistar o futuro dos seus sonhos está aqui'. No português culto prescritivo tradicional, qual ajuste de regência seria exigido?",
        [
            "Inserção da preposição 'de' antes do pronome relativo: 'O curso de que você precisa...'.",
            "Substituição do verbo 'precisar' pelo verbo 'haver' na terceira pessoa do plural.",
            "Eliminação do pronome 'você' por ser considerado um vocábulo de baixo calão social.",
            "Inclusão de um pronome oblíquo no início absoluto da frase comercial de rua.",
            "Substituição da palavra 'futuro' por um substantivo abstrato terminado em consoante."
        ],
        "A",
        "O verbo precisar rege preposição 'de' (precisar de algo). Na norma culta escrita formal, essa preposição antepõe-se ao pronome relativo ('de que')."
    ),
    # q27 - B
    (
        "Por que o preconceito contra o sotaque nordestino nas grandes capitais do Sudeste não é um fenômeno puramente gramatical?",
        [
            "Porque os nordestinos utilizam um alfabeto diferente com símbolos que não existem no latim.",
            "Porque está ancorado em estigmas históricos de desigualdade regional e migração de mão de obra.",
            "Porque a constituição brasileira autoriza piadas regionais em programas humorísticos de televisão.",
            "Porque o clima árido do semiárido impede a circulação de ar pela cavidade bucal dos falantes.",
            "Porque os gramáticos de Portugal declararam o sotaque paulistano como o único padrão do planeta."
        ],
        "B",
        "O estigma contra o sotaque nordestino reflete o preconceito social contra fluxos migratórios e a assimetria econômica e política histórica do país."
    ),
    # q28 - C
    (
        "Um jovem médico atende um paciente idoso do meio rural e, para explicar o tratamento, diz: 'O senhor está com uma isquemia transitória no miocárdio decorrente de ateromatose severa'. Como avaliar essa interação?",
        [
            "O médico agiu com extrema excelência porque médicos nunca devem falar com pessoas simples.",
            "O paciente deve ser responsabilizado por não ter cursado uma faculdade de medicina antes da consulta.",
            "Houve falha grave de adequação diafásica, pois o jargão técnico bloqueou a compreensão terapêutica.",
            "O médico cometeu um erro de concordância verbal que invalida o diploma emitido pela universidade.",
            "A linguagem técnica é o único meio pelo qual a cura de doenças cardíacas pode ser alcançada no país."
        ],
        "C",
        "O jargão técnico é adequado entre pares médicos, mas sua aplicação com um paciente leigo gera ruído e viola a necessidade de clareza terapêutica."
    ),
    # q29 - D
    (
        "Em um fórum da internet sobre videogames, um usuário escreve: 'O boss dropou um item lendário muito apelão'. Qual é a classificação desse registro?",
        [
            "Arcaísmo do século dezesseis herdado das crônicas de Pero Vaz de Caminha.",
            "Norma culta jornalística formal recomendada para artigos do Supremo Tribunal Federal.",
            "Dialeto regional diatópico exclusivo de pescadores tradicionais do litoral baiano.",
            "Jargão sociocultural diastrático próprio de uma comunidade jovem de jogadores digitais.",
            "Erro de tradução automática que não possui nenhum significado inteligível entre falantes."
        ],
        "D",
        "Expressões como 'boss', 'dropou' e 'apelão' formam o léxico específico (jargão e gírias) da comunidade de jogos eletrônicos (variação diastrática)."
    ),
    # q30 - E
    (
        "Analise a oração: 'A gente fomos no cinema ontem'. Por que a linguística descritiva identifica uma concordância lógica nessa construção popular?",
        [
            "Porque a palavra 'cinema' exige que todos os verbos da frase fiquem na primeira pessoa do plural.",
            "Porque a oração é uma cópia literal de provérbios latinos encontrados nas ruínas da cidade de Roma.",
            "Porque os pronomes retos no português devem sempre terminar com a consoante s no final.",
            "Porque o verbo 'ir' é um verbo defectivo que não aceita conjugação no singular em dias de semana.",
            "Porque o falante realiza uma concordância ideológica (silepse), associando o sentido plural de 'a gente' a 'fomos'."
        ],
        "E",
        "Trata-se de uma concordância por atração semântica (silepse de número): o pronome coletivo 'a gente' carrega valor de 'nós', atraindo o verbo 'fomos'."
    ),
    # q31 - B
    (
        "Qual é o impacto social do preconceito linguístico quando praticado por profissionais de recursos humanos em entrevistas de contratação?",
        [
            "Estimula os candidatos excluídos a comprarem dicionários caros de língua francesa antiga.",
            "Atua como filtro de exclusão econômica que perpetua barreiras contra classes populares.",
            "Garante que as empresas contratem apenas gênios matemáticos capazes de criar novas tecnologias.",
            "Obriga os jovens da periferia a mudarem de país para conseguirem vagas de trabalho dignas.",
            "Comprova que a gramática normativa é uma invenção sem relação com a divisão de classes."
        ],
        "B",
        "O preconceito linguístico funciona como barreira invisível de classe social, barrando candidatos não por incompetência, mas pela sua origem sociocultural."
    ),
    # q32 - C
    (
        "Ao analisar letras de funk paulista e de rap nacional, linguistas destacam a riqueza de recursos expressivos inovadores. Qual atitude respeita a BNCC?",
        [
            "Banir as músicas das escolas por considerá-las desprovidas de valor cultural para os jovens.",
            "Exigir que os cantores de rap façam cursos obrigatórios de métrica clássica parnasiana.",
            "Reconhecer esses gêneros como manifestações legítimas de identidade, denúncia e criatividade linguística.",
            "Obrigar as gravadoras a corrigirem a concordância de todas as músicas populares do país.",
            "Afirmar que a música popular brasileira acabou após a morte dos compositores da época colonial."
        ],
        "C",
        "A BNCC determina o reconhecimento da cultura juvenil periférica como patrimônio cultural vivo dotado de potência expressiva e valor discursivo."
    ),
    # q33 - D
    (
        "Considere a placa artesanal de beira de estrada: 'Vende-se quejo fresco e mió da terra'. O que a leitura dessa placa revela ao viajante consciente?",
        [
            "Que o produtor rural não tem capacidade de produzir queijos saborosos para o consumo humano.",
            "Que a placa deve ser destruída pela polícia rodoviária por violar a constituição federal do país.",
            "Que a língua escrita só deve ser permitida para cidadãos portadores de diploma universitário.",
            "Que a mensagem cumpriu plenamente seu papel informativo e comercial no contexto de circulação.",
            "Que o vendedor de queijos pretendia pregar uma peça nos motoristas que trafegam na rodovia."
        ],
        "D",
        "A placa cumpriu plenamente sua eficácia comunicativa no contexto: informar com clareza o produto à venda, sendo a ortografia não escolarizada reflexo social."
    ),
    # q34 - E
    (
        "Em um tribunal, o juiz repreende duramente uma testemunha humilde que disse 'vi ele roubando a cerca'. Que problema ético se manifesta nessa cena?",
        [
            "O juiz demonstrou erudição ao impedir que pessoas sem instrução formal falem a verdade em juízo.",
            "A testemunha cometeu perjúrio porque o pronome 'ele' não pode ser utilizado diante de cercas.",
            "O tribunal comprovou que a justiça brasileira trata todos os cidadãos com igualdade absoluta.",
            "A testemunha deveria ter redigido o depoimento em versos livres antes de entrar na sala de audiência.",
            "O juiz usou a gramática como instrumento de intimidação autoritária e violência simbólica."
        ],
        "E",
        "Usar a norma culta como ferramenta de constrangimento e silenciamento contra pessoas vulneráveis ilustra o conceito de violência simbólica de Bourdieu."
    ),
    # q35 - A
    (
        "Por que as línguas não possuem variedades intrinsecamente 'feias' ou 'bonitas' do ponto de vista da ciência linguística?",
        [
            "Porque juízos estéticos sobre sons linguísticos são construções sociais e ideológicas subjetivas.",
            "Porque todas as línguas do mundo descendem diretamente do hebraico falado na antiguidade.",
            "Porque a ciência não estuda os sons vocálicos ou consonantais emitidos pela garganta humana.",
            "Porque as cordas vocais de todas as raças humanas vibram exatamente no mesmo tom musical afinado.",
            "Porque a beleza de um idioma é determinada pela quantidade de dinheiro que o país exporta."
        ],
        "A",
        "A linguística demonstrou que classificar uma pronúncia como 'feia' ou 'bonita' é projeção de julgamentos sociais sobre os grupos que a utilizam."
    ),
    # q36 - C
    (
        "Em qual das alternativas a concordância nominal obedece rigorosamente às exigências da norma-padrão para redações formais?",
        [
            "A diretoria adquiriu três computador novo para o laboratório de pesquisas da faculdade.",
            "Ficou evidente na reunião que havia bastantes motivos para comemorar os lucros da firma.",
            "A diretoria adquiriu três computadores novos para o laboratório de pesquisas da faculdade.",
            "Seguem anexo as tabelas com os nomes dos candidatos aprovados no exame seletivo da empresa.",
            "Os professores e os alunos ficaram meio preocupados com as notícias que chegaram da capital."
        ],
        "C",
        "A alternativa C apresenta concordância nominal plena ('três computadores novos') conforme prescreve a norma-padrão formal."
    ),
    # q37 - D
    (
        "Um imigrante haitiano recém-chegado ao Brasil é zombado no trabalho pelo seu modo de falar português. Esse ato configura qual tipo de violência?",
        [
            "Uma discordância puramente técnica sobre as origens do latim vulgar na Península Ibérica.",
            "Um exercício de liberdade de expressão assegurado pelas leis trabalhistas internacionais vigentes.",
            "Um incentivo pedagógico saudável para que o trabalhador procure uma escola pública noturna.",
            "Uma manifestação de xenofobia aliada ao preconceito linguístico contra falantes estrangeiros.",
            "Uma homenagem à diversidade cultural que acolhe os refugiados de maneira fraterna e solidária."
        ],
        "D",
        "Zombar da fala de migrantes e refugiados articula preconceito linguístico, xenofobia e discriminação social, ferindo direitos humanos fundamentais."
    ),
    # q38 - E
    (
        "Ao ler um texto medieval escrito em português arcaico (como as cantigas trovadorescas), qual atitude analítica o estudante deve adotar?",
        [
            "Considerar o autor um ignorante por não ter seguido as regras do Novo Acordo Ortográfico de 1990.",
            "Corrigir as cantigas substituindo todos os versos medievais por parágrafos de redação do ENEM.",
            "Afirmar que a língua medieval portuguesa era uma farsa inventada por monges da igreja católica.",
            "Proibir a leitura de textos medievais nas universidades para evitar contaminação da norma atual.",
            "Reconhecer que se trata de uma fase histórica diferente da língua, dotada de coerência interna própria."
        ],
        "E",
        "Textos históricos devem ser compreendidos em sua própria dimensão diacrônica, sem anacronismos ou cobrança de padrões ortográficos contemporâneos."
    ),
    # q39 - A
    (
        "O emprego do pronome oblíquo no início de frase ('Me ajuda aqui') é consagrado na fala brasileira. Como agir em uma redação de concurso?",
        [
            "Reestruturar a frase na norma-padrão ('Ajude-me' ou com sujeito explícito anteposto 'Você me ajuda').",
            "Manter a próclise inicial e processar a banca examinadora por preconceito linguístico regional.",
            "Escrever a redação inteira em latim arcaico para demonstrar erudição superior aos avaliadores.",
            "Eliminar todos os pronomes do texto dissertativo para evitar qualquer risco de desvio formal.",
            "Desistir de prestar o concurso público por considerar a gramática uma ferramenta opressora."
        ],
        "A",
        "Em exames formais e concursos, a prudência de cidadania orienta adaptar a sintaxe à convenção cobrada pela banca avaliadora (ênclise ou sujeito anteposto)."
    ),
    # q40 - B
    (
        "Por que o conceito laboviano de 'heterogeneidade ordenada' foi uma revolução nos estudos da linguagem no século vinte?",
        [
            "Porque provou que a língua escrita não precisa de nenhuma regra gramatical para ser ensinada.",
            "Porque demonstrou cientificamente que a variação linguística não é erro aleatório, mas um sistema regular.",
            "Porque determinou que todos os países que falam português deveriam ter exatamente as mesmas leis.",
            "Porque aboliu o ensino de línguas estrangeiras em todas as escolas e universidades do mundo.",
            "Porque convenceu os governos a demitirem todos os professores de língua materna das escolas públicas."
        ],
        "B",
        "Labov rompeu com a visão preconceituosa que via a fala popular como caos, provando que a variação obedece a regras probabilísticas e sociais precisas."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Analise a decisão de uma grande universidade que incluiu em seu vestibular letras de canções de rap e clássicos da literatura colonial. Sob a perspectiva da sociolinguística crítica, qual é o sentido político e educacional dessa medida?",
        [
            "Rebaixar a exigência acadêmica do exame para facilitar a entrada de candidatos despreparados.",
            "Declarar que a literatura dos séculos passados não possui nenhum valor estético ou histórico para o país.",
            "Obrigar todos os estudantes universitários a abandonarem os estudos de ciências exatas e tecnologia.",
            "Reconhecer a legitimidade de múltiplas matrizes discursivas e democratizar o patrimônio cultural avaliado.",
            "Transformar o vestibular em um evento puramente comercial de venda de ingressos para shows musicais."
        ],
        "D",
        "- **Etapa 1:** Compreender que a matriz tradicional de vestibulares historicamente legitimava apenas o cânone literário das classes dominantes.\n- **Etapa 2:** Concluir que incluir o rap ao lado de clássicos consagra a diversidade das manifestações culturais brasileiras e rompe com o elitismo do cânone monolítico."
    ),
    # q42 - E
    (
        "Considere a proposta legislativa de determinados parlamentares que pretendiam proibir o uso de gírias e palavras estrangeiras em repartições públicas sob pena de demissão. Como a ciência sociolinguística julga esse tipo de iniciativa jurídica?",
        [
            "Como uma medida brilhante que salvará a língua portuguesa de desaparecer no século vinte e um.",
            "Como um projeto moderno que tornará o Brasil o país mais rico e desenvolvido de todo o planeta.",
            "Como uma exigência obrigatória dos tratados internacionais de cooperação econômica e social.",
            "Como uma ação pedagógica que facilitará a vida de milhões de famílias que procuram postos de saúde.",
            "Como uma postura purista e autoritária que desconhece a dinâmica viva e imparável da evolução das línguas."
        ],
        "E",
        "- **Etapa 1:** Recordar que tentativas de controlar a língua por decreto de lei ocorrem ciclicamente na história (purismo nacionalista ingênuo).\n- **Etapa 2:** Analisar que a língua é patrimônio imaterial dinâmico dos falantes, sendo cientificamente inviável e socialmente autoritário tentar congelar seu léxico por meio de coerção estatal."
    ),
    # q43 - A
    (
        "Analise o rotacismo histórico que transformou o latim 'blandu' no português 'brando' e 'clavu' no português 'cravo'. Ao mesmo tempo, a sociedade estigmatiza o falante humilde que diz 'chicrete'. Qual contradição sociológica essa comparação evidencia?",
        [
            "Evidencia que a aceitação de uma mudança fônica depende do prestígio da classe que a emprega, e não da fonética em si.",
            "Demonstra que o latim era uma língua corrompida que nenhum falante moderno consegue compreender na Europa.",
            "Comprova que as pessoas que dizem cravo cometeram um erro crasso que a academia precisa corrigir urgentemente.",
            "Mostra que as regras de pronúncia do português brasileiro foram criadas por matemáticos no século dezenove.",
            "Revela que o povo humilde tem mais facilidade biológica para pronunciar sons vibrantes que as classes ricas."
        ],
        "A",
        "- **Etapa 1:** Notar que o fenômeno fonológico é estritamente o mesmo nos dois casos (troca de consoante lateral por vibrante em encontro consonantal).\n- **Etapa 2:** Perceber a contradição: quando o rotacismo foi praticado pelas elites letradas históricas virou padrão culto; quando praticado pelo povo hoje é chamado de ignorância."
    ),
    # q44 - B
    (
        "Em uma audiência judicial trabalhista, um trabalhador braçal analfabeto tenta relatar as horas extras que cumpriu. O juiz interrompe a fala a cada instante para exigir que ele 'fale em bom português'. De acordo com os direitos humanos e a linguística, qual é a consequência dessa atitude?",
        [
            "O trabalhador aprende a conjugar verbos irregulares e agradece ao magistrado pela generosa lição de gramática.",
            "A atitude constrange a testemunha, cerceia o direito à ampla defesa e perpetua a exclusão judiciária dos vulneráveis.",
            "A audiência ganha velocidade e eficácia jurídica porque juízes não devem perder tempo ouvindo pessoas do povo.",
            "A sentença final se torna mais justa porque foi redigida exclusivamente em latim jurídico arcaico do império.",
            "O magistrado cumpre com perfeição o código de ética da magistratura que exige expulsar testemunhas simples."
        ],
        "B",
        "- **Etapa 1:** Analisar o espaço judiciário como ambiente de alta tensão e desigualdade de poder institucional.\n- **Etapa 2:** Identificar que a exigência pedante de adequação culta contra uma pessoa vulnerável viola a dignidade humana e bloqueia o acesso à justiça material."
    ),
    # q45 - C
    (
        "Considere o fenômeno da 'hipercorreção', no qual um falante inseguro, com medo de cometer desvios populares, diz 'estrupo' em vez de 'estupro' ou 'poblema' em vez de 'problema'. Sob o prisma da sociolinguística, o que esse comportamento revela?",
        [
            "Uma deficiência neurológica grave no processamento das sílabas complexas da língua materna.",
            "A vontade consciente de desrespeitar os professores de redação e os dicionários da língua culta.",
            "A pressão social coercitiva e o pavor de ser estigmatizado pelo preconceito linguístico da sociedade.",
            "A prova definitiva de que as pessoas que não têm dinheiro nunca conseguem aprender a falar palavras difíceis.",
            "O efeito da ingestão de alimentos com excesso de agrotóxicos na fala de populações periféricas."
        ],
        "C",
        "- **Etapa 1:** Definir hipercorreção: o falante tenta aplicar uma regra culta fora de seu ambiente legítimo por medo do estigma.\n- **Etapa 2:** Compreender que esse fenômeno é sintoma direto da opressão social do preconceito linguístico, que gera insegurança verbal extrema no sujeito."
    ),
    # q46 - E
    (
        "Em um romance modernista de 1930 como 'Vidas Secas', de Graciliano Ramos, o vaqueiro Fabiano quase não fala, e quando o faz emite 'exclamações guturais e sons ríspidos'. Qual crítica social o autor constrói por meio da caracterização linguística da personagem?",
        [
            "A demonstração de que os trabalhadores do campo não possuem sentimentos humanos ou laços familiares.",
            "A defesa da tese de que a seca nordestina foi provocada pela falta de escolas de gramática no sertão.",
            "A prova de que os vaqueiros deveriam ter sido substituídos por máquinas a vapor no século vinte.",
            "O elogio à ignorância como a forma mais pura e santa de convivência comunitária no interior do país.",
            "A denúncia de que a exclusão econômica e o latifúndio desumanizam o homem, roubando-lhe o direito à palavra."
        ],
        "E",
        "- **Etapa 1:** Analisar a condição de extrema miséria e opressão vivida por Fabiano perante o patrão e o soldado amarelo.\n- **Etapa 2:** Concluir que a mudez e a quase animalização verbal de Fabiano simbolizam a privação histórica da cidadania e da linguagem imposta ao sertanejo oprimido."
    ),
    # q47 - A
    (
        "Analise a influência das línguas bantas (como o Quimbundo e o Quicongo) e do Iorubá no português brasileiro. Por que o desconhecimento dessa herança africana alimenta o preconceito linguístico e racial no país?",
        [
            "Porque mascara a matriz civilizatória afro-brasileira, associando desvios da norma lusitana à inferioridade cultural.",
            "Porque os brasileiros acreditam que todas as palavras de origem africana foram eliminadas da língua no século dezoito.",
            "Porque a constituição federal proíbe o estudo de vocábulos de matriz africana nos livros escolares de ensino médio.",
            "Porque a África é um continente que nunca utilizou linguagens verbais para organizar suas sociedades comunitárias.",
            "Porque os povos africanos escravizados no Brasil falavam fluentemente o latim clássico dos imperadores de Roma."
        ],
        "A",
        "- **Etapa 1:** Reconhecer a profunda fecundação do português brasileiro pelo contato com línguas africanas (vocabulário como caçula, moleque, fofoca, melodia e sintaxe).\n- **Etapa 2:** Perceber que o racismo estrutural desqualifica essas marcas, tratando como 'erro' construções que nasceram do encontro cultural dessas matrizes."
    ),
    # q48 - B
    (
        "Considere a atitude de uma família de classe média alta que repreende o filho adolescente por usar termos da cultura hip-hop como 'tá ligado' ou 'fechou'. De que maneira a teoria sociolinguística analisa esse conflito geracional e social?",
        [
            "Como uma prova de que os jovens da nova geração estão perdendo a faculdade biológica de falar a língua nativa.",
            "Como uma disputa de capitais culturais em que a família defende marcadores de distinção de classe social.",
            "Como um dever cívico obrigatório previsto no estatuto da criança e do adolescente para preservar o idioma.",
            "Como uma recomendação dos médicos pediatras para impedir que os jovens tenham problemas de dicção.",
            "Como uma evidência de que a cultura hip-hop é um gênero exclusivo de criminosos que vivem fora das cidades."
        ],
        "B",
        "- **Etapa 1:** Lembrar o conceito de 'distinção social' de Pierre Bourdieu (a linguagem como marcador de fronteira entre grupos socioeconômicos).\n- **Etapa 2:** Analisar que a censura familiar visa proteger o capital simbólico da elite, evitando que o jovem adote marcas linguísticas associadas à periferia urbana."
    ),
    # q49 - C
    (
        "Um professor de cursinho preparatório para o vestibular afirma em sala: 'Aqui nós ensinamos o português de verdade; o que o povo fala na rua é lixo'. Como avaliar essa declaração sob a ética docente e científica?",
        [
            "Uma postura exemplar e correta que todos os professores de redação deveriam adotar em suas aulas.",
            "Um conselho prudente que ensina os estudantes a terem nojo das pessoas pobres de sua própria comunidade.",
            "Uma manifestação criminosa de preconceito linguístico que agride a dignidade da maioria da população brasileira.",
            "Uma exigência do Ministério da Educação para garantir que os alunos tirem nota mil na prova dissertativa do ENEM.",
            "Um método pedagógico baseado nas mais recentes pesquisas de neurociência cognitiva internacional."
        ],
        "C",
        "- **Etapa 1:** Confrontar a frase com a ética humanística da BNCC e as descobertas incontestáveis da linguística moderna.\n- **Etapa 2:** Concluir que desqualificar a variedade materna de milhões de cidadãos como 'lixo' é violência simbólica pura, elitismo e pedagogia do ódio."
    ),
    # q50 - D
    (
        "Analise a oração interrogativa popular: 'Cadê o livro que eu deixei ele em cima da mesa?'. Pela norma culta prescritiva, o pronome 'ele' é considerado redundante (pleonástico). Qual é a explicação funcional para o surgimento do chamado 'pronome lembrete'?",
        [
            "O falante possui memória fraca e esquece o nome do livro durante a formulação da oração interrogativa.",
            "A frase é uma cópia defeituosa de provérbios franceses traduzidos por computadores na internet moderna.",
            "O pronome 'ele' foi inserido acidentalmente por um vício fonético semelhante à tosse ou ao soluço humano.",
            "O pronome lembrete alivia a carga cognitiva do interlocutor, recuperando o referente direto na oração subordinada.",
            "A língua portuguesa falada no Brasil baniu o uso de pronomes relativos de todas as suas variedades populares."
        ],
        "D",
        "- **Etapa 1:** Reconhecer a estrutura com pronome lembrete (*resumptive pronoun*): o falante introduz 'que' e retoma o objeto com 'ele'.\n- **Etapa 2:** Entender que na modalidade oral essa estratégia é altamente funcional para a memória imediata do ouvinte, mantendo a coerência sem esforço de decodificação."
    ),
    # q51 - A
    (
        "Em debates sobre a diversidade linguística na escola, alguns críticos alegam que valorizar as variedades populares impede os alunos de aprenderem a norma culta. Como a pedagogia sociolinguística crítica responde a essa objeção?",
        [
            "Mostrando que reconhecer o valor da língua materna gera autoestima e segurança cognitiva para dominar a norma-padrão.",
            "Concordando com a crítica e defendendo a volta de castigos físicos para estudantes que cometerem erros de concordância.",
            "Propondo que as aulas de língua portuguesa sejam ministradas exclusivamente em silêncio por meio de gestos.",
            "Afirmando que a norma culta deve ser abolida dos vestibulares para que todos tirem a nota máxima sem estudar.",
            "Declarando que as crianças das periferias urbanas não possuem capacidade intelectual para aprender gramática."
        ],
        "A",
        "- **Etapa 1:** Analisar o impacto psicológico da escola tradicional autoritária (insegurança linguística e silenciamento do aluno humilde).\n- **Etapa 2:** Concluir que a abordagem dialógica decolonial empodera o sujeito, permitindo que ele aprenda a norma culta como ferramenta aditiva, sem vergonha de sua raiz."
    ),
    # q52 - B
    (
        "Analise a variação diatópica no tratamento com 'tu' e 'você' no território nacional. Por que o uso de 'tu vai' no Sul e em partes do litoral não pode ser rotulado como ignorância gramatical?",
        [
            "Porque os moradores dessas regiões possuem autorização judicial do Supremo Tribunal Federal para cometerem desvios.",
            "Porque representa um estágio legítimo da evolução pronominal no qual o pronome tu assumiu a flexão verbal de terceira pessoa.",
            "Porque a palavra 'vai' deixou de ser um verbo na língua portuguesa e virou uma interjeição de surpresa cotidiana.",
            "Porque os falantes do Sul desconhecem a existência de outras pessoas gramaticais além da primeira pessoa do singular.",
            "Porque a gramática normativa de Portugal considera a forma 'tu vai' como a mais bela e nobre de todas as conjugações."
        ],
        "B",
        "- **Etapa 1:** Observar que o pronome 'você' migrou de forma cerimoniosa para segunda pessoa sem alterar a desinência verbal de terceira pessoa.\n- **Etapa 2:** Compreender que o 'tu' seguiu o mesmo vetor analógico em vastas regiões do país ('tu vai', 'tu viu'), consolidando um subsistema morfossintático consistente."
    ),
    # q53 - C
    (
        "Em um processo eleitoral, um candidato da elite zomba do adversário de origem popular por pronunciar 'pobrema' em vez de 'problema'. Sob a ótica da sociologia política, qual estratégia discursiva está em jogo?",
        [
            "Um debate filosófico profundo e elevado sobre a etimologia grega das palavras que regem a economia pública.",
            "A tentativa inocente de ensinar gramática ao adversário para melhorar a qualidade dos debates eleitorais na TV.",
            "O deslocamento do debate programático de ideias para um ataque moral que desqualifica a origem social do oponente.",
            "A comprovação científica de que governantes que pronunciam problemas com 'r' nunca cometem desvios de recursos.",
            "Uma encenação teatral comemorativa dos quinhentos anos da chegada da esquadra de Pedro Álvares Cabral ao Brasil."
        ],
        "C",
        "- **Etapa 1:** Identificar a tática retórica da falácia *ad hominem* combinada com o preconceito linguístico de classe.\n- **Etapa 2:** Perceber que ridicularizar a fala do oponente serve para desviar a atenção pública de seus projetos e despertar o preconceito social do eleitorado elitizado."
    ),
    # q54 - D
    (
        "Considere a riqueza lexical do português brasileiro no campo das plantas e da culinária, com termos de matriz indígena como 'abacaxi', 'caju', 'tapioca' e 'pipoca'. O que esses vocábulos comprovam sobre o contato linguístico histórico?",
        [
            "Que os colonizadores portugueses impuseram sua língua sem receber nenhuma influência dos povos originários.",
            "Que as palavras de origem indígena foram banidas dos dicionários contemporâneos pelo Novo Acordo Ortográfico.",
            "Que os povos indígenas do Brasil não sabiam como nomear os frutos e raízes da fauna e da flora da floresta tropical.",
            "Que a língua dos povos Tupinambá e Guarani nomeou com extrema precisão a realidade material desconhecida pelos europeus.",
            "Que as línguas indígenas foram inventadas no século vinte para serem utilizadas exclusivamente na indústria turística."
        ],
        "D",
        "- **Etapa 1:** Recordar que os colonizadores europeus desconheciam a natureza tropical e seus alimentos nativos.\n- **Etapa 2:** Concluir que a absorção massiva de étimos tupis e guaranis comprova a sofisticação botânica e o protagonismo civilizatório indígena na formação da identidade nacional."
    ),
    # q55 - E
    (
        "Ao redigir uma carta formal de reclamação para o diretor de uma empresa de transporte público, qual postura garante a máxima eficácia cidadã do texto?",
        [
            "Empregar gírias juvenis das redes sociais digitais para tornar a reclamação divertida para a diretoria.",
            "Utilizar termos em latim arcaico que impeçam a equipe de atendimento ao cliente de compreender a queixa.",
            "Ameaçar o diretor com agressões físicas verbais para demonstrar coragem e valentia diante da empresa.",
            "Escrever o documento rimado em versos livres para disputar um prêmio de poesia promovido pela viação.",
            "Adotar a norma-padrão com clareza, objetividade factual e respeito às convenções epistolares de civilidade."
        ],
        "E",
        "- **Etapa 1:** Avaliar o gênero 'carta formal de reclamação' e suas condições de circulação (esfera administrativa e de defesa do consumidor).\n- **Etapa 2:** Entender que a obediência à norma culta confere seriedade jurídica, clareza probatória e poder persuasivo à reivindicação do cidadão."
    ),
    # q56 - B
    (
        "Analise a presença de arcaísmos linguísticos no vocabulário jurídico brasileiro (como 'o parquet', 'o writ', 'data venia'). Qual crítica a sociolinguística e a cidadania democrática formulam contra esse pedantismo excessivo?",
        [
            "Elogiam a prática por transformar as sentenças em charadas divertidas para a população que procura os tribunais.",
            "Denunciam que o uso de arcaísmos afasta o cidadão comum da justiça, transformando a lei em um monopólio hermético de casta.",
            "Defendem que todos os brasileiros deveriam ser obrigados a fazer cursos de latim para poderem registrar boletins de ocorrência.",
            "Afirmam que a língua jurídica não é um código verbal humano, mas uma invenção de computadores quânticos.",
            "Consideram que o pedantismo jurídico é a forma mais eficaz de combater a corrupção nos poderes da república."
        ],
        "B",
        "- **Etapa 1:** Analisar o impacto social do 'juridiquês' rebuscado nas relações entre o Poder Judiciário e a sociedade civil.\n- **Etapa 2:** Concluir que a blindagem da linguagem jurídica por arcaísmos pedantes impede a compreensão democrática dos cidadãos sobre seus próprios direitos básicos."
    ),
    # q57 - C
    (
        "Em uma pesquisa sociolinguística quantitativa na periferia de Salvador, constatou-se que a concordância verbal de terceira pessoa do plural é mais frequente entre mulheres jovens escolarizadas que entre homens idosos. Que conclusão teórica se extrai desses dados empíricos?",
        [
            "Que as mulheres idosas deveriam ser impedidas de conversar com os jovens nos espaços públicos da cidade.",
            "Que a cidade de Salvador não possui regras de concordância verbal em nenhuma de suas escolas ou faculdades.",
            "Que variáveis sociais como gênero, faixa etária e escolarização condicionam sistematicamente as taxas de uso das variantes.",
            "Que os homens idosos da Bahia decidiram voluntariamente abolir a língua portuguesa de suas casas de moradia.",
            "Que as pesquisas sociolinguísticas não possuem rigor científico porque analisam falantes do mundo real."
        ],
        "C",
        "- **Etapa 1:** Recuperar a metodologia quantitativa laboviana de cruzamento de variáveis linguísticas e extralinguísticas.\n- **Etapa 2:** Concluir que os dados empíricos comprovam a correlação direta entre fatores sociais (escolarização, juventude, gênero) e a adesão a variantes prestigiadas."
    ),
    # q58 - D
    (
        "Considere o anúncio governamental veiculado em emissoras públicas de rádio e TV: 'Lugar de mulher é onde ela quiser. Violência doméstica é crime: denuncie pelo Ligue 180'. Por que a clareza e a simplicidade da redação são fundamentais nessa peça?",
        [
            "Porque as mulheres brasileiras não sabem decodificar palavras com mais de três sílabas no cotidiano.",
            "Porque os governos são proibidos de utilizar a norma-padrão em campanhas de conscientização cidadã nacional.",
            "Porque o Ligue 180 é um serviço telefônico pago que cobra tarifas altíssimas por minuto de conversa gravada.",
            "Porque a mensagem precisa atingir todas as camadas sociolinguísticas da população com eficácia e rapidez máxima.",
            "Porque os criadores de propagandas governamentais são obrigados a rimar todas as frases dos comerciais."
        ],
        "D",
        "- **Etapa 1:** Avaliar o alcance universal exigido por uma campanha de utilidade pública contra o feminicídio e a violência de gênero.\n- **Etapa 2:** Entender que a linguagem direta, sem rebuscamentos e com acessibilidade máxima garante que mulheres de todas as classes e regiões compreendam e busquem socorro."
    ),
    # q59 - E
    (
        "Ao examinar a obra de Guimarães Rosa, observa-se que o autor funde o linguajar sertanejo de Minas Gerais com o grego arcaico e o latim clássico. Como essa técnica poética dialoga com a variação linguística?",
        [
            "Demonstrando que Guimarães Rosa não sabia escrever e precisava copiar frases de pessoas que encontrava na roça.",
            "Provando que a literatura brasileira deve ser escrita exclusivamente em dialetos medievais incompreensíveis.",
            "Obrigando as escolas de ensino médio a eliminarem as aulas de gramática para que todos falem como jagunços.",
            "Comprovando que o português do interior é uma língua morta que só serve para ser guardada em museus arqueológicos.",
            "Elevando a fala sertaneja estigmatizada ao mais alto patamar da universalidade estética e filosófica mundial."
        ],
        "E",
        "- **Etapa 1:** Analisar a proposta estética roseana de superação do regionalismo ingênuo pitoresco.\n- **Etapa 2:** Concluir que Guimarães Rosa desconstrói o preconceito linguístico ao provar que a matriz sertaneja abriga metafísica, erudição poética e densidade universal."
    ),
    # q60 - A
    (
        "Em síntese, qual é a missão definitiva da formação sociolinguística do estudante do Ensino Médio de acordo com os princípios republicanos da BNCC?",
        [
            "Formar um cidadão consciente que combate todo preconceito linguístico e domina a norma culta para agir na sociedade.",
            "Criar um indivíduo que corrige agressivamente o português de seus pais e avós na hora do jantar em família.",
            "Preparar os jovens para trabalharem como censores linguísticos em tribunais de julgamento de sotaques regionais.",
            "Garantir que os estudantes esqueçam a cultura de sua cidade natal para imitarem a fala de cidadãos estrangeiros ricos.",
            "Eliminar todas as gírias, piadas e músicas populares da história do Brasil para transformar a língua em um museu de regras."
        ],
        "A",
        "- **Etapa 1:** Resgatar a síntese curricular da Área de Linguagens e suas Tecnologias (EM13LP09, EM13LP10).\n- **Etapa 2:** Consolidar que a verdadeira cidadania articula a ética do respeito à diversidade cultural ao empoderamento prático propiciado pelo domínio seguro da norma-padrão."
    )
]

# Construção do Documento Markdown
linhas = []
linhas.append("---")
linhas.append('série: "Ensino Médio"')
linhas.append('disciplina: "Língua Portuguesa"')
linhas.append('objeto_de_conhecimento: "Sociolinguística e as Dimensões da Variação Linguística: Variedades de Prestígio e Preconceito Linguístico"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — Sociolinguística e as Dimensões da Variação Linguística: Variedades de Prestígio e Preconceito Linguístico")
linhas.append("")
linhas.append("## Nível Básico (Questões 1-20)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_basicas, 1):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: basico | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append(f"**Resolução:** {resol}")
    linhas.append("")

linhas.append("## Nível Intermediário (Questões 21-40)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_intermediarias, 21):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: intermediario | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append(f"**Resolução:** {resol}")
    linhas.append("")

linhas.append("## Nível Difícil (Questões 41-60)")
linhas.append("")

for idx, (enunc, alts, gab, resol) in enumerate(q_dificeis, 41):
    linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: dificil | objeto: {slug_objeto} -->")
    linhas.append(f"### Questão {idx}")
    linhas.append(enunc)
    linhas.append("")
    for l_idx, alt in enumerate(alts):
        letra = chr(ord('a') + l_idx)
        linhas.append(f"{letra}) {alt}")
    linhas.append("")
    linhas.append(f"**Gabarito:** {gab}")
    linhas.append("**Resolução Detalhada:**")
    linhas.append(resol)
    linhas.append("")

linhas.append("## Referências")
linhas.append("")
linhas.append("- BAGNO, Marcos. *Preconceito Linguístico: O que É, Como se Faz*. 56. ed. São Paulo: Loyola, 2015.")
linhas.append("- BECHARA, Evanildo. *Ensino da Gramática: Opressão? Liberdade?*. 11. ed. São Paulo: Ática, 2008.")
linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
linhas.append("- CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. 1. ed. São Paulo: Contexto, 2010.")
linhas.append("- ILARI, Rodolfo; BASSO, Renato. *O Português da Gente: A Língua que Estudamos, a Língua que Falamos*. São Paulo: Contexto, 2006.")
linhas.append("- LABOV, William. *Padrões Sociolinguísticos*. Tradução de Marcos Bagno, Maria Marta Pereira Scherre e Caroline Rodrigues Cardoso. São Paulo: Parábola Editorial, 2008.")
linhas.append("- TARALLO, Fernando. *A Pesquisa Sociolinguística*. 8. ed. São Paulo: Ática, 2007.")

conteudo_md = "\n".join(linhas)

with open(arquivo_temporario, "w", encoding="utf-8") as f:
    f.write(conteudo_md)

print(f"[OK] Draft gerado com sucesso em: {arquivo_temporario}")
print("Acionando validador_educamob.py...")

cmd = [
    sys.executable,
    r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py",
    arquivo_temporario,
    caminho_final
]

res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
print(res.stdout)
if res.stderr:
    print(res.stderr)

if res.returncode == 0:
    print(f"🏆 SUCESSO: Capítulo 02 100% Validado e Salvo em {caminho_final}")
else:
    print(f"❌ ERRO: Falha na validação do Capítulo 02 (Exit Code {res.returncode})")
    sys.exit(res.returncode)

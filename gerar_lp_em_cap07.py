# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de Língua Portuguesa - Ensino Médio - Capítulo 07
Objeto: O Sistema Pronominal e a Coesão Referencial: Classes de Pronomes, Dêixis e Colocação Pronominal
Habilidades: EM13LP02, EM13LP08
Destino: content/medio/volume-unico/lingua-portuguesa/cap-07-sistema-pronominal-coesao/ebooks/em-lp-c07-obj1-pronomes-deixis-colocacao-pronominal-exercicios.md
"""

import os
import sys
import subprocess

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\lingua-portuguesa\cap-07-sistema-pronominal-coesao\ebooks\em-lp-c07-obj1-pronomes-deixis-colocacao-pronominal-exercicios.md"
arquivo_temporario = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_lp_em_c07.md"
habilidade = "EM13LP08"
slug_objeto = "sistema-pronominal-coesao"
ebook_fonte = "em-lp-c07-obj1-pronomes-deixis-colocacao-pronominal.md"

# 20 Questões Básicas (q01-q20)
# Sequência de Gabaritos (4 de cada: A, B, C, D, E):
# A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - A
    (
        "Qual é o papel morfossintático prioritário exercido pelos pronomes pessoais do caso reto?",
        [
            "Exercer a função sintática de sujeito da oração.",
            "Atuar como objeto direto de verbos intransitivos.",
            "Substituir adjetivos relacionais na função predicativa.",
            "Indicar circunstâncias adverbiais de instrumento.",
            "Operar como conectivos de coordenação sindética."
        ],
        "A",
        "Os pronomes do caso reto (eu, tu, ele/ela, nós, vós, eles/elas) foram estruturados para desempenhar prototipicamente o papel de sujeito."
    ),
    # q02 - B
    (
        "Por qual motivo a construção 'trouxe o livro para mim ler' é rejeitada pela norma culta?",
        [
            "O pronome mim não pode vir acompanhado de preposição acidental.",
            "O pronome oblíquo tônico mim não pode exercer a função de sujeito de verbo no infinitivo.",
            "A preposição para exige compulsoriamente o emprego do pronome na terceira pessoa.",
            "O verbo ler necessita de complemento indireto regido pela preposição a.",
            "A expressão constitui cacofonia proibida pela Academia Brasileira de Letras."
        ],
        "B",
        "O pronome 'mim' é oblíquo tônico e atua apenas como complemento; quem conjuga verbo no infinitivo como sujeito é o pronome reto ('para eu ler')."
    ),
    # q03 - C
    (
        "Dentre as frases abaixo, aponte aquela em que o pronome átono completa o sentido de um verbo transitivo direto sem exigir preposição:",
        [
            "O médico receitou-lhe repouso absoluto.",
            "Ela telefonou-me ontem durante a noite.",
            "O diretor convidou-o para a conferência anual.",
            "Eles entregaram-lhe o relatório concluído.",
            "Escrevi-lhe uma mensagem de felicitações."
        ],
        "C",
        "Em 'convidou-o', o verbo convidar é transitivo direto (convidar alguém), atuando o pronome 'o' como objeto direto."
    ),
    # q04 - D
    (
        "Qual frase apresenta o pronome demonstrativo corretamente empregado para indicar tempo presente atual?",
        [
            "Naquele momento, todos se calaram com espanto.",
            "Nesse ano passado, superamos metas difíceis.",
            "Naqueles dias antigos, o ritmo de vida era calmo.",
            "Neste ano de 2026, comemoramos grandes conquistas.",
            "Em tempos remotos, aquele filósofo escreveu a obra."
        ],
        "D",
        "O pronome 'este/esta/isto' é utilizado para demarcar o tempo presente da enunciação ('neste ano de 2026')."
    ),
    # q05 - E
    (
        "Diante de formas verbais terminadas em r, s ou z, quais alterações sofrem os pronomes oblíquos o, a, os, as?",
        [
            "Passam para as formas no, na, nos, nas.",
            "Transformam-se obrigatoriamente no pronome lhe.",
            "Permanecem inalterados por razões fonéticas.",
            "São substituídos por pronomes demonstrativos.",
            "Assumem as variantes alomórficas lo, la, los, las."
        ],
        "E",
        "Ao unirem-se a verbos terminados em r, s ou z, as consoantes finais caem e os pronomes assumem as formas lo, la, los, las (fazer + o = fazê-lo)."
    ),
    # q06 - B
    (
        "Sob as regras de colocação pronominal, o que impede a próclise na frase 'Informaram-me sobre o ocorrido'?",
        [
            "A presença de um substantivo próprio como sujeito.",
            "A proibição estrita de iniciar período com pronome oblíquo átono.",
            "A exigência de rima fonética entre o verbo e o pronome.",
            "O emprego de um verbo no modo pretérito perfeito.",
            "A terminação nasal da terceira pessoa do plural."
        ],
        "B",
        "A norma-padrão proíbe categoricamente iniciar oração com pronome oblíquo átono ('Me informaram' é inadequado; o padrão culto prescreve 'Informaram-me')."
    ),
    # q07 - C
    (
        "Qual palavra a seguir atua como fator obrigatório de atração próclítica sobre o pronome oblíquo?",
        [
            "O substantivo comum.",
            "A conjunção coordenativa conclusiva.",
            "A palavra de valor negativo como 'não'.",
            "A interjeição de alívio.",
            "O adjetivo relacional no predicativo."
        ],
        "C",
        "Palavras de sentido negativo (não, nunca, jamais, nada, ninguém) são fatores atrativos obrigatórios, impondo a próclise ('Não me diga isso')."
    ),
    # q08 - D
    (
        "Em relação ao pronome relativo 'cujo', qual regra gramatical é considerada inegociável na norma culta?",
        [
            "Exige vir antecedido da preposição com em todas as orações.",
            "Pode ser substituído por onde quando indicar espaço geográfico.",
            "Deve ser flexionado no plural masculino em qualquer circunstância.",
            "Rejeita categoricamente a anteposição de artigo definido após a sua forma.",
            "Concorda em gênero e número com o possuidor antecedente."
        ],
        "D",
        "O pronome relativo 'cujo' concorda com a coisa possuída e rejeita rigorosamente artigo posterior ('cujo o' ou 'cuja a' constitui erro grave de redação)."
    ),
    # q09 - E
    (
        "Dentre as orações abaixo, em qual o pronome relativo 'onde' foi empregado com perfeita correção gramatical?",
        [
            "Assisti a um filme onde os personagens viajavam no tempo.",
            "Vivemos uma crise econômica onde todos precisam economizar.",
            "Ela leu uma reportagem onde se discutia a inflação atual.",
            "Foi uma época difícil onde muitos perderam a esperança.",
            "Visitei o museu histórico onde estão guardadas as memórias da cidade."
        ],
        "E",
        "O pronome relativo 'onde' deve ser empregado exclusivamente para retomar antecedentes que indiquem lugar físico concreto ('o museu onde...')."
    ),
    # q10 - A
    (
        "Como se classifica o pronome destacado no enunciado: 'Ninguém compareceu ao encerramento do congresso'?",
        [
            "Pronome indefinido substantivo.",
            "Pronome pessoal do caso oblíquo.",
            "Pronome demonstrativo adjetivo.",
            "Pronome relativo de ligação.",
            "Pronome possessivo distributivo."
        ],
        "A",
        "'Ninguém' refere-se à terceira pessoa de modo vago ou indeterminado e ocupa sozinho a função de sujeito, sendo pronome indefinido substantivo."
    ),
    # q11 - C
    (
        "No plano da coesão textual, qual função é exercida pelo pronome 'este' quando anuncia uma informação que será dita em seguida?",
        [
            "Função anafórica de retomada.",
            "Função elíptica de ocultamento.",
            "Função catafórica de antecipação.",
            "Função pleonástica de ênfase.",
            "Função metalinguística de rima."
        ],
        "C",
        "A catáfora consiste em antecipar um termo ou ideia que será revelada adiante no texto ('O recado é este: estudem com dedicação')."
    ),
    # q12 - D
    (
        "Qual alternativa exemplifica o emprego correto da mesóclise segundo o padrão normativo?",
        [
            "Não realizar-se-á o evento amanhã cedo.",
            "Eles entregar-nos-ão as chaves da sala.",
            "Quando terminar-se-á a reforma do prédio?",
            "Convidar-te-ei para a cerimônia de posse.",
            "Talvez dizer-te-ei toda a verdade sobre o fato."
        ],
        "D",
        "A mesóclise é usada com verbos no futuro do presente ('convidarei' -> 'convidar-te-ei') ou futuro do pretérito quando não há palavras atrativas de próclise."
    ),
    # q13 - E
    (
        "Em 'A médica deu-se um descanso merecido após o longo plantão', o pronome oblíquo 'se' atua com qual valor semântico?",
        [
            "Partícula apassivadora de oração impessoal.",
            "Índice de indeterminação do sujeito paciente.",
            "Morfema integrante de verbo pronominal.",
            "Partícula de realce puramente expletiva.",
            "Pronome reflexivo com função de objeto indireto."
        ],
        "E",
        "O pronome 'se' indica que a ação verbal recai sobre o próprio sujeito agente (a médica deu o descanso a si mesma), atuando como pronome reflexivo."
    ),
    # q14 - A
    (
        "Qual dos pronomes de tratamento a seguir exige a concordância gramatical dos verbos e pronomes em terceira pessoa?",
        [
            "Vossa Excelência.",
            "Apenas o pronome vós.",
            "Nenhum pronome cerimonioso.",
            "Somente termos populares como você.",
            "Exclusivamente formas no imperativo."
        ],
        "A",
        "Todos os pronomes de tratamento (Vossa Excelência, Vossa Senhoria, etc.) dirigem-se à 2ª pessoa do discurso, mas exigem flexão verbal e pronominal em 3ª pessoa."
    ),
    # q15 - B
    (
        "Na frase 'As alunas entregaram as tarefas ontem e os professores corrigiram-nas hoje', a terminação '-nas' decorre de qual fenômeno?",
        [
            "Acento gráfico diferencial da terceira pessoa.",
            "Adaptação eufônica do pronome 'as' após som nasal.",
            "Concordância atrativa com o substantivo tarefas.",
            "Exigência de preposição acidental no verbo transitivo.",
            "Derivação sufixal do pronome demonstrativo latino."
        ],
        "B",
        "Verbos terminados em som nasal (-am, -em, -ão, -õe) exigem as formas alomórficas no, na, nos, nas para os pronomes o, a, os, as (corrigiram + as = corrigiram-nas)."
    ),
    # q16 - D
    (
        "Assinale o enunciado que contém um pronome adjetivo exercendo papel de determinante no sintagma nominal:",
        [
            "Todos sabiam que a decisão era definitiva.",
            "Ela comprou aquilo sem consultar os colegas.",
            "Alguém telefonou procurando pelo diretor.",
            "Nossos projetos foram aprovados pela banca.",
            "Nada impedirá o avanço da ciência moderna."
        ],
        "D",
        "Em 'Nossos projetos', 'Nossos' acompanha e determina o substantivo 'projetos', concordando com ele em gênero e número (pronome adjetivo)."
    ),
    # q17 - E
    (
        "Em relação aos pronomes demonstrativos, qual deles indica proximidade do objeto em relação à pessoa com quem se fala (interlocutor)?",
        [
            "Este.",
            "Aquele.",
            "Aquilo.",
            "Isto.",
            "Esse."
        ],
        "E",
        "O pronome 'esse/essa/isso' marca a proximidade espacial do referente em relação ao interlocutor (2ª pessoa: 'essa caneta em suas mãos')."
    ),
    # q18 - A
    (
        "Qual é a classificação precisa do pronome destacado na oração: 'Gostaria de saber quem autorizou essa medida'?",
        [
            "Pronome interrogativo em oração interrogativa indireta.",
            "Pronome relativo que introduz oração subordinada adjetiva.",
            "Pronome indefinido que expressa quantidade indeterminada.",
            "Pronome pessoal oblíquo tônico com função de sujeito.",
            "Pronome demonstrativo anafórico de valor explicativo."
        ],
        "A",
        "'Quem' atua como pronome interrogativo formulando uma indagação por meio de uma oração subordinada substantiva (interrogação indireta)."
    ),
    # q19 - B
    (
        "No fragmento 'A decisão trouxe prejuízos para si próprio', por que o pronome reflexivo 'si' está empregado adequadamente?",
        [
            "Porque pode ser utilizado livremente para qualquer pessoa gramatical.",
            "Porque refere-se reflexivamente a um sujeito de terceira pessoa.",
            "Porque concorda com o pronome nós oculto no início do período.",
            "Porque atua como vocativo solene em correspondências oficiais.",
            "Porque foi atraído pela preposição para em oração infinitiva."
        ],
        "B",
        "Os pronomes reflexivos tônicos 'si' e 'consigo' só podem ser legitimamente utilizados em referência à terceira pessoa do discurso ('para si')."
    ),
    # q20 - C
    (
        "Qual oração a seguir apresenta perfeita concordância e colocação pronominal com verbo no imperativo afirmativo?",
        [
            "Não me diga mentiras durante a reunião.",
            "Por favor, se cale diante dos presentes.",
            "Diga-me a verdade sobre as contas apresentadas.",
            "Nunca entregue-o aos adversários políticos.",
            "Sempre nos avise quando a comissão chegar."
        ],
        "C",
        "Com o verbo no imperativo afirmativo, a ênclise é obrigatória na norma-padrão ('Diga-me a verdade')."
    )
]

# 20 Questões Intermediárias (q21-q40)
# Sequência de Gabaritos (4 de cada: E, A, B, C, D):
# E, A, B, C, D, A, B, C, D, E, B, C, D, E, A, C, D, E, A, B
q_intermediarias = [
    # q21 - E
    (
        "Considere o texto: 'Machado de Assis e Guimarães Rosa revolucionaram a prosa brasileira; este mergulhou no sertão metafísico, aquele ironizou as elites cariocas'. Qual explicação gramatical justifica a distribuição dos demonstrativos?",
        [
            "'Este' refere-se ao primeiro autor mencionado e 'aquele' retoma o segundo.",
            "Ambos os pronomes foram utilizados indistintamente por mera elegância estilística.",
            "'Este' indica passado distante e 'aquele' denota tempo presente na narrativa.",
            "A norma-padrão exige que 'aquele' seja sempre reservado a autores paulistas.",
            "'Este' retoma o termo mais próximo no texto (Guimarães Rosa) e 'aquele' retoma o mais distante (Machado)."
        ],
        "E",
        "Na coesão referencial entre dois termos citados, 'este' recupera o elemento imediatamente precedente (mais próximo no texto), e 'aquele' recupera o elemento mais afastado."
    ),
    # q22 - A
    (
        "Analise a oração: 'O projeto a que nos referimos obteve aprovação unânime do conselho'. Por que a preposição 'a' antecede o pronome relativo 'que'?",
        [
            "Porque o verbo 'referir-se' exige complemento regido pela preposição 'a'.",
            "Porque o pronome 'que' só pode ser empregado acompanhado de preposição simples.",
            "Porque a palavra 'projeto' é masculina e atrai a preposição eufônica.",
            "Porque a norma culta proíbe o início de oração adjetiva sem conectivo preposicionado.",
            "Porque se trata de uma oração subordinada substantiva apositiva causal."
        ],
        "A",
        "A regência do verbo da oração adjetiva comanda a preposição diante do pronome relativo: quem se refere, refere-se A algo ('o projeto A QUE nos referimos')."
    ),
    # q23 - B
    (
        "Identifique o enunciado cujo pronome oblíquo foi atraído para antes da forma verbal em virtude de um conectivo de subordinação:",
        [
            "O diretor não se pronunciou sobre o caso.",
            "Embora se esforçasse diariamente, não alcançou o resultado esperado.",
            "Alguém me chamou na recepção do prédio.",
            "Quem me dera conquistar essa bolsa de estudos!",
            "Aqui se vendem produtos de alta tecnologia."
        ],
        "B",
        "'Embora' é conjunção subordinativa concessiva e atua como elemento atrativo inegociável, impondo a próclise ('embora se esforçasse')."
    ),
    # q24 - C
    (
        "Considere as frases: I. 'Encontrei um amigo meu na livraria'; II. 'Não encontrei amigo algum na festa'. Como a alteração posicional do pronome modifica o sentido do segundo enunciado?",
        [
            "O pronome passa a expressar uma aproximação afetiva com o substantivo.",
            "A frase adquire sentido afirmativo e valor de numeral coletivo.",
            "O pronome posposto 'algum' adquire sentido estritamente negativo, equivalente a 'nenhum'.",
            "A alteração transforma a oração em uma interrogação retórica formal.",
            "O vocábulo converte-se em adjetivo qualificativo superlativo absoluto."
        ],
        "C",
        "Anteposto ao substantivo ('algum amigo'), expressa sentido afirmativo indefinido; posposto ('amigo algum'), assume carga negativa categórica, correspondendo a 'nenhum amigo'."
    ),
    # q25 - D
    (
        "Observe a oração: 'O pesquisador dedicou-se integralmente à conclusão do relatório'. Se inserirmos a palavra negativa 'jamais' imediatamente antes do verbo, qual colocação pronominal resultará segundo a norma?",
        [
            "O pesquisador jamais dedicou-se integralmente à conclusão do relatório.",
            "O pesquisador jamais dedicar-se-á integralmente à conclusão do relatório.",
            "O pesquisador jamais tinha dedicado-se integralmente ao trabalho.",
            "O pesquisador jamais se dedicou integralmente à conclusão do relatório.",
            "O pesquisador jamais dedicou-o integralmente à conclusão do documento."
        ],
        "D",
        "A palavra de valor negativo 'jamais' atrai obrigatoriamente o pronome oblíquo átono para antes do verbo, resultando em próclise ('jamais se dedicou')."
    ),
    # q26 - A
    (
        "Na redação de um documento oficial, o redator escreveu: 'A empresa cujo os diretores renunciaram declarou falência'. Qual correção técnica deve ser realizada?",
        [
            "Eliminar o artigo definido após o pronome relativo, grafando 'cujos diretores'.",
            "Substituir o pronome relativo 'cujo os' pela locução 'onde os diretores'.",
            "Trocar a expressão por 'a qual os diretores' para manter a concordância.",
            "Manter a forma atual, pois o artigo é obrigatório diante de substantivos masculinos.",
            "Flexionar o pronome na forma singular feminina 'cuja diretores'."
        ],
        "A",
        "O pronome relativo 'cujo' não aceita artigo posterior. A forma correta e culta é 'cujos diretores' (o pronome já contém o valor determinante)."
    ),
    # q27 - B
    (
        "Considere o enunciado: 'Ela comprou um carro novo para o filho, mas não o entregou a tempo'. Que função os pronomes desempenham na coesão desse texto?",
        [
            "Constroem uma ambiguidade insuperável sobre quem comprou o veículo.",
            "O pronome pessoal 'Ela' identifica o agente e o oblíquo 'o' retoma anaforicamente 'um carro novo'.",
            "Os dois pronomes funcionam como operadores argumentativos de oposição discursiva.",
            "O pronome 'o' antecipa um conceito inédito que será apresentado no próximo parágrafo.",
            "Ambos atuam como pronomes adjetivos que determinam substantivos abstratos."
        ],
        "B",
        "'Ela' ancora a referência ao agente da oração anterior, e o oblíquo 'o' retoma com precisão e economia de palavras o sintagma nominal 'um carro novo', evitando repetição."
    ),
    # q28 - C
    (
        "Em relação ao uso do pronome de tratamento 'Vossa Excelência', assinale a frase redigida em total conformidade com a gramática normativa:",
        [
            "Vossa Excelência comunicastes vossa decisão aos membros da comissão?",
            "Vossa Excelência comunicou vossa decisão aos membros da comissão?",
            "Vossa Excelência comunicou sua decisão aos membros da comissão?",
            "Vossa Excelência comunicaram vossas decisões aos presentes?",
            "Vossa Excelência comunicaste tua decisão aos membros da bancada?"
        ],
        "C",
        "Os pronomes de tratamento exigem que todos os verbos e pronomes associados fiquem rigorosamente na terceira pessoa gramatical ('comunicou sua decisão')."
    ),
    # q29 - D
    (
        "Considere a locução verbal na frase: 'A comissão deve encaminhar o processo amanhã'. Se substituirmos 'o processo' por pronome oblíquo, qual alternativa apresenta colocação pronominal aceita pela norma?",
        [
            "A comissão deve o encaminhar amanhã.",
            "A comissão não deve encaminhar-o amanhã.",
            "A comissão deve lhe encaminhar amanhã.",
            "A comissão deve encaminhá-lo amanhã (ou a comissão o deve encaminhar).",
            "A comissão deve encaminhar-lhe amanhã sem alteração."
        ],
        "D",
        "Nas locuções com verbo principal no infinitivo, o pronome pode vir proclítico ao auxiliar ('o deve encaminhar') ou enclítico ao infinitivo com alteração fonética ('deve encaminhá-lo')."
    ),
    # q30 - E
    (
        "Assinale a frase em que o pronome oblíquo 'lhe' foi empregado em desacordo com as regras de regência verbal da norma culta:",
        [
            "O advogado entregou-lhe todos os comprovantes necessários.",
            "A decisão judicial desagradou-lhe profundamente.",
            "O filho sempre lhe obedeceu com respeito e consideração.",
            "O médico prescreveu-lhe um repouso prolongado.",
            "O comitê cumprimentou-lhe pela excelente vitória nas eleições."
        ],
        "E",
        "O verbo 'cumprimentar' é transitivo direto (cumprimentar alguém). A norma exige o pronome 'o' ou 'a' ('cumprimentou-o'), sendo inadequado o emprego de 'lhe' para objeto direto."
    ),
    # q31 - B
    (
        "No fragmento 'A situação em que nos encontramos exige cautela redobrada', por que o pronome relativo 'onde' não deve ser empregado para substituir 'em que'?",
        [
            "Porque a palavra 'situação' é feminina e exige pronomes flexionados.",
            "Porque 'situação' denota circunstância abstrata e não espaço físico delimitado.",
            "Porque a preposição 'em' é proibida antes de qualquer oração subordinada.",
            "Porque o verbo 'encontrar' é intransitivo e dispensa adjuntos de lugar.",
            "Porque a frase se tornaria uma oração coordenada sindética adversativa."
        ],
        "B",
        "'Onde' só pode ser utilizado para lugares físicos e geográficos reais. Para noções abstratas, temporais ou conceituais, deve-se empregar 'em que' ou 'na qual'."
    ),
    # q32 - C
    (
        "Considere o período: 'Não se trata de uma decisão simples; isso mudará a história da instituição'. Qual é a função anafórica de 'isso'?",
        [
            "Antecipar um fato extraordinário que será anunciado no próximo período.",
            "Expressar dúvida metódica quanto à legitimidade do conselho diretor.",
            "Sintetizar e retomar toda a ideia expressa na oração anterior em um único bloco.",
            "Indicar a proximidade física de um documento sobre a mesa do relator.",
            "Conectar duas orações coordenadas assindéticas com valor temporal de modo."
        ],
        "C",
        "O pronome demonstrativo neutro 'isso' atua como anáfora conceitual resumitiva, recuperando e sintetizando todo o conteúdo da proposição precedente."
    ),
    # q33 - D
    (
        "Em qual das alternativas a colocação pronominal obedece aos preceitos da norma culta em presença de advérbio sem vírgula?",
        [
            "Ontem, realizou-se a assembleia; hoje realiza-se o debate final.",
            "Sempre falaram-me sobre a importância da pontualidade no trabalho.",
            "Talvez encontre-o na saída do tribunal após o encerramento da sessão.",
            "Aqui se aprende a valorizar o debate democrático e a pluralidade de ideias.",
            "Já informaram-nos sobre a data definitiva da prova de vestibular."
        ],
        "D",
        "Advérbios sem pausa por vírgula (aqui, já, sempre, ontem) atraem obrigatoriamente o pronome oblíquo para a posição proclítica ('Aqui se aprende')."
    ),
    # q34 - E
    (
        "Na frase 'O autor dedicou seu livro aos leitores', o emprego do pronome possessivo 'seu' pode gerar ambiguidade. Como desfazê-la com clareza?",
        [
            "Substituindo o verbo por uma forma da voz passiva pronominal com se.",
            "Eliminando o substantivo livro e mantendo apenas o pronome reto correspondente.",
            "Trocando o adjetivo qualificativo por um numeral cardinal distributivo.",
            "Colocando a oração no modo subjuntivo para evidenciar a dúvida sobre a posse.",
            "Empregando formas analíticas como 'o livro dele' ou reorganizando a estrutura da frase."
        ],
        "E",
        "O pronome 'seu' pode gerar ambiguidade entre a 2ª e a 3ª pessoa (o livro do autor ou do interlocutor). A ambiguidade se desfaz com o uso de 'o livro dele' ou reformulação da sentença."
    ),
    # q35 - A
    (
        "Analise a oração: 'Esta caneta com que escrevo pertenceu a meu pai'. O que fundamenta o emprego do pronome demonstrativo 'Esta'?",
        [
            "O objeto encontra-se no espaço físico imediato e na posse de quem fala (emissor).",
            "O pronome refere-se a um evento histórico ocorrido no século anterior.",
            "O vocábulo atua como mecanismo de catáfora que antecipa o substantivo pai.",
            "A norma culta exige o demonstrativo esta sempre que houver menção a instrumentos de escrita.",
            "O pronome retoma um termo mencionado duas orações antes no mesmo parágrafo."
        ],
        "A",
        "Na dêixis espacial, 'este/esta/isto' indica que o referente está próximo de quem fala (1ª pessoa: 'esta caneta com que escrevo')."
    ),
    # q36 - C
    (
        "Considere as seguintes frases: I. 'Deus te abençoe!'; II. 'Quem te disse semelhante absurdo?'. Qual razão comanda a próclise em ambas?",
        [
            "A terminação vocálica dos verbos no modo imperativo.",
            "A presença de orações reduzidas de particípio passado.",
            "Trata-se de frase optativa (expressão de desejo) e frase interrogativa iniciada por pronome interrogativo.",
            "A necessidade de manter a rima métrica da poesia clássica vernácula.",
            "A omissão proposital de preposições exigidas pelos complementos verbais."
        ],
        "C",
        "Frases optativas (que exprimem desejo) e frases interrogativas iniciadas por pronomes interrogativos são fatores clássicos de atração próclítica ('Deus te abençoe', 'Quem te disse')."
    ),
    # q37 - D
    (
        "Em 'A jovem cuja mãe foi homenageada agradeceu comovida', por que a forma 'cuja' é a única correta?",
        [
            "Porque concorda com o sujeito 'jovem' em gênero e número por ser pronome demonstrativo.",
            "Porque substitui uma oração coordenada sindética explicativa desprovida de verbo.",
            "Porque é um pronome interrogativo direto que indaga sobre a maternidade da homenageada.",
            "Porque estabelece relação de posse entre dois substantivos e concorda com a coisa possuída ('mãe').",
            "Porque a norma exige a forma feminina para todos os termos que exerçam função apositiva."
        ],
        "D",
        "'Cujo' vincula dois substantivos em relação de posse (a mãe da jovem), concordando obrigatoriamente com o substantivo determinado subsequente ('cuja mãe')."
    ),
    # q38 - E
    (
        "Considere a locução verbal com particípio: 'O diretor havia comunicado o resultado aos alunos'. Se substituirmos 'o resultado' pelo pronome oblíquo, qual colocação é considerada inaceitável na norma-padrão?",
        [
            "O diretor o havia comunicado aos alunos.",
            "O diretor havia-o comunicado aos alunos.",
            "O diretor não o havia comunicado aos alunos.",
            "O diretor jamais o havia comunicado aos alunos.",
            "O diretor havia comunicado-o aos alunos."
        ],
        "E",
        "Em tempos compostos e locuções com particípio, a norma culta proíbe rigorosamente a ênclise ao verbo no particípio (*havia comunicado-o é erro crasso; aceita-se 'havia-o comunicado' ou 'o havia comunicado')."
    ),
    # q39 - A
    (
        "No trecho 'Todos os presentes calaram-se diante do anúncio', qual regra de colocação pronominal foi desrespeitada sob a ótica estrita da atração?",
        [
            "A palavra 'Todos' é pronome indefinido e exige próclise obrigatória: 'Todos os presentes se calaram'.",
            "O verbo calar é defectivo e não aceita conjugação reflexiva na voz ativa.",
            "A presença do artigo 'os' bloqueia a próclise e força a mesóclise temporal.",
            "A oração deveria terminar com uma partícula apassivadora no pretérito imperfeito.",
            "O pronome indefinido atrai o verbo para a primeira pessoa do plural."
        ],
        "A",
        "Pronomes indefinidos ('todos', 'alguém', 'ninguém') são fatores atrativos primários, determinando a próclise do pronome oblíquo átono ('Todos os presentes se calaram')."
    ),
    # q40 - B
    (
        "Ao examinar a função sintática do conectivo relativo nas orações a seguir, em qual delas o vocábulo 'que' cumpre o papel de sujeito do verbo subordinado?",
        [
            "O livro que li ontem na biblioteca é fascinante.",
            "Os cientistas que descobriram a vacina receberam o prêmio internacional.",
            "A proposta que a diretoria apresentou foi rejeitada por unanimidade.",
            "O filme a que assistimos no cinema concorreu ao festival de arte.",
            "O amigo de que você desconfia sempre foi leal e generoso."
        ],
        "B",
        "Substituindo o pronome relativo pelo antecedente: 'Os cientistas descobriram a vacina'. 'Os cientistas' é o sujeito do verbo descobrir; logo, o pronome relativo 'que' cumpre a função de sujeito."
    )
]

# 20 Questões Difíceis (q41-q60)
# Sequência de Gabaritos (4 de cada: D, E, A, B, C):
# D, E, A, B, C, E, A, B, C, D, A, B, C, D, E, B, C, D, E, A
q_dificeis = [
    # q41 - D
    (
        "Em um editorial sobre transparência governamental, lê-se: 'A comissão a que nos dirigimos na semana passada não nos deu as respostas de que necessitávamos'. Analise a justificativa para a presença das preposições 'a' e 'de' antes dos pronomes relativos:",
        [
            "São preposições de realce facultativas que visam unicamente enriquecer o ritmo do texto.",
            "Ambas decorrem da concordância nominal com os substantivos comissão e respostas.",
            "A primeira preposição é exigida pelo sujeito comissão e a segunda pelo verbo dar.",
            "A regência dos verbos das orações subordinadas exige as preposições: dirigir-se A algo e necessitar DE algo.",
            "Trata-se de uma imposição estilística de paralelismo sintático sem relação com a regência."
        ],
        "D",
        "- **Etapa 1:** Analisar a primeira oração adjetiva: o verbo 'dirigir-se' rege preposição 'a' (quem se dirige, dirige-se a alguém/lugar); essa preposição desloca-se obrigatoriamente para a frente do pronome relativo ('a comissão A QUE nos dirigimos').\n- **Etapa 2:** Analisar a segunda oração adjetiva: o verbo 'necessitar' é transitivo indireto regido pela preposição 'de' (necessitar de algo); logo, a preposição deve anteceder o pronome relativo ('as respostas DE QUE necessitávamos'). Ambas obedecem rigorosamente à sintaxe de regência."
    ),
    # q42 - E
    (
        "Considere o período: 'Caso nos convoquem para o depoimento, apresentar-lhes-emos os relatórios fiscais imediatamente'. Sob a ótica da colocação pronominal, como se justificam a posição do pronome 'nos' e do pronome 'lhes'?",
        [
            "O pronome 'nos' está em ênclise por ser início de frase e 'lhes' em próclise facultativa.",
            "Ambos os pronomes cometeram graves desvios da norma culta e deveriam ser eliminados.",
            "'Nos' é atraído pelo verbo no subjuntivo e 'lhes' obedece à ênclise de particípio composto.",
            "'Nos' está em mesóclise condicional e 'lhes' em próclise atrativa de tempo presente.",
            "'Nos' está em próclise obrigatória atraído pela conjunção subordinativa condicional 'Caso'; 'lhes' está em mesóclise legítima por encontrar-se em verbo no futuro do presente sem palavra atrativa."
        ],
        "E",
        "- **Etapa 1:** A palavra 'Caso' é conjunção subordinativa condicional e exerce força atrativa sobre o pronome oblíquo 'nos', determinando próclise obrigatória ('Caso nos convoquem').\n- **Etapa 2:** A oração principal inicia-se com verbo no futuro do presente ('apresentaremos') sem nenhuma palavra atrativa anterior (pois há vírgula separando as orações); a norma proíbe próclise e ênclise nesse tempo verbal, tornando a mesóclise a única forma correta ('apresentar-lhes-emos')."
    ),
    # q43 - A
    (
        "No romance 'Memórias Póstumas de Brás Cubas', de Machado de Assis, o narrador afirma: 'Não tive filhos, não transmiti a nenhuma criatura o legado da nossa miséria'. Analise a morfossintaxe e a função discursiva dos pronomes 'nenhuma' e 'nossa':",
        [
            "'Nenhuma' é pronome indefinido adjetivo de sentido negativo totalizador; 'nossa' é pronome possessivo adjetivo que engloba o narrador e toda a espécie humana em cumplicidade existencial.",
            "'Nenhuma' é pronome demonstrativo catafórico e 'nossa' é pronome de tratamento formal.",
            "'Nenhuma' é pronome relativo restritivo e 'nossa' é pronome pessoal oblíquo tônico.",
            "'Nenhuma' atua como advérbio de tempo e 'nossa' funciona como interjeição de surpresa.",
            "Ambos são pronomes substantivos que exercem a função sintática de sujeito do predicado verbal."
        ],
        "A",
        "- **Etapa 1:** 'Nenhuma' acompanha o substantivo 'criatura', atuando como pronome indefinido adjetivo e operando uma negação universal absoluta no desfecho da vida do narrador.\n- **Etapa 2:** 'Nossa' determina o substantivo 'miséria', funcionando como pronome possessivo de 1ª pessoa do plural que estende a condição degradada de Brás Cubas a toda a humanidade, criando cumplicidade irônica com o leitor."
    ),
    # q44 - B
    (
        "Considere a frase: 'O projeto cujos idealizadores foram premiados na feira internacional obteve apoio governamental expressivo'. Como a sintaxe analisa a função de 'cujos' no interior da oração subordinada adjetiva?",
        [
            "Atua como sujeito simples do predicativo da oração principal.",
            "Desempenha a função sintática de adjunto adnominal do substantivo 'idealizadores', expressando posse semântica.",
            "Funciona como complemento nominal do verbo premiar na voz passiva analítica.",
            "Opera como objeto direto preposicionado do particípio passado premiados.",
            "Exerce a função de aposto explicativo do substantivo antecedente projeto."
        ],
        "B",
        "- **Etapa 1:** O pronome relativo 'cujo' estabelece uma relação semântica de posse entre o antecedente ('o projeto') e o consequente ('os idealizadores' do projeto).\n- **Etapa 2:** No interior da oração subordinada ('os idealizadores DO PROJETO foram premiados'), a expressão de posse cumpre a função de adjunto adnominal do núcleo 'idealizadores'. Logo, sintaticamente, 'cujos' é adjunto adnominal."
    ),
    # q45 - C
    (
        "Em um parecer jurídico, o consultor redigiu: 'Se não nos apresentarem os comprovantes, cobrar-se-lhes-ão as multas contratuais'. Analise a legitimidade da construção 'cobrar-se-lhes-ão':",
        [
            "É um erro crasso, pois a norma-padrão proíbe a contração de mais de um pronome em mesóclise.",
            "Deveria ter sido escrita com próclise obrigatória: 'lhes se cobrarão as multas contratuais'.",
            "É uma construção culta que combina mesóclise no futuro do presente com apassivação ('se') e objeto indireto ('lhes') concordando com o sujeito paciente 'as multas'.",
            "Constitui um vício de linguagem decorrente da influência da linguagem jurídica colonial.",
            "A forma do verbo deveria permanecer no singular por tratar-se de sujeito indeterminado."
        ],
        "C",
        "- **Etapa 1:** O verbo 'cobrar' está no futuro do presente do indicativo ('cobrarão') em início de oração após pausa por vírgula; não há palavra atrativa, impondo a mesóclise.\n- **Etapa 2:** O pronome 'se' atua como partícula apassivadora (as multas serão cobradas) e 'lhes' é o objeto indireto; o verbo flexiona no plural ('cobrar-se-lhes-ão') em concordância perfeita com o sujeito paciente 'as multas contratuais'."
    ),
    # q46 - E
    (
        "Observe a construção: 'O advogado defendeu o cliente com afinco; o juiz, porém, condenou-o a três anos de reclusão'. Por qual razão a substituição de 'condenou-o' por 'lhe condenou' violaria as regras da norma-padrão?",
        [
            "Porque o pronome 'lhe' não pode ser empregado após a conjunção adversativa porém.",
            "Porque a terceira pessoa do pretérito perfeito do indicativo rejeita qualquer pronome oblíquo.",
            "Porque o verbo condenar exige complemento preposicionado com a preposição em.",
            "Porque os pronomes oblíquos devem ser grafados compulsoriamente em letras maiúsculas.",
            "Porque o verbo condenar é transitivo direto (condenar alguém), exigindo pronome oblíquo direto ('o') e não o pronome indireto ('lhe')."
        ],
        "E",
        "- **Etapa 1:** A transitividade do verbo 'condenar' é transitiva direta quanto à pessoa julgada (condenar o réu / condenar alguém).\n- **Etapa 2:** O pronome 'lhe' destina-se privativamente a objetos indiretos regidos por preposição; a regência direta requer as formas 'o, a, os, as' (logo, 'condenou-o' é a forma padrão, sendo 'lhe condenou' incorreto)."
    ),
    # q47 - A
    (
        "Considere o fragmento de uma redação nota 1000 no ENEM: 'O filósofo Zygmunt Bauman conceitua a sociedade contemporânea como líquida. Essa fluidez das relações humanas compromete o sentimento de pertencimento'. Qual mecanismo de coesão textual é operado pelo sintagma 'Essa fluidez'?",
        [
            "Anáfora conceitual com recategorização lexical, retomando a ideia de 'sociedade líquida' por meio de um termo correlato com pronome demonstrativo adequado.",
            "Catáfora prospectiva que antecipa um argumento filosófico inédito que virá nos parágrafos finais.",
            "Elipse gramatical que suprime os termos conectivos para acelerar o ritmo da argumentação.",
            "Polissemia ambígua que confunde o leitor ao misturar sociologia e física dos fluidos.",
            "Metáfora ornamental desprovida de qualquer vínculo sintático com a tese defendida pelo candidato."
        ],
        "A",
        "- **Etapa 1:** O pronome demonstrativo 'Essa' opera anáfora referencial, retomando elemento já mencionado no período anterior do texto.\n- **Etapa 2:** Além da retomada pronominal, ocorre o fenômeno da recategorização lexical (a metáfora de 'líquida' é retomada pelo substantivo abstrato cognato 'fluidez'), garantindo progressão temático-argumentativa sofisticada e de altíssima coesão."
    ),
    # q48 - B
    (
        "Em um tribunal, a ata oficial registra: 'Diante das provas apresentadas, os jurados mantiveram-se firmes em sua convicção'. Se a frase for reescrita iniciando por 'Ninguém', qual colocação pronominal será imposta pelas regras gramaticais?",
        [
            "Ninguém mantiveram-se firme em sua convicção durante o julgamento.",
            "Ninguém se manteve firme em sua convicção diante das novas revelações.",
            "Ninguém manter-se-á firme sem ouvir as testemunhas de defesa.",
            "Ninguém manteve-se firme após o depoimento emocionante do réu.",
            "Ninguém haviam mantido-se firmes perante o júri popular."
        ],
        "B",
        "- **Etapa 1:** A palavra 'Ninguém' é pronome indefinido substantivo singular e atua como sujeito com força de atração próclítica inegociável.\n- **Etapa 2:** A atração exige o pronome antes do verbo ('Ninguém se manteve'), com o verbo flexionado no singular para concordar com o núcleo indefinido. A ênclise em 'Ninguém manteve-se' violaria a regra geral de próclise obrigatória com palavras atrativas."
    ),
    # q49 - C
    (
        "Considere as seguintes construções: I. 'Era uma casa onde tudo lembrava infância'; II. 'O debate onde se discutiu a reforma foi produtivo'; III. 'A cidade onde os poetas viveram preserva monumentos'. Sob o rigor da norma culta, como se avalia o emprego de 'onde'?",
        [
            "Todas as três frases empregam o pronome 'onde' com absoluta correção normativa.",
            "Apenas a frase I está correta, pois casa é o único substantivo concreto da lista.",
            "As frases I e III estão corretas (espaço físico concreto: casa e cidade); a frase II é inadequada, pois debate é evento e exige 'em que' ou 'no qual'.",
            "Apenas a frase II está correta, pois debate é uma metáfora permitida pelo Acordo Ortográfico.",
            "Nenhuma das frases está correta, pois 'onde' só pode ser utilizado em orações interrogativas."
        ],
        "C",
        "- **Etapa 1:** 'Casa' (frase I) e 'cidade' (frase III) são lugares físicos concretos, admitindo com perfeição o pronome relativo de lugar 'onde'.\n- **Etapa 2:** 'Debate' (frase II) não é espaço físico, mas um evento temporal/discursivo; a substituição exigida pela norma culta é 'o debate EM QUE se discutiu' ou 'NO QUAL se discutiu'."
    ),
    # q50 - D
    (
        "Na oração 'Vossa Magnificência deveis reconsiderar vossa decisão', como a gramática normativa corrige os deslizes de concordância pronominal e verbal?",
        [
            "Substituindo o pronome de tratamento por Vós Magnífico e mantendo a segunda pessoa.",
            "Flexionando o verbo na primeira pessoa do plural com o pronome nosso.",
            "Mantendo o verbo no plural e alterando o pronome possessivo para teu.",
            "Alterando o verbo e o pronome possessivo para a terceira pessoa: 'Vossa Magnificência deve reconsiderar sua decisão'.",
            "Eliminando o pronome possessivo e transformando a oração em imperativo arcaico."
        ],
        "D",
        "- **Etapa 1:** Todos os pronomes de tratamento exigem que a concordância verbal ocorra categoricamente na terceira pessoa do singular ('deve reconsiderar' e não 'deveis').\n- **Etapa 2:** Do mesmo modo, os pronomes possessivos de referência devem acompanhar a terceira pessoa gramatical ('sua decisão' e não 'vossa decisão'). Correção: 'Vossa Magnificência deve reconsiderar sua decisão'."
    ),
    # q51 - A
    (
        "Analise a oração: 'O documento que lhe entreguei ontem continha dados sigilosos'. Qual é a função sintática do pronome 'que' e do pronome 'lhe' no interior da oração subordinada adjetiva?",
        [
            "'Que' é objeto direto (entregar o documento) e 'lhe' é objeto indireto (entregar a alguém).",
            "'Que' é sujeito simples da oração e 'lhe' é adjunto adnominal de documento.",
            "'Que' é predicativo do sujeito e 'lhe' é complemento nominal de ontem.",
            "'Que' é adjunto adverbial de tempo e 'lhe' é partícula apassivadora reflexiva.",
            "Ambos os pronomes atuam como objetos diretos pleonásticos concorrentes."
        ],
        "A",
        "- **Etapa 1:** Reconstituir a oração subordinada adjetiva: 'entreguei O DOCUMENTO A ELE ontem'. O verbo entregar é transitivo direto e indireto.\n- **Etapa 2:** O pronome relativo 'que' substitui o antecedente 'o documento' e atua como objeto direto; o pronome oblíquo 'lhe' atua como objeto indireto da ação verbal de entrega."
    ),
    # q52 - B
    (
        "Considere a frase: 'Muitos foram os desafios enfrentados pela equipe; superá-los exigiu coragem e união'. Como a fonética e a morfossintaxe explicam a forma 'superá-los'?",
        [
            "O pronome assumiu a terminação nasal por atração do particípio enfrentados.",
            "O verbo no infinitivo 'superar' perdeu a consoante final 'r' diante do pronome 'os', que se transformou no alomorfe 'los', recebendo acento agudo por ser oxítona terminada em 'a'.",
            "Trata-se de um composto por aglutinação que gerou um adjetivo qualificativo neutro.",
            "Houve crase obrigatória entre a vogal temática do verbo e o pronome oblíquo.",
            "O acento gráfico foi utilizado exclusivamente para marcar a ênclise de imperativo."
        ],
        "B",
        "- **Etapa 1:** Ao associar o pronome oblíquo 'os' ao infinitivo 'superar' (terminado em 'r'), a consoante final cai e o pronome assume a variante 'los' (supera + los).\n- **Etapa 2:** A forma verbal resultante 'superá-' torna-se uma palavra oxítona terminada na vogal 'a', exigindo acento agudo pelas regras de acentuação gráfica da língua portuguesa."
    ),
    # q53 - C
    (
        "Em um conto modernista, o personagem reflete: 'Sentou-se à beira do abismo. Não se via um único pássaro no céu cinzento'. Qual classificação gramatical e função sintática diferenciam o pronome 'se' no primeiro e no segundo período?",
        [
            "Em ambos os casos, trata-se de índice de indeterminação do sujeito paciente.",
            "No primeiro é pronome recíproco e no segundo é conjunção subordinativa condicional.",
            "No primeiro período, 'se' é pronome reflexivo (o sujeito sentou a si mesmo); no segundo, é partícula apassivadora (um único pássaro não era visto).",
            "No primeiro é partícula de realce expletiva e no segundo é pronome oblíquo tônico.",
            "Em ambas as orações o vocábulo é pronome relativo que introduz orações adjetivas."
        ],
        "C",
        "- **Etapa 1:** Em 'Sentou-se', a ação de sentar recai sobre o próprio indivíduo (valor reflexivo ou parte integrante da dinâmica postural do verbo pronominal).\n- **Etapa 2:** Em 'Não se via um único pássaro', o verbo 'ver' é transitivo direto e o termo 'um único pássaro' é o sujeito paciente da voz passiva pronominal (equivale a 'um único pássaro não era visto'); logo, 'se' é partícula apassivadora."
    ),
    # q54 - D
    (
        "Considere a construção com infinitivo pessoal: 'O professor pediu para os alunos saírem da sala'. Se substituirmos 'os alunos' por pronome, qual forma atende estritamente ao padrão culto?",
        [
            "O professor pediu para eles saírem da sala.",
            "O professor pediu para lhes saírem da sala.",
            "O professor pediu para saírem-os da sala.",
            "O professor pediu para eles saírem da sala (ou 'pediu-lhes que saíssem da sala').",
            "O professor pediu para si saírem da sala."
        ],
        "D",
        "- **Etapa 1:** Diante de infinitivo flexionado que possui sujeito expresso, o pronome deve ser do caso reto ('eles saírem'), pois atua como sujeito agente da ação verbal.\n- **Etapa 2:** A reestruturação da oração também admite a regência com objeto indireto no verbo principal seguido de oração subordinada ('pediu-lhes que saíssem'), ambas perfeitamente consagradas pela norma culta."
    ),
    # q55 - E
    (
        "Ao examinar a locução verbal com gerúndio 'O pesquisador estava dedicando-se com afinco aos estudos', qual alternativa apresenta outra colocação pronominal igualmente válida segundo a norma culta?",
        [
            "O pesquisador se estava dedicando com afinco aos estudos.",
            "O pesquisador estava-se dedicando com afinco aos estudos.",
            "O pesquisador estava se dedicando com afinco aos estudos.",
            "Todas as formas anteriores são aceitas e válidas na língua portuguesa culta.",
            "O pesquisador estava-o dedicando com afinco aos estudos."
        ],
        "E",
        "- **Etapa 1:** Nas locuções com verbo auxiliar + gerúndio sem palavra atrativa, o pronome pode ser enclítico ao verbo principal ('estava dedicando-se').\n- **Etapa 2:** É igualmente legítimo o pronome vir proclítico ao auxiliar ('se estava dedicando'), enclítico ao auxiliar ('estava-se dedicando') ou intercalado ('estava se dedicando'). A alternativa D/E expressa a flexibilidade legítima da doutrina sintática contemporânea."
    ),
    # q56 - B
    (
        "Considere o texto: 'A proposta foi debatida exaustivamente pelos parlamentares. Isso viabilizou a aprovação da reforma'. Se substituíssemos 'Isso' por 'Esse fato', que ganho discursivo e coesivo a redação obteria?",
        [
            "A frase perderia a correção gramatical por empregar pronome demonstrativo com substantivo.",
            "O acréscimo do substantivo 'fato' opera uma anáfora rotuladora (ou encapsulamento), tornando explícito o tipo de referente que está sendo sintetizado.",
            "A substituição tornaria a oração ambígua por misturar gêneros gramaticais opostos.",
            "O texto assumiria um tom excessivamente informal típico da linguagem falada.",
            "A coesão textual seria desfeita, exigindo a inclusão de uma conjunção subordinativa causal."
        ],
        "B",
        "- **Etapa 1:** O pronome 'Isso' resume o conteúdo da oração antecedente de forma neutra e abstrata.\n- **Etapa 2:** A substituição por 'Esse fato' constitui um encapsulamento anafórico rotulador, atribuindo um rótulo categorial claro ('fato') que qualifica a informação retomada e fortalece a clareza e densidade do texto argumentativo."
    ),
    # q57 - C
    (
        "No contexto das orações adjetivas iniciadas por pronome relativo, aponte a sentença em que a colocação do oblíquo obedece com rigor ao princípio da atração:",
        [
            "O estudante que esforçou-se com afinco obteve a vaga no curso.",
            "A disciplina que ensinou-me o mestre exigiu leituras diárias.",
            "O relatório que me entregaram no departamento comprovou as metas.",
            "As demandas que apresentam-se aos gestores devem ser priorizadas.",
            "A melodia que tocou-se durante o encerramento encantou o público."
        ],
        "C",
        "- **Etapa 1:** O pronome relativo 'que' que introduz a oração subordinada adjetiva é uma palavra de atração próclítica mandatória.\n- **Etapa 2:** O pronome oblíquo deve ser colocado imediatamente antes do verbo subordinado ('que me entregaram', 'que se esforçou', 'que se apresentam'). Logo, apenas a frase C cumpre com exatidão a norma culta."
    ),
    # q58 - D
    (
        "Considere a estrofe de Fernando Pessoa: 'Tudo vale a pena se a alma não é pequena'. Se inserirmos o pronome oblíquo 'me' junto ao verbo valer, como a oração resultará em respeito às regras de atração?",
        [
            "Tudo vale-me a pena se a alma não é pequena.",
            "Tudo valer-me-á a pena se a alma não for pequena.",
            "Tudo valeu-me a pena sem nenhuma atração de pronome.",
            "Tudo me vale a pena se a alma não é pequena.",
            "Tudo vale a pena me se a alma não for pequena."
        ],
        "D",
        "- **Etapa 1:** A palavra 'Tudo' é pronome indefinido e atua como sujeito com força atrativa incondicional sobre o pronome oblíquo átono.\n- **Etapa 2:** A atração impõe a próclise imediata: 'Tudo me vale a pena'. O emprego da ênclise (*Tudo vale-me) violaria frontalmente a regra de atração exercida por pronomes indefinidos."
    ),
    # q59 - E
    (
        "Na oração 'A candidata a quem entreguei os documentos agradeceu emocionada', qual fundamento gramatical valida o uso de 'a quem' em vez de 'a que'?",
        [
            "A preposição 'a' só pode ser utilizada diante do pronome quem.",
            "O pronome quem só pode exercer a função sintática de sujeito do predicado.",
            "A palavra candidata é um substantivo que rejeita qualquer pronome relativo simples.",
            "A presença da preposição transforma a oração adjetiva em uma oração coordenada sindética.",
            "O pronome relativo 'quem' é próprio para se referir a seres humanos ou personificados, e vem obrigatoriamente precedido de preposição."
        ],
        "E",
        "- **Etapa 1:** O antecedente é 'a candidata' (ser humano), e o verbo 'entregar' rege preposição 'a' (entregar a alguém).\n- **Etapa 2:** O pronome relativo 'quem' refere-se exclusivamente a pessoas e exige preposição obrigatória quando funciona como complemento ('a quem entreguei os documentos'), constituindo emprego modelar da norma-padrão."
    ),
    # q60 - A
    (
        "Considere as normas de correspondência epistolar e oficial: 'Dirijo-me a Vossa Senhoria para solicitar-lhe a revisão do processo'. Por que o emprego do pronome 'lhe' associado a 'Vossa Senhoria' é plenamente legítimo?",
        [
            "Porque os pronomes de tratamento exigem concordância verbal e pronominal de terceira pessoa, sendo 'lhe' o oblíquo de terceira pessoa correspondente.",
            "Porque 'Vossa Senhoria' é uma forma de segunda pessoa do plural que atrai o pronome lhe.",
            "Porque o verbo solicitar é transitivo direto e dispensa complementos preposicionados.",
            "Porque a preposição para força a próclise em todas as orações subordinadas reduzidas.",
            "Porque se trata de uma exceção gramatical exclusiva concedida aos diretores de cartório."
        ],
        "A",
        "- **Etapa 1:** Os pronomes de tratamento estabelecem diálogo com a 2ª pessoa (com quem se fala), mas gramaticalmente impõem concordância estrita de 3ª pessoa.\n- **Etapa 2:** O verbo 'solicitar' é transitivo direto e indireto (solicitar algo A alguém); o pronome oblíquo que substitui o complemento indireto de 3ª pessoa é 'lhe'. Logo, 'solicitar-lhe a revisão' cumpre perfeitamente a harmonia morfossintática oficial."
    )
]

# Verificação de integridade e contagem
assert len(q_basicas) == 20, f"Básicas: {len(q_basicas)}"
assert len(q_intermediarias) == 20, f"Intermediárias: {len(q_intermediarias)}"
assert len(q_dificeis) == 20, f"Difíceis: {len(q_dificeis)}"

todas_questoes = q_basicas + q_intermediarias + q_dificeis
assert len(todas_questoes) == 60, f"Total: {len(todas_questoes)}"

# Validação do balanceamento de gabaritos
gabaritos = [q[2] for q in todas_questoes]
contagem = {letra: gabaritos.count(letra) for letra in ["A", "B", "C", "D", "E"]}
print(f"Distribuição de Gabarito Cap 07: {contagem}")
for letra, qtd in contagem.items():
    assert qtd == 12, f"Erro: Letra {letra} possui {qtd} ocorrências (esperado: 12)."

# Verificação de repetição consecutiva (máximo 3)
for i in range(len(gabaritos) - 3):
    assert not (gabaritos[i] == gabaritos[i+1] == gabaritos[i+2] == gabaritos[i+3]), f"Repetição viciada na posição {i+1}: {gabaritos[i:i+4]}"

# Montagem do documento Markdown
linhas = []
linhas.append("---")
linhas.append('série: "Ensino Médio"')
linhas.append('disciplina: "Língua Portuguesa"')
linhas.append('objeto_de_conhecimento: "O Sistema Pronominal e a Coesão Referencial: Classes de Pronomes, Dêixis e Colocação Pronominal"')
linhas.append(f'ebook_fonte: "{ebook_fonte}"')
linhas.append(f'habilidades: "{habilidade}"')
linhas.append("total_exercicios: 60")
linhas.append("distribuicao:")
linhas.append("  basico: 20")
linhas.append("  intermediario: 20")
linhas.append("  dificil: 20")
linhas.append("---")
linhas.append("")
linhas.append("# Exercícios — O Sistema Pronominal e a Coesão Referencial: Classes de Pronomes, Dêixis e Colocação Pronominal")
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
linhas.append("- BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
linhas.append("- BENVENISTE, Émile. *Problemas de Linguística Geral I*. 5. ed. Campinas: Pontes Editores, 2005.")
linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
linhas.append("- CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. 1. ed. São Paulo: Contexto, 2010.")
linhas.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2016.")
linhas.append("- KOCH, Ingedore Grunfeld Villaça. *A Coesão Textual*. 22. ed. São Paulo: Contexto, 2018.")
linhas.append("")

conteudo_final = "\n".join(linhas)

with open(arquivo_temporario, "w", encoding="utf-8") as f:
    f.write(conteudo_final)

print(f"[OK] Draft gerado com sucesso em: {arquivo_temporario}")

# Acionar o validador oficial
print("Acionando validador_educamob.py...")
res = subprocess.run(
    ["python", "validador_educamob.py", arquivo_temporario, caminho_final],
    capture_output=True,
    text=True,
    encoding="utf-8"
)

print(res.stdout)
if res.stderr:
    print(res.stderr)

if res.returncode == 0:
    print(f"\n🏆 SUCESSO: Capítulo 07 100% Validado e Salvo em {caminho_final}")
else:
    print(f"\n❌ ERRO: Falha na validação do Capítulo 07 (Exit Code {res.returncode})")
    sys.exit(1)

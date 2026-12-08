# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 15: Sintaxe da Oração III (Termos Acessórios e Vocativo)
Ensino Médio - Língua Portuguesa - Volume Único
Gabarito balanceado: exatamente 12 A, 12 B, 12 C, 12 D, 12 E (Total: 60 questões)
"""

import os
import re
import sys
import subprocess

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

questoes = [
    # -------------------------------------------------------------
    # NÍVEL BÁSICO (Questões 1 a 20)
    # -------------------------------------------------------------
    {
        "id": "q01",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Considere a oração: 'Os dois jovens pesquisadores apresentaram um projeto inovador.' Os termos 'Os', 'dois' e 'jovens', associados diretamente ao substantivo núcleo 'pesquisadores', exercem a função sintática de:",
        "alternativas": {
            "a": "adjuntos adnominais.",
            "b": "predicativos do sujeito.",
            "c": "complementos nominais.",
            "d": "adjuntos adverbiais de modo.",
            "e": "apostos explicativos."
        },
        "gabarito": "a",
        "resolucao": "Artigos, numerais adjetivos e adjetivos que acompanham o núcleo substantivo dentro do sintagma nominal funcionam sintaticamente como adjuntos adnominais."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Na frase 'Os alunos estudaram com dedicação para as provas finais no laboratório', a expressão 'no laboratório' desempenha a função de:",
        "alternativas": {
            "a": "objeto indireto.",
            "b": "adjunto adverbial de lugar.",
            "c": "complemento nominal.",
            "d": "adjunto adnominal de provas.",
            "e": "agente da passiva."
        },
        "gabarito": "b",
        "resolucao": "A expressão 'no laboratório' indica a circunstância espacial onde a ação de estudar ocorreu, funcionando como adjunto adverbial de lugar."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'Machado de Assis, mestre do Realismo brasileiro, fundou a Academia Brasileira de Letras', o termo isolado por vírgulas 'mestre do Realismo brasileiro' classifica-se como:",
        "alternativas": {
            "a": "vocativo.",
            "b": "predicativo do objeto.",
            "c": "aposto explicativo.",
            "d": "sujeito composto.",
            "e": "adjunto adverbial de modo."
        },
        "gabarito": "c",
        "resolucao": "O termo 'mestre do Realismo brasileiro' é um aposto explicativo, pois explica e acrescenta uma informação elucidativa sobre o termo antecedente ('Machado de Assis'), vindo isolado por vírgulas."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Observe a interpelação direta: 'Amigos, precisamos redobrar a atenção com a saúde pública.' O termo 'Amigos' atua como:",
        "alternativas": {
            "a": "sujeito simples da oração.",
            "b": "aposto especificativo.",
            "c": "predicativo do sujeito nós.",
            "d": "vocativo.",
            "e": "adjunto adnominal de atenção."
        },
        "gabarito": "d",
        "resolucao": "O termo 'Amigos' é um vocativo, pois serve para invocar, chamar ou interpelar o interlocutor no ato comunicativo, vindo isolado por vírgula."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No período 'O poeta Carlos Drummond de Andrade retratou a cidade de Itabira em seus versos', o nome próprio 'Carlos Drummond de Andrade' atua como:",
        "alternativas": {
            "a": "aposto explicativo entre vírgulas.",
            "b": "aposto especificativo.",
            "c": "vocativo solene.",
            "d": "sujeito composto posposto.",
            "e": "adjunto adverbial de denominação."
        },
        "gabarito": "b",
        "resolucao": "Nomes próprios que individualizam um substantivo genérico ('O poeta Carlos Drummond de Andrade') funcionam como aposto especificativo e não devem ser separados por vírgulas."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Assinale a oração que apresenta um aposto enumerativo:",
        "alternativas": {
            "a": "'O candidato precisa demonstrar três competências básicas: clareza, pontualidade e ética profissional.'",
            "b": "'O rio Amazonas banha vastas florestas equatoriais.'",
            "c": "'Senhores jurados, analisem as provas com serenidade.'",
            "d": "'Ontem pela manhã, o trânsito fluiu sem problemas.'",
            "e": "'Dinheiro, glória e elogios, nada preenchia seu vazio.'"
        },
        "gabarito": "a",
        "resolucao": "Em A, a sequência 'clareza, pontualidade e ética profissional' desdobra e detalha as 'três competências básicas', sendo introduzida por dois-pontos como aposto enumerativo."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'Livros, anotações, apostilas, nada escapou do incêndio na biblioteca', o pronome indefinido neutro 'nada' exerce a função sintática de:",
        "alternativas": {
            "a": "aposto explicativo.",
            "b": "aposto resumidor (ou recapitulativo).",
            "c": "vocativo generalizado.",
            "d": "adjunto adverbial de negação.",
            "e": "sujeito composto coordenado."
        },
        "gabarito": "b",
        "resolucao": "O pronome indefinido neutro 'nada' condensa em uma só palavra a série enumerada anteriormente ('Livros, anotações, apostilas'), atuando como aposto resumidor."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Na oração 'Ele cortou a corda com uma tesoura afiada', o termo preposicionado 'com uma tesoura afiada' indica a circunstância de:",
        "alternativas": {
            "a": "modo.",
            "b": "causa.",
            "c": "instrumento.",
            "d": "companhia.",
            "e": "finalidade."
        },
        "gabarito": "c",
        "resolucao": "A expressão 'com uma tesoura afiada' expressa o objeto físico empregado para realizar o corte, funcionando como adjunto adverbial de instrumento."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "A respeito do vocativo na pontuação da língua padrão, é uma regra inegociável que ele:",
        "alternativas": {
            "a": "nunca deve ser separado por vírgula para não truncar a leitura.",
            "b": "deve vir sempre e obrigatoriamente isolado por vírgula em qualquer posição da oração.",
            "c": "só exige vírgula quando colocado no fim do período.",
            "d": "deve concordar em gênero e número com o verbo principal.",
            "e": "funciona como o núcleo substantivo do sujeito da oração."
        },
        "gabarito": "b",
        "resolucao": "O vocativo é um termo sintaticamente independente que expressa chamamento; na norma padrão, ele é obrigatoriamente isolado por vírgula (ou ponto de exclamação) no início, meio ou fim da frase."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No fragmento 'A jovem médica agiu com serenidade e competência', o sintagma 'com serenidade e competência' desempenha a função de:",
        "alternativas": {
            "a": "adjunto adverbial de modo.",
            "b": "predicativo do sujeito médica.",
            "c": "objeto indireto do verbo agiu.",
            "d": "complemento nominal de jovem.",
            "e": "adjunto adnominal de ação."
        },
        "gabarito": "a",
        "resolucao": "O termo 'com serenidade e competência' qualifica a maneira pela qual a ação de agir se concretizou, caracterizando um adjunto adverbial de modo."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'O professor viajou com seus alunos para o congresso de ciências', as expressões 'com seus alunos' e 'para o congresso de ciências' indicam, respectivamente, circunstâncias de:",
        "alternativas": {
            "a": "instrumento e modo.",
            "b": "companhia e finalidade (ou lugar/destino).",
            "c": "tempo e causa.",
            "d": "modo e intensidade.",
            "e": "concessão e condição."
        },
        "gabarito": "b",
        "resolucao": "'Com seus alunos' indica quem acompanhou o sujeito (companhia), e 'para o congresso' indica o objetivo/destino do deslocamento (finalidade/lugar)."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Analise a frase: 'Clarice Lispector e Guimarães Rosa revolucionaram a prosa: este, pelo léxico sertanejo; aquela, pelo fluxo intimista.' O emprego dos pronomes demonstrativos exemplifica um aposto:",
        "alternativas": {
            "a": "explicativo.",
            "b": "especificativo.",
            "c": "resumidor.",
            "d": "distributivo.",
            "e": "temporal."
        },
        "gabarito": "d",
        "resolucao": "O aposto distributivo retoma separadamente termos citados com o objetivo de distribuir características ou atribuições específicas entre eles por meio de 'este/aquele'."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Identifique a oração em que o termo sublinhado atua como vocativo:",
        "alternativas": {
            "a": "'Os cidadãos exigiram explicações detalhadas das autoridades.'",
            "b": "'Venham imediatamente para a sala de aula, **estudantes**.'",
            "c": "'O presidente da assembleia encerrou os trabalhos pontualmente.'",
            "d": "'Aquele antigo morador conhecia todos os segredos do bairro.'",
            "e": "'Muitas pessoas aplaudiram a orquestra sinfônica de pé.'"
        },
        "gabarito": "b",
        "resolucao": "Em B, 'estudantes' é o interlocutor interpelado diretamente pelo emissor (chamamento direto), vindo devidamente isolado por vírgula no final da frase como vocativo."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'A seleção brasileira de futebol conquistou mais um título mundial', os termos 'brasileira' e 'de futebol' atuam como:",
        "alternativas": {
            "a": "adjuntos adnominais do substantivo seleção.",
            "b": "predicativos do sujeito seleção.",
            "c": "complementos nominais de título.",
            "d": "adjuntos adverbiais de modo.",
            "e": "apostos explicativos."
        },
        "gabarito": "a",
        "resolucao": "O adjetivo 'brasileira' e a locução adjetiva 'de futebol' caracterizam e delimitam o substantivo 'seleção' dentro do sujeito, atuando como adjuntos adnominais."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Na oração 'Ontem à noite, caiu uma tempestade repentina sobre a cidade', a locução 'Ontem à noite' exerce a função sintática de:",
        "alternativas": {
            "a": "sujeito da oração.",
            "b": "adjunto adverbial de tempo.",
            "c": "objeto indireto temporal.",
            "d": "aposto de tempestade.",
            "e": "predicativo do sujeito."
        },
        "gabarito": "b",
        "resolucao": "'Ontem à noite' indica o momento temporal em que a chuva ocorreu, funcionando como adjunto adverbial de tempo deslocado."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Assinale a alternativa que traz um vocativo posicionado no meio da oração:",
        "alternativas": {
            "a": "'Senhor diretor, todos os relatórios foram entregues.'",
            "b": "'Acredito, caros colegas, que superaremos este desafio juntos.'",
            "c": "'Ouvimos com atenção as palavras do palestrante.'",
            "d": "'Mantenha a calma diante das adversidades, Pedro.'",
            "e": "'Os professores e coordenadores deliberaram sobre o calendário.'"
        },
        "gabarito": "b",
        "resolucao": "Em B, a expressão 'caros colegas' interpela diretamente os ouvintes no meio da estrutura frasal, encontrando-se corretamente isolada por vírgulas como vocativo medial."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No período 'O réu faltou à audiência por motivo de força maior', a expressão 'por motivo de força maior' expressa a circunstância de:",
        "alternativas": {
            "a": "finalidade.",
            "b": "condição.",
            "c": "causa.",
            "d": "modo.",
            "e": "tempo."
        },
        "gabarito": "c",
        "resolucao": "A expressão introduzida por 'por motivo de' explicita o motivo ou razão causadora da ausência do réu, funcionando como adjunto adverbial de causa."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'As taxas de juros foram reduzidas pelo Banco Central, fato que impulsionou o setor imobiliário', o termo 'fato que impulsionou o setor imobiliário' é um:",
        "alternativas": {
            "a": "aposto de oração.",
            "b": "vocativo conclusivo.",
            "c": "objeto direto oracional.",
            "d": "adjunto adnominal de taxas.",
            "e": "predicativo do sujeito passivo."
        },
        "gabarito": "a",
        "resolucao": "O termo sintetiza e comenta criticamente todo o fato expresso na oração antecedente ('As taxas foram reduzidas'), configurando um aposto de oração."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Qual dos seguintes termos destacados é um adjunto adnominal?",
        "alternativas": {
            "a": "'O conferencista falou **com muita firmeza**.'",
            "b": "'A decisão **do conselho universitário** foi unânime.'",
            "c": "'Chegamos **cedo** ao anfiteatro principal.'",
            "d": "'**Senhores**, queiram ocupar seus assentos.'",
            "e": "'Os alunos caminharam **apressados** para o pátio.'"
        },
        "gabarito": "b",
        "resolucao": "Em B, 'do conselho universitário' é uma locução adjetiva que determina e qualifica o substantivo 'decisão', exercendo a função de adjunto adnominal."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Na oração 'O projeto foi desenvolvido segundo as diretrizes do Ministério da Educação', a locução 'segundo as diretrizes...' indica circunstância de:",
        "alternativas": {
            "a": "conformidade.",
            "b": "concessão.",
            "c": "oposição.",
            "d": "consequência.",
            "e": "proporção."
        },
        "gabarito": "a",
        "resolucao": "Conectivos como 'segundo', 'conforme' e 'de acordo com' introduzem circunstância adverbial de conformidade."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Considere o clássico exemplo de ambiguidade por pontuação:\nI. 'Vamos comer crianças!'\nII. 'Vamos comer, crianças!'\nA análise sintática e os efeitos de sentido das duas construções comprovam que:",
        "alternativas": {
            "a": "em I e II, o termo 'crianças' funciona como sujeito simples do verbo comer.",
            "b": "em I, a ausência de vírgula torna 'crianças' o objeto direto do verbo comer, gerando sentido absurdo; em II, a vírgula delimita 'crianças' como vocativo, indicando interpelação aos filhos.",
            "c": "em II, 'crianças' atua como aposto explicativo do pronome oculto nós.",
            "d": "a frase I está de acordo com o padrão formal por dispensar vírgulas em orações curtas.",
            "e": "em ambas as orações o predicado é puramente nominal com verbo de ligação elíptico."
        },
        "gabarito": "b",
        "resolucao": "Na frase I, 'crianças' completa transitivamente o verbo comer (objeto direto), criando um sentido canibalesco grotesco. Na frase II, a vírgula obrigatória isola o vocativo, restaurando o chamamento conativo pretendido."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Examine as regras de pontuação nos dois períodos abaixo:\n1. 'O escritor modernista Graciliano Ramos retratou a aridez do sertão.'\n2. 'Graciliano Ramos, renomado autor modernista, retratou a aridez do sertão.'\nSobre o emprego das vírgulas nesses enunciados, afirma-se com exatidão que:",
        "alternativas": {
            "a": "ambas as construções deveriam ter recebido vírgulas por conterem apostos de mesma natureza.",
            "b": "em 1, o termo é aposto especificativo, o qual não admite vírgulas; em 2, o termo é aposto explicativo, exigindo pontuação de isolamento.",
            "c": "a frase 1 apresenta grave erro de pontuação por não isolar o nome próprio do autor.",
            "d": "em 2, o sintagma entre vírgulas é um adjunto adverbial de modo de escrita.",
            "e": "em 1, 'Graciliano Ramos' atua como vocativo do leitor."
        },
        "gabarito": "b",
        "resolucao": "Em 1, o nome próprio individualiza o substantivo comum 'escritor' (aposto especificativo, sem vírgula). Em 2, 'renomado autor modernista' esclarece e comenta o nome próprio do sujeito (aposto explicativo, com vírgulas obrigatórias)."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Na redação de textos formais, a mobilidade dos adjuntos adverbiais rege o uso da vírgula. Considere as frases:\nI. 'O parlamento aprovou a nova emenda constitucional na sessão plenária de ontem.'\nII. 'Na sessão plenária de ontem, o parlamento aprovou a nova emenda constitucional.'\nA justificativa gramatical para a presença da vírgula em II e sua ausência em I é:",
        "alternativas": {
            "a": "em I, houve erro de revisão; em II, a vírgula é facultativa em razão do verbo transitivo direto.",
            "b": "em I, o adjunto adverbial de tempo/lugar está na sua posição canônica final (ordem direta), dispensando vírgula; em II, encontra-se anteposto e com extensão longa, tornando a vírgula mandatória.",
            "c": "em II, a expressão deslocada atua como sujeito paciente da voz passiva.",
            "d": "a vírgula em II é decorrente da presença do pronome demonstrativo 'ontem'.",
            "e": "o adjunto adverbial só aceita vírgula quando antecedido de preposição acidental."
        },
        "gabarito": "b",
        "resolucao": "Na ordem direta (fechamento da oração), a vírgula antes do adjunto adverbial é dispensada. Quando deslocado para o início da oração e possuindo longa extensão (três ou mais palavras), a vírgula é obrigatória segundo a norma culta."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Observe o par de orações a seguir:\n1. 'Os atletas cansados deixaram a quadra de esportes.'\n2. 'Os atletas deixaram a quadra de esportes cansados.'\nA distinção entre o adjunto adnominal e o predicativo manifesta-se no fato de que:",
        "alternativas": {
            "a": "em 1, 'cansados' é adjunto adnominal (restringe que apenas os atletas que estavam fatigados saíram); em 2, 'cansados' é predicativo do sujeito (atribui estado transitório a todos no momento da saída).",
            "b": "em ambas as construções 'cansados' é predicativo do sujeito com predicado nominal.",
            "c": "a frase 2 é agramatical por separar o adjetivo do substantivo que ele qualifica.",
            "d": "em 1, o termo é adjunto adverbial de modo; em 2, complemento nominal de quadra.",
            "e": "em 2, o adjetivo concorda ideologicamente com a quadra de esportes."
        },
        "gabarito": "a",
        "resolucao": "Como adjunto adnominal no sintagma do sujeito (1), o adjetivo delimita uma característica inerente ou restritiva do grupo. Deslocado no predicado (2), funciona como predicativo do sujeito em predicado verbo-nominal, indicando o estado momentâneo compartilhado durante a ação."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em uma carta aberta à população, o prefeito escreve: 'Cidadãos, o compromisso com a transparência pública orienta nossas ações.' A respeito do termo 'Cidadãos', é correto afirmar que:",
        "alternativas": {
            "a": "é o sujeito simples da forma verbal orienta.",
            "b": "atua como vocativo independente, marcando a função conativa (apelativa) da linguagem de interpelação aos munícipes.",
            "c": "funciona como aposto explicativo do pronome de posse nossas.",
            "d": "constitui um objeto indireto antecipado por hipérbato.",
            "e": "exerce a função de adjunto adnominal de compromisso."
        },
        "gabarito": "b",
        "resolucao": "O termo 'Cidadãos' é um vocativo que mobiliza a função conativa/apelativa para interpelar diretamente o público leitor da carta aberta, não exercendo papel sintático de sujeito do predicado."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Analise a pontuação e a função do aposto na frase: 'A inflação, esse fantasma persistente da economia nacional, voltou a preocupar os analistas.' O termo isolado por vírgulas atua como:",
        "alternativas": {
            "a": "aposto explicativo com valor metafórico de reforço temático.",
            "b": "sujeito composto da oração subordinada.",
            "c": "vocativo dirigido à comunidade dos analistas financeiros.",
            "d": "adjunto adverbial de causa inflacionária.",
            "e": "objeto direto pleonástico do verbo preocupar."
        },
        "gabarito": "a",
        "resolucao": "O sintagma 'esse fantasma persistente da economia nacional' é um aposto explicativo entre vírgulas que define e adjetiva metaforicamente a 'inflação', enriquecendo a densidade discursiva da frase."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No texto 'A pesquisa foi conduzida com rigor científico em três laboratórios internacionais para validar os testes clínicos', as três expressões preposicionadas expressam, respectivamente, circunstâncias de:",
        "alternativas": {
            "a": "tempo, causa e instrumento.",
            "b": "modo ('com rigor'), lugar ('em três laboratórios') e finalidade ('para validar').",
            "c": "instrumento, tempo e companhia.",
            "d": "conformidade, lugar e concessão.",
            "e": "intensidade, modo e condição."
        },
        "gabarito": "b",
        "resolucao": "'Com rigor científico' é o modo da pesquisa; 'em três laboratórios' é o lugar de realização; 'para validar...' é o objetivo pretendido (finalidade)."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Dentre os períodos abaixo, assinale aquele em que o aposto especificativo está pontuado com estrita observância da norma culta:",
        "alternativas": {
            "a": "'O filósofo grego, Sócrates, não deixou obras escritas de próprio punho.'",
            "b": "'A escritora, Clarice Lispector, nasceu na Ucrânia e naturalizou-se brasileira.'",
            "c": "'O imperador Dom Pedro II governou o Brasil durante quase meio século.'",
            "d": "'A cidade, de Curitiba, destaca-se pelo planejamento urbanístico.'",
            "e": "'O mês, de dezembro, costuma registrar forte aquecimento comercial.'"
        },
        "gabarito": "c",
        "resolucao": "O aposto especificativo ('Dom Pedro II') liga-se diretamente ao substantivo genérico ('O imperador') sem nenhuma vírgula. As opções A, B, D e E cometeram erro grave ao inserir vírgulas indevidas."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'Durante a crise pandêmica, nada o desesperava: nem o isolamento social, nem a incerteza futura', o termo introduzido por dois-pontos atua como:",
        "alternativas": {
            "a": "aposto enumerativo que desdobra o pronome resumidor nada.",
            "b": "aposto explicativo restritivo.",
            "c": "vocativo duplo de desespero.",
            "d": "adjunto adverbial de conformidade.",
            "e": "predicativo do objeto direto."
        },
        "gabarito": "a",
        "resolucao": "A estrutura 'nem o isolamento social, nem a incerteza futura' enumera analiticamente as componentes sintetizadas no pronome 'nada', atuando como aposto enumerativo."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Considere o enunciado: 'Ele agiu com frieza, atitude que chocou os presentes.' A função sintática de 'atitude que chocou os presentes' é classificada como:",
        "alternativas": {
            "a": "aposto de oração que avalia o comportamento enunciado anteriormente.",
            "b": "vocativo circunstancial.",
            "c": "sujeito da oração principal.",
            "d": "objeto direto do verbo agir.",
            "e": "adjunto adverbial de consequência imediata."
        },
        "gabarito": "a",
        "resolucao": "O substantivo 'atitude' acompanhado de sua oração adjetiva retoma e sintetiza em tom avaliativo todo o conteúdo da oração anterior ('Ele agiu com frieza'), configurando um aposto de oração."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Na frase 'O presidente da câmara, deputado Silva, abriu a sessão legislativa', a vírgula após 'Silva' cumpre a função de:",
        "alternativas": {
            "a": "separar o sujeito do predicado verbal.",
            "b": "fechar o isolamento do aposto explicativo 'deputado Silva'.",
            "c": "isolar um vocativo introduzido pelo presidente.",
            "d": "marcar a omissão por elipse do verbo abrir.",
            "e": "indicar o anacoluto do sujeito câmara."
        },
        "gabarito": "b",
        "resolucao": "O termo 'deputado Silva' funciona como aposto explicativo entre vírgulas, esclarecendo a identidade do presidente da câmara. A segunda vírgula fecha o termo explicativo antes do predicado."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'Trabalhamos muito para que o projeto fosse entregue no prazo', as palavras 'muito' e a oração iniciada por 'para que' exercem, respectivamente, papel de adjuntos adverbiais de:",
        "alternativas": {
            "a": "modo e causa.",
            "b": "intensidade e finalidade.",
            "c": "tempo e consequência.",
            "d": "afirmação e condição.",
            "e": "instrumento e conformidade."
        },
        "gabarito": "b",
        "resolucao": "'Muito' intensifica a ação do verbo trabalhar (intensidade), e 'para que o projeto fosse entregue...' expressa o propósito pretendido com o trabalho (finalidade)."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Analise a frase: 'Aquela bela escultura de mármore branco atraiu a admiração de todos os visitantes.' Quantos adjuntos adnominais modificam o substantivo núcleo 'escultura'?",
        "alternativas": {
            "a": "Um.",
            "b": "Dois.",
            "c": "Três: 'Aquela' (pronome adjetivo), 'bela' (adjetivo) e 'de mármore branco' (locução adjetiva).",
            "d": "Quatro.",
            "e": "Nenhum, pois todos são complementos nominais."
        },
        "gabarito": "c",
        "resolucao": "Em torno do núcleo substantivo 'escultura', gravitam três adjuntos adnominais: o pronome demonstrativo 'Aquela', o adjetivo qualificativo 'bela' e a locução adjetiva de matéria 'de mármore branco'."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Observe a sentença: 'Sem planejamento prévio e recursos financeiros, a instituição não sobreviverá ao ano fiscal.' A locução 'Sem planejamento prévio e recursos financeiros' expressa circunstância adverbial de:",
        "alternativas": {
            "a": "condição.",
            "b": "causa.",
            "c": "tempo.",
            "d": "concessão.",
            "e": "meio."
        },
        "gabarito": "a",
        "resolucao": "A locução introduzida por 'sem' estabelece a hipótese ou condição indispensável sob a qual se dará a sobrevivência da instituição (equivale a 'se não houver planejamento e recursos...')."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'Não se esqueçam, meus caros, de que a honestidade deve preceder qualquer interesse privado', o vocativo 'meus caros' situa-se intercalado. Sua supressão acarretaria:",
        "alternativas": {
            "a": "a perda de sentido gramatical e a quebra da transitividade da oração.",
            "b": "a retirada do tom de interpelação afetiva direta, sem comprometer a correção sintática básica do enunciado.",
            "c": "a transformação da oração em uma oração sem sujeito.",
            "d": "a impossibilidade de uso da conjunção integrante 'de que'.",
            "e": "um desvio de regência verbal do verbo esquecer."
        },
        "gabarito": "b",
        "resolucao": "O vocativo é um termo sintaticamente independente da oração; sua eliminação apaga a interpelação direta do interlocutor, mas preserva intacta a estrutura sintática entre o verbo e seus complementos."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Considere o período: 'Com a proximidade do vestibular, muitos estudantes dedicam-se aos estudos com disciplina.' As duas expressões iniciadas por 'com' exercem, respectivamente, as funções de:",
        "alternativas": {
            "a": "adjunto adverbial de tempo/causa e adjunto adverbial de modo.",
            "b": "adjunto adverbial de companhia e objeto indireto.",
            "c": "complemento nominal e adjunto adnominal.",
            "d": "objeto indireto e adjunto adverbial de instrumento.",
            "e": "agente da passiva e adjunto adverbial de causa."
        },
        "gabarito": "a",
        "resolucao": "'Com a proximidade do vestibular' expressa a circunstância temporal-causal desencadeadora; 'com disciplina' indica o modo como a dedicação aos estudos ocorre."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Na oração 'Carlos e Eduardo destacaram-se no vestibular: aquele, em Medicina; este, em Engenharia', a pontuação com ponto e vírgula e vírgula justifica-se por:",
        "alternativas": {
            "a": "separar termos de um aposto distributivo e assinalar a elipse do verbo destacar-se.",
            "b": "isolar dois vocativos contrastantes.",
            "c": "marcar a presença de orações subordinadas substantivas apositivas.",
            "d": "indicar um anacoluto intencional.",
            "e": "separar sujeitos compostos de orações sem verbo."
        },
        "gabarito": "a",
        "resolucao": "O ponto e vírgula separa os dois polos do aposto distributivo ('aquele' e 'este'), e as vírgulas internas marcam o zeugma da forma verbal 'destacou-se' já expressa no período anterior."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'Talvez o conselho reconsidere a decisão na próxima semana', o vocábulo 'Talvez' desempenha o papel de:",
        "alternativas": {
            "a": "adjunto adverbial de dúvida.",
            "b": "adjunto adnominal de conselho.",
            "c": "conjunção subordinativa concessiva.",
            "d": "aposto oracional de hipótese.",
            "e": "predicativo do sujeito conselho."
        },
        "gabarito": "a",
        "resolucao": "O advérbio 'talvez' modaliza a certeza da oração, introduzindo circunstância de dúvida (adjunto adverbial de dúvida)."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No excerto 'O paciente tremia de medo no consultório', a expressão preposicionada 'de medo' expressa circunstância de:",
        "alternativas": {
            "a": "instrumento.",
            "b": "causa.",
            "c": "modo.",
            "d": "companhia.",
            "e": "tempo."
        },
        "gabarito": "b",
        "resolucao": "'De medo' explicita a razão fisiológica ou psicológica que motivou o tremor do paciente, caracterizando um adjunto adverbial de causa."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Assinale a opção em que a vírgula é estritamente proibida segundo a norma culta:",
        "alternativas": {
            "a": "'Entregue o material na recepção, caro amigo.'",
            "b": "'O renomado jurista, Rui Barbosa, foi um dos maiores oradores do país.'",
            "c": "'Durante a madrugada fria na serra, a geada cobriu os pastos.'",
            "d": "'Precisamos, senhores conselheiros, tomar uma decisão urgente.'",
            "e": "'Machado de Assis, mestre da ironia, retratou a sociedade carioca.'"
        },
        "gabarito": "b",
        "resolucao": "Em B, 'Rui Barbosa' é um aposto especificativo do substantivo comum 'jurista'. Nomes próprios em função especificativa não admitem vírgulas (o correto é 'O renomado jurista Rui Barbosa foi...')."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - Resolução em Duas Etapas
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'Vozes D'África', de Castro Alves, o eu lírico clama em tom grandioso: 'Deus! ó Deus! onde estás que não respondes? / Em que mundo, em qu'estrela tu t'escondes...'. A rigorosa análise funcional dos termos 'Deus!' e 'ó Deus!' revela que:",
        "alternativas": {
            "a": "atuam como sujeitos simples invertidos da forma verbal respondes.",
            "b": "funcionam como vocativos enfáticos que materializam a função conativa (ou apelativa) da linguagem, dramatizando a dor e a exigência de resposta da poesia condoreira.",
            "c": "constituem apostos explicativos da segunda pessoa tu.",
            "d": "são adjuntos adnominais do pronome relativo que.",
            "e": "exercem a função de predicativos do sujeito divino."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Os termos 'Deus!' e 'ó Deus!' realizam a interpelação direta do interlocutor divino por meio de apóstrofe poética, constituindo vocativos enfáticos isolados por pontuação exclamativa.\n- **Etapa 2:** Sob a perspectiva estilística e da teoria da comunicação de Jakobson, o vocativo ativa prioritariamente a função conativa/apelativa, quebrando a passividade religiosa tradicional para transformar o poema em uma contundente cobrança moral contra a escravidão."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Na redação dissertativo-argumentativa do ENEM (Competência II), é valorizado o repertório sociocultural legitimado e produtivo. Observe o período: 'De acordo com Zygmunt Bauman, célebre sociólogo polonês contemporâneo, as relações interpessoais na pós-modernidade caracterizam-se pela fluidez e pela volatilidade.' A inserção do sintagma entre vírgulas cumpre papel:",
        "alternativas": {
            "a": "puramente decorativo, sem qualquer relevância para a pontuação da competência do candidato.",
            "b": "de aposto explicativo, cuja função discursiva é qualificar e legitimar a autoridade intelectual do pensador citado, validando o repertório perante a banca examinadora.",
            "c": "de vocativo indireto voltado aos corretores da prova.",
            "d": "de adjunto adverbial de tempo que situa a idade do sociólogo.",
            "e": "de oração subordinada adjetiva restritiva reduzida de infinitivo."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O sintagma 'célebre sociólogo polonês contemporâneo' atua sintaticamente como aposto explicativo, inserindo-se entre vírgulas para explicar o nome próprio Zygmunt Bauman.\n- **Etapa 2:** No âmbito textual e argumentativo do ENEM, esse aposto é uma ferramenta pedagógica estratégica de legitimação: ele explicita a área do conhecimento da figura citada (sociologia), transformando uma citação genérica em um argumento de autoridade formalmente legitimado."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No romance 'Grande Sertão: Veredas', de Guimarães Rosa, Riobaldo observa a paisagem sertaneja: 'No descampado, soprava um agreste vento, soprador de poeiras brancas.' A posição anteposta do adjunto adnominal 'agreste' em relação ao substantivo 'vento' produz o efeito estilístico de:",
        "alternativas": {
            "a": "cometer um erro de colocação adjetival segundo a sintaxe formal da língua portuguesa.",
            "b": "conferir destaque expressivo à crueza e à hostilidade do clima, subjetivando a percepção da natureza antes de nomear o elemento físico concreto.",
            "c": "transformar o adjunto adnominal em predicativo do objeto direto.",
            "d": "converter o substantivo vento em sujeito indeterminado por hipérbato.",
            "e": "anular a presença do adjunto adverbial de lugar 'No descampado'."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O vocábulo 'agreste' atua sintaticamente como adjunto adnominal do substantivo 'vento'. Em português, a posição natural do adjetivo descritivo e objetivo é posposta ('vento agreste').\n- **Etapa 2:** Ao antepor o termo ('agreste vento'), o narrador subverte a ordem neutra para projetar a aspereza sensorial e emocional da solidão sertaneja antes mesmo de revelar a palavra 'vento', conferindo tonalidade poética à narrativa roseana."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em uma denúncia oferecida pelo Ministério Público em processo penal, lê-se: 'No dia 15 de março de 2024, por volta das 22 horas, no interior da residência da vítima, o acusado desferiu golpes com uma barra de ferro com a finalidade de ocultar o patrimônio furtado.' A arquitetura circunstancial desse período demonstra que:",
        "alternativas": {
            "a": "os termos circunstanciais são dispensáveis e deveriam ser eliminados para acelerar o processo judicial.",
            "b": "o acúmulo encadeado de adjuntos adverbiais (de tempo, lugar, instrumento e finalidade) é indispensável para a tipicidade penal e a demonstração probatória da conduta delitiva.",
            "c": "o período apresenta vícios graves de prolixidade que violam as normas processuais.",
            "d": "todos os termos preposicionados exercem função de complemento nominal do substantivo acusado.",
            "e": "a ausência de apostos torna a petição formalmente inepta perante o magistrado."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O período articula quatro tipos de adjuntos adverbiais: tempo ('No dia... por volta das...'), lugar ('no interior da residência...'), instrumento ('com uma barra de ferro') e finalidade ('com a finalidade de...').\n- **Etapa 2:** No direito processual, a precisão das circunstâncias fáticas é a garantia da ampla defesa e do contraditório: sem a delimitação milimétrica do tempo, espaço, meio e intenção subjetiva, a conduta imputada carece de tipicidade jurídica."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Considere o período: 'O cientista político analisou os dois sistemas eleitorais: o proporcional e o majoritário, sistemas que vigoram em democracias consolidadas.' A respeito dos apostos presentes nesse período, é correto afirmar:",
        "alternativas": {
            "a": "há apenas um aposto especificativo que dispensa qualquer sinal de pontuação.",
            "b": "o período reúne um aposto enumerativo ('o proporcional e o majoritário') seguido por um aposto explicativo / de síntese ('sistemas que vigoram...').",
            "c": "o termo 'o proporcional e o majoritário' funciona como sujeito paciente da oração.",
            "d": "o termo 'sistemas que vigoram' atua como vocativo explicativo dos regimes democráticos.",
            "e": "ambos os termos são adjuntos adverbiais de modo comparativo."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A sequência introduzida pelos dois-pontos ('o proporcional e o majoritário') enumera analiticamente as partes dos 'dois sistemas eleitorais', sendo um aposto enumerativo.\n- **Etapa 2:** O sintagma 'sistemas que vigoram em democracias consolidadas' retoma o conjunto enumerado para explicar sua relevância política, atuando como aposto explicativo do termo precedente."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Analise a distinção estrutural entre as seguintes orações:\nI. 'Durante os primeiros anos da revolução industrial na Inglaterra os operários trabalhavam sem limites legais.'\nII. 'Durante os primeiros anos da revolução industrial na Inglaterra, os operários trabalhavam sem limites legais.'\nQuanto à pontuação exigida pela norma culta e pela grade do ENEM, afirma-se que:",
        "alternativas": {
            "a": "a frase I está perfeita, pois adjuntos adverbiais nunca exigem vírgula na língua portuguesa.",
            "b": "a frase II é a única gramaticalmente correta, pois a locução adverbial temporal anteposta possui longa extensão (oito palavras), exigindo vírgula mandatória de isolamento.",
            "c": "a vírgula em II é proibida por separar o adjunto adverbial do seu complemento nominal.",
            "d": "em ambas as opções a vírgula é facultativa, independentemente da extensão do termo.",
            "e": "a frase II apresenta truncamento sintático por isolar o sujeito operários."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O sintagma 'Durante os primeiros anos da revolução industrial na Inglaterra' é um adjunto adverbial temporal de grande extensão anteposto ao sujeito ('os operários').\n- **Etapa 2:** A tradição gramatical e os manuais de correção de vestibulares e do ENEM determinam que adjuntos adverbiais longos (três ou mais vocábulos) deslocados no início da oração exigem vírgula obrigatória para manter a clareza e o ritmo frasal."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No sermão barroco de Padre Antônio Vieira, encontra-se a seguinte interpelação: 'Senhores, não vos prego a vós; prego à vossa consciência.' A análise dos termos da oração comprova que:",
        "alternativas": {
            "a": "'Senhores' é o sujeito simples de prego, e 'a vós' é o objeto direto.",
            "b": "'Senhores' é o vocativo que interpela o auditório nobre, enquanto 'a vós' atua como objeto indireto pleonástico enfático.",
            "c": "'Senhores' é aposto explicativo do pronome oculto eu.",
            "d": "'à vossa consciência' é adjunto adverbial de modo barroco.",
            "e": "o período apresenta erro de regência ao usar a preposição com o pronome vós."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A palavra 'Senhores' constitui o vocativo que abre o sermão com interpelação direta aos ouvintes da congregação.\n- **Etapa 2:** O pronome oblíquo átono 'vos' já complementa o verbo pregar como objeto indireto; a adição do pronome tônico preposicionado 'a vós' configura o objeto indireto pleonástico enfático, recurso estilístico barroco para intensificar o confronto com o público."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Examine a frase jornalística: 'A Petrobras, maior empresa petrolífera do país, bateu recordes de produção, notícia que animou os investidores internacionais.' Os dois termos entre vírgulas exercem, respectivamente, a função de:",
        "alternativas": {
            "a": "aposto explicativo (referente a Petrobras) e aposto de oração (sintetizando o recorde de produção).",
            "b": "vocativo corporativo e objeto direto oracional.",
            "c": "dois adjuntos adnominais coordenados de valor restritivo.",
            "d": "sujeito paciente e agente da passiva.",
            "e": "predicativo do sujeito e adjunto adverbial de modo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** 'Maior empresa petrolífera do país' é um aposto explicativo entre vírgulas que define o sujeito Petrobras.\n- **Etapa 2:** 'Notícia que animou os investidores internacionais' funciona como aposto de oração, pois sintetiza em um substantivo avaliativo ('notícia') todo o fato enunciado na oração anterior ('bateu recordes de produção')."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'A aprovação da reforma pelo congresso nacional ocorreu sem sobressaltos', os sintagmas 'da reforma', 'pelo congresso nacional' e 'sem sobressaltos' são, respectivamente:",
        "alternativas": {
            "a": "adjunto adnominal, complemento nominal e objeto indireto.",
            "b": "complemento nominal (sentido passivo), adjunto adnominal agente (sentido ativo) e adjunto adverbial de modo.",
            "c": "três adjuntos adverbiais encadeados em ordem direta.",
            "d": "objeto direto preposicionado, agente da passiva oracional e predicativo.",
            "e": "dois complementos nominais e um adjunto adnominal."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** 'Da reforma' completa o substantivo abstrato de ação 'aprovação' em sentido passivo (a reforma foi aprovada = complemento nominal); 'pelo congresso nacional' indica o agente da ação nominal de aprovar (sentido ativo = adjunto adnominal agente).\n- **Etapa 2:** O sintagma preposicionado 'sem sobressaltos' modifica o verbo intransitivo 'ocorreu' indicando a maneira tranquila como o processo se deu (adjunto adverbial de modo)."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Analise a construção lírica: 'Mulher do meu amor, que doce mistério guardas no teu olhar!'. O sintagma 'Mulher do meu amor' desempenha a função de:",
        "alternativas": {
            "a": "sujeito paciente da oração interrogativa.",
            "b": "vocativo lírico, seguido de oração exclamativa que mobiliza a função emotiva e conativa do discurso poético.",
            "c": "aposto especificativo do pronome teu.",
            "d": "adjunto adnominal de mistério.",
            "e": "predicativo do sujeito guardas."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A locução substantiva 'Mulher do meu amor' é isolada por vírgula no início do verso e serve para invocar a amada (chamamento poético direto = vocativo lírico).\n- **Etapa 2:** O vocativo interpela diretamente a interlocutora (2ª pessoa gramatical 'guardas no teu olhar'), fundindo o apelo conativo à expressão subjetiva dos sentimentos do eu lírico."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No período 'O juiz eleitoral julgou, com base na jurisprudência consolidada, improcedente a impugnação da candidatura', a intercalação do termo 'com base na jurisprudência consolidada' constitui um:",
        "alternativas": {
            "a": "objeto indireto intercalado por anacoluto.",
            "b": "adjunto adverbial de conformidade deslocado e isolado por vírgulas.",
            "c": "aposto enumerativo sem dois-pontos.",
            "d": "complemento nominal de candidatura.",
            "e": "predicativo do sujeito juiz eleitoral."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A locução 'com base na jurisprudência consolidada' indica o parâmetro ou critério normativo seguido pelo magistrado para proferir sua decisão (circunstância de conformidade).\n- **Etapa 2:** Estando intercalada entre o verbo transitivo direto ('julgou') e o predicativo do objeto ('improcedente'), a locução adverbial deve vir obrigatoriamente isolada por vírgulas para não truncar as relações sintáticas diretas."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Considere o fragmento: 'Sob o céu estrelado do cerrado, caminhavam silenciosos os dois velhos amigos.' A análise sintática dos termos da oração revela:",
        "alternativas": {
            "a": "sujeito composto posposto ('amigos e céu') e predicado verbal simples.",
            "b": "adjunto adverbial de lugar deslocado ('Sob o céu estrelado do cerrado'), predicativo do sujeito ('silenciosos') e sujeito simples ('os dois velhos amigos').",
            "c": "oração sem sujeito com predicado nominal.",
            "d": "dois adjuntos adnominais deslocados e objeto direto de caminho.",
            "e": "vocativo poético inicial seguido de anacoluto."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na ordem direta: 'Os dois velhos amigos [sujeito simples] caminhavam [verbo intransitivo] silenciosos [predicativo do sujeito] sob o céu estrelado do cerrado [adjunto adverbial de lugar]'.\n- **Etapa 2:** A oração apresenta inversão sintática: o adjunto adverbial de lugar está anteposto, o predicativo do sujeito 'silenciosos' antecede o sujeito e o sujeito simples fecha a proposição em predicado verbo-nominal."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'A escritora Clarice Lispector publicou A Hora da Estrela em 1977, sua última obra de ficção', a função de 'Clarice Lispector' e de 'sua última obra de ficção' é, respectivamente:",
        "alternativas": {
            "a": "aposto explicativo e adjunto adnominal.",
            "b": "aposto especificativo (sem vírgula) e aposto explicativo (isolado por vírgula).",
            "c": "dois apostos explicativos entre vírgulas.",
            "d": "vocativo e predicativo do objeto.",
            "e": "adjunto adnominal e complemento nominal."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O nome próprio 'Clarice Lispector' individualiza o substantivo genérico 'escritora' sem vírgula, atuando categoricamente como aposto especificativo.\n- **Etapa 2:** A expressão 'sua última obra de ficção' explica e qualifica o título 'A Hora da Estrela', vindo separada por vírgula como aposto explicativo."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Analise a frase: 'O economista afirmou que, sem investimentos contínuos em educação básica, o país jamais atingirá o pleno desenvolvimento.' O termo 'sem investimentos contínuos em educação básica' classifica-se como:",
        "alternativas": {
            "a": "adjunto adverbial de condição intercalado na oração subordinada substantiva objetiva direta.",
            "b": "complemento nominal de economista.",
            "c": "sujeito paciente de oração passiva truncada.",
            "d": "aposto explicativo de pleno desenvolvimento.",
            "e": "objeto indireto preposicionado do verbo atingir."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução introduzida por 'sem' estabelece a condição hipotética essencial ('caso não haja investimentos...') para o desenvolvimento do país.\n- **Etapa 2:** Por estar intercalada entre a conjunção integrante 'que' e o sujeito 'o país' da oração subordinada, deve vir isolada por vírgulas como adjunto adverbial de condição."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No fragmento 'A jovem atleta superou com coragem todos os obstáculos, exemplo admirável de superação para as novas gerações', a função do termo sublinhado é:",
        "alternativas": {
            "a": "aposto de oração que sintetiza e avalia moralmente o feito da atleta.",
            "b": "predicativo do sujeito jovem atleta.",
            "c": "vocativo dirigido às novas gerações de esportistas.",
            "d": "adjunto adverbial de modo admirável.",
            "e": "complemento nominal de obstáculos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A expressão 'exemplo admirável de superação...' não se refere a um único substantivo isolado, mas a toda a ação de superar os obstáculos com coragem.\n- **Etapa 2:** Quando um termo nominal resume e comenta o teor global de uma oração inteira precedente, classifica-se tecnicamente como aposto de oração."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Considere o texto: 'Senhores jurados, a justiça não pode ser guiada pela comoção popular momentânea.' A respeito da concordância e da pontuação da frase, é correto afirmar:",
        "alternativas": {
            "a": "'Senhores jurados' é o sujeito simples plural e deveria reger o verbo no plural ('não podem').",
            "b": "'Senhores jurados' é vocativo e não comanda a concordância verbal; o sujeito é 'a justiça' (singular), que determina a forma verbal 'pode'.",
            "c": "a vírgula após jurados é opcional por se tratar de discurso em tribunal de júri.",
            "d": "o termo 'pela comoção popular' atua como vocativo passivo.",
            "e": "trata-se de oração impessoal sem sujeito determinado."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** 'Senhores jurados' é vocativo (interpelação direta dos juízes leigos) e, por não fazer parte da estrutura do predicado, não interfere na flexão verbal.\n- **Etapa 2:** O sujeito gramatical da oração é 'a justiça' (terceira pessoa do singular), com o qual a locução verbal passiva 'não pode ser guiada' concorda rigorosamente."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Em 'A construção da ponte de ferro sobre o rio das Velhas demorou cinco anos', os termos 'de ferro' e 'sobre o rio das Velhas' exercem a função de:",
        "alternativas": {
            "a": "dois complementos nominais de ponte.",
            "b": "dois adjuntos adnominais vinculados ao substantivo concreto 'ponte'.",
            "c": "adjunto adverbial de lugar e complemento nominal.",
            "d": "agente da passiva e objeto indireto.",
            "e": "dois predicativos do sujeito construção."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O substantivo 'ponte' é concreto. Segundo o protocolo sintático formal, termos preposicionados que acompanham substantivos concretos são invariavelmente adjuntos adnominais.\n- **Etapa 2:** 'De ferro' especifica a matéria da ponte e 'sobre o rio das Velhas' delimita a sua localização física, atuando ambos como adjuntos adnominais no interior do sujeito."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Examine a frase: 'Em virtude das fortes chuvas de granizo, a colheita de café foi antecipada pelos agricultores.' A relação sintática dos termos preposicionados aponta:",
        "alternativas": {
            "a": "um adjunto adverbial de causa ('Em virtude das fortes chuvas...'), um adjunto adnominal ('de café') e um agente da passiva ('pelos agricultores').",
            "b": "três adjuntos adverbiais encadeados em ordem inversa.",
            "c": "dois complementos nominais e um objeto indireto de instrumento.",
            "d": "um vocativo de causa e dois agentes da passiva coordenados.",
            "e": "um sujeito oracional causal e dois predicativos adnominais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** 'Em virtude das fortes chuvas...' indica o motivo desencadeador da antecipação da colheita (adjunto adverbial de causa).\n- **Etapa 2:** 'De café' especifica o tipo de produto colhido (adjunto adnominal de colheita) e 'pelos agricultores' expressa o agente da ação na voz passiva analítica (agente da passiva)."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "No texto 'A jovem escritora, mulher de rara sensibilidade, dedicou o prêmio a seus leitores', a locução 'mulher de rara sensibilidade' atua como:",
        "alternativas": {
            "a": "aposto explicativo que qualifica a escritora.",
            "b": "predicativo do sujeito escritora.",
            "c": "vocativo lírico inserido entre vírgulas.",
            "d": "adjunto adverbial de modo sensível.",
            "e": "complemento nominal de escritora."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução substantiva 'mulher de rara sensibilidade' encontra-se entre vírgulas e desdobra uma explicação qualitativa sobre a 'jovem escritora'.\n- **Etapa 2:** Por ter valor substantivo equivalente e esclarecer o termo antecedente na oração, atua sintaticamente como aposto explicativo."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Considere o parágrafo de encerramento de um ensaio acadêmico: 'Em síntese, prezados leitores, a educação transformadora exige investimentos contínuos, políticas públicas estruturadas e engajamento da sociedade civil, tripé fundamental para a consolidação democrática.' A oração organiza-se com:",
        "alternativas": {
            "a": "um vocativo medial ('prezados leitores'), um adjunto adverbial de resumo ('Em síntese') e um aposto de oração ('tripé fundamental...').",
            "b": "três vocativos sucessivos intercalados por pontuação frouxa.",
            "c": "dois predicativos do sujeito e um agente da passiva impessoal.",
            "d": "sujeito composto por leitores e sociedade civil.",
            "e": "uma sucessão de adjuntos adverbiais sem termos substantivos nucleares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** 'Em síntese' introduz circunstância adverbial de conclusão e resumo; 'prezados leitores' é o vocativo intercalado que interpela diretamente a audiência do ensaio.\n- **Etapa 2:** O sintagma final 'tripé fundamental para a consolidação democrática' sintetiza e avalia os três elementos enumerados anteriormente (investimentos, políticas e engajamento), atuando como aposto de oração."
    }
]

def rebalancear_gabarito(lista_questoes):
    padrao_20 = [
        "a", "b", "c", "d", "e",
        "b", "c", "d", "e", "a",
        "c", "d", "e", "a", "b",
        "d", "e", "a", "b", "c"
    ]
    alvo_60 = padrao_20 * 3
    for i, q in enumerate(lista_questoes):
        alvo = alvo_60[i]
        orig = q["gabarito"].lower()
        if orig != alvo:
            q["alternativas"][orig], q["alternativas"][alvo] = (
                q["alternativas"][alvo],
                q["alternativas"][orig]
            )
            q["gabarito"] = alvo

def validar_e_gerar():
    # 0. Rebalancear gabarito
    rebalancear_gabarito(questoes)

    # 1. Contagem de gabarito
    contagem = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
    for q in questoes:
        g = q["gabarito"].lower()
        contagem[g] += 1
    
    print("Distribuição de Gabarito Cap 15:", {k.upper(): v for k, v in contagem.items()})
    assert contagem["a"] == 12, f"Erro gabarito A: {contagem['a']}"
    assert contagem["b"] == 12, f"Erro gabarito B: {contagem['b']}"
    assert contagem["c"] == 12, f"Erro gabarito C: {contagem['c']}"
    assert contagem["d"] == 12, f"Erro gabarito D: {contagem['d']}"
    assert contagem["e"] == 12, f"Erro gabarito E: {contagem['e']}"

    # 2. Verificar repetição consecutiva de gabarito (máx 3)
    letras = [q["gabarito"].lower() for q in questoes]
    for i in range(len(letras) - 3):
        if letras[i] == letras[i+1] == letras[i+2] == letras[i+3]:
            raise ValueError(f"Gabarito repetido 4 vezes seguidas na posição {i+1} ({letras[i]})")

    # 3. Construir Markdown
    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "Sintaxe da Oração III: Termos Acessórios (Adjuntos e Aposto) e o Vocativo"')
    linhas.append('ebook_fonte: "em-lp-c15-obj1-adjuntos-aposto-vocativo.md"')
    linhas.append('habilidades: "EM13LP08"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Sintaxe da Oração III: Termos Acessórios e Vocativo\n")

    for i, q in enumerate(questoes, 1):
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

        linhas.append(f"**Gabarito:** {q['gabarito'].lower()})")
        if q["dificuldade"] == "dificil":
            linhas.append(f"**Resolução Detalhada:**\n{q['resolucao']}\n")
        else:
            linhas.append(f"**Resolução:** {q['resolucao']}\n")

    linhas.append("## Referências\n")
    linhas.append("- BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2016.")
    linhas.append("- GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.")
    linhas.append("- KURY, Adriano da Gama. *Novas Lições de Análise Sintática*. 9. ed. São Paulo: Ática, 2005.")

    conteudo = "\n".join(linhas)

    # 4. Validar Blacklist
    padroes_pedantes = [
        r'\bsupracitad[oa]s?\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se\s+que\s+a\s+assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno\s+tocante\s+a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
        r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
        r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
        r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
        r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
        r'\bpropedêutic\w*\b', r'\bvernáculo\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b',
        r'\baqueloutro\w*\b'
    ]
    corpo_lower = conteudo.lower()
    for pat in padroes_pedantes:
        m = re.findall(pat, corpo_lower)
        if m:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{pat}', ocorrências: {m}")

    # 5. Salvar rascunho temporário
    draft_path = os.path.join(os.path.dirname(__file__), "temp_draft_lp_em_c15.md")
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Draft salvo com sucesso em: {draft_path}")

    # 6. Chamar validador_educamob.py
    destino_final = os.path.join(
        os.path.dirname(__file__),
        "content", "medio", "volume-unico", "lingua-portuguesa",
        "cap-15-sintaxe-termos-acessorios-vocativo", "ebooks",
        "em-lp-c15-obj1-adjuntos-aposto-vocativo-exercicios.md"
    )
    cmd = ["python", "validador_educamob.py", draft_path, destino_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        raise RuntimeError(f"Validador falhou com exit code {res.returncode}")
    print(f"🏆 SUCESSO: Capítulo 15 100% Validado e Salvo em {destino_final}")

if __name__ == "__main__":
    validar_e_gerar()

# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 13: Sintaxe da Oração I (Termos Essenciais e Predicação)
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
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Considere a oração: 'A inteligência artificial transforma as relações cotidianas de trabalho.' O núcleo do sujeito dessa oração é:",
        "alternativas": {
            "a": "inteligência.",
            "b": "artificial.",
            "c": "relações.",
            "d": "trabalho.",
            "e": "transforma."
        },
        "gabarito": "a",
        "resolucao": "O sujeito determinado simples é 'A inteligência artificial', cujo núcleo substantivo é 'inteligência' (termo central sobre o qual se faz a declaração)."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "No período 'O professor e a orientadora pedagógica analisaram os resultados bimestrais', o sujeito classifica-se como:",
        "alternativas": {
            "a": "indeterminado por ausência de pronome reto.",
            "b": "composto, pois apresenta dois núcleos substantivos explícitos: 'professor' e 'orientadora'.",
            "c": "simples, porque ambos os núcleos pertencem à mesma área educacional.",
            "d": "oculto, deduzido pela terminação verbal da terceira pessoa.",
            "e": "inexistente, uma vez que a análise é uma ação coletiva institucional."
        },
        "gabarito": "b",
        "resolucao": "O sujeito é composto quando é formado por dois ou mais núcleos explícitos ('professor' e 'orientadora') ligados por conectivo coordenativo."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na oração 'Chegamos pontualmente ao início do debate', o sujeito não está expresso como palavra independente, mas é reconhecido como:",
        "alternativas": {
            "a": "inexistente, em razão do verbo intransitivo de movimento.",
            "b": "indeterminado, pois o falante esconde quem participou do debate.",
            "c": "oculto (ou desinencial), identificado pela desinência número-pessoal de primeira pessoa do plural ('nós').",
            "d": "composto por elipse de substantivos próprios.",
            "e": "paciente em voz reflexiva recíproca."
        },
        "gabarito": "c",
        "resolucao": "O sujeito oculto (ou desinencial) é aquele que não aparece grafado na oração, mas cuja identidade ('nós') é revelada com clareza pela terminação verbal '-mos'."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Observe a manchete: 'Falaram muito sobre a nova reforma tributária no noticiário.' Como o verbo está na 3ª pessoa do plural sem antecedente textual que o determine, o sujeito é classificado como:",
        "alternativas": {
            "a": "composto.",
            "b": "oculto.",
            "c": "inexistente.",
            "d": "indeterminado.",
            "e": "simples topicalizado."
        },
        "gabarito": "d",
        "resolucao": "Quando o verbo é flexionado na 3ª pessoa do plural sem qualquer termo anterior a que se refira no contexto, ocorre a indeterminação do sujeito."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na oração 'Precisa-se de colaboradores experientes na fábrica', a presença da partícula 'se' associada a um verbo transitivo indireto caracteriza:",
        "alternativas": {
            "a": "partícula apassivadora que torna o sujeito paciente no plural.",
            "b": "pronome reflexivo com função sintática de objeto direto.",
            "c": "conjunção integrante que introduz oração subordinada.",
            "d": "pronome de realce dispensável para a correção formal.",
            "e": "índice de indeterminação do sujeito, mantendo o verbo obrigatoriamente no singular."
        },
        "gabarito": "e",
        "resolucao": "Junto a verbos transitivos indiretos (acompanhados de preposição, como 'de colaboradores'), o vocábulo 'se' atua como índice de indeterminação do sujeito, exigindo verbo na 3ª pessoa do singular."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Assinale a alternativa que apresenta uma oração sem sujeito (sujeito inexistente):",
        "alternativas": {
            "a": "'Houve muitos questionamentos durante a assembleia geral.'",
            "b": "'Os alunos fizeram todos os exercícios da apostila escolar.'",
            "c": "'Anoiteceu triste e desanimado o jovem estudante.'",
            "d": "'Existiam dúvidas fundamentais sobre o novo projeto.'",
            "e": "'Disseram coisas absurdas a respeito do incidente.'"
        },
        "gabarito": "a",
        "resolucao": "O verbo 'haver', quando empregado com o significado de existir ou ocorrer, é impessoal, constituindo uma oração sem sujeito e permanecendo fixo na 3ª pessoa do singular."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'Choveu granizo durante toda a tarde no vale', o verbo 'chover' exprime fenômeno meteorológico em sentido literal. Trata-se de uma:",
        "alternativas": {
            "a": "oração com sujeito oculto 'o tempo'.",
            "b": "oração sem sujeito constituída por verbo impessoal.",
            "c": "oração com sujeito indeterminado na voz passiva sintética.",
            "d": "oração com sujeito composto determinado por 'granizo e tarde'.",
            "e": "oração de predicado nominal com verbo de ligação."
        },
        "gabarito": "b",
        "resolucao": "Verbos que expressam fenômenos naturais e climáticos em sentido estrito (chover, ventar, trovejar) são impessoais, configurando oração sem sujeito."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na oração 'Faz três anos que não visito a minha cidade natal', a forma verbal 'faz' mantém-se no singular porque:",
        "alternativas": {
            "a": "o sujeito é a oração adjetiva restritiva subsequente.",
            "b": "o termo 'três anos' exerce a função de sujeito simples singular.",
            "c": "o verbo 'fazer' é impessoal quando indica tempo decorrido, não admitindo flexão de plural.",
            "d": "concorda por atração com o pronome 'minha cidade'.",
            "e": "atua como verbo auxiliar de uma locução participial oculta."
        },
        "gabarito": "c",
        "resolucao": "O verbo 'fazer', quando indica tempo decorrido ou condições de clima/temperatura, é impessoal e não tem sujeito, permanecendo rigorosamente na 3ª pessoa do singular."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Considere a oração: 'O pássaro voou para o topo da montanha.' Quanto à predicação verbal, o verbo 'voou' classifica-se como:",
        "alternativas": {
            "a": "transitivo direto, pois exige complemento sem preposição.",
            "b": "transitivo indireto, regido pela preposição 'para'.",
            "c": "de ligação, pois liga o sujeito ao local de repouso.",
            "d": "intransitivo, pois encerra sentido completo, sendo 'para o topo' um adjunto adverbial de lugar.",
            "e": "transitivo direto e indireto simultâneo."
        },
        "gabarito": "d",
        "resolucao": "O verbo 'voar' é intransitivo porque tem sentido completo em si mesmo. O termo preposicionado 'para o topo da montanha' não é objeto indireto, mas sim um adjunto adverbial de lugar."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na frase 'A comissão avaliou minuciosamente as redações dos candidatos', o verbo 'avaliou' estabelece predicação classificada como:",
        "alternativas": {
            "a": "intransitiva.",
            "b": "transitiva indireta.",
            "c": "transitiva direta.",
            "d": "de ligação.",
            "e": "bitransitiva."
        },
        "gabarito": "c",
        "resolucao": "O verbo 'avaliou' exige um complemento sem preposição obrigatória ('as redações dos candidatos'), atuando sintaticamente como verbo transitivo direto (VTD)."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'Todos os cidadãos devem obedecer às leis constitucionais', o verbo 'obedecer' exige complemento regido pela preposição 'a'. Portanto, é classificado como:",
        "alternativas": {
            "a": "transitivo direto.",
            "b": "intransitivo.",
            "c": "transitivo indireto.",
            "d": "de ligação.",
            "e": "impessoal."
        },
        "gabarito": "c",
        "resolucao": "Verbos que necessitam de complemento introduzido por preposição obrigatória ('às leis' = a + as leis) são classificados como transitivos indiretos (VTI)."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "No enunciado 'O escritor dedicou seu novo romance aos jovens leitores', o verbo 'dedicou' relaciona-se a dois complementos. Essa predicação denomina-se:",
        "alternativas": {
            "a": "transitiva direta e indireta (bitransitiva).",
            "b": "intransitiva com dois adjuntos adnominais.",
            "c": "transitiva indireta com objeto direto pleonástico.",
            "d": "de ligação com dois predicativos coordenados.",
            "e": "impessoal com objeto duplo."
        },
        "gabarito": "a",
        "resolucao": "O verbo 'dedicar' reclama simultaneamente um objeto direto ('seu novo romance') e um objeto indireto preposicionado ('aos jovens leitores'), sendo transitivo direto e indireto (VTDI)."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Analise a oração: 'Os estudantes pareciam tranquilos antes da divulgação dos gabaritos.' O verbo 'pareciam' funciona como:",
        "alternativas": {
            "a": "verbo nocional de ação contínua.",
            "b": "verbo de ligação, cuja função é conectar o sujeito ao predicativo 'tranquilos'.",
            "c": "verbo transitivo direto com objeto direto adjetivado.",
            "d": "verbo intransitivo seguido de adjunto adverbial de modo.",
            "e": "verbo impessoal com predicado verbal simples."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'parecer' é um verbo de ligação (VL), desprovido de ação física, cuja função essencial é unir o sujeito ao seu atributo ('tranquilos', predicativo do sujeito)."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'O vento derrubou árvores centenárias na praça', o predicado 'derrubou árvores centenárias na praça' é classificado como:",
        "alternativas": {
            "a": "predicado nominal, pois o núcleo significativo é o substantivo 'árvores'.",
            "b": "predicado verbo-nominal, pois traz um predicativo implícito.",
            "c": "predicado verbal, pois seu núcleo significativo é o verbo de ação 'derrubou'.",
            "d": "predicado adjetival com núcleo adverbial.",
            "e": "oração sem predicado por se tratar de força da natureza."
        },
        "gabarito": "c",
        "resolucao": "No predicado verbal, o núcleo significativo em torno do qual se organiza a informação é um verbo de ação ou processo ('derrubou')."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na oração 'Aquele rapaz continuava apreensivo com as notícias', o predicado é classificado como:",
        "alternativas": {
            "a": "verbal.",
            "b": "nominal.",
            "c": "verbo-nominal.",
            "d": "intransitivo.",
            "e": "adverbial."
        },
        "gabarito": "b",
        "resolucao": "O predicado é nominal porque é constituído por um verbo de ligação ('continuava') e tem como núcleo significativo um nome que atua como predicativo do sujeito ('apreensivo')."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Examine a frase: 'Os operários voltaram cansados da longa jornada de trabalho.' O predicado dessa oração é classificado como:",
        "alternativas": {
            "a": "verbal simples.",
            "b": "verbo-nominal, pois apresenta dois núcleos: o verbo nocional 'voltaram' e o nome predicativo 'cansados'.",
            "c": "nominal estrito com elipse do verbo ser.",
            "d": "intransitivo com adjunto adnominal duplo.",
            "e": "transitivo direto com objeto direto adjetivo."
        },
        "gabarito": "b",
        "resolucao": "O predicado verbo-nominal possui dois núcleos: um verbo que expressa ação ('voltaram') e um nome que qualifica o sujeito no momento da ação ('cansados', predicativo do sujeito)."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na construção 'O juiz julgou o réu culpado', o termo 'culpado' exerce a função sintática de:",
        "alternativas": {
            "a": "adjunto adnominal de réu.",
            "b": "predicativo do sujeito juiz.",
            "c": "predicativo do objeto direto 'o réu'.",
            "d": "objeto indireto preposicionado.",
            "e": "adjunto adverbial de causa."
        },
        "gabarito": "c",
        "resolucao": "'Culpado' é predicativo do objeto, pois expressa uma qualidade atribuída ao objeto direto ('o réu') em decorrência do julgamento proferido pelo sujeito."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Qual das seguintes frases apresenta um verbo de ligação seguido de predicativo do sujeito?",
        "alternativas": {
            "a": "'O atleta correu rapidamente pela pista.'",
            "b": "'O atleta parecia exausto após a corrida.'",
            "c": "'O atleta comprou sapatilhas novas na loja.'",
            "d": "'O atleta agradeceu aos torcedores no estádio.'",
            "e": "'O atleta dedicou a medalha aos familiares.'"
        },
        "gabarito": "b",
        "resolucao": "Em 'O atleta parecia exausto...', 'parecia' é verbo de ligação e 'exausto' é o predicativo do sujeito, compondo um predicado nominal."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em qual das seguintes orações o termo em destaque funciona como sujeito simples?",
        "alternativas": {
            "a": "'Naquela casa antiga, viviam **três velhos amigos**.'",
            "b": "'Entregaram **três presentes caros** ao aniversariante.'",
            "c": "'Gostamos muito de **filmes de ficção científica**.'",
            "d": "'Havia **muitas pessoas curiosas** na calçada.'",
            "e": "'Consideramos **a proposta excelente** para a empresa.'"
        },
        "gabarito": "a",
        "resolucao": "Em 'viviam três velhos amigos', a oração está invertida: na ordem direta, 'Três velhos amigos viviam naquela casa antiga'. Portanto, 'três velhos amigos' é o sujeito da oração."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "A frase 'Não nos encontrávamos havia quase duas décadas' exibe a forma verbal 'havia'. Essa concordância justifica-se porque:",
        "alternativas": {
            "a": "o verbo 'haver' concorda no singular com a palavra 'décadas'.",
            "b": "o verbo 'haver' indicando tempo transcorrido é impessoal e não flexiona para o plural.",
            "c": "trata-se de um erro da linguagem oral que deveria ser substituído por 'haviam'.",
            "d": "o pronome 'nos' atua como sujeito composto da oração principal.",
            "e": "o sujeito da oração é elíptico e indeterminado."
        },
        "gabarito": "b",
        "resolucao": "Quando indica tempo decorrido, o verbo 'haver' é impessoal, devendo permanecer invariavelmente na 3ª pessoa do singular."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Analise a diferença sintática entre os dois enunciados a seguir:\nI. 'Alugam-se salas comerciais no centro da cidade.'\nII. 'Precisa-se de atendentes comerciais no centro da cidade.'\nQuanto à função da partícula 'se' e ao tipo de sujeito em cada caso, conclui-se que:",
        "alternativas": {
            "a": "em ambos os casos a partícula 'se' é índice de indeterminação do sujeito, sendo a flexão de plural em I opcional.",
            "b": "em I, o 'se' é partícula apassivadora e 'salas comerciais' é sujeito paciente (voz passiva sintética); em II, o 'se' é índice de indeterminação do sujeito e o sujeito é indeterminado.",
            "c": "em I, o sujeito é indeterminado; em II, o sujeito é paciente e rege o verbo na voz passiva analítica.",
            "d": "ambas as orações são desprovidas de sujeito por conterem verbos de ligação implícitos.",
            "e": "em I, 'salas comerciais' atua como objeto direto preposicionado; em II, 'atendentes' é o sujeito simples."
        },
        "gabarito": "b",
        "resolucao": "Com verbo transitivo direto ('alugar'), o pronome 'se' atua como partícula apassivadora, concordando o verbo com o sujeito paciente ('salas comerciais são alugadas'). Com verbo transitivo indireto acompanhado de preposição ('precisar de'), o 'se' indetermina o sujeito e o verbo permanece no singular."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Compare a regência e a concordância nas seguintes frases:\nI. 'Houve momentos inesquecíveis durante aquela viagem escolar.'\nII. 'Existiram momentos inesquecíveis durante aquela viagem escolar.'\nA explicação gramatical rigorosa para a diferença de flexão verbal entre I e II é:",
        "alternativas": {
            "a": "em I, 'momentos inesquecíveis' é o sujeito que atrai o verbo; em II, o verbo é impessoal.",
            "b": "em I, o verbo 'haver' é impessoal com sentido de existir, tendo 'momentos inesquecíveis' como objeto direto; em II, o verbo 'existir' é pessoal e concorda normalmente com seu sujeito ('momentos inesquecíveis').",
            "c": "ambos os verbos são impessoais, configurando erro gramatical a flexão no plural em II.",
            "d": "o verbo 'existir' não admite objeto direto, transformando todo predicado em oração sem predicativo.",
            "e": "o verbo 'haver' exige preposição implícita que bloqueia a concordância de número."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'haver' com valor de existir não tem sujeito (é impessoal), permanecendo no singular e regendo objeto direto. O verbo 'existir', por sua vez, é um verbo comum (pessoal e intransitivo) que concorda obrigatoriamente com o seu sujeito gramatical ('momentos inesquecíveis existiram')."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Considere o fragmento: 'Sob as luzes da ribalta, desfilavam radiantes as atrizes da nova companhia teatral.' A análise da estrutura dessa oração revela:",
        "alternativas": {
            "a": "sujeito oculto 'elas' e predicado puramente verbal.",
            "b": "sujeito simples 'as atrizes da nova companhia teatral' e predicado verbo-nominal com predicativo do sujeito 'radiantes'.",
            "c": "sujeito composto formado por 'luzes' e 'atrizes' em ordem direta.",
            "d": "oração sem sujeito por inversão sintática absoluta do verbo desfilar.",
            "e": "predicado nominal com núcleo no adjunto adverbial 'sob as luzes'."
        },
        "gabarito": "b",
        "resolucao": "O sujeito simples é 'as atrizes da nova companhia teatral' (núcleo: 'atrizes'). O verbo 'desfilavam' é nocional e 'radiantes' qualifica o sujeito durante o desfile, formando um predicado verbo-nominal."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em dissertações formais, a distinção entre predicativo do sujeito e adjunto adnominal é crucial para a precisão argumentativa. Observe os dois exemplos:\n1. 'Os eleitores indignados protestaram contra o aumento de impostos.'\n2. 'Os eleitores protestaram contra o aumento de impostos indignados.'\nSobre as implicações semânticas e sintáticas dessas construções, é correto afirmar:",
        "alternativas": {
            "a": "em 1, 'indignados' é predicativo do sujeito; em 2, atua como adjunto adnominal fixo.",
            "b": "em 1, 'indignados' é adjunto adnominal, delimitando que apenas a parcela indignada dos eleitores protestou; em 2, 'indignados' é predicativo do sujeito, indicando o estado circunstancial de todos os eleitores no momento do protesto.",
            "c": "ambas as construções possuem predicado puramente nominal com verbos de ligação ocultos.",
            "d": "a frase 2 apresenta desvio gramatical insanável por distanciar o adjetivo do substantivo.",
            "e": "a mudança de posição do adjetivo não altera em nada o significado nem a classificação sintática."
        },
        "gabarito": "b",
        "resolucao": "Como adjunto adnominal (1), o adjetivo restringe o substantivo (apenas os que estavam indignados). Como predicativo do sujeito deslocado (2), atribui um estado transitório compartilhado por todos os agentes durante a ação verbal, caracterizando um predicado verbo-nominal."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "No contexto da crônica jornalística, leem-se os seguintes trechos:\nI. 'Avisaram aos passageiros sobre o atraso do voo.'\nII. 'Os fiscais avisaram os passageiros do atraso do voo.'\nQuanto à predicação do verbo 'avisar' em I e II, constata-se que:",
        "alternativas": {
            "a": "em I, o sujeito é composto; em II, o sujeito é inexistente.",
            "b": "em I, o sujeito é indeterminado e o verbo é transitivo direto e indireto com preposição em ambos os termos; em II, o verbo é transitivo direto e indireto com sujeito determinado simples.",
            "c": "o verbo 'avisar' é intransitivo em ambas as orações.",
            "d": "a frase I constitui oração sem sujeito por expressar ação governamental.",
            "e": "em II, 'os passageiros' funciona como adjunto adverbial de modo."
        },
        "gabarito": "b",
        "resolucao": "Em I, o verbo na 3ª do plural sem antecedente indetermina o sujeito. Em II, 'os fiscais' é o sujeito determinado simples. O verbo 'avisar' é VTDI (avisar alguém de algo ou avisar algo a alguém)."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na frase 'Choveram felicitações e homenagens ao escritor homenageado após a publicação do livro', a concordância no plural do verbo 'choveram' justifica-se porque:",
        "alternativas": {
            "a": "o verbo exprime fenômeno natural involuntário em sentido denotativo.",
            "b": "foi empregado em sentido figurado (metafórico), passando a ter sujeito determinado composto ('felicitações e homenagens').",
            "c": "trata-se de uma silepse de gênero com a palavra 'chuva'.",
            "d": "o verbo 'chover' é sempre pessoal quando acompanhado de complementos indiretos.",
            "e": "o sujeito é inexistente e a concordância no plural ocorreu por atração irregular."
        },
        "gabarito": "b",
        "resolucao": "Quando verbos de fenômenos meteorológicos são empregados conotativamente (sentido figurado de grande quantidade), perdem a impessoalidade e concordam normalmente com o seu sujeito gramatical ('felicitações e homenagens choveram')."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Analise o enunciado: 'Na assembleia de acionistas, consideraram a proposta inovadora.' A função sintática de 'a proposta' e 'inovadora' é, respectivamente:",
        "alternativas": {
            "a": "sujeito paciente e predicativo do sujeito.",
            "b": "objeto direto e predicativo do objeto.",
            "c": "objeto indireto e adjunto adnominal.",
            "d": "objeto direto e adjunto adverbial de modo.",
            "e": "aposto explicativo e predicativo do sujeito."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'considerar' é transitivo direto e rege o objeto direto 'a proposta'. O adjetivo 'inovadora' atribui uma qualidade a esse objeto direto resultante do ato de considerar, funcionando como predicativo do objeto."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Observe a oração: 'Tratam-se de assuntos de extrema relevância institucional.' Sob o ponto de vista da gramática normativa culta, essa construção apresenta um desvio de concordância porque:",
        "alternativas": {
            "a": "o verbo 'tratar' é transitivo direto e deveria ter ido para a voz passiva analítica.",
            "b": "o verbo 'tratar-se de' é transitivo indireto acompanhado do índice de indeterminação 'se', devendo permanecer obrigatoriamente na 3ª pessoa do singular ('Trata-se de assuntos...').",
            "c": "o sujeito é composto e exigiria a preposição 'para' no início do período.",
            "d": "a palavra 'assuntos' exerce a função de sujeito agente e deveria vir sem preposição.",
            "e": "o pronome 'se' atua como conjunção condicional apassivadora."
        },
        "gabarito": "b",
        "resolucao": "Em construções com verbos que regem preposição ('tratar-se de'), o 'se' é índice de indeterminação do sujeito. Não havendo sujeito que comande o plural, o verbo é impessoal no uso e deve ficar fixo no singular: 'Trata-se de assuntos...'."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Identifique a alternativa em que o verbo em destaque é intransitivo:",
        "alternativas": {
            "a": "'O conferencista **chegou** atrasado à palestra de encerramento.'",
            "b": "'A empresa **ofereceu** treinamento gratuito aos novatos.'",
            "c": "'Os estudantes **obedeciam** aos avisos dos monitores.'",
            "d": "'O comitê **aprovou** a ata da assembleia ordinária.'",
            "e": "'A nova política **parecia** justa a todos os cidadãos.'"
        },
        "gabarito": "a",
        "resolucao": "O verbo 'chegar' tem sentido completo (intransitivo). Os termos que o acompanham são predicativo ('atrasado') e adjunto adverbial de lugar ('à palestra'), não havendo objeto direto ou indireto."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'Permaneceram calados todos os convidados durante a solenidade', a classificação correta do sujeito e do predicado é:",
        "alternativas": {
            "a": "sujeito simples ('todos os convidados') e predicado nominal ('Permaneceram calados...').",
            "b": "sujeito oculto ('eles') e predicado verbal intransitivo.",
            "c": "sujeito indeterminado com partícula de ligação e predicado verbo-nominal.",
            "d": "oração sem sujeito e predicado adjetival.",
            "e": "sujeito composto ('calados e convidados') e predicado relacional."
        },
        "gabarito": "a",
        "resolucao": "Na ordem direta: 'Todos os convidados [sujeito simples] permaneceram [verbo de ligação] calados [predicativo do sujeito] durante a solenidade'. O predicado é nominal."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Leia o período: 'Fazem dois meses que a equipe trabalha sem descanso.' A respeito da adequação dessa frase à norma padrão da língua portuguesa, é correto afirmar que:",
        "alternativas": {
            "a": "está plenamente correta, pois o verbo 'fazer' concorda com o sujeito plural 'dois meses'.",
            "b": "apresenta erro de concordância, pois o verbo 'fazer', no sentido de tempo decorrido, é impessoal e deve ficar na 3ª pessoa do singular ('Faz dois meses...').",
            "c": "o erro consiste no emprego da preposição 'que', que deveria ser substituída por 'onde'.",
            "d": "trata-se de voz passiva pronominal com elipse do pronome oblíquo 'se'.",
            "e": "a concordância é facultativa, sendo aceitas ambas as formas no padrão culto."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'fazer', indicando transcurso temporal, é impessoal. Não possui sujeito e, portanto, não se flexiona no plural: o correto é estritamente 'Faz dois meses'."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na oração 'Ele andava triste pelos corredores da universidade', o verbo 'andar' adquire valor relacional. Essa predicação difere da observada em 'Ele andava dez quilômetros por dia' porque:",
        "alternativas": {
            "a": "na primeira frase, 'andar' é verbo de ligação indicando estado transitório; na segunda, é verbo nocional intransitivo de ação física.",
            "b": "na primeira frase, o verbo é transitivo direto; na segunda, transitivo indireto.",
            "c": "em ambas as frases o predicado é puramente verbal com adjuntos de modo.",
            "d": "a segunda oração é sem sujeito por expressar rotina corporal impessoal.",
            "e": "a primeira oração contém anacoluto decorrente da preposição 'pelos'."
        },
        "gabarito": "a",
        "resolucao": "Verbos como 'andar', 'viver', 'estar' podem funcionar como verbos nocionais de ação ('andar a pé') ou como verbos de ligação ('andar triste', indicando estado emotivo circunstancial)."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Considere as seguintes orações:\nI. 'Nevou muito nas regiões serranas durante a madrugada.'\nII. 'Fazia muito frio no alto da cordilheira.'\nIII. 'Havia centenas de turistas na pousada.'\nQuanto à tipologia do sujeito, as três orações têm em comum o fato de:",
        "alternativas": {
            "a": "apresentarem sujeitos ocultos de terceira pessoa.",
            "b": "serem orações sem sujeito, pois são formadas por verbos impessoais conjugados na terceira pessoa do singular.",
            "c": "possuírem sujeitos indeterminados pela partícula passiva implícita.",
            "d": "terem seus núcleos substantivos posicionados no fim do predicado por hipérbato.",
            "e": "admitirem flexão regular de plural caso os adjuntos adverbiais se pluralizem."
        },
        "gabarito": "b",
        "resolucao": "Em I (fenômeno natural 'nevar'), em II ('fazer' indicando clima/temperatura) e em III ('haver' com valor de existir), os verbos são impessoais, configurando orações sem sujeito (sujeito inexistente)."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "No texto 'A diretoria nomeou o economista coordenador do projeto', a oração estrutura-se com predicado verbo-nominal. Isso ocorre porque o predicado reúne:",
        "alternativas": {
            "a": "um verbo transitivo indireto e um adjunto adnominal de cargo.",
            "b": "um verbo nocional transitivo direto ('nomeou') e um predicativo do objeto ('coordenador do projeto').",
            "c": "dois verbos de ligação coordenados por assíndeto.",
            "d": "um sujeito paciente e um agente da passiva elíptico.",
            "e": "um núcleo substantivo composto antecedido por preposição."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'nomeou' é o núcleo verbal de ação (VTD que rege 'o economista'); o termo 'coordenador do projeto' é o núcleo nominal (predicativo do objeto), totalizando dois núcleos significativos no predicado verbo-nominal."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'Nasceram várias flores raras naquele recanto do jardim', o sujeito da oração é:",
        "alternativas": {
            "a": "inexistente, pois o nascimento é um evento biológico espontâneo.",
            "b": "indeterminado, pela ausência de quem plantou as flores.",
            "c": "simples: 'várias flores raras' (núcleo: 'flores').",
            "d": "oculto: 'aquele recanto do jardim'.",
            "e": "composto: 'recanto e jardim'."
        },
        "gabarito": "c",
        "resolucao": "Na ordem direta: 'Várias flores raras [sujeito simples] nasceram naquele recanto do jardim'. O verbo 'nasceram' concorda em número e pessoa com o núcleo do sujeito ('flores')."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Assinale a oração que apresenta predicado nominal:",
        "alternativas": {
            "a": "'O professor corrigiu as provas com muita atenção.'",
            "b": "'O vento soprava forte pelas frestas da janela.'",
            "c": "'A decisão dos jurados foi justa e equilibrada.'",
            "d": "'Os alunos caminharam apressados para a cantina.'",
            "e": "'Os médicos operaram o paciente com sucesso.'"
        },
        "gabarito": "c",
        "resolucao": "Em 'A decisão dos jurados foi justa e equilibrada', temos o verbo de ligação 'foi' associado aos adjetivos que funcionam como núcleo significativo do predicado ('justa e equilibrada', predicativos do sujeito)."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "No fragmento 'Aos sábados, assiste-se a espetáculos memoráveis no teatro municipal', a oração caracteriza-se por conter:",
        "alternativas": {
            "a": "sujeito determinado simples 'espetáculos memoráveis'.",
            "b": "sujeito indeterminado com partícula 'se' associada ao verbo transitivo indireto 'assistir' (no sentido de presenciar).",
            "c": "voz passiva sintética com sujeito paciente no plural.",
            "d": "oração sem sujeito com verbo transitivo direto.",
            "e": "predicado verbo-nominal com predicativo do teatro."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'assistir' no sentido de presenciar/ver é VTI (rege preposição 'a'). Quando acompanhado de 'se', este atua como índice de indeterminação do sujeito, mantendo o verbo na 3ª do singular."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'O sol brilhava radiante sobre as águas calmas da lagoa', o predicado é classificado como verbo-nominal porque:",
        "alternativas": {
            "a": "reúne o núcleo verbal de processo 'brilhava' e o núcleo nominal predicativo do sujeito 'radiante'.",
            "b": "é composto por dois verbos transitivos diretos coordenados.",
            "c": "apresenta o verbo de ligação 'brilhar' e o predicativo 'sol'.",
            "d": "possui sujeito oculto que se transforma em predicado.",
            "e": "o termo 'sobre as águas' funciona como objeto indireto nocional."
        },
        "gabarito": "a",
        "resolucao": "O predicado tem dois núcleos informativos: o verbo intransitivo 'brilhava' (núcleo verbal) e o adjetivo 'radiante' (núcleo nominal que funciona como predicativo do sujeito 'o sol')."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Observe o enunciado: 'Bateram à porta com violência desmedida.' Não havendo contexto antecedente que aponte o agente, o sujeito é classificado como:",
        "alternativas": {
            "a": "simples.",
            "b": "indeterminado.",
            "c": "inexistente.",
            "d": "composto.",
            "e": "oculto de primeira pessoa."
        },
        "gabarito": "b",
        "resolucao": "Verbo na 3ª pessoa do plural sem menção prévia a quem praticou a ação no parágrafo constitui caso típico de indeterminação do sujeito."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na construção 'Venderam-se todas as cotas do fundo de investimento em poucas horas', a concordância verbal no plural fundamenta-se no fato de que:",
        "alternativas": {
            "a": "o sujeito é 'todas as cotas do fundo de investimento', que comanda a concordância na voz passiva sintética.",
            "b": "o pronome 'se' indetermina o sujeito e exige concordância atrativa.",
            "c": "o verbo 'vender' é intransitivo e concorda com o adjunto adverbial de tempo.",
            "d": "a oração é impessoal e a terminação em 'am' é meramente enfática.",
            "e": "o sujeito é composto por elipse do comprador das cotas."
        },
        "gabarito": "a",
        "resolucao": "Com o verbo transitivo direto 'vender', o pronome 'se' é partícula apassivadora (voz passiva sintética). A frase equivale a 'Todas as cotas do fundo foram vendidas'; portanto, 'todas as cotas' é o sujeito paciente que exige o verbo no plural ('venderam-se')."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - Resolução em Duas Etapas
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'Memórias Póstumas de Brás Cubas', de Machado de Assis, lê-se: 'Camilo saiu da repartição pálido e atônito.' A rigorosa dissecação da predicação dessa oração evidencia que:",
        "alternativas": {
            "a": "o predicado é puramente verbal, sendo 'pálido e atônito' adjuntos adnominais do substantivo repartição.",
            "b": "trata-se de um predicado verbo-nominal com dois núcleos semânticos: o verbo intransitivo nocional ('saiu') e os predicativos coordenados do sujeito ('pálido e atônito').",
            "c": "o verbo 'sair' atua como verbo de ligação esvaziado de conteúdo dinâmico.",
            "d": "a oração é desprovida de sujeito por se tratar de narrativa em fluxo de consciência.",
            "e": "o termo 'da repartição' desempenha a função de objeto indireto regido pelo verbo sair."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'sair' encerra sentido completo de movimento físico (verbo intransitivo nocional), sendo complementado pelo adjunto adverbial de lugar 'da repartição'.\n- **Etapa 2:** Os adjetivos 'pálido e atônito' qualificam o estado psicológico do sujeito Camilo no momento exato da saída, atuando como predicativos do sujeito. A reunião de um núcleo verbal de ação e de núcleos nominais de estado caracteriza inequivocamente o predicado verbo-nominal."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Considere o texto extraído de um parecer jurídico: 'No Estado Democrático de Direito, não haverá concessões ilimitadas nem se tolerarão privilégios injustificáveis.' Do ponto de vista da sintaxe dos termos essenciais, constata-se que:",
        "alternativas": {
            "a": "ambas as orações são impessoais e não admitem sujeito gramatical.",
            "b": "na primeira oração, o verbo 'haverá' é impessoal com sentido de existir (oração sem sujeito); na segunda oração, 'privilégios injustificáveis' é o sujeito paciente que flexiona o verbo 'tolerarão' no plural com partícula apassivadora.",
            "c": "na primeira oração, 'concessões ilimitadas' é o sujeito agente; na segunda, o sujeito é indeterminado.",
            "d": "ambas as orações possuem sujeitos determinados compostos deslocados por hipérbato.",
            "e": "o pronome 'se' na segunda oração é índice de indeterminação do sujeito, tornando a flexão de plural um erro gramatical."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na primeira oração, 'haver' significa existir/ocorrer; sendo impessoal, não possui sujeito e rege o objeto direto 'concessões ilimitadas' no singular fixo ('não haverá').\n- **Etapa 2:** Na segunda oração, o verbo 'tolerar' é transitivo direto e une-se ao pronome apassivador 'se' (voz passiva sintética), fazendo com que 'privilégios injustificáveis' atue como sujeito paciente plural, exigindo a concordância mandatória 'não se tolerarão'."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em relatórios governamentais de auditoria, encontra-se a seguinte formulação: 'Detectaram-se graves irregularidades na prestação de contas dos convênios.' A análise morfossintática e discursiva dessa oração revela que:",
        "alternativas": {
            "a": "o sujeito é indeterminado pelo índice 'se', devendo o verbo ter sido mantido no singular.",
            "b": "o sintagma 'graves irregularidades' desempenha a função de sujeito paciente na voz passiva sintética, legitimando a concordância verbal no plural.",
            "c": "o termo 'graves irregularidades' é o objeto direto de um verbo que atua como intransitivo impessoal.",
            "d": "trata-se de uma oração sem sujeito cujo objetivo é isentar os auditores de emitir juízo de valor.",
            "e": "a partícula 'se' exerce função de pronome reflexivo recíproco entre os convênios."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração encontra-se na voz passiva sintética (VTD 'detectar' + pronome apassivador 'se'), equivalente à passiva analítica 'Graves irregularidades foram detectadas'.\n- **Etapa 2:** O sintagma 'graves irregularidades' é o sujeito paciente determinado simples (núcleo no plural 'irregularidades'), comandando a concordância do verbo na 3ª pessoa do plural ('detectaram-se')."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Analise a estrutura do fragmento literário: 'Naquele casebre de palha, vivia-se com escassez e resignação.' A classificação do sujeito e a justificativa para a forma verbal no singular são:",
        "alternativas": {
            "a": "sujeito indeterminado, pois o verbo 'viver' é intransitivo e o pronome 'se' atua como índice de indeterminação do sujeito, mantendo o verbo obrigatoriamente na 3ª pessoa do singular.",
            "b": "oração sem sujeito, porque o verbo viver denota condição natural humana.",
            "c": "sujeito simples 'escassez e resignação' colocado após o verbo com preposição poética.",
            "d": "sujeito oculto 'os moradores do casebre', identificado pelo contexto das palavras.",
            "e": "voz passiva pronominal com sujeito composto posposto."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O verbo 'viver' atua como intransitivo, seguido de adjuntos adverbiais ('com escassez e resignação').\n- **Etapa 2:** A associação de verbo intransitivo com a partícula 'se' configura índice de indeterminação do sujeito (IIS). Nessa construção, não há sujeito gramatical determinado, ficando o verbo invariável na 3ª pessoa do singular."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "No conto 'A Hora e a Vez de Augusto Matraga', de Guimarães Rosa, relata-se: 'Bateram no infeliz com varas de marmelo até deixá-lo ensanguentado.' O emprego do sujeito indeterminado com verbo na 3ª pessoa do plural sem antecedente produz o efeito estilístico de:",
        "alternativas": {
            "a": "identificar detalhadamente os jagunços que executaram a agressão.",
            "b": "despersonalizar os agressores, conferindo à agressão um caráter de violência anônima, coletiva e impiedosa que potencializa a vulnerabilidade da vítima.",
            "c": "transformar o predicado verbal em predicado puramente nominal.",
            "d": "gerar um anacoluto que impossibilita a compreensão cronológica da narrativa.",
            "e": "atribuir a culpa do espancamento ao próprio protagonista da história."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'bateram' é flexionado na 3ª pessoa do plural sem menção prévia a personagens agentes, caracterizando sujeito indeterminado.\n- **Etapa 2:** Sob a perspectiva estilística, omitir a identidade dos capangas transforma a violência em uma força brutal e invisível do ambiente jagunço, ressaltando o martírio solitário e a indefesa condição de Augusto Matraga."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Examine a oração: 'Consideravam os debatedores insustentável aquela justificativa apresentada pelo palestrante.' Os núcleos e a organização sintática do predicado revelam:",
        "alternativas": {
            "a": "predicado verbal simples cujo núcleo é a justificativa apresentada.",
            "b": "predicado verbo-nominal formado pelo núcleo verbal 'consideravam' (VTD) e pelo núcleo nominal 'insustentável', que funciona como predicativo do objeto direto ('aquela justificativa...').",
            "c": "predicado nominal com verbo de ligação posposto por hipérbato.",
            "d": "sujeito composto formado por debatedores e palestrante.",
            "e": "oração sem sujeito com predicativo adverbializado."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na ordem direta: 'Os debatedores [sujeito] consideravam [verbo] aquela justificativa apresentada pelo palestrante [objeto direto] insustentável [predicativo do objeto]'.\n- **Etapa 2:** O predicado possui simultaneamente um núcleo verbal nocional ('consideravam') e um núcleo nominal avaliativo ('insustentável', qualidade atribuída ao objeto direto), estruturando um predicado verbo-nominal complexo."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em ensaios acadêmicos sobre políticas públicas, encontra-se com frequência a frase: 'Devem existir alternativas viáveis para a crise habitacional.' Se substituirmos a locução verbal pelo verbo 'haver', a nova formulação segundo a norma culta será:",
        "alternativas": {
            "a": "'Devem haver alternativas viáveis para a crise habitacional.'",
            "b": "'Deve haver alternativas viáveis para a crise habitacional.'",
            "c": "'Devem haverem alternativas viáveis para a crise habitacional.'",
            "d": "'Devem de haver alternativas viáveis para a crise habitacional.'",
            "e": "'Haverão de existir alternativas viáveis para a crise habitacional.'"
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na oração original, 'alternativas viáveis' é o sujeito do verbo 'existir', que comanda o plural do verbo auxiliar ('Devem existir').\n- **Etapa 2:** Ao introduzir o verbo principal impessoal 'haver' (sentido de existir), a impessoalidade transmite-se integralmente ao verbo auxiliar 'dever'. Assim, a locução inteira congela-se no singular: 'Deve haver alternativas viáveis'."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Considere o enunciado: 'Vieram à tona durante a CPI revelações estarrecedoras sobre desvios de verbas.' A identificação do sujeito e de sua posição sintática aponta que:",
        "alternativas": {
            "a": "a oração não possui sujeito por se tratar de apuração parlamentar.",
            "b": "o sujeito é determinado simples ('revelações estarrecedoras sobre desvios de verbas'), colocado em posição posposta ao verbo em hipérbato.",
            "c": "o sujeito é 'a CPI', núcleo responsável pela revelação dos desvios.",
            "d": "o termo 'à tona' funciona como sujeito preposicionado anômalo.",
            "e": "o sujeito é indeterminado pela flexão da terceira pessoa do plural do verbo vir."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração exibe inversão sintática: na ordem direta, lê-se 'Revelações estarrecedoras sobre desvios de verbas vieram à tona durante a CPI'.\n- **Etapa 2:** O núcleo do sujeito é 'revelações' (substantivo no plural), que comanda a concordância de número e pessoa do verbo intransitivo 'vieram', tratando-se de sujeito determinado simples posposto."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "No romance 'São Bernardo', de Graciliano Ramos, o narrador Paulo Honório declara: 'Julguei-me perdido quando a crise financeira atingiu as exportações de algodão.' A estrutura sintática de 'Julguei-me perdido' expressa:",
        "alternativas": {
            "a": "um predicado verbal com objeto direto pleonástico sem predicativo.",
            "b": "um predicado verbo-nominal no qual o pronome reflexivo 'me' atua como objeto direto e 'perdido' funciona como predicativo do objeto.",
            "c": "um predicado nominal com verbo de ligação pronominal transitivo.",
            "d": "uma oração sem sujeito por expressar desespero psicológico íntimo.",
            "e": "uma construção apassivadora sintética com sujeito indeterminado."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'julgar' é transitivo direto e rege o pronome reflexivo 'me' (julguei a mim mesmo), que desempenha a função de objeto direto.\n- **Etapa 2:** O particípio com valor adjetivo 'perdido' qualifica o estado resultante atribuído ao pronome objeto ('me'), atuando como predicativo do objeto e configurando um predicado verbo-nominal."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Analise a adequação gramatical das seguintes frases quanto ao emprego dos verbos impessoais:\nI. 'Fazem anos que não ocorrem enchentes tão graves na região.'\nII. 'Vai fazer duas semanas que os funcionários entraram em greve.'\nIII. 'Houveram bastantes divergências na última reunião de condomínio.'\nSegundo a norma culta contemporânea, está(estão) plenamente correta(s) apenas:",
        "alternativas": {
            "a": "I e III.",
            "b": "II.",
            "c": "I e II.",
            "d": "III.",
            "e": "nenhuma das frases."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Em I, 'fazer' indicando tempo decorrido é impessoal, devendo ficar no singular ('Faz anos'); em III, 'haver' no sentido de ocorrer é impessoal e não flexiona no plural ('Houve bastantes divergências').\n- **Etapa 2:** Em II, na locução 'vai fazer', o verbo principal impessoal 'fazer' transfere sua impessoalidade ao verbo auxiliar 'ir', mantendo-o corretamente no singular ('Vai fazer duas semanas'). Portanto, apenas II está correta."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'Aos vencedores das olimpíadas científicas, coube o reconhecimento unânime da comunidade acadêmica', o sujeito gramatical da forma verbal 'coube' é:",
        "alternativas": {
            "a": "'Aos vencedores das olimpíadas científicas'.",
            "b": "'o reconhecimento unânime da comunidade acadêmica'.",
            "c": "indeterminado, pela presença da preposição 'a'.",
            "d": "oculto, referente aos organizadores da olimpíada.",
            "e": "inexistente, por expressar distribuição de mérito acadêmico."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Em português, o sujeito nunca é introduzido por preposição obrigatória na norma padrão ('Aos vencedores' é objeto indireto regido pelo verbo caber).\n- **Etapa 2:** Na ordem direta: 'O reconhecimento unânime da comunidade acadêmica coube aos vencedores...'. Portanto, 'o reconhecimento unânime...' é o sujeito determinado simples que governa a concordância de 'coube'."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "No fragmento 'A jovem advogada assistiu ao cliente angustiada durante o interrogatório policial', o termo 'angustiada' funciona como:",
        "alternativas": {
            "a": "adjunto adnominal de cliente.",
            "b": "predicativo do sujeito 'A jovem advogada', indicando seu estado emocional temporário no decorrer da ação verbal.",
            "c": "predicativo do objeto indireto 'ao cliente'.",
            "d": "adjunto adverbial de modo derivado de particípio.",
            "e": "núcleo de uma oração subordinada substantiva apositiva."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O adjetivo feminino singular 'angustiada' concorda em gênero e número com o sujeito 'A jovem advogada' e não com o objeto indireto masculino ('ao cliente').\n- **Etapa 2:** Como expressa um estado momentâneo e transitório da advogada enquanto prestava assistência jurídica, atua como predicativo do sujeito, constituindo um predicado verbo-nominal com o verbo transitivo indireto 'assistiu'."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'Durante a madrugada fria, soaram dez badaladas no relógio da matriz', a flexão de plural do verbo 'soaram' ocorre porque:",
        "alternativas": {
            "a": "concorda com o sujeito determinado simples posposto 'dez badaladas' (núcleo: badaladas).",
            "b": "o verbo soar é impessoal quando indica contagem horária e aceita plural facultativo.",
            "c": "concorda por atração atípica com o adjunto adverbial 'no relógio da matriz'.",
            "d": "o sujeito é indeterminado pela omissão da figura do sineiro.",
            "e": "o sujeito é composto por 'madrugada fria e relógio'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Ao contrário de 'fazer' ou 'haver' temporais, verbos como 'soar', 'bater' e 'dar' associados a horas e toques têm como sujeito o numeral ou o substantivo que indica as horas/badaladas.\n- **Etapa 2:** O sintagma 'dez badaladas' é o sujeito gramatical da oração; sendo plural, exige obrigatoriamente a flexão do verbo no plural ('soaram dez badaladas')."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Considere o período: 'Não se trata de soluções mágicas, mas de medidas de planejamento de longo prazo.' A análise sintática da primeira oração confirma que:",
        "alternativas": {
            "a": "'soluções mágicas' atua como sujeito paciente na voz passiva sintética.",
            "b": "o sujeito é indeterminado, sendo o verbo transitivo indireto acompanhado do índice 'se' e regendo objeto indireto preposicionado.",
            "c": "trata-se de oração sem sujeito com predicado nominal.",
            "d": "o pronome 'se' atua como sujeito simples na função de pronome demonstrativo neutro.",
            "e": "o predicado é verbo-nominal com dois núcleos coordenados adversativamente."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A locução verbal 'tratar-se de' exige preposição obrigatória ('de soluções mágicas'), atuando como verbo transitivo indireto.\n- **Etapa 2:** Nessa estrutura, a partícula 'se' opera como índice de indeterminação do sujeito (IIS). O verbo não flexiona no plural e o sintagma preposicionado exerce a função de objeto indireto."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Na passagem 'O cientista permaneceu impassível diante das críticas dos colegas', a substituição de 'permaneceu' por 'trabalhou' acarreta como mudança sintática:",
        "alternativas": {
            "a": "a transformação do predicado nominal em predicado verbo-nominal.",
            "b": "a conversão do predicado verbal em predicado nominal simples.",
            "c": "a anulação da função de predicativo do termo 'impassível'.",
            "d": "a indeterminação do sujeito 'O cientista'.",
            "e": "a mudança de voz ativa para voz passiva analítica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Na oração original, 'permaneceu' é verbo de ligação (VL) e 'impassível' é predicativo do sujeito, constituindo um predicado puramente nominal.\n- **Etapa 2:** Com a substituição por 'trabalhou', o verbo passa a ser nocional (intransitivo de ação). Mantendo-se o adjetivo 'impassível' (predicativo do sujeito), o predicado passa a contar com dois núcleos (um verbal e um nominal), tornando-se um predicado verbo-nominal."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Analise a oração: 'Basta de promessas não cumpridas para este bairro abandonado.' A classificação sintática do verbo 'bastar' e do sujeito da oração é:",
        "alternativas": {
            "a": "verbo transitivo direto com sujeito composto 'promessas e bairro'.",
            "b": "verbo impessoal seguido de objeto preposicionado, configurando oração sem sujeito.",
            "c": "verbo transitivo indireto com sujeito oculto 'nós'.",
            "d": "verbo intransitivo com sujeito paciente na voz passiva sintética.",
            "e": "verbo de ligação com predicativo nominal implícito."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Empregado no sentido de cessação ou suficiência peremptória seguido da preposição 'de' ('Basta de...'), o verbo 'bastar' adquire caráter impessoal na língua padrão.\n- **Etapa 2:** Não havendo agente promotor do processo nem termo com o qual o verbo estabeleça concordância, trata-se de oração sem sujeito (sujeito inexistente)."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'A comissão julgadora declarou vencedora a pesquisa apresentada pela jovem cientista', a função de 'vencedora' e de 'a pesquisa apresentada pela jovem cientista' é, respectivamente:",
        "alternativas": {
            "a": "predicativo do sujeito e sujeito paciente.",
            "b": "predicativo do objeto e objeto direto.",
            "c": "adjunto adnominal e complemento nominal.",
            "d": "objeto indireto e objeto direto.",
            "e": "aposto especificativo e predicativo do sujeito."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na ordem direta: 'A comissão julgadora [sujeito] declarou [VTD] a pesquisa apresentada pela jovem cientista [objeto direto] vencedora [predicativo do objeto]'.\n- **Etapa 2:** O termo 'vencedora' atribui um estado/qualidade ao objeto direto como consequência da decisão da comissão, desempenhando a função categórica de predicativo do objeto em um predicado verbo-nominal."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Examine as orações:\nI. 'Esclareceram-se todas as dúvidas dos estudantes durante o plantão.'\nII. 'Esclareceu-se aos estudantes sobre todas as dúvidas durante o plantão.'\nA respeito do sujeito e da estrutura oracional em I e II, afirma-se corretamente que:",
        "alternativas": {
            "a": "em I, o sujeito é indeterminado; em II, o sujeito é determinado simples.",
            "b": "em I, 'todas as dúvidas dos estudantes' é o sujeito paciente que exige o verbo no plural com a partícula apassivadora 'se'; em II, o verbo rege objeto indireto preposicionado e a partícula 'se' indetermina o sujeito, mantendo o verbo no singular.",
            "c": "ambas as frases contêm desvios de regência segundo a norma culta.",
            "d": "em II, 'aos estudantes' atua como sujeito preposicionado legítimo.",
            "e": "o predicado é nominal em ambas as construções pela presença de adjetivos participiais."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Em I, 'esclarecer' é VTD associado a 'se'; opera a voz passiva sintética, na qual 'todas as dúvidas' atua como sujeito paciente plural, determinando 'esclareceram-se'.\n- **Etapa 2:** Em II, o verbo rege preposição ('aos estudantes' / 'sobre...'), tornando a partícula 'se' índice de indeterminação do sujeito, o que mantém o verbo invariavelmente na 3ª do singular."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Em 'Custou aos cidadãos mais conscientes aceitar aquelas medidas arbitrárias do governo', o sujeito da forma verbal 'custou' classifica-se como:",
        "alternativas": {
            "a": "sujeito oracional ('aceitar aquelas medidas arbitrárias do governo').",
            "b": "sujeito simples preposicionado ('aos cidadãos mais conscientes').",
            "c": "sujeito indeterminado com partícula elíptica.",
            "d": "oração sem sujeito por se tratar de verbo de sentimento psicológico.",
            "e": "sujeito composto por 'cidadãos e medidas'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O termo 'aos cidadãos mais conscientes' é o objeto indireto da oração regido pela preposição 'a' (o sujeito em português jamais aceita preposição mandatória).\n- **Etapa 2:** Na ordem direta: 'Aceitar aquelas medidas arbitrárias do governo [oração subordinada substantiva subjetiva reduzida de infinitivo] custou aos cidadãos...'. Sendo uma oração que desempenha o papel de sujeito, classifica-se como sujeito oracional."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-essenciais-predicacao",
        "enunciado": "Considere o período: 'Pairava sobre a cidade uma densa neblina matinal que ocultava o contorno dos edifícios históricos.' A análise exata dos termos essenciais da oração principal aponta que:",
        "alternativas": {
            "a": "o sujeito é inexistente porque 'pairar' indica fenômeno atmosférico involuntário.",
            "b": "o sujeito é 'uma densa neblina matinal' (núcleo: 'neblina') e o predicado é puramente verbal ('Pairava sobre a cidade...'), estruturado em torno do verbo intransitivo nocional.",
            "c": "o sujeito é 'a cidade', termo sobre o qual se faz a declaração espacial.",
            "d": "o predicado é verbo-nominal por conter o predicativo 'históricos'.",
            "e": "o verbo 'pairava' atua como verbo de ligação com predicativo 'neblina'."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na ordem direta da oração principal: 'Uma densa neblina matinal [sujeito determinado simples, núcleo 'neblina'] pairava [verbo intransitivo nocional] sobre a cidade [adjunto adverbial de lugar]'.\n- **Etapa 2:** Como o verbo expressa um processo espacial autônomo (não liga sujeito a predicativo e não exige complementos de objeto), o predicado é puramente verbal, articulado em torno do núcleo significativo 'pairava'."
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
    
    print("Distribuição de Gabarito Cap 13:", {k.upper(): v for k, v in contagem.items()})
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
    linhas.append('objeto_de_conhecimento: "Sintaxe da Oração I: Termos Essenciais (Sujeito e Predicado) e Predicação Verbal"')
    linhas.append('ebook_fonte: "em-lp-c13-obj1-sujeito-predicado-transitividade.md"')
    linhas.append('habilidades: "EM13LP08"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Sintaxe da Oração I: Termos Essenciais e Predicação\n")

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
    linhas.append("- CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. 1. ed. São Paulo: Contexto, 2010.")
    linhas.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2016.")
    linhas.append("- PERINI, Mário Alberto. *Gramática do Português Brasileiro*. 1. ed. São Paulo: Parábola Editorial, 2010.")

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
    draft_path = os.path.join(os.path.dirname(__file__), "temp_draft_lp_em_c13.md")
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Draft salvo com sucesso em: {draft_path}")

    # 6. Chamar validador_educamob.py
    destino_final = os.path.join(
        os.path.dirname(__file__),
        "content", "medio", "volume-unico", "lingua-portuguesa",
        "cap-13-sintaxe-termos-essenciais", "ebooks",
        "em-lp-c13-obj1-sujeito-predicado-transitividade-exercicios.md"
    )
    cmd = ["python", "validador_educamob.py", draft_path, destino_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        raise RuntimeError(f"Validador falhou com exit code {res.returncode}")
    print(f"🏆 SUCESSO: Capítulo 13 100% Validado e Salvo em {destino_final}")

if __name__ == "__main__":
    validar_e_gerar()

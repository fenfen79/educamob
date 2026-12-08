# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 14: Sintaxe da Oração II (Termos Integrantes)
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
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Considere a oração: 'O comitê internacional aprovou o novo regulamento desportivo.' O termo 'o novo regulamento desportivo' completa o sentido de um verbo transitivo direto sem auxílio de preposição obrigatória, exercendo a função de:",
        "alternativas": {
            "a": "objeto direto.",
            "b": "objeto indireto.",
            "c": "complemento nominal.",
            "d": "agente da passiva.",
            "e": "sujeito paciente."
        },
        "gabarito": "a",
        "resolucao": "O termo 'o novo regulamento desportivo' integra o sentido do verbo transitivo direto 'aprovou', funcionando sintaticamente como objeto direto."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na oração 'Todos os presentes concordaram com as novas diretrizes apresentadas', o termo regido por preposição obrigatória 'com as novas diretrizes apresentadas' classifica-se como:",
        "alternativas": {
            "a": "objeto direto preposicionado.",
            "b": "objeto indireto.",
            "c": "complemento nominal.",
            "d": "adjunto adverbial de instrumento.",
            "e": "agente da passiva."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'concordar' é transitivo indireto e exige a preposição 'com'; seu complemento obrigatório ('com as novas diretrizes apresentadas') atua como objeto indireto."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em 'A sociedade contemporânea tem necessidade de transparência pública', o termo preposicionado 'de transparência pública' completa o substantivo abstrato 'necessidade'. Trata-se de um:",
        "alternativas": {
            "a": "objeto direto.",
            "b": "objeto indireto.",
            "c": "complemento nominal.",
            "d": "adjunto adnominal.",
            "e": "predicativo do objeto."
        },
        "gabarito": "c",
        "resolucao": "Termos preposicionados que completam o sentido de substantivos abstratos (como 'necessidade'), adjetivos ou advérbios desempenham a função de complemento nominal."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Observe a oração na voz passiva analítica: 'O projeto arquitetônico foi elaborado pelos especialistas da universidade.' O termo preposicionado 'pelos especialistas da universidade' é classificado como:",
        "alternativas": {
            "a": "objeto indireto.",
            "b": "adjunto adverbial de causa.",
            "c": "complemento nominal.",
            "d": "agente da passiva.",
            "e": "sujeito composto posposto."
        },
        "gabarito": "d",
        "resolucao": "Em construções na voz passiva analítica, o termo introduzido pela preposição 'por' (ou 'pelo/pelos') que expressa quem pratica a ação sofrida pelo sujeito paciente é o agente da passiva."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na frase bíblica tradicional 'Amar a Deus sobre todas as coisas', o verbo 'amar' é transitivo direto, mas seu complemento veio acompanhado da preposição 'a'. Essa construção exemplifica um:",
        "alternativas": {
            "a": "objeto indireto por regência obrigatória.",
            "b": "objeto direto preposicionado.",
            "c": "complemento nominal de valor sagrado.",
            "d": "adjunto adverbial de finalidade.",
            "e": "objeto pleonástico de reverência."
        },
        "gabarito": "b",
        "resolucao": "Trata-se de um objeto direto preposicionado: o verbo 'amar' é transitivo direto, porém a preposição 'a' é inserida por razões estilísticas de solenidade e reverência religiosa perante Deus."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Examine a sentença: 'Aquele antigo casarão, os herdeiros venderam-no na semana passada.' O pronome oblíquo '-no' retoma e reitera o termo 'Aquele antigo casarão' antecipado no período, funcionando como:",
        "alternativas": {
            "a": "objeto direto pleonástico.",
            "b": "objeto indireto pleonástico.",
            "c": "complemento nominal repetido.",
            "d": "adjunto adnominal demonstrativo.",
            "e": "sujeito paciente da voz passiva."
        },
        "gabarito": "a",
        "resolucao": "O pronome oblíquo '-no' repete o objeto direto antecipado ('Aquele antigo casarão'), atuando como objeto direto pleonástico com finalidade de ênfase e topicalização."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em qual das seguintes frases o pronome 'lhe' foi empregado com estrita correção segundo a norma padrão (atuando como objeto indireto)?",
        "alternativas": {
            "a": "'Eu lhe vi ontem caminhando pelo calçadão.'",
            "b": "'O professor entregou-lhe a prova corrigida.'",
            "c": "'O médico examinou-lhe com muita atenção.'",
            "d": "'Nós lhe convidamos para a solenidade de formatura.'",
            "e": "'A empresa demitiu-lhe sem justa causa.'"
        },
        "gabarito": "b",
        "resolucao": "O pronome 'lhe' funciona sintaticamente apenas como objeto indireto (equivale a 'a ele / a ela'). Em 'entregou-lhe a prova', o verbo entregar é VTDI (entregou a prova a ele), legitimando o uso do pronome."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "No período 'O réu permaneceu fiel aos seus princípios éticos', o termo preposicionado 'aos seus princípios éticos' completa o adjetivo 'fiel'. Sintaticamente, esse termo é um:",
        "alternativas": {
            "a": "objeto indireto.",
            "b": "adjunto adverbial de modo.",
            "c": "complemento nominal.",
            "d": "adjunto adnominal.",
            "e": "agente da passiva."
        },
        "gabarito": "c",
        "resolucao": "Termos que completam o sentido de adjetivos (como 'fiel') são categoricamente complementos nominais, pois adjetivos não recebem objetos verbais."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Considere a frase: 'O poeta viveu uma vida intensa e cheia de aventuras.' A presença do complemento 'uma vida intensa' associado ao verbo intransitivo 'viver' configura um:",
        "alternativas": {
            "a": "objeto indireto preposicionado.",
            "b": "complemento nominal adjetivado.",
            "c": "objeto direto cognato (ou interno).",
            "d": "agente da passiva poético.",
            "e": "predicativo do sujeito intransitivo."
        },
        "gabarito": "c",
        "resolucao": "O objeto cognato ou interno ocorre quando um verbo habitualmente intransitivo rege um objeto direto de radical ou campo semântico idêntico ('viver uma vida', 'sonhar um sonho')."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na oração 'A casa de alvenaria foi destruída pela tempestade', os termos 'de alvenaria' e 'pela tempestade' classificam-se, respectivamente, como:",
        "alternativas": {
            "a": "complemento nominal e objeto indireto.",
            "b": "adjunto adnominal e agente da passiva.",
            "c": "objeto direto preposicionado e adjunto adverbial.",
            "d": "adjunto adverbial e complemento nominal.",
            "e": "predicativo do sujeito e agente da passiva."
        },
        "gabarito": "b",
        "resolucao": "'De alvenaria' completa um substantivo concreto ('casa'), sendo adjunto adnominal. 'Pela tempestade' pratica a ação na voz passiva analítica, atuando como agente da passiva."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Ao transpor a oração ativa 'O comitê científico analisou as propostas dos pesquisadores' para a voz passiva analítica, obtém-se:",
        "alternativas": {
            "a": "'As propostas dos pesquisadores foram analisadas pelo comitê científico.'",
            "b": "'As propostas dos pesquisadores tinham sido analisadas pelo comitê científico.'",
            "c": "'Analisou-se pelo comitê científico as propostas dos pesquisadores.'",
            "d": "'O comitê científico foi analisado pelas propostas dos pesquisadores.'",
            "e": "'As propostas dos pesquisadores seriam analisadas pelo comitê científico.'"
        },
        "gabarito": "a",
        "resolucao": "O objeto direto da ativa ('as propostas') torna-se sujeito paciente; o sujeito da ativa vira agente da passiva ('pelo comitê científico'); e o verbo no pretérito perfeito vira locução com auxiliar ser no pretérito perfeito + particípio ('foram analisadas')."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em 'A aprovação da lei gerou alívio na população', a relação semântica do termo 'da lei' revela que a lei:",
        "alternativas": {
            "a": "praticou ativamente a ação de aprovar o parlamento.",
            "b": "sofreu a ação de ser aprovada, funcionando como complemento nominal do substantivo abstrato 'aprovação'.",
            "c": "atua como adjunto adverbial de instrumento parlamentar.",
            "d": "exerce a função de objeto indireto do verbo gerou.",
            "e": "atua como agente da passiva oculta."
        },
        "gabarito": "b",
        "resolucao": "O substantivo 'aprovação' deriva do verbo aprovar. A lei foi aprovada (sentido passivo), atuando portanto como complemento nominal."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na oração 'Ele agiu favoravelmente às reivindicações dos trabalhadores', o termo preposicionado 'às reivindicações dos trabalhadores' completa o advérbio 'favoravelmente'. Trata-se de um:",
        "alternativas": {
            "a": "objeto indireto.",
            "b": "complemento nominal.",
            "c": "adjunto adnominal.",
            "d": "adjunto adverbial de causa.",
            "e": "predicativo do sujeito."
        },
        "gabarito": "b",
        "resolucao": "Termos preposicionados que completam o sentido de advérbios terminados em '-mente' (como 'favoravelmente') exercem categoricamente a função de complemento nominal."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Assinale a alternativa que traz um objeto direto preposicionado empregado para evitar ambiguidade entre sujeito e objeto:",
        "alternativas": {
            "a": "'O caçador abateu a presa na floresta escura.'",
            "b": "'Venceu ao lobo o leão enfurecido.'",
            "c": "'Ele gosta de cinema europeu e de teatro clássico.'",
            "d": "'A notícia agradou a todos os presentes.'",
            "e": "'Os alunos dedicaram o prêmio aos professores.'"
        },
        "gabarito": "b",
        "resolucao": "Em 'Venceu ao lobo o leão enfurecido', a ordem inversa tornaria ambíguo identificar o vencedor e o vencido caso não houvesse a preposição 'a' indicando que 'ao lobo' é o objeto direto (quem venceu foi o leão)."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na frase 'Aos pais amorosos, os filhos dedicaram-lhes a conquista universitária', o pronome oblíquo 'lhes' funciona como:",
        "alternativas": {
            "a": "objeto indireto pleonástico.",
            "b": "objeto direto pleonástico.",
            "c": "adjunto adnominal possessivo.",
            "d": "complemento nominal de filhos.",
            "e": "sujeito composto da oração subordinada."
        },
        "gabarito": "a",
        "resolucao": "O termo 'Aos pais amorosos' é o objeto indireto anteposto, o qual é reiterado pelo pronome 'lhes' (objeto indireto pleonástico)."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Identifique a oração em que o termo em destaque funciona como complemento nominal:",
        "alternativas": {
            "a": "'O homem confiava **em seus velhos amigos**.'",
            "b": "'A confiança **em seus velhos amigos** salvou-lhe a vida.'",
            "c": "'Ele comprou **um relógio de ouro** na feira.'",
            "d": "'A secretária enviou os avisos **a todos os funcionários**.'",
            "e": "'O atleta correu **pelas ruas do bairro** de manhã.'"
        },
        "gabarito": "b",
        "resolucao": "Em B, 'em seus velhos amigos' completa o substantivo abstrato 'confiança' (termo nominal), atuando como complemento nominal. Em A, o mesmo termo completa o verbo 'confiava' (objeto indireto)."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na voz passiva 'A obra de arte foi admirada de todos os críticos de arte', o agente da passiva veio introduzido pela preposição:",
        "alternativas": {
            "a": "por.",
            "b": "com.",
            "c": "para.",
            "d": "de.",
            "e": "em."
        },
        "gabarito": "d",
        "resolucao": "Embora a preposição típica do agente da passiva seja 'por' (pelo/pela), a literatura e o padrão culto admitem o uso da preposição 'de' com certos verbos de estima ou conhecimento ('admirada de todos', 'amado de Deus')."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em 'O professor explicou a matéria aos alunos com paciência', os termos 'a matéria' e 'aos alunos' são, respectivamente:",
        "alternativas": {
            "a": "objeto indireto e objeto direto.",
            "b": "objeto direto e objeto indireto.",
            "c": "sujeito paciente e agente da passiva.",
            "d": "objeto direto e complemento nominal.",
            "e": "complemento nominal e adjunto adnominal."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'explicar' é transitivo direto e indireto: 'a matéria' é o objeto direto (sem preposição) e 'aos alunos' é o objeto indireto (com preposição)."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Assinale a alternativa em que o pronome oblíquo 'o' exerce a função sintática de objeto direto:",
        "alternativas": {
            "a": "'O diretor deu-o uma nova função de comando.'",
            "b": "'O guarda municipal repreendeu-o asperamente no trânsito.'",
            "c": "'O pai obedeceu-o sem qualquer discussão.'",
            "d": "'A decisão pertence-o por direito legítimo.'",
            "e": "'O contrato agradou-o plenamente no final.'"
        },
        "gabarito": "b",
        "resolucao": "O verbo 'repreender' é transitivo direto (repreender alguém); portanto, o pronome 'o' é seu objeto direto legítimo."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "No fragmento 'A casa de campo pertencia a uma antiga família da região', o sintagma 'a uma antiga família da região' exerce a função de:",
        "alternativas": {
            "a": "objeto direto preposicionado.",
            "b": "complemento nominal.",
            "c": "objeto indireto.",
            "d": "agente da passiva.",
            "e": "adjunto adnominal."
        },
        "gabarito": "c",
        "resolucao": "O verbo 'pertencer' é transitivo indireto e rege a preposição 'a'. Seu termo completivo é obrigatoriamente um objeto indireto."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Compare as duas frases quanto à função sintática dos termos preposicionados em destaque:\nI. 'A crítica **do jornalista** desestabilizou o elenco da peça teatral.'\nII. 'A crítica **ao espetáculo** repercutiu em todo o meio artístico.'\nA análise correta desses termos revela que:",
        "alternativas": {
            "a": "ambos são complementos nominais, pois completam o substantivo 'crítica'.",
            "b": "em I, o termo é adjunto adnominal (sentido ativo: o jornalista fez a crítica); em II, é complemento nominal (sentido passivo: o espetáculo foi criticado).",
            "c": "em I, o termo é objeto indireto; em II, é adjunto adnominal.",
            "d": "ambos são adjuntos adnominais de posse restrita.",
            "e": "em I, o termo é agente da passiva; em II, é objeto direto preposicionado."
        },
        "gabarito": "b",
        "resolucao": "No sintagma I, 'do jornalista' é o agente da ação de criticar (sentido ativo = adjunto adnominal). No sintagma II, 'ao espetáculo' recebe a crítica (sentido passivo = complemento nominal)."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Analise a transitividade e a sintaxe pronominal na frase: 'O empresário perdoou aos devedores as multas contratuais.' Sobre essa oração, afirma-se corretamente que:",
        "alternativas": {
            "a": "o verbo perdoar é puramente transitivo direto, sendo 'aos devedores' um erro gramatical.",
            "b": "o verbo perdoar é transitivo direto e indireto: 'as multas contratuais' é o objeto direto (coisa perdoada) e 'aos devedores' é o objeto indireto (pessoa perdoada).",
            "c": "o termo 'aos devedores' atua como agente da passiva da ação de cobrar.",
            "d": "trata-se de oração sem sujeito com dois objetos diretos concorrentes.",
            "e": "o predicado é verbo-nominal com predicativo de multas."
        },
        "gabarito": "b",
        "resolucao": "Na regência padrão, os verbos 'perdoar' e 'pagar' são VTDI: têm como objeto direto a coisa (a dívida, a multa) e como objeto indireto a pessoa a quem se perdoa ou paga ('aos devedores')."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Considere o enunciado: 'O sedento viajante bebeu daquela água límpida com avidez.' O emprego da preposição 'de' no objeto direto confere-lhe valor semântico:",
        "alternativas": {
            "a": "causal, indicando a razão da sede.",
            "b": "partitivo, indicando que o viajante consumiu apenas uma porção ou fração da água existente.",
            "c": "instrumental, indicando a vasilha utilizada.",
            "d": "locativo, indicando a procedência da fonte.",
            "e": "concessivo, contrapondo o cansaço à pureza da fonte."
        },
        "gabarito": "b",
        "resolucao": "O objeto direto partitivo é aquele antecedido pela preposição 'de' para exprimir que a ação verbal recai sobre apenas uma parte ou porção do todo ('bebeu da água' = bebeu parte da água)."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Leia o par de orações a seguir:\n1. 'Ele aspirava o ar puro das montanhas.'\n2. 'Ele aspirava a uma vaga no conselho diretor.'\nQuanto à predicação do verbo 'aspirar' e à função dos termos sublinhados, conclui-se que:",
        "alternativas": {
            "a": "em 1, o verbo é intransitivo; em 2, é transitivo direto preposicionado.",
            "b": "em 1, 'o ar puro' é objeto direto (aspirar no sentido de inalar); em 2, 'a uma vaga' é objeto indireto (aspirar no sentido de almejar, pretender).",
            "c": "em ambas as construções o verbo é transitivo indireto com preposição facultativa.",
            "d": "em 1, o verbo é de ligação; em 2, o verbo é transitivo direto e indireto.",
            "e": "em 2, o termo preposicionado exerce a função de complemento nominal."
        },
        "gabarito": "b",
        "resolucao": "O verbo 'aspirar' muda de transitividade conforme o sentido: no sentido de inalar/respirar, é VTD e rege objeto direto ('o ar puro'); no sentido de desejar/almejar, é VTI regido pela preposição 'a' e exige objeto indireto ('a uma vaga')."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "No texto 'A leitura dos clássicos literários é indispensável à formação humanística dos estudantes', o termo 'à formação humanística dos estudantes' exerce a função de:",
        "alternativas": {
            "a": "objeto indireto do verbo ser.",
            "b": "complemento nominal do adjetivo 'indispensável'.",
            "c": "adjunto adnominal de clássicos literários.",
            "d": "agente da passiva de leitura.",
            "e": "adjunto adverbial de finalidade."
        },
        "gabarito": "b",
        "resolucao": "O termo preposicionado completa o adjetivo 'indispensável' (indispensável a quê?). Termos preposicionados vinculados a adjetivos são invariavelmente complementos nominais."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em 'A terra foi banhada pelo orvalho matinal', a transformação dessa oração para a voz ativa resulta em:",
        "alternativas": {
            "a": "'O orvalho matinal banhava a terra.'",
            "b": "'O orvalho matinal banhou a terra.'",
            "c": "'A terra banhou-se com o orvalho matinal.'",
            "d": "'O orvalho matinal tinha banhado a terra.'",
            "e": "'Banhava-se a terra pelo orvalho matinal.'"
        },
        "gabarito": "b",
        "resolucao": "O verbo auxiliar da passiva está no pretérito perfeito do indicativo ('foi'). Ao passar para a voz ativa, o verbo principal 'banhar' deve assumir exatamente esse tempo e modo no singular: 'O orvalho matinal banhou a terra'."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Observe o fragmento: 'Não temo a ninguém neste tribunal, pois tenho a consciência limpa.' A presença da preposição 'a' diante do pronome 'ninguém' justifica-se gramaticalmente porque:",
        "alternativas": {
            "a": "o verbo temer é transitivo indireto em qualquer circunstância.",
            "b": "com pronomes indefinidos que se referem a pessoas, a norma padrão recomenda o emprego do objeto direto preposicionado.",
            "c": "o pronome 'ninguém' funciona como sujeito da oração subordinada.",
            "d": "trata-se de uma contração obrigatória com artigo feminino.",
            "e": "o pronome atua como complemento nominal do adjetivo limpa."
        },
        "gabarito": "b",
        "resolucao": "Embora o verbo 'temer' seja transitivo direto, pronomes indefinidos que representam pessoas (como 'ninguém', 'alguém', 'todos') comumente recebem a preposição 'a', formando objeto direto preposicionado."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na construção 'A confissão do réu surpreendeu o magistrado', o termo 'do réu' desempenha a função de:",
        "alternativas": {
            "a": "complemento nominal, pois o réu sofreu a confissão.",
            "b": "adjunto adnominal, pois o réu é o agente ativo que realizou a ação de confessar.",
            "c": "objeto indireto do verbo confessar.",
            "d": "agente da passiva nominal.",
            "e": "predicativo do sujeito réu."
        },
        "gabarito": "b",
        "resolucao": "O réu praticou o ato de confessar (sentido ativo perante o substantivo abstrato derivado de verbo). Portanto, segundo o protocolo sintático, funciona como adjunto adnominal."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Considere o enunciado: 'Ele agiu contrariamente às normas vigentes da instituição.' O termo 'às normas vigentes da instituição' é sintaticamente classificado como:",
        "alternativas": {
            "a": "objeto indireto do verbo agiu.",
            "b": "complemento nominal do advérbio contrariamente.",
            "c": "adjunto adverbial de oposição.",
            "d": "adjunto adnominal de instituição.",
            "e": "agente da passiva circunstancial."
        },
        "gabarito": "b",
        "resolucao": "O termo preposicionado completa o advérbio 'contrariamente' (contrariamente a quê?), atuando como complemento nominal."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Dentre as frases abaixo, assinale aquela em que a voz passiva analítica é agramatical (inaceitável segundo a norma culta):",
        "alternativas": {
            "a": "'O novo regulamento foi aprovado pelo conselho.'",
            "b": "'A casa foi construída pelos engenheiros da prefeitura.'",
            "c": "'As ordens do comandante foram obedecidas pelos soldados.'",
            "d": "'A verdade foi dita pelas testemunhas no tribunal.'",
            "e": "'O prêmio foi concedido aos pesquisadores pela fundação.'"
        },
        "gabarito": "c",
        "resolucao": "Tradicionalmente na gramática normativa estrita, apenas verbos transitivos diretos admitem voz passiva analítica. O verbo 'obedecer' é transitivo indireto (rege preposição 'a'), sendo desaconselhada a passiva analítica ('foram obedecidas') em provas de alto rigor gramatical."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na frase 'O advogado pagou a dívida ao banco no prazo correto', os termos 'a dívida' e 'ao banco' são, respectivamente:",
        "alternativas": {
            "a": "objeto indireto e objeto direto.",
            "b": "objeto direto e objeto indireto.",
            "c": "sujeito e predicativo do objeto.",
            "d": "complemento nominal e adjunto adverbial.",
            "e": "objeto direto e complemento nominal."
        },
        "gabarito": "b",
        "resolucao": "Com o verbo 'pagar', a coisa paga é o objeto direto ('a dívida') e a entidade receptora preposicionada é o objeto indireto ('ao banco')."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em 'A defesa da floresta amazônica mobilizou governos do mundo inteiro', a expressão 'da floresta amazônica' é complemento nominal porque:",
        "alternativas": {
            "a": "é introduzida pela preposição 'de' e expressa o paciente que recebe a proteção da defesa (sentido passivo).",
            "b": "a floresta praticou a ação de defender os governos mundiais.",
            "c": "completa o verbo mobilizar como objeto direto estendido.",
            "d": "constitui um adjunto adverbial de espaço ecológico.",
            "e": "funciona como aposto de governos."
        },
        "gabarito": "a",
        "resolucao": "A floresta amazônica é o alvo da defesa (ela é defendida). Estando associada a um substantivo abstrato com sentido passivo, funciona categoricamente como complemento nominal."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Analise o trecho poético: 'Feriu-me o olhar aquela ingrata desilusão.' O pronome oblíquo 'me' desempenha a função de:",
        "alternativas": {
            "a": "sujeito paciente da oração.",
            "b": "objeto direto do verbo transitivo direto ferir.",
            "c": "objeto indireto de benefício pessoal.",
            "d": "adjunto adnominal de olhar.",
            "e": "predicativo do sujeito poético."
        },
        "gabarito": "b",
        "resolucao": "Na ordem direta: 'Aquela ingrata desilusão feriu-me o olhar'. O verbo 'ferir' é transitivo direto (feriu a mim) e o pronome 'me' atua como objeto direto."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "No período 'O cientista estava convicto de seus postulados teóricos', o termo 'de seus postulados teóricos' classifica-se como:",
        "alternativas": {
            "a": "objeto indireto do verbo estava.",
            "b": "complemento nominal do adjetivo convicto.",
            "c": "adjunto adnominal de cientista.",
            "d": "agente da passiva teórica.",
            "e": "adjunto adverbial de causa."
        },
        "gabarito": "b",
        "resolucao": "'Convicto' é um adjetivo que exige complemento preposicionado (convicto de quê?). Logo, 'de seus postulados teóricos' é complemento nominal."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Assinale a alternativa que traz um objeto indireto expresso por pronome oblíquo tônico regido de preposição:",
        "alternativas": {
            "a": "'Entregaram a encomenda a ele na portaria.'",
            "b": "'Os diretores convidaram-me para a reunião.'",
            "c": "'Nós o encontramos no aeroporto internacional.'",
            "d": "'A notícia espalhou-se rapidamente pela internet.'",
            "e": "'Os alunos dedicaram-se aos estudos com disciplina.'"
        },
        "gabarito": "a",
        "resolucao": "Em 'a ele', temos o pronome pessoal oblíquo tônico 'ele' precedido da preposição 'a', exercendo a função de objeto indireto do verbo bitransitivo 'entregaram'."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na construção 'A população tinha horror a guerras violentas', o termo preposicionado 'a guerras violentas' funciona como:",
        "alternativas": {
            "a": "objeto indireto.",
            "b": "complemento nominal.",
            "c": "adjunto adnominal.",
            "d": "objeto direto preposicionado.",
            "e": "agente da passiva."
        },
        "gabarito": "b",
        "resolucao": "O termo 'a guerras violentas' completa o substantivo abstrato 'horror' e vem introduzido pela preposição 'a'. Trata-se de complemento nominal."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em 'O edifício foi cercado pelos manifestantes pacifistas', o sintagma 'pelos manifestantes pacifistas' deixaria de existir se a oração fosse convertida para a voz ativa, passando a exercer o papel de:",
        "alternativas": {
            "a": "objeto direto.",
            "b": "objeto indireto.",
            "c": "sujeito agente da oração.",
            "d": "predicativo do sujeito.",
            "e": "adjunto adverbial de meio."
        },
        "gabarito": "c",
        "resolucao": "Na voz ativa: 'Os manifestantes pacifistas [sujeito agente] cercaram o edifício [objeto direto]'. O agente da passiva converte-se no sujeito agente da voz ativa."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Examine a frase: 'O orador convenceu os ouvintes de suas teses com argumentos sólidos.' A predicação do verbo 'convencer' e a função de seus complementos configuram:",
        "alternativas": {
            "a": "verbo transitivo direto e indireto, com 'os ouvintes' como objeto direto e 'de suas teses' como objeto indireto.",
            "b": "verbo transitivo indireto com dois objetos indiretos coordenados.",
            "c": "verbo transitivo direto com complemento nominal duplicado.",
            "d": "verbo intransitivo acompanhado de dois adjuntos adverbiais.",
            "e": "verbo de ligação com predicativos coordenados."
        },
        "gabarito": "a",
        "resolucao": "O verbo 'convencer' é VTDI (convencer alguém de algo): 'os ouvintes' é objeto direto e 'de suas teses' é objeto indireto."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "No fragmento 'A vitória do time empolgou os torcedores', o termo 'do time' classifica-se como:",
        "alternativas": {
            "a": "complemento nominal.",
            "b": "adjunto adnominal, pois o time é o agente que alcançou a vitória.",
            "c": "objeto indireto.",
            "d": "agente da passiva.",
            "e": "predicativo do sujeito vitória."
        },
        "gabarito": "b",
        "resolucao": "O time venceu (sentido ativo do substantivo abstrato 'vitória'). Por atuar como agente do processo nominal, funciona como adjunto adnominal."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em qual das seguintes opções o pronome 'me' atua como objeto indireto?",
        "alternativas": {
            "a": "'O susto repentino paralisou-me por alguns instantes.'",
            "b": "'O médico examinou-me com rapidez no consultório.'",
            "c": "'O diretor deu-me uma advertência formal por escrito.'",
            "d": "'A polícia encontrou-me no meio da multidão.'",
            "e": "'O resultado da prova surpreendeu-me positivamente.'"
        },
        "gabarito": "c",
        "resolucao": "Em C, o verbo 'dar' é VTDI (deu uma advertência a mim); portanto, o pronome 'me' atua como objeto indireto. Nas demais opções, o pronome complementa verbos transitivos diretos (objeto direto)."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - Resolução em Duas Etapas
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em 'Dom Casmurro', de Machado de Assis, Bentinho declara: 'Judas não traiu a Cristo com maior frieza do que aquela com que planejei a ruína de meu rival.' A presença da preposição 'a' em 'a Cristo' cumpre a função sintática e estilística de:",
        "alternativas": {
            "a": "transformar o verbo transitivo direto 'trair' em verbo transitivo indireto permanente na língua portuguesa.",
            "b": "estruturar um objeto direto preposicionado por motivo de reverência e solenidade religiosa perante a figura sagrada de Cristo.",
            "c": "evitar a ambiguidade com o adjunto adverbial de modo que fecha o período.",
            "d": "operar um zeugma da preposição que regia a oração comparativa seguinte.",
            "e": "constituir um complemento nominal do substantivo próprio Judas."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'trair' é transitivo direto (trair alguém). Não há exigência de preposição imposta pela regência gramatical pura do verbo.\n- **Etapa 2:** O emprego da preposição 'a' diante de substantivos que designam a divindade ou entidades sacras ('a Cristo', 'a Deus') caracteriza o objeto direto preposicionado de reverência, conferindo peso ético e gravidade solene à confissão do narrador."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Examine a distinção sintática entre os dois sintagmas nominais a seguir:\nI. 'O apoio da comunidade garantiu a continuidade da creche comunitária.'\nII. 'A preservação do patrimônio histórico exige recursos orçamentários contínuos.'\nQuanto à classificação dos termos preposicionados 'da comunidade' e 'do patrimônio histórico', afirma-se com rigor que:",
        "alternativas": {
            "a": "ambos são adjuntos adnominais de posse genérica.",
            "b": "ambos são complementos nominais, pois completam substantivos abstratos derivados de verbos.",
            "c": "em I, temos um adjunto adnominal (sentido ativo: a comunidade apoia); em II, temos um complemento nominal (sentido passivo: o patrimônio histórico é preservado).",
            "d": "em I, temos um complemento nominal de agente; em II, um objeto indireto de substantivo.",
            "e": "o termo em I é agente da passiva; o termo em II é adjunto adverbial de matéria."
        },
        "gabarito": "c",
        "resolucao": "- **Etapa 1:** Em I, 'apoio' é substantivo abstrato. A comunidade realiza o ato de apoiar (papel temático de agente / sentido ativo), o que define gramaticalmente o termo como adjunto adnominal.\n- **Etapa 2:** Em II, 'preservação' é substantivo abstrato derivado do verbo preservar. O patrimônio histórico não preserva nada; ele sofre a ação de ser preservado (papel temático de paciente / sentido passivo), o que define categoricamente o termo como complemento nominal."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Analise a construção da voz passiva no trecho: 'Foram concedidos aos jovens pesquisadores todos os subsídios financeiros solicitados.' Ao converter a oração para a voz ativa e identificar a função de seus termos, obtém-se:",
        "alternativas": {
            "a": "'Concedeu-se aos jovens pesquisadores todos os subsídios', sendo 'todos os subsídios' o objeto indireto.",
            "b": "'Alguém concedeu todos os subsídios financeiros solicitados aos jovens pesquisadores', no qual 'todos os subsídios...' passa a ser o objeto direto e 'aos jovens pesquisadores' permanece como objeto indireto.",
            "c": "'Os jovens pesquisadores concederam todos os subsídios financeiros', invertendo-se os papéis semânticos.",
            "d": "'Foram todos os subsídios concedendo aos jovens pesquisadores os recursos solicitados.'",
            "e": "'Os subsídios financeiros concederam-se aos pesquisadores com rigor analítico.'"
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na oração passiva analítica dada, 'todos os subsídios financeiros solicitados' é o sujeito paciente plural (que determinou o verbo 'foram concedidos') e 'aos jovens pesquisadores' é o objeto indireto.\n- **Etapa 2:** Na transposição para a voz ativa com sujeito indeterminado ('Alguém concedeu...'), o antigo sujeito paciente converte-se no objeto direto da oração, enquanto o objeto indireto preposicionado mantém rigorosamente sua função oracional original."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em peças judiciais e textos legais, lê-se: 'A recusa do testemunho por parte do depoente motivou a aplicação de multa coercitiva.' A análise funcional dos sintagmas nominais revela que:",
        "alternativas": {
            "a": "'do testemunho' é complemento nominal (sentido passivo) e 'por parte do depoente' atua como locução de valor adverbial delimitador.",
            "b": "'do testemunho' é adjunto adnominal de posse e 'de multa coercitiva' é objeto direto.",
            "c": "ambos os termos são complementos nominais de verbos intransitivos ocultos.",
            "d": "'do testemunho' funciona como sujeito paciente e 'de multa' como adjunto adnominal de instrumento.",
            "e": "a oração não apresenta termos integrantes, apenas termos acessórios."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O substantivo abstrato 'recusa' deriva do verbo recusar (quem recusa, recusa algo). O 'testemunho' foi recusado (alvo/paciente da conduta), configurando complemento nominal.\n- **Etapa 2:** A locução prepositiva 'por parte do depoente' especifica o agente da ação nominal de recusar, enquanto 'de multa coercitiva' é complemento nominal do substantivo abstrato 'aplicação' (a multa foi aplicada)."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Considere o período: 'Aos governantes omissos, o tribunal imputou-lhes severas penalidades administrativas.' O emprego do pronome 'lhes' nessa oração configura:",
        "alternativas": {
            "a": "um desvio grave de colocação pronominal condenável pela norma culta.",
            "b": "um objeto indireto pleonástico que reforça e reitera o termo 'Aos governantes omissos' antecipado no enunciado para fins de destaque discursivo.",
            "c": "um adjunto adnominal possessivo equivalente a 'suas penalidades'.",
            "d": "um complemento nominal que preenche o sentido do substantivo penalidades.",
            "e": "um sujeito paciente da voz passiva sintética pronominal."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'imputar' é VTDI (imputar algo [severas penalidades = OD] a alguém [aos governantes omissos = OI]).\n- **Etapa 2:** Como o termo 'Aos governantes omissos' foi colocado no início da oração para ganhar relevo argumentativo (topicalização), o pronome oblíquo 'lhes' retoma-o na oração principal como objeto indireto pleonástico enfático."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "No romance 'Vidas Secas', de Graciliano Ramos, Fabiano contempla a terra seca: 'Sentia um ódio terrível àquela paisagem crestada que o expulsava do sertão.' O termo 'àquela paisagem crestada' é sintaticamente:",
        "alternativas": {
            "a": "objeto indireto do verbo sentia.",
            "b": "complemento nominal do substantivo abstrato 'ódio', regido pela preposição 'a' com crase.",
            "c": "adjunto adverbial de lugar hostil.",
            "d": "objeto direto preposicionado por motivo de aversão emocional.",
            "e": "agente da passiva de expulsava."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'sentir' é transitivo direto e rege o objeto direto 'um ódio terrível'.\n- **Etapa 2:** O sintagma 'àquela paisagem crestada' não se vincula ao verbo 'sentia', mas sim ao substantivo abstrato 'ódio' (quem tem ódio, tem ódio a algo), funcionando como complemento nominal com fusão da preposição 'a' com o demonstrativo 'aquela' (crase)."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em uma reportagem econômica, afirma-se: 'A compra da refinaria pela estatal petrolífera causou controvérsias no mercado financeiro.' A classificação sintática de 'da refinaria' e de 'pela estatal petrolífera' é, respectivamente:",
        "alternativas": {
            "a": "adjunto adnominal e complemento nominal.",
            "b": "complemento nominal e adjunto adnominal (ou agente de substantivo de ação).",
            "c": "objeto direto e agente da passiva oracional.",
            "d": "complemento nominal e objeto indireto preposicionado.",
            "e": "dois adjuntos adnominais coordenados sem valor passivo."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O substantivo 'compra' deriva do verbo comprar. 'Da refinaria' representa o que foi comprado (paciente/alvo da compra), caracterizando complemento nominal.\n- **Etapa 2:** O sintagma 'pela estatal petrolífera' expressa o agente que efetuou a compra (sentido ativo de agente da ação nominal), funcionando sintaticamente como adjunto adnominal agente."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Examine a frase: 'O orador discursou com elegância, mas não convenceu aos presentes na plateia.' A respeito do termo 'aos presentes na plateia', a análise morfossintática aponta:",
        "alternativas": {
            "a": "um objeto indireto imposto pela regência intransitiva do verbo discursar.",
            "b": "um objeto direto preposicionado, uma vez que 'convencer' no sentido de persuadir alguém é VTD, sendo a preposição 'a' empregada por eufonia e estilo diante de substantivo de pessoa.",
            "c": "um complemento nominal do substantivo elegância.",
            "d": "um erro crasso de sintaxe que anula a coesão da frase.",
            "e": "um sujeito paciente invertido que deveria concordar no singular."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'convencer' pode reger objeto direto de pessoa ('convenceu os presentes') quando empregado sem o complemento de assunto ('de algo').\n- **Etapa 2:** O acréscimo facultativo da preposição 'a' ('convenceu aos presentes') transforma o termo em objeto direto preposicionado, recurso estilístico aceito na língua culta para conferir sonoridade mais equilibrada diante de pessoas plurais."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Considere o período: 'A condenação do réu pelo tribunal de júri foi considerada exemplar pela sociedade civil.' A estrutura sintática desse período contém:",
        "alternativas": {
            "a": "dois agentes da passiva oracionais concorrentes.",
            "b": "um complemento nominal ('do réu'), um adjunto adnominal agente ('pelo tribunal') e um agente da passiva oracional ('pela sociedade civil').",
            "c": "três complementos nominais subordinados em cadeia ao substantivo condenação.",
            "d": "dois objetos diretos preposicionados com verbo de ligação transitivo.",
            "e": "um predicado verbal simples sem termos integrantes."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** No sujeito ('A condenação do réu pelo tribunal de júri'): 'do réu' é complemento nominal (o réu foi condenado) e 'pelo tribunal' é o agente nominal ativo (adjunto adnominal de agente).\n- **Etapa 2:** No predicado na voz passiva analítica ('foi considerada exemplar pela sociedade civil'): 'pela sociedade civil' é o agente da passiva oracional da locução 'foi considerada'."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na passagem 'Ele permaneceu alheio a todas as discussões políticas da época', o termo 'a todas as discussões políticas da época' desempenha a função de:",
        "alternativas": {
            "a": "objeto indireto do verbo permaneceu.",
            "b": "complemento nominal do adjetivo alheio.",
            "c": "adjunto adverbial de exclusão.",
            "d": "adjunto adnominal restritivo de época.",
            "e": "agente da passiva de discussões."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'permaneceu' atua como verbo de ligação (VL) ligando o sujeito 'Ele' ao adjetivo 'alheio' (predicativo do sujeito).\n- **Etapa 2:** O sintagma preposicionado completa o adjetivo 'alheio' (alheio a quê?); como complementa um nome adjetivo, é categoricamente um complemento nominal."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em editoriais de economia, constata-se a oração: 'A inflação corroeu o poder de compra da população trabalhadora.' A análise da transitividade e dos termos integrantes revela que:",
        "alternativas": {
            "a": "'o poder de compra' é o objeto direto do verbo corroer, no qual 'de compra' atua como adjunto adnominal de poder, e 'da população trabalhadora' atua como adjunto adnominal de posse.",
            "b": "'o poder de compra da população' é um objeto indireto com elipse de preposição inicial.",
            "c": "'da população trabalhadora' é o agente da passiva de compra.",
            "d": "'poder' é predicativo do sujeito inflação.",
            "e": "o verbo corroer é intransitivo acompanhado de adjunto adverbial de instrumento financeiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O verbo 'corroer' é transitivo direto (VTD) e rege o sintagma substantivo 'o poder de compra da população trabalhadora' como objeto direto pleno.\n- **Etapa 2:** Dentro desse sintagma nominal complexo, 'de compra' e 'da população trabalhadora' são adjuntos adnominais preposicionados que especificam a natureza e a titularidade do substantivo 'poder'."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Analise a regência dos termos na oração: 'O filme a que assistimos ontem fez alusão a fatos históricos marcantes.' Os termos preposicionados introduzidos por 'a' exercem, respectivamente, a função de:",
        "alternativas": {
            "a": "objeto indireto (do verbo 'assistir') e complemento nominal (do substantivo 'alusão').",
            "b": "complemento nominal e objeto direto preposicionado.",
            "c": "dois objetos indiretos coordenados em períodos diferentes.",
            "d": "adjunto adverbial de tempo e objeto indireto.",
            "e": "dois adjuntos adnominais restritivos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O pronome relativo 'que' antecedido pela preposição 'a' complementa o verbo 'assistir' no sentido de presenciar/ver (quem assiste, assiste a algo = objeto indireto).\n- **Etapa 2:** O sintagma 'a fatos históricos marcantes' completa o substantivo abstrato 'alusão' (fazer alusão a algo = complemento nominal)."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "No texto 'A demolição do antigo prédio pelos tratores municipais causou imensa poeira na avenida', o termo 'pelos tratores municipais' é classificado sintaticamente como:",
        "alternativas": {
            "a": "agente da passiva oracional.",
            "b": "adjunto adnominal de valor agente (ou agente de substantivo de ação verbal).",
            "c": "adjunto adverbial de instrumento municipal.",
            "d": "complemento nominal paciente.",
            "e": "objeto indireto do substantivo demolição."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração principal está na voz ativa ('A demolição... causou imensa poeira'); portanto, não há voz passiva analítica oracional que justifique a existência de um agente da passiva tradicional.\n- **Etapa 2:** O sintagma 'pelos tratores municipais' subordina-se diretamente ao substantivo 'demolição', indicando quem executou a ação do nome (sentido ativo), atuando na sintaxe clássica como adjunto adnominal agente."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Considere o enunciado: 'O diretor não atendeu aos pedidos dos alunos, nem lhes deu explicações plausíveis.' Os termos 'aos pedidos dos alunos' e 'lhes' exercem, respectivamente, a função de:",
        "alternativas": {
            "a": "objeto direto e objeto direto.",
            "b": "objeto indireto e objeto indireto.",
            "c": "complemento nominal e adjunto adnominal.",
            "d": "objeto indireto e complemento nominal.",
            "e": "adjunto adverbial e objeto indireto."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'atender' rege preposição 'a' quando complementado por coisas/solicitações ('atendeu aos pedidos' = objeto indireto).\n- **Etapa 2:** O verbo 'dar' é VTDI (deu explicações plausíveis [OD] a eles [OI]); o pronome 'lhes' funciona rigorosamente como objeto indireto."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Em 'A paciente tinha receio de diagnósticos precipitados', a substituição de 'tinha receio de' por 'receava' acarreta a seguinte alteração funcional no termo sublinhado:",
        "alternativas": {
            "a": "a conversão de complemento nominal em objeto direto sem preposição ('diagnósticos precipitados').",
            "b": "a transformação de adjunto adnominal em objeto indireto.",
            "c": "a transformação de objeto indireto em agente da passiva.",
            "d": "a conversão de predicativo do sujeito em adjunto adverbial de causa.",
            "e": "nenhuma alteração funcional, mantendo-se a mesma classificação sintática."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Na frase original, 'de diagnósticos precipitados' completa o substantivo abstrato 'receio', sendo complemento nominal preposicionado.\n- **Etapa 2:** Ao usar o verbo 'recear' ('A paciente receava diagnósticos precipitados'), o verbo é transitivo direto (VTD) e o termo passa a integrar sua predicação como objeto direto sem preposição."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Na construção 'Cumpriu-se a promessa feita aos eleitores durante o comício', os termos 'a promessa' e 'aos eleitores' desempenham, respectivamente, as funções de:",
        "alternativas": {
            "a": "objeto direto e objeto indireto.",
            "b": "sujeito paciente da voz passiva sintética e complemento nominal do adjetivo participial 'feita'.",
            "c": "sujeito agente e adjunto adverbial de alvo.",
            "d": "objeto indireto e agente da passiva.",
            "e": "predicativo do sujeito e complemento nominal."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'cumprir' é VTD acompanhado da partícula apassivadora 'se' (voz passiva sintética); 'a promessa' é o sujeito paciente que comanda o verbo no singular.\n- **Etapa 2:** O sintagma 'aos eleitores' completa o particípio com valor adjetivo 'feita' (feita a quem?), atuando sintaticamente como complemento nominal."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Examine a frase poética: 'Chorou um pranto doloroso a pobre mãe diante do túmulo do filho.' A oração possui como objeto direto um termo que se classifica como:",
        "alternativas": {
            "a": "objeto indireto preposicionado por motivo de luto.",
            "b": "objeto direto cognato (ou interno), cujo núcleo 'pranto' partilha o campo semântico do verbo intransitivo 'chorar'.",
            "c": "predicativo do sujeito deslocado por hipérbato.",
            "d": "agente da passiva poético com elipse de preposição.",
            "e": "complemento nominal de mãe."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O verbo 'chorar' é naturalmente intransitivo. Na oração, surge acompanhado do substantivo 'pranto', que repete a raiz semântica da ação verbal.\n- **Etapa 2:** Essa articulação estilística configura um objeto direto cognato (ou interno), permitindo qualificar intensamente o ato com o adjetivo 'doloroso'."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "No período 'O juiz julgou improcedente a ação movida pelos servidores públicos', a função de 'a ação movida pelos servidores públicos' e de 'improcedente' é:",
        "alternativas": {
            "a": "sujeito paciente e predicativo do sujeito.",
            "b": "objeto direto e predicativo do objeto.",
            "c": "objeto indireto e adjunto adnominal.",
            "d": "complemento nominal e adjunto adverbial de modo.",
            "e": "sujeito oracional e predicativo do sujeito."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na ordem direta: 'O juiz [sujeito] julgou [VTD] a ação movida pelos servidores públicos [objeto direto] improcedente [predicativo do objeto]'.\n- **Etapa 2:** O termo 'a ação...' é o objeto direto que completa 'julgou', e 'improcedente' é o predicativo do objeto que expressa o julgamento decisório sobre essa ação."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Analise o fragmento: 'O general foi aclamado presidente pelas tropas revoltosas.' A classificação sintática de 'presidente' e de 'pelas tropas revoltosas' é, respectivamente:",
        "alternativas": {
            "a": "objeto direto e agente da passiva.",
            "b": "predicativo do sujeito e agente da passiva.",
            "c": "adjunto adnominal e objeto indireto.",
            "d": "complemento nominal e adjunto adverbial de causa.",
            "e": "predicativo do objeto e sujeito paciente."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração está na voz passiva analítica com sujeito paciente 'O general'. O termo 'pelas tropas revoltosas' pratica a ação sofrida pelo general, atuando como agente da passiva.\n- **Etapa 2:** O substantivo 'presidente' qualifica o sujeito paciente 'O general' após a aclamação, exercendo a função de predicativo do sujeito."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "termos-integrantes-oracao",
        "enunciado": "Considere o texto: 'A confiança da juventude no futuro do país impulsiona transformações sociais duradouras.' Os termos 'da juventude' e 'no futuro do país' classificam-se, respectivamente, como:",
        "alternativas": {
            "a": "complemento nominal e adjunto adnominal.",
            "b": "adjunto adnominal (sentido ativo: a juventude confia) e complemento nominal (sentido de alvo: o futuro recebe a confiança).",
            "c": "dois complementos nominais com regências preposicionais distintas.",
            "d": "dois adjuntos adnominais vinculados ao núcleo juventude.",
            "e": "objeto direto preposicionado e objeto indireto do substantivo."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Ambos os termos completam o substantivo abstrato 'confiança'. O sintagma 'da juventude' indica quem confia (papel temático de agente / sentido ativo), atuando como adjunto adnominal.\n- **Etapa 2:** O sintagma 'no futuro do país' é introduzido pela preposição 'em' (no) e expressa o objeto/alvo sobre o qual recai a confiança depositada (sentido passivo/alvo), configurando estritamente um complemento nominal."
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
    
    print("Distribuição de Gabarito Cap 14:", {k.upper(): v for k, v in contagem.items()})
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
    linhas.append('objeto_de_conhecimento: "Sintaxe da Oração II: Termos Integrantes da Oração (Objetos, Complemento Nominal e Agente da Passiva)"')
    linhas.append('ebook_fonte: "em-lp-c14-obj1-objetos-complemento-nominal-agente-passiva.md"')
    linhas.append('habilidades: "EM13LP08"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Sintaxe da Oração II: Termos Integrantes da Oração\n")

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
    draft_path = os.path.join(os.path.dirname(__file__), "temp_draft_lp_em_c14.md")
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Draft salvo com sucesso em: {draft_path}")

    # 6. Chamar validador_educamob.py
    destino_final = os.path.join(
        os.path.dirname(__file__),
        "content", "medio", "volume-unico", "lingua-portuguesa",
        "cap-14-sintaxe-termos-integrantes", "ebooks",
        "em-lp-c14-obj1-objetos-complemento-nominal-agente-passiva-exercicios.md"
    )
    cmd = ["python", "validador_educamob.py", draft_path, destino_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        raise RuntimeError(f"Validador falhou com exit code {res.returncode}")
    print(f"🏆 SUCESSO: Capítulo 14 100% Validado e Salvo em {destino_final}")

if __name__ == "__main__":
    validar_e_gerar()

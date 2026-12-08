# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 16: Período Composto por Coordenação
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
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o período: 'O cientista coletou as amostras minerais no campo e a equipe iniciou as análises laboratoriais.' A respeito da relação entre as duas orações, afirma-se que são coordenadas porque:",
        "alternativas": {
            "a": "apresentam independência sintática mútua, não exercendo nenhuma função de sujeito ou objeto uma da outra.",
            "b": "a segunda oração desempenha a função de predicativo do sujeito da primeira.",
            "c": "ambas dependem de uma terceira oração subordinada que foi omitida.",
            "d": "o verbo da segunda oração determina a regência transitiva da primeira.",
            "e": "são ligadas por uma conjunção subordinativa causal de efeito imediato."
        },
        "gabarito": "a",
        "resolucao": "No período composto por coordenação, as orações são sintaticamente independentes entre si, isto é, possuem estrutura interna própria e nenhuma funciona como termo sintático da outra."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Observe a sequência: 'O alarme tocou, os funcionários levantaram-se rapidamente, as portas abriram-se.' As orações que compõem esse período classificam-se como:",
        "alternativas": {
            "a": "coordenadas sindéticas aditivas.",
            "b": "coordenadas assindéticas, pois são justapostas por vírgulas sem auxílio de conjunção conectiva.",
            "c": "subordinadas substantivas subjetivas.",
            "d": "coordenadas sindéticas consecutivas.",
            "e": "subordinadas adverbiais temporais."
        },
        "gabarito": "b",
        "resolucao": "Orações coordenadas assindéticas são aquelas que se unem no período sem o emprego de conjunções coordenativas, articuladas apenas por pausas gráficas (vírgulas)."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No período 'Ele não apenas concluiu a pesquisa no prazo estipulado, mas também publicou os resultados em revista científica internacional', a segunda oração classifica-se como:",
        "alternativas": {
            "a": "coordenada sindética adversativa.",
            "b": "coordenada sindética conclusiva.",
            "c": "coordenada sindética aditiva, introduzida pela locução correlativa 'mas também'.",
            "d": "subordinada adverbial proporcional.",
            "e": "coordenada sindética alternativa."
        },
        "gabarito": "c",
        "resolucao": "Estruturas correlativas como 'não apenas... mas também' ou 'não só... como também' estabelecem acréscimo e soma enfática de fatos, caracterizando oração coordenada sindética aditiva."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'A equipe dedicou-se intensamente aos treinamentos diários, porém não alcançou a vitória no torneio', a conjunção 'porém' expressa:",
        "alternativas": {
            "a": "uma relação de causa objetiva.",
            "b": "uma relação de oposição, quebra de expectativa ou contraste com o esforço realizado.",
            "c": "uma dedução lógica decorrente do treino.",
            "d": "uma alternância entre duas possibilidades excludentes.",
            "e": "uma justificativa explicativa da derrota."
        },
        "gabarito": "b",
        "resolucao": "A conjunção 'porém' é coordenativa adversativa, introduzindo uma ideia de oposição e frustração da expectativa gerada pela oração antecedente."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere a frase: 'Ou a diretoria aprova as reformas administrativas, ou a empresa enfrentará sérios problemas financeiros.' As orações introduzidas pelo conectivo 'ou' são classificadas como:",
        "alternativas": {
            "a": "coordenadas sindéticas alternativas.",
            "b": "coordenadas sindéticas aditivas.",
            "c": "coordenadas sindéticas explicativas.",
            "d": "subordinadas condicionais.",
            "e": "subordinadas finais."
        },
        "gabarito": "a",
        "resolucao": "O conectivo 'ou... ou' estabelece uma disjunção, escolha ou alternância excludente entre duas situações, classificando as orações como coordenadas sindéticas alternativas."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No período 'O réu era primário e confessou voluntariamente o delito; deve, portanto, receber a atenuação da pena', a oração 'deve, portanto, receber...' expressa uma:",
        "alternativas": {
            "a": "conclusão dedutiva necessária a partir dos fatos anteriormente expostos.",
            "b": "oposição radical às normas do processo penal.",
            "c": "justificativa hipotética sem respaldo legal.",
            "d": "condição prévia para a existência do crime.",
            "e": "comparação de gravidade entre duas condutas."
        },
        "gabarito": "a",
        "resolucao": "O conectivo 'portanto' é coordenativo conclusivo, introduzindo o encerramento lógico ou dedução decorrente das premissas afirmadas na oração anterior."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Analise a ordem: 'Feche as janelas da biblioteca, porque a chuva forte já começou.' A oração introduzida por 'porque' classifica-se sintaticamente como:",
        "alternativas": {
            "a": "coordenada sindética conclusiva.",
            "b": "coordenada sindética explicativa.",
            "c": "subordinada adverbial causal estrita.",
            "d": "coordenada sindética adversativa.",
            "e": "coordenada assindética de modo."
        },
        "gabarito": "b",
        "resolucao": "Quando a oração antecedente traz um verbo no modo imperativo ('Feche'), a oração subsequente que justifica a ordem dada atua como coordenada sindética explicativa."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "termos-acessorios-vocativo",
        "enunciado": "Assinale a alternativa que traz uma conjunção coordenativa adversativa que possui posição estritamente fixa no início da oração (não admitindo deslocamento):",
        "alternativas": {
            "a": "Porém.",
            "b": "Contudo.",
            "c": "Mas.",
            "d": "Todavia.",
            "e": "No entanto."
        },
        "gabarito": "c",
        "resolucao": "A conjunção 'mas' tem posição sintática obrigatoriamente fixa na abertura da oração adversativa. Conectivos como 'porém', 'contudo', 'todavia' e 'no entanto' podem transitar livremente no interior da oração."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Na oração 'O jovem estudou com afco durante meses, e não obteve a pontuação desejada', a conjunção 'e' adquire valor semântico de:",
        "alternativas": {
            "a": "soma puramente aditiva.",
            "b": "finalidade de estudo.",
            "c": "oposição (valor adversativo equivalente a 'mas').",
            "d": "alternância de notas.",
            "e": "conclusão matemática."
        },
        "gabarito": "c",
        "resolucao": "Em virtude da quebra de expectativa entre o estudo intenso e a não aprovação, a conjunção 'e' assume valor semântico de oposição (adversativo), equivalendo a 'mas' ou 'contudo'."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'O projeto apresentou falhas estruturais graves; não pôde, pois, obter o financiamento bancário', a conjunção 'pois' foi posicionada após o verbo. Nesse contexto, ela atua com sentido:",
        "alternativas": {
            "a": "explicativo, equivalente a 'porque'.",
            "b": "conclusivo, equivalente a 'portanto'.",
            "c": "adversativo, equivalente a 'porém'.",
            "d": "aditivo, equivalente a 'além disso'.",
            "e": "concessivo, equivalente a 'embora'."
        },
        "gabarito": "b",
        "resolucao": "Quando a conjunção 'pois' surge posposta ao verbo da oração sindética e isolada entre vírgulas, ela tem valor puramente conclusivo, equivalendo a 'portanto' ou 'por conseguinte'."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "A respeito do emprego da vírgula antes da conjunção aditiva 'e', a norma padrão da língua portuguesa determina que:",
        "alternativas": {
            "a": "a vírgula é estritamente proibida em qualquer situação em que a conjunção 'e' apareça.",
            "b": "a vírgula é recomendada quando as orações coordenadas ligadas pelo 'e' possuem sujeitos gramaticais diferentes.",
            "c": "a vírgula é obrigatória mesmo quando as orações possuem exatamente o mesmo sujeito.",
            "d": "a vírgula deve ser substituída obrigatoriamente por ponto e vírgula.",
            "e": "a conjunção 'e' só aceita vírgula quando antecedida de advérbio de modo."
        },
        "gabarito": "b",
        "resolucao": "Quando as orações coordenadas aditivas unidas pelo conectivo 'e' possuem sujeitos gramaticais diferentes ('O professor falou, e os alunos ouviram'), o uso da vírgula é recomendado para evitar ambiguidades."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Qual dos seguintes períodos apresenta uma oração coordenada assindética seguida de uma coordenada sindética conclusiva?",
        "alternativas": {
            "a": "'O trânsito estava paralisado; cheguei, por isso, atrasado ao compromisso.'",
            "b": "'Cheguei cedo e organizei todos os arquivos da recepção.'",
            "c": "'Embora chovesse torrencialmente, todos compareceram ao evento.'",
            "d": "'Ou você assume suas responsabilidades, ou deixará a equipe.'",
            "e": "'Não viajei no feriado porque precisava concluir o artigo acadêmico.'"
        },
        "gabarito": "a",
        "resolucao": "Em A, a primeira oração ('O trânsito estava paralisado') é coordenada assindética, e a segunda ('cheguei, por isso, atrasado...') é coordenada sindética conclusiva com a locução 'por isso'."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No aforismo 'Vim, vi, venci', célebre máxima de Júlio César, o recurso sintático dominante na estruturação do período é:",
        "alternativas": {
            "a": "a coordenação assindética, que confere velocidade e concisão vigorosa ao relato das conquistas.",
            "b": "a subordinação consecutiva de ações militares.",
            "c": "o polissíndeto aditivo de verbos intransitivos.",
            "d": "a coordenação sindética alternativa excludente.",
            "e": "a presença de orações subordinadas substantivas reduzidas."
        },
        "gabarito": "a",
        "resolucao": "O período é formado por três orações coordenadas assindéticas justapostas, cuja ausência de conectivos imprime dinamismo relâmpago e expressividade marcial à frase."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'Não grite no corredor, que as crianças estão dormindo no quarto ao lado', o conectivo 'que' introduz uma oração:",
        "alternativas": {
            "a": "subordinada substantiva completiva nominal.",
            "b": "coordenada sindética explicativa, justificando a ordem dada na primeira oração.",
            "c": "subordinada adjetiva restritiva de corredor.",
            "d": "coordenada sindética adversativa de contraste.",
            "e": "subordinada adverbial comparativa de intensidade."
        },
        "gabarito": "b",
        "resolucao": "O conectivo 'que' atua como conjunção coordenativa explicativa (equivale a 'pois' ou 'porque'), justificando a recomendação imperativa anterior ('Não grite')."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Assinale a alternativa que traz um vício de linguagem comum na fala coloquial, caracterizado pela duplicação redundante de conectivos adversativos:",
        "alternativas": {
            "a": "'O plano era ambicioso, mas faltaram recursos financeiros para o investimento.'",
            "b": "'O plano era ambicioso, mas porém faltaram recursos financeiros para o investimento.'",
            "c": "'O plano era ambicioso; contudo, faltaram recursos financeiros para o investimento.'",
            "d": "'O plano era ambicioso; os recursos, todavia, foram insuficientes.'",
            "e": "'O plano era ambicioso, no entanto faltou articulação política.'"
        },
        "gabarito": "b",
        "resolucao": "A expressão 'mas porém' constitui pleonasmo vicioso redundante por juntar duas conjunções adversativas de mesmo valor semântico no mesmo período."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No período 'O motorista não respeitou a sinalização de parada e colidiu com o poste de iluminação', a conjunção 'e' estabelece entre as orações uma relação discursiva de:",
        "alternativas": {
            "a": "oposição contraditória.",
            "b": "adição temporal que expressa também causa e consequência sucessiva.",
            "c": "alternância de comportamentos.",
            "d": "explicação moral do trânsito.",
            "e": "concessão imprevista da via pública."
        },
        "gabarito": "b",
        "resolucao": "Além da soma de ações no tempo (adição), o conectivo 'e' veicula uma clara relação de causa (desrespeito ao sinal) e efeito/consequência (a colisão resultante)."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'Ora o mercado financeiro apresentava euforia, ora recuava em pânico generalizado', o par conjuntivo 'ora... ora' introduz orações coordenadas sindéticas:",
        "alternativas": {
            "a": "aditivas.",
            "b": "adversativas.",
            "c": "alternativas.",
            "d": "conclusivas.",
            "e": "explicativas."
        },
        "gabarito": "c",
        "resolucao": "A locução correlativa 'ora... ora' marca a alternância periódica ou oscilação de estados sucessivos, configurando orações coordenadas sindéticas alternativas."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere a frase: 'Ele não compareceu à reunião ministerial, porquanto estava em missão diplomática no exterior.' O conectivo 'porquanto' atua com valor semântico de:",
        "alternativas": {
            "a": "conclusão, equivalente a 'portanto'.",
            "b": "explicação ou causa, equivalente a 'porque' ou 'já que'.",
            "c": "concessão, equivalente a 'conquanto'.",
            "d": "adversidade, equivalente a 'todavia'.",
            "e": "proporção, equivalente a 'à medida que'."
        },
        "gabarito": "b",
        "resolucao": "O conectivo clássico 'porquanto' tem valor explicativo/causal (equivale a 'porque', 'visto que'), não devendo ser confundido com a conjunção concessiva 'conquanto' (embora)."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Na oração 'A candidata atendeu a todos os pré-requisitos do edital, por conseguinte foi homologada pelo comitê examinador', a locução 'por conseguinte' classifica a oração como:",
        "alternativas": {
            "a": "coordenada sindética conclusiva.",
            "b": "coordenada sindética adversativa.",
            "c": "coordenada sindética aditiva.",
            "d": "subordinada adverbial consecutiva.",
            "e": "coordenada assindética de modo."
        },
        "gabarito": "a",
        "resolucao": "'Por conseguinte' é uma locução conjuntiva coordenativa conclusiva típica do registro formal culto, equivalente a 'portanto', 'logo' e 'assim sendo'."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Observe o fragmento: 'O jovem não aceitou a proposta de emprego, nem justificou sua recusa à gerência.' A oração introduzida por 'nem' é classificada como:",
        "alternativas": {
            "a": "coordenada sindética aditiva, introduzindo uma adição negativa ('e não').",
            "b": "coordenada sindética alternativa excludente.",
            "c": "coordenada sindética explicativa de recusa.",
            "d": "subordinada adverbial negativa de condição.",
            "e": "coordenada sindética adversativa de oposição."
        },
        "gabarito": "a",
        "resolucao": "A conjunção 'nem' equivale a 'e não', somando uma nova ação negativa ao enunciado anterior, caracterizando oração coordenada sindética aditiva."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Analise a diferença funcional entre as conjunções explicativas e causais nos períodos a seguir:\nI. 'Leve o agasalho grosso, porque a temperatura cairá bastante durante a noite.'\nII. 'As aulas foram suspensas porque a tempestade destelhou a escola.'\nSobre a classificação da segunda oração em I e II, afirma-se com rigor que:",
        "alternativas": {
            "a": "ambas são orações subordinadas adverbiais causais por expressarem fenômenos climáticos.",
            "b": "em I, temos uma oração coordenada sindética explicativa (justifica uma ordem anterior dada no imperativo); em II, temos uma oração subordinada adverbial causal (expressa a causa física real da suspensão das aulas).",
            "c": "em I, temos uma oração conclusiva; em II, uma oração adversativa.",
            "d": "ambas são orações coordenadas assindéticas com conjunções pleonásticas.",
            "e": "em II, a oração é coordenada explicativa porque admite substituição por portanto."
        },
        "gabarito": "b",
        "resolucao": "Em I, a oração justifica o comando imperativo prévio ('Leve'), atuando como coordenada sindética explicativa. Em II, a tempestade é a causa material que motivou o efeito (suspensão das aulas), atuando como subordinada adverbial causal."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em redações do ENEM, o uso de operadores argumentativos adversativos deslocados agrega sofisticação à coesão textual. Examine o parágrafo:\n'O investimento governamental na modernização da frota pública é elogiável. Essa iniciativa, contudo, mostra-se insuficiente sem a melhoria da malha viária.'\nA respeito do conectivo 'contudo' no interior da segunda oração, conclui-se que:",
        "alternativas": {
            "a": "sua colocação intercalada entre vírgulas demonstra domínio da mobilidade sintática dos conectivos adversativos, enriquecendo o ritmo frasal.",
            "b": "trata-se de um desvio gramatical, pois conjunções adversativas devem sempre abrir o período.",
            "c": "o conectivo perdeu o sentido de oposição ao ser deslocado do início da frase.",
            "d": "a oração transformou-se em uma subordinada concessiva.",
            "e": "o deslocamento do conectivo obriga o verbo a ficar no pretérito imperfeito."
        },
        "gabarito": "a",
        "resolucao": "Ao contrário de 'mas' (que é fixo no início), conectivos como 'contudo', 'porém' e 'todavia' gozam de mobilidade sintática. Deslocá-los para o meio do período entre vírgulas é recurso formal legítimo que confere elegância ao texto."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o período: 'A economia apresentou sinais de recuperação no último trimestre, e a taxa de desemprego caiu para o menor patamar dos últimos anos.' Sobre o emprego da vírgula antes da conjunção 'e', é correto afirmar:",
        "alternativas": {
            "a": "constitui erro de pontuação, pois a conjunção aditiva jamais admite vírgula.",
            "b": "é plenamente recomendável pela norma culta, pois a primeira oração tem como sujeito 'A economia' e a segunda oração tem como sujeito 'a taxa de desemprego'.",
            "c": "a vírgula foi empregada porque a segunda oração expressa adversidade absoluta.",
            "d": "trata-se de um polissíndeto arcaico facultativo.",
            "e": "a vírgula indica a ocorrência de uma oração subordinada adjetiva explicativa."
        },
        "gabarito": "b",
        "resolucao": "Quando duas orações coordenadas aditivas possuem sujeitos gramaticais diferentes ('A economia' e 'a taxa de desemprego'), o emprego da vírgula antes de 'e' é recomendado pela norma padrão para organizar a leitura dos enunciados."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No ensaio argumentativo, o autor afirma: 'Os cidadãos pagam tributos elevados; têm direito, pois, a serviços públicos de qualidade superior.' A substituição do conectivo 'pois' por outro operador sem alterar o sentido básico da oração resultaria em:",
        "alternativas": {
            "a": "'têm direito, porque, a serviços públicos de qualidade superior.'",
            "b": "'têm direito, portanto, a serviços públicos de qualidade superior.'",
            "c": "'têm direito, conquanto, a serviços públicos de qualidade superior.'",
            "d": "'têm direito, no entanto, a serviços públicos de qualidade superior.'",
            "e": "'têm direito, visto que, a serviços públicos de qualidade superior.'"
        },
        "gabarito": "b",
        "resolucao": "O termo 'pois' posposto ao verbo tem valor estritamente conclusivo. Portanto, pode ser perfeitamente substituído pelo operador conclusivo canônico 'portanto' (ou 'por conseguinte')."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'O projeto pedagógico não só ampliou a oferta de oficinas artísticas, como também fomentou o interesse pela pesquisa científica', as duas orações estabelecem uma relação semântica de:",
        "alternativas": {
            "a": "oposição argumentativa moderada.",
            "b": "adição enfática com paralelismo sintático e correlação de fatores positivos.",
            "c": "alternância entre arte e ciência.",
            "d": "conclusão lógica de causa e efeito.",
            "e": "comparação de superioridade qualitativa."
        },
        "gabarito": "b",
        "resolucao": "A correlação 'não só... como também' opera uma adição cumulativa enfática, valorizando ambos os eventos enunciados e mantendo o paralelismo da argumentação."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Na teoria da argumentação de Ducrot, a conjunção adversativa 'mas' introduz um argumento que anula a orientação discursiva do segmento anterior. Observe:\n'O candidato possui excelente formação acadêmica, mas demonstrou pouca empatia com a equipe.'\nA orientação argumentativa final desse período direciona-se para:",
        "alternativas": {
            "a": "uma avaliação favorável da contratação em razão dos títulos acadêmicos.",
            "b": "uma avaliação desfavorável do candidato, pois a oração adversativa introduz o argumento de maior peso decisório na argumentação.",
            "c": "uma neutralidade absoluta entre os dois aspectos mencionados.",
            "d": "uma explicação de causa e consequência da formação universitária.",
            "e": "uma conclusão matemática sobre o currículo."
        },
        "gabarito": "b",
        "resolucao": "A oração iniciada pela conjunção adversativa introduz o argumento mais forte, que vence a premissa favorável anterior e conduz a conclusão do período para um sentido desfavorável ao candidato."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Analise o fragmento literário: 'Trabalhava de sol a sol, economizava cada centavo, sonhava com um futuro próspero.' A pontuação por vírgulas sem conectivos constrói como efeito estilístico:",
        "alternativas": {
            "a": "a sensação de estagnação e monotonia do tempo.",
            "b": "o ritmo contínuo, árduo e encadeado da rotina incansável do trabalhador.",
            "c": "a quebra da coesão textual por ausência de pronomes relativos.",
            "d": "uma estrutura de anacoluto vicioso.",
            "e": "um dilema moral sem resolução."
        },
        "gabarito": "b",
        "resolucao": "O encadeamento assindético de ações dinâmicas justapostas confere agilidade ao relato, simbolizando a persistência ininterrupta do esforço diário da personagem."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No texto 'Venha imediatamente para a reunião extraordinária, que o assunto tratado é de interesse de todos', a conjunção 'que' equivale funcionalmente a:",
        "alternativas": {
            "a": "'para que' (finalidade).",
            "b": "'porque' ou 'pois' (explicação).",
            "c": "'embora' (concessão).",
            "d": "'conforme' (conformidade).",
            "e": "'à medida que' (proporção)."
        },
        "gabarito": "b",
        "resolucao": "O 'que' explicativo atua como justificativa da ordem emitida no imperativo ('Venha'), equivalendo exatamente a 'porque' ou 'pois'."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'O advogado reuniu provas documentais irrefutáveis; obteve, por conseguinte, a anulação da sentença condenatória', a locução 'por conseguinte' pode ser substituída sem alteração de sentido por:",
        "alternativas": {
            "a": "'contudo'.",
            "b": "'portanto'.",
            "c": "'porquanto'.",
            "d": "'todavia'.",
            "e": "'conquanto'."
        },
        "gabarito": "b",
        "resolucao": "'Por conseguinte' e 'portanto' são locuções/conjunções coordenativas conclusivas sinônimas na língua culta, expressando a dedução ou resultado natural de um fato prévio."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o período: 'A equipe não só venceu o campeonato estadual, bem como quebrou o recorde histórico de gols da competição.' A locução 'bem como' exerce papel de:",
        "alternativas": {
            "a": "conjunção aditiva correlativa.",
            "b": "conjunção comparativa de igualdade.",
            "c": "conjunção explicativa de causa.",
            "d": "conjunção adversativa de quebra de expectativa.",
            "e": "conjunção condicional de resultado."
        },
        "gabarito": "a",
        "resolucao": "Em correlação com 'não só', a locução 'bem como' atua como conjunção aditiva que soma um segundo fato grandioso à primeira realização."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Analise a pontuação no período: 'O paciente recusou os medicamentos prescritos; seu quadro de saúde, no entanto, permaneceu estável.' As duas vírgulas que isolam 'no entanto' justificam-se porque:",
        "alternativas": {
            "a": "isolam uma oração subordinada adjetiva explicativa.",
            "b": "delimitam uma locução conjuntiva adversativa deslocada no interior da oração.",
            "c": "marcam a presença de um vocativo no meio da frase.",
            "d": "separam o sujeito composto do seu predicado verbal.",
            "e": "indicam a ocorrência de uma silepse de número."
        },
        "gabarito": "b",
        "resolucao": "A locução conjuntiva adversativa 'no entanto' está deslocada para o meio da oração (entre o sujeito e o predicado), devendo vir obrigatoriamente isolada por vírgulas."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'Quer você concorde com a decisão, quer você discorde dos rumos tomados, as novas normas entrarão em vigor', o par 'quer... quer' estabelece uma coordenação:",
        "alternativas": {
            "a": "alternativa de disjunção.",
            "b": "aditiva de soma cumulativa.",
            "c": "conclusiva com valor de portanto.",
            "d": "adversativa de choque frontal.",
            "e": "explicativa de ordens institucionais."
        },
        "gabarito": "a",
        "resolucao": "O par correlativo 'quer... quer' (assim como 'ora... ora', 'seja... seja') introduz orações coordenadas sindéticas alternativas que contemplam hipóteses divergentes."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No fragmento 'A água do reservatório acabou, e o racionamento foi decretado em todo o município', a oração introduzida por 'e' articula valor simultâneo de:",
        "alternativas": {
            "a": "adição e consequência do fato anterior.",
            "b": "oposição radical ao desfecho esperado.",
            "c": "condição prévia para o enchimento do lago.",
            "d": "concessão circunstancial das autoridades.",
            "e": "finalidade de consumo comunitário."
        },
        "gabarito": "a",
        "resolucao": "A conjunção 'e' une duas proposições aditivamente, mas no plano lógico a segunda oração representa a consequência necessária do esgotamento da água."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Assinale a opção em que a pontuação do período coordenado com a conjunção 'pois' atende com rigor à norma culta com valor conclusivo:",
        "alternativas": {
            "a": "'O réu confessou tudo, pois deve ser condenado.'",
            "b": "'O réu confessou tudo; deve, pois, ser condenado segundo a lei.'",
            "c": "'O réu confessou tudo, pois, deve ser condenado.'",
            "d": "'O réu confessou tudo; pois deve, ser condenado.'",
            "e": "'Pois o réu confessou tudo; deve ser condenado.'"
        },
        "gabarito": "b",
        "resolucao": "Com valor conclusivo ('portanto'), a conjunção 'pois' deve vir obrigatoriamente após o verbo da oração sindética e isolada por vírgulas: '; deve, pois, ser condenado'."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'Não despreze as pequenas vitórias, porque delas depende a construção de grandes conquistas', a oração sindética classifica-se como:",
        "alternativas": {
            "a": "explicativa.",
            "b": "adversa.",
            "c": "alternativa.",
            "d": "conclusiva.",
            "e": "aditiva."
        },
        "gabarito": "a",
        "resolucao": "A oração introduzida por 'porque' justifica o conselho ou ordem emitida no imperativo negativo ('Não despreze'), atuando como coordenada sindética explicativa."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No texto 'A noite caía silenciosa sobre a serra, as luzes da cidade acendiam-se ao longe, os viajantes apressavam o passo', o período é constituído exclusivamente por:",
        "alternativas": {
            "a": "orações subordinadas adjetivas explicativas.",
            "b": "orações coordenadas assindéticas justapostas por vírgulas.",
            "c": "orações coordenadas sindéticas alternativas.",
            "d": "orações subordinadas substantivas subjetivas.",
            "e": "um período simples com sujeitos coordenados."
        },
        "gabarito": "b",
        "resolucao": "O período é formado por três orações gramaticalmente completas e independentes, articuladas sem nenhuma conjunção conectiva, ou seja, coordenadas assindéticas."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o enunciado: 'Ele era um profissional extremamente qualificado, contudo não conseguiu a vaga de gerência.' A conjunção 'contudo' pode ser substituída sem qualquer alteração sintático-semântica por:",
        "alternativas": {
            "a": "'todavia'.",
            "b": "'portanto'.",
            "c": "'porquanto'.",
            "d": "'conquanto'.",
            "e": "'por isso'."
        },
        "gabarito": "a",
        "resolucao": "'Contudo' e 'todavia' são conjunções coordenativas adversativas equivalentes que denotam oposição e ressalva em relação à oração anterior."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'Ou bem a sociedade civil se mobiliza contra os abusos, ou continuará refém de medidas autoritárias', a relação lógica expressa pela coordenação é de:",
        "alternativas": {
            "a": "disjunção exclusiva / exclusão mútua.",
            "b": "soma gradativa de danos.",
            "c": "causa puramente natural.",
            "d": "conclusão dedutiva formal.",
            "e": "justificativa de ato pretérito."
        },
        "gabarito": "a",
        "resolucao": "A estrutura 'ou bem... ou' coloca duas opções que se excluem mutuamente, operando como disjunção exclusiva (a escolha de uma afasta a outra)."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No excerto 'O cientista apresentou dados estatísticos detalhados; convenceu, assim, a banca examinadora da viabilidade do projeto', o conectivo 'assim' cumpre função de:",
        "alternativas": {
            "a": "conjunção coordenativa conclusiva.",
            "b": "advérbio de modo descritivo.",
            "c": "conjunção subordinativa comparativa.",
            "d": "operador aditivo de acréscimo.",
            "e": "pronome demonstrativo anafórico."
        },
        "gabarito": "a",
        "resolucao": "O vocábulo 'assim', deslocado no interior da segunda oração e equivalendo a 'portanto' ou 'por conseguinte', atua como conjunção coordenativa conclusiva."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Assinale a alternativa que traz um período composto por coordenação contendo uma oração assindética e uma oração sindética aditiva negativa:",
        "alternativas": {
            "a": "'O homem não falou nada e saiu da sala imediatamente.'",
            "b": "'O homem permaneceu calado, nem olhou para os presentes na sala.'",
            "c": "'O homem não falou nada, mas todos entenderam seu silêncio.'",
            "d": "'Ou o homem fala a verdade, ou será considerado cúmplice.'",
            "e": "'O homem falou pouco, logo não pudemos esclarecer o fato.'"
        },
        "gabarito": "b",
        "resolucao": "Em B, 'O homem permaneceu calado' é coordenada assindética, e 'nem olhou para os presentes' é coordenada sindética aditiva negativa introduzida por 'nem' (e não)."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - Resolução em Duas Etapas
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'São Bernardo' (1934), de Graciliano Ramos, o narrador Paulo Honório declara: 'Tentei reconstruir o passado, não consegui, perdi-me nas contas.' A escolha da coordenação assindética com períodos secos e desprovidos de conjunções subordinares reflete estilisticamente:",
        "alternativas": {
            "a": "o refinamento lírico e romântico das personagens das oligarquias rurais alagoanas.",
            "b": "a mente pragmática, fragmentada e embrutecida do fazendeiro, incapaz de articular afetos complexos e dilacerado pela culpa pelo suicídio de Madalena.",
            "c": "um desvio gramatical involuntário cometido pelo autor na redação de seu romance modernista.",
            "d": "a tentativa de reproduzir os decassílabos heroicos da epopeia camoniana.",
            "e": "a negação da finitude biológica através de operadores lógicos de causa e efeito."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O período estrutura-se em três orações coordenadas assindéticas curtas e justapostas por vírgulas ('Tentei...', 'não consegui', 'perdi-me...'), suprimindo conectivos explicativos ou subordinativos.\n- **Etapa 2:** Sob a perspectiva estilística de Graciliano Ramos, essa contenção sintática drástica materializa a psique de Paulo Honório: um homem que coisifica as relações humanas pelo cálculo capitalista e que, diante da tragédia conjugal, depara-se com a esterilidade emocional expressa na própria sintaxe cortante do romance."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o fragmento de um artigo de opinião: 'O plenário da corte superior julgou procedente a arguição de descumprimento de preceito fundamental, e o governo federal acatou imediatamente a determinação judicial.' A respeito do uso da vírgula antes da conjunção aditiva 'e', a justificativa gramatical exata é:",
        "alternativas": {
            "a": "a vírgula é facultativa em razão do número reduzido de sílabas das orações.",
            "b": "a vírgula é plenamente legítima e recomendada, pois as orações coordenadas ligadas pelo conectivo 'e' possuem sujeitos gramaticais distintos ('O plenário da corte superior' e 'o governo federal').",
            "c": "a vírgula é proibida pela gramática normativa quando o 'e' une orações afirmativas.",
            "d": "a vírgula foi inserida para marcar um erro de concordância do verbo acatar.",
            "e": "o conectivo 'e' adquiriu valor semântico de concessão, exigindo vírgula dupla."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A primeira oração tem como sujeito simples 'O plenário da corte superior'; a segunda oração coordenada sindética aditiva tem como sujeito simples 'o governo federal'.\n- **Etapa 2:** Nos cânones da sintaxe padrão (Bechara, Cunha & Cintra), quando orações aditivas possuem sujeitos diferentes, a vírgula antes do 'e' é um recurso recomendado para evitar que o leitor tome o segundo sujeito como complemento do verbo antecedente, assegurando clareza e ritmo à prosa formal."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Na teoria da argumentação desenvolvida por Oswald Ducrot, operadores coordenativos atuam como marcadores da escala argumentativa. Considere os enunciados:\n1. 'O projeto é inovador, mas os custos de implantação são proibitivos.'\n2. 'Os custos de implantação são proibitivos, mas o projeto é inovador.'\nA comparação discursiva entre 1 e 2 confirma que:",
        "alternativas": {
            "a": "ambos os enunciados produzem exatamente o mesmo efeito persuasivo e direcionam para a aprovação do projeto.",
            "b": "em 1, o peso argumentativo recai sobre os custos proibitivos (conclusão desfavorável ao projeto); em 2, o peso argumentativo recai sobre a inovação (conclusão favorável à aprovação do projeto).",
            "c": "em 2, a conjunção 'mas' opera como conector de tempo que anula a inovação.",
            "d": "ambos os enunciados são gramaticalmente incorretos por inverterem os predicados.",
            "e": "a colocação do 'mas' não altera o foco atencional do leitor."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A conjunção adversativa 'mas' introduz o argumento decisório de maior força persuasiva na escala argumentativa do enunciado.\n- **Etapa 2:** Em 1, ao colocar os custos proibitivos após o 'mas', o enunciador orienta a conclusão para o veto ou rejeição da proposta; em 2, ao colocar a inovação após o 'mas', o argumento favorável sobrepõe-se aos custos, orientando para a defesa da execução do projeto."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Analise a estrutura do período: 'A ciência desenvolveu vacinas altamente eficazes em tempo recorde; o negacionismo, contudo, impediu a imunização homogênea da população.' A presença do conectivo 'contudo' intercalado comprova:",
        "alternativas": {
            "a": "uma oração coordenada sindética conclusiva que resume a pesquisa epidemiológica.",
            "b": "uma oração coordenada sindética adversativa com conectivo deslocado entre vírgulas, recurso que valoriza o sujeito temático ('o negacionismo') antes de explicitar a oposição aos avanços da ciência.",
            "c": "um vício de pontuação por separar o sujeito do predicado com termo inútil.",
            "d": "uma oração subordinada adverbial concessiva truncada por ponto e vírgula.",
            "e": "uma relação de causa e efeito puramente matemática."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A segunda oração expressa oposição e quebra da expectativa favorável gerada pelo avanço científico na primeira oração, atuando como coordenada sindética adversativa.\n- **Etapa 2:** O deslocamento do operador adversativo 'contudo' para a posição pós-sujeito opera a topicalização do sintagma 'o negacionismo', destacando o obstáculo ideológico antes de enunciar a quebra do processo de imunização."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'Os investimentos em energias renováveis cresceram exponencialmente no país; consolidou-se, por conseguinte, uma matriz energética limpa e diversificada', a substituição de 'por conseguinte' pelo conectivo 'pois' exige como adaptação de pontuação:",
        "alternativas": {
            "a": "a colocação de 'pois' no início da oração sem nenhuma vírgula.",
            "b": "a manutenção de 'pois' posposto ao verbo 'consolidou-se' e isolado entre vírgulas ('; consolidou-se, pois, uma matriz...'), garantindo seu valor conclusivo.",
            "c": "a transformação da oração em subordinada causal antecedida de dois-pontos.",
            "d": "a flexão do verbo no modo subjuntivo por se tratar de conjectura futura.",
            "e": "a supressão definitiva do ponto e vírgula que separa os enunciados."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** 'Por conseguinte' atua como operador conclusivo ('portanto'). Ao substituí-lo pela conjunção 'pois', esta deve herdar estritamente a carga conclusiva do período.\n- **Etapa 2:** Na gramática padrão, a conjunção 'pois' só é conclusiva quando se posiciona após o verbo da oração sindética e envolta por vírgulas ('; consolidou-se, pois, uma matriz energética...'). Se fosse colocada antes do verbo, adquiriria valor puramente explicativo."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No soneto de Luís de Camões, lê-se: 'Mudam-se os tempos, mudam-se as vontades, / Muda-se o ser, muda-se a confiança; / Todo o mundo é composto de mudança, / Tomando sempre novas qualidades.' A coordenação assindética dominante nos dois primeiros quartetos cumpre o papel de:",
        "alternativas": {
            "a": "apresentar um encadeamento subordinado de causas secundárias da decadência moral lusitana.",
            "b": "mimetizar no plano da sintaxe o fluxo contínuo, vertiginoso e ininterrupto da mutabilidade cósmica e humana, sem freios conjuncionais que retardem o movimento.",
            "c": "gerar anacolutos intencionais que quebrem as regras clássicas de versificação renascentista.",
            "d": "promover uma silepse de pessoa com os leitores da corte de Lisboa.",
            "e": "estabelecer uma relação alternativa de escolhas morais excludentes."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Os dois versos iniciais articulam quatro orações coordenadas assindéticas consecutivas separadas apenas por vírgulas, repetindo a raiz do verbo 'mudar'.\n- **Etapa 2:** A supressão voluntária de conjunções (assíndeto) faz com que as ações se sucedam em velocidade contínua, recriando formalmente a própria dinâmica implacável e inestancável da passagem do tempo que arrasta a existência humana."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o seguinte período: 'O candidato prometeu rigor fiscal na gestão das contas públicas, e gastou quantias exorbitantes na contratação de aliados políticos.' O emprego da conjunção 'e' nesse contexto revela que:",
        "alternativas": {
            "a": "o conectivo expressa adição pura e linear de promessas de campanha.",
            "b": "a conjunção 'e' foi empregada com valor adversativo de forte quebra de expectativa ética, equivalendo a 'mas' ou 'contudo', e exigindo o isolamento prévio por vírgula.",
            "c": "trata-se de erro de regência verbal do verbo prometer.",
            "d": "a oração sindética atua como complemento nominal de aliados políticos.",
            "e": "o período é subordinado adjetivo restritivo."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A primeira oração afirma a promessa de austeridade e economia; a segunda relata o gasto vultoso em benefício de aliados, gerando evidente contradição prática.\n- **Etapa 2:** Esse contraste semântico flagrante atribui à conjunção aditiva 'e' uma função adversativa (equivale a 'mas gastou...'), fenômeno polissêmico comum em que a vírgula antes do 'e' é mandatória para sinalizar a oposição ao leitor."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em um texto acadêmico de sociologia, lê-se: 'A urbanização desordenada não apenas aprofundou a segregação socioespacial nas metrópoles brasileiras, mas também inviabilizou o acesso universal ao saneamento básico.' A respeito da coesão sequencial e do paralelismo sintático do período, afirma-se:",
        "alternativas": {
            "a": "a locução 'não apenas... mas também' opera como um par correlativo coordenativo aditivo que une duas premissas estruturalmente paralelas no mesmo campo semântico de crítica social.",
            "b": "a expressão 'mas também' é uma conjunção adversativa pura que anula a relevância da segregação socioespacial.",
            "c": "o período apresenta falha de coesão por misturar subordinação causal com adição.",
            "d": "o verbo inviabilizar deveria ter sido flexionado no modo imperativo.",
            "e": "as duas orações são assindéticas subordinadas entre si."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O par correlativo 'não apenas... mas também' estabelece uma coordenação sindética aditiva enfática que soma duas consequências gravíssimas da urbanização descontrolada.\n- **Etapa 2:** A estrutura mantém o rigoroso paralelismo sintático (verbo transitivo direto + objeto direto em ambas as orações), demonstrando refinamento coesivo essencial para notas máximas na Competência IV do ENEM."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o período: 'Não desanime perante as reprovações iniciais nos concursos públicos, que a perseverança no método de estudo costuma recompensar os disciplinados.' A função sintática da oração introduzida por 'que' e a explicação para sua classificação são:",
        "alternativas": {
            "a": "oração subordinada substantiva apositiva que define as reprovações.",
            "b": "oração coordenada sindética explicativa, pois introduz uma justificativa ou fundamento de ânimo após uma oração imperativa ('Não desanime').",
            "c": "oração subordinada adjetiva restritiva de concursos públicos.",
            "d": "oração coordenada sindética conclusiva equivalente a logo.",
            "e": "oração subordinada adverbial comparativa de perseverança."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração inicial traz o verbo flexionado no imperativo negativo ('Não desanime'), formulando uma exortação moral ao interlocutor.\n- **Etapa 2:** O conectivo 'que' introduz a justificativa ou argumento racional que sustenta o conselho anterior, atuando como conjunção coordenativa explicativa equivalente a 'porque' ou 'pois'."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Analise a construção: 'O tribunal declarou o réu culpado das acusações formuladas; impôs-lhe, todavia, pena restritiva de direitos em vez de reclusão fechada.' A respeito da articulação oracional, conclui-se que:",
        "alternativas": {
            "a": "as orações são subordinadas substantivas objetivas diretas.",
            "b": "a segunda oração é coordenada sindética adversativa, introduzida pelo conectivo móvel 'todavia' posposto ao verbo para ressaltar a moderação da sanção penal em contraste com a culpabilidade.",
            "c": "o termo 'todavia' exerce função de advérbio de intensidade de culpabilidade.",
            "d": "houve quebra de sintaxe formal decorrente do ponto e vírgula inicial.",
            "e": "o pronome 'lhe' atua como sujeito paciente da pena restritiva."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A primeira oração afirma a culpa integral do acusado; a segunda contrapõe a essa declaração a concessão de uma pena alternativa mais branda (contraste adversativo).\n- **Etapa 2:** O conectivo 'todavia' situa-se deslocado entre vírgulas após o verbo e o pronome ('impôs-lhe, todavia,'), conferindo sobriedade formal ao enunciado jurídico e demonstrando o domínio da mobilidade dos operadores de oposição."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Examine a relação lógica no seguinte período: 'O paciente sofreu traumatismo craniano grave no acidente automobilístico, e os médicos decidiram operá-lo com urgência.' A respeito do papel semântico do conectivo 'e', afirma-se com exatidão que:",
        "alternativas": {
            "a": "apenas soma dois fatos desconexos no tempo sem implicação mútua.",
            "b": "assume valor simultâneo de adição e consequência lógica (valor consecutivo), uma vez que a cirurgia de urgência é o efeito direto decorrente do trauma grave sofrido.",
            "c": "atua como conectivo alternativo de emergência hospitalar.",
            "d": "expressa concessão atípica com desfecho cirúrgico.",
            "e": "funciona como pronome aditivo relativo."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração inicial expõe a lesão crítica do paciente (causa); a segunda oração relata a deliberação médica imediata (efeito/consequência).\n- **Etapa 2:** A conjunção 'e' desempenha nesse caso função polissêmica consecutiva: embora gramaticalmente aditiva, seu sentido no texto equivale a 'e por isso' ou 'consequentemente', unindo soma factual e nexo de causalidade."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o texto: 'O magistrado indeferiu o pedido de liminar impetrado pela defesa; considerou, com efeito, que os requisitos legais não estavam preenchidos.' A locução 'com efeito' opera sintaticamente como:",
        "alternativas": {
            "a": "conector coordenativo conclusivo/confirmativo que atesta a procedência da decisão anterior.",
            "b": "conjunção subordinativa concessiva de valor reduzido.",
            "c": "locução adverbial de lugar institucional.",
            "d": "aposto explicativo do magistrado.",
            "e": "objeto direto oracional de indeferir."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução 'com efeito' é empregada na língua culta formal para ratificar, confirmar ou extrair a consequência direta de uma premissa estabelecida.\n- **Etapa 2:** No período, atua como operador conclusivo-afirmativo que valida a decisão de indeferimento a partir da ausência comprovada dos requisitos legais."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'Ou o estado investe maciçamente em pesquisa básica, ou permanecerá eternamente dependente da tecnologia importada das potências estrangeiras', a relação lógica entre as orações coordenadas sindéticas alternativas expressa:",
        "alternativas": {
            "a": "uma alternância serena de dois caminhos igualmente benéficos para a nação.",
            "b": "um dilema ou disjunção excludente imperativa, em que a não realização da primeira hipótese implicará necessariamente a concretização da consequência desastrosa enunciada na segunda.",
            "c": "uma concessão de dependência industrial internacional.",
            "d": "uma explicação histórica de orações subordinadas coordenadas.",
            "e": "uma analogia metafórica entre pesquisa e comércio exterior."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A estrutura de coordenação alternativa baseia-se na correlação 'Ou... ou', ligando duas orações com valor de exclusão mútua.\n- **Etapa 2:** No contexto argumentativo, estabelece um ultimato lógico: a alternativa de investir em ciência é colocada como condição indispensável para escapar da fatalidade da subserviência tecnológica."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Analise a pontuação e a classificação das orações no fragmento: 'As luzes da sala apagaram-se, o murmúrio da plateia cessou gradativamente, os holofotes iluminaram o centro do palco.' Sobre o período, afirma-se corretamente que:",
        "alternativas": {
            "a": "apresenta três orações coordenadas assindéticas justapostas, cuja ausência deliberada de conjunções mimetiza o suspense e a expectativa solene antes do início da apresentação artística.",
            "b": "contém duas orações subordinadas adverbiais temporais coordenadas entre si.",
            "c": "é formado por um período composto por subordinação substantiva subjetiva.",
            "d": "apresenta erro de pontuação por não utilizar o conectivo 'e' antes da última oração.",
            "e": "o sujeito das três orações é elíptico e indeterminado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O período reúne três orações sintaticamente autônomas sem nenhuma conjunção coordenativa ('apagaram-se', 'cessou', 'iluminaram'), separadas apenas por vírgulas.\n- **Etapa 2:** Sob a perspectiva estilística, o assíndeto puro constrói uma atmosfera cinematográfica de expectativa gradual: cada oração foca um detalhe sensorial sucessivo (visão da escuridão, audição do silêncio e foco de luz), preparando o espectador para o espetáculo."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No texto 'O atleta sofreu uma grave lesão ligamentar no início da partida; continuou, todavia, jogando com bravura até o apito final do árbitro', a relação morfossintática e discursiva demonstra:",
        "alternativas": {
            "a": "uma relação de causa e efeito em que a lesão provocou a permanência em campo.",
            "b": "uma coordenação adversativa em que o operador 'todavia' introduz a superação da dor física, destacando a bravura moral do esportista em contraste com o impedimento corporal.",
            "c": "um anacoluto entre o sujeito atleta e a oração reduzida de gerúndio.",
            "d": "uma oração subordinada consecutiva de bravura esportiva.",
            "e": "uma correlação proporcional de tempo transcorrido."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A lesão grave gerava a expectativa natural de interrupção imediata da atividade (saída de campo); a permanência até o fim contraria categoricamente essa expectativa (relação adversativa).\n- **Etapa 2:** O conectivo 'todavia' intercalado entre vírgulas formaliza o valor da persistência heróica da personagem, ressaltando o esforço psicológico que superou a limitação anatômica do corpo."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere as orações:\nI. 'Choveu torrencialmente a noite inteira, porque os bueiros estão transbordando.'\nII. 'Os bueiros estão transbordando porque choveu torrencialmente a noite inteira.'\nQuanto à relação lógico-sintática entre I e II, afirma-se com rigor:",
        "alternativas": {
            "a": "em I, a chuva foi provocada pelo transbordamento dos bueiros; em II, os bueiros causaram a chuva.",
            "b": "em I, o transbordamento dos bueiros é a prova/evidência que justifica a afirmação da chuva (oração coordenada explicativa); em II, a chuva é a causa material real do transbordamento dos bueiros (oração subordinada adverbial causal).",
            "c": "ambas são orações coordenadas sindéticas conclusivas por transposição de verbos.",
            "d": "em II, a oração é adversativa por quebra de expectativa hidráulica.",
            "e": "as duas construções são idênticas sob todos os critérios de classificação sintática."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Em I, ver os bueiros cheios não fez chover no passado; é apenas a constatação empírica que permite ao falante afirmar que choveu muito (relação explicativa / de evidência lógica).\n- **Etapa 2:** Em II, a precipitação torrencial da chuva foi o fenômeno físico antecedente causador do transbordamento dos bueiros (relação de causalidade objetiva do mundo real = oração subordinada adverbial causal)."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em 'A jovem cientista não só descobriu o novo princípio ativo, mas também coordenou os testes clínicos em hospitais universitários', a transformação desse período em uma oração coordenada adversativa mantendo o sentido das ações exigiria a formulação:",
        "alternativas": {
            "a": "'A jovem cientista descobriu o novo princípio ativo, embora coordenasse os testes clínicos.'",
            "b": "'A jovem cientista descobriu o novo princípio ativo, mas não coordenou os testes clínicos em hospitais universitários.'",
            "c": "'A jovem cientista não só descobriu o princípio ativo, como coordenou os testes.'",
            "d": "'Descobriu o princípio ativo; portanto, coordenou os testes clínicos.'",
            "e": "'Ou a jovem cientista descobria o princípio ativo, ou coordenava os testes clínicos.'"
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração original expressa a realização acumulada de duas tarefas vitoriosas (aditiva: 'não só... mas também').\n- **Etapa 2:** Para convertê-la em uma estrutura adversativa autêntica com o conectivo 'mas', deve-se introduzir uma quebra de expectativa ou contraste com a primeira ação (ex: 'descobriu o princípio ativo, mas não coordenou os testes')."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "No fragmento 'O escritor recolheu histórias orais de antigos pescadores; escreveu, pois, um relato fiel da cultura caiçara', a oração 'escreveu, pois, um relato fiel...' apresenta:",
        "alternativas": {
            "a": "uma oração coordenada explicativa com conjunção preposta ao sujeito.",
            "b": "uma oração coordenada sindética conclusiva, na qual o operador 'pois' posposto ao verbo 'escreveu' atua como elo de dedução lógica e fechamento da pesquisa etnográfica.",
            "c": "uma oração subordinada consecutiva com elipse de conectivo de intensidade.",
            "d": "um período composto por subordinação adjetiva explicativa.",
            "e": "uma estrutura de vocativo que interpela o leitor do relato caiçara."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A coleta das narrativas orais constitui a premissa de base da pesquisa; a produção da obra etnográfica representa o resultado ou conclusão decorrente dessa coleta.\n- **Etapa 2:** A conjunção 'pois' posposta ao verbo 'escreveu' e circunscrita por vírgulas cumpre de maneira exemplar o papel de operador lógico conclusivo na língua culta, equivalendo a 'portanto'."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Considere o período: 'A equipe de arqueologia realizou escavações durante três anos no sítio histórico, e nenhum vestígio fóssil foi encontrado na camada de sedimentos.' A análise morfossintática e semântica dessa construção revela que:",
        "alternativas": {
            "a": "a conjunção 'e' une orações com o mesmo sujeito gramatical de pesquisa.",
            "b": "a conjunção 'e' assume valor semântico adversativo (quebra da expectativa gerada pelo longo tempo de escavação) e liga orações com sujeitos distintos ('A equipe de arqueologia' e 'nenhum vestígio fóssil'), legitimando a vírgula antes do conector.",
            "c": "o período apresenta desvio sintático por não utilizar a conjunção portanto.",
            "d": "a segunda oração classifica-se como subordinada adverbial concessiva analítica.",
            "e": "trata-se de um polissíndeto imperfeito com elipse de predicado verbal."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A realização de escavações por três anos engendra a expectativa natural de encontrar fósseis; o fato de nada ser localizado introduz clara oposição adversativa (o 'e' equivale a 'mas/porém').\n- **Etapa 2:** Além disso, os sujeitos das duas orações são diferentes ('A equipe de arqueologia' na oração 1 e 'nenhum vestígio fóssil' na oração 2), o que duplamente fundamenta e exige a presença da vírgula antes da conjunção."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "coordenadas-assindeticas-sindeticas",
        "enunciado": "Em discursos de grandes estadistas e na oratória clássica, a combinação entre assíndetos e polissíndetos produz cadência rítmica memorável. Observe o excerto:\n'Lutamos nas praias, resistimos nas colinas, enfrentamos o inimigo nas cidades; e não nos renderemos, e não cederemos um milímetro de nossa terra soberana.'\nA arquitetura oracional desse período articula com maestria:",
        "alternativas": {
            "a": "apenas orações subordinadas adjetivas em cascata conceitual.",
            "b": "um primeiro bloco de orações coordenadas assindéticas (dinamismo e sucessão de frentes de batalha) seguido por um segundo bloco de orações coordenadas sindéticas aditivas em polissíndeto (cadência solene e inabalável determinação cívica).",
            "c": "três anacolutos consecutivos intercalados por orações subordinadas causais.",
            "d": "uma sequência de orações alternativas excludentes com elipse do conector ou.",
            "e": "uma estrutura de predicado nominal puro sem núcleos verbais expressos."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O primeiro segmento une três orações sem conjunção ('Lutamos...', 'resistimos...', 'enfrentamos...'), utilizando a assíndese para marcar a velocidade e a ubiquidade das frentes de resistência militar.\n- **Etapa 2:** O segundo segmento introduz o polissíndeto aditivo com a reiteração da conjunção 'e' ('e não nos renderemos, e não cederemos...'), gerando um ritmo pausado, litânico e martelado que fixa a promessa inegociável de soberania na memória da nação."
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
    
    print("Distribuição de Gabarito Cap 16:", {k.upper(): v for k, v in contagem.items()})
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
    linhas.append('objeto_de_conhecimento: "Período Composto por Coordenação: Critérios de Independência, Orações Assindéticas e Sindéticas"')
    linhas.append('ebook_fonte: "em-lp-c16-obj1-coordenadas-assindeticas-sindeticas.md"')
    linhas.append('habilidades: "EM13LP02, EM13LP08"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Período Composto por Coordenação\n")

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
    linhas.append("- KOCH, Ingedore Grunfeld Villaça. *A Coesão Textual*. 22. ed. São Paulo: Contexto, 2018.")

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
    draft_path = os.path.join(os.path.dirname(__file__), "temp_draft_lp_em_c16.md")
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Draft salvo com sucesso em: {draft_path}")

    # 6. Chamar validador_educamob.py
    destino_final = os.path.join(
        os.path.dirname(__file__),
        "content", "medio", "volume-unico", "lingua-portuguesa",
        "cap-16-periodo-composto-coordenacao", "ebooks",
        "em-lp-c16-obj1-coordenadas-assindeticas-sindeticas-exercicios.md"
    )
    cmd = ["python", "validador_educamob.py", draft_path, destino_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        raise RuntimeError(f"Validador falhou com exit code {res.returncode}")
    print(f"🏆 SUCESSO: Capítulo 16 100% Validado e Salvo em {destino_final}")

if __name__ == "__main__":
    validar_e_gerar()

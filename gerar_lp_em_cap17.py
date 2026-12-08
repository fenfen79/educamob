# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 17: Período Composto por Subordinação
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
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o período: 'É fundamental que todos os cidadãos exerçam o voto com responsabilidade ética.' A oração subordinada 'que todos os cidadãos exerçam o voto...' desempenha em relação à oração principal a função de:",
        "alternativas": {
            "a": "sujeito (oração subordinada substantiva subjetiva).",
            "b": "objeto direto (oração subordinada substantiva objetiva direta).",
            "c": "predicativo do sujeito (oração subordinada substantiva predicativa).",
            "d": "adjunto adverbial de modo.",
            "e": "aposto explicativo da política."
        },
        "gabarito": "a",
        "resolucao": "Ao aplicar o teste da substituição por 'ISSO', obtém-se 'É fundamental ISSO' (ou 'ISSO é fundamental'). Como a oração exerce a função de sujeito do verbo de ligação com predicativo, classifica-se como substantiva subjetiva."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No período 'O diretor da empresa afirmou que as metas anuais foram plenamente atingidas', a oração iniciada pela conjunção integrante 'que' atua como:",
        "alternativas": {
            "a": "sujeito da oração principal.",
            "b": "objeto direto do verbo transitivo direto 'afirmou'.",
            "c": "complemento nominal de diretor.",
            "d": "objeto indireto preposicionado.",
            "e": "adjunto adnominal de metas."
        },
        "gabarito": "b",
        "resolucao": "A oração subordinada completa o sentido do verbo transitivo direto 'afirmou' sem preposição ('afirmou ISSO'), classificando-se como subordinada substantiva objetiva direta."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'A sociedade desconfia de que as medidas provisórias resolvam a crise habitacional', a oração subordinada é introduzida por preposição exigida pelo verbo 'desconfiar'. Trata-se de uma oração subordinada substantiva:",
        "alternativas": {
            "a": "subjetiva.",
            "b": "objetiva direta.",
            "c": "objetiva indireta.",
            "d": "completiva nominal.",
            "e": "predicativa."
        },
        "gabarito": "c",
        "resolucao": "O verbo 'desconfiar' é transitivo indireto e exige a preposição 'de'. A oração 'de que as medidas provisórias resolvam a crise' atua como seu objeto indireto ('desconfia DISTO')."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Observe a frase: 'Todos nós tínhamos a certeza de que a verdade triunfaria no tribunal.' A oração 'de que a verdade triunfaria no tribunal' completa o substantivo abstrato 'certeza'. Portanto, classifica-se como:",
        "alternativas": {
            "a": "objetiva indireta.",
            "b": "completiva nominal.",
            "c": "subjetiva.",
            "d": "adjetiva restritiva.",
            "e": "apositiva."
        },
        "gabarito": "b",
        "resolucao": "Como a oração completa o sentido de um nome transitivo (o substantivo abstrato 'certeza') e vem regida por preposição ('certeza DISTO'), é classificada como subordinada substantiva completiva nominal."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No período 'O maior desejo da comunidade escolar era que a biblioteca fosse reaberta', a oração subordinada introduzida após o verbo de ligação 'era' funciona como:",
        "alternativas": {
            "a": "predicativo do sujeito (oração subordinada substantiva predicativa).",
            "b": "sujeito paciente da oração principal.",
            "c": "objeto direto do verbo de ligação.",
            "d": "adjunto adverbial de finalidade.",
            "e": "complemento nominal de reaberta."
        },
        "gabarito": "a",
        "resolucao": "A oração liga-se ao sujeito 'O maior desejo da comunidade escolar' por meio do verbo de ligação 'era', exercendo o papel de predicativo do sujeito ('O desejo era ISSO')."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'O professor fez apenas uma exigência aos estudantes: que entregassem os relatórios no prazo estipulado', a oração subordinada desempenha a função de:",
        "alternativas": {
            "a": "objeto indireto.",
            "b": "aposto do substantivo 'exigência' (oração subordinada substantiva apositiva).",
            "c": "predicativo do sujeito.",
            "d": "adjunto adnominal de estudantes.",
            "e": "sujeito oracional."
        },
        "gabarito": "b",
        "resolucao": "A oração introduzida por dois-pontos explica e especifica o termo 'uma exigência', funcionando como aposto do nome antecedente (subordinada substantiva apositiva)."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Analise a oração adjetiva em 'Os atletas que treinaram diariamente conquistaram medalhas de ouro'. A ausência de vírgulas indica que se trata de uma oração:",
        "alternativas": {
            "a": "subordinada adjetiva restritiva, limitando o fato apenas à parcela de atletas que treinou todos os dias.",
            "b": "subordinada adjetiva explicativa de todo o grupo desportivo.",
            "c": "coordenada assindética de modo de treino.",
            "d": "subordinada substantiva subjetiva invertida.",
            "e": "subordinada adverbial consecutiva de esforço."
        },
        "gabarito": "a",
        "resolucao": "As orações subordinadas adjetivas restritivas não admitem vírgulas, pois delimitam e particularizam o significado do substantivo antecedente a um subgrupo restrito."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No período 'O Sol, que é o centro do nosso sistema planetário, emite calor e energia vitais à Terra', a oração 'que é o centro do nosso sistema planetário' é classificada como:",
        "alternativas": {
            "a": "subordinada adjetiva restritiva.",
            "b": "subordinada adjetiva explicativa, por vir entre vírgulas e explicar um atributo inerente à totalidade do Sol.",
            "c": "subordinada substantiva apositiva sem dois-pontos.",
            "d": "coordenada sindética explicativa astronômica.",
            "e": "subordinada adverbial causal de iluminação."
        },
        "gabarito": "b",
        "resolucao": "A oração vem isolada por vírgulas e expressa uma característica universal do termo antecedente único ('O Sol'), caracterizando oração subordinada adjetiva explicativa."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'Como a chuva torrencial alagou as principais avenidas, as aulas foram canceladas', a oração iniciada pelo conectivo 'Como' exerce a função de:",
        "alternativas": {
            "a": "subordinada adverbial causal.",
            "b": "subordinada adverbial comparativa.",
            "c": "subordinada adverbial conformativa.",
            "d": "subordinada adverbial consecutiva.",
            "e": "subordinada adjetiva explicativa."
        },
        "gabarito": "a",
        "resolucao": "Quando a conjunção 'como' surge no início do período ligando orações e equivalendo a 'já que' ou 'visto que', ela introduz uma oração subordinada adverbial causal."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No período 'Ele falou com tanta convicção que todos os jurados acreditaram em seu testemunho', a oração introduzida por 'que' em correlação com o termo intensivo 'tanta' é classificada como:",
        "alternativas": {
            "a": "subordinada adverbial causal.",
            "b": "subordinada adverbial consecutiva.",
            "c": "subordinada adverbial final.",
            "d": "subordinada adverbial proporcional.",
            "e": "subordinada adjetiva restritiva."
        },
        "gabarito": "b",
        "resolucao": "A correlação de intensidade 'tanta... que' expressa a consequência ou o efeito resultante do grau de convicção, caracterizando oração subordinada adverbial consecutiva."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'Embora o cenário econômico global estivesse desfavorável, as empresas nacionais expandiram suas exportações', a oração iniciada por 'Embora' classifica-se como:",
        "alternativas": {
            "a": "subordinada adverbial concessiva.",
            "b": "subordinada adverbial causal.",
            "c": "subordinada adverbial condicional.",
            "d": "subordinada adverbial conformativa.",
            "e": "subordinada adverbial comparativa."
        },
        "gabarito": "a",
        "resolucao": "A conjunção 'embora' introduz um fato real que poderia representar um obstáculo, mas que é incapaz de impedir a realização da oração principal (oração subordinada adverbial concessiva)."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No período 'Se todos os cidadãos colaborarem com a limpeza urbana, a cidade permanecerá saudável', a oração iniciada por 'Se' indica uma circunstância de:",
        "alternativas": {
            "a": "tempo.",
            "b": "condição (oração subordinada adverbial condicional).",
            "c": "consequência.",
            "d": "modo.",
            "e": "proporção."
        },
        "gabarito": "b",
        "resolucao": "A conjunção 'se' formula a hipótese indispensável sob a qual a cidade permanecerá saudável, atuando como oração subordinada adverbial condicional."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'A pesquisa foi desenvolvida conforme as orientações metodológicas da ABNT previam', o conectivo 'conforme' expressa:",
        "alternativas": {
            "a": "conformidade (oração subordinada adverbial conformativa).",
            "b": "causa.",
            "c": "comparação de igualdade.",
            "d": "finalidade técnica.",
            "e": "tempo decorrido."
        },
        "gabarito": "a",
        "resolucao": "Conectivos como 'conforme', 'segundo' e 'consoante' introduzem orações subordinadas adverbiais conformativas, indicando alinhamento a um modelo, norma ou modelo prévio."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No período 'O governo organizou campanhas públicas a fim de que a população economizasse energia elétrica', a locução conjuntiva 'a fim de que' introduz uma oração subordinada adverbial:",
        "alternativas": {
            "a": "causal.",
            "b": "consecutiva.",
            "c": "final.",
            "d": "proporcional.",
            "e": "temporal."
        },
        "gabarito": "c",
        "resolucao": "A locução conjuntiva 'a fim de que' expressa o objetivo, meta ou propósito visado pela ação da oração principal, caracterizando oração subordinada adverbial final."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'À medida que a noite avançava sobre a serra, a temperatura diminuía gradativamente', a locução 'À medida que' estabelece:",
        "alternativas": {
            "a": "proporcionalidade simultânea entre o avançar da noite e a queda da temperatura.",
            "b": "condição prévia para o resfriamento atmosférico.",
            "c": "concessão ao frio da montanha.",
            "d": "comparação qualitativa entre tempo e clima.",
            "e": "explicação do fenômeno meteorológico."
        },
        "gabarito": "a",
        "resolucao": "'À medida que' é a locução conjuntiva subordinativa proporcional por excelência, indicando processos que variam de modo concomitante e proporcional."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No fragmento 'Quando os fiscais sanitários chegaram ao local, os comerciantes já haviam fechado os estabelecimentos', a oração iniciada por 'Quando' situa a ação principal no:",
        "alternativas": {
            "a": "espaço geográfico.",
            "b": "tempo (oração subordinada adverbial temporal).",
            "c": "modo de fechamento.",
            "d": "motivo das vistorias.",
            "e": "resultado das autuações."
        },
        "gabarito": "b",
        "resolucao": "A conjunção 'quando' estabelece o marco temporal e cronológico no qual a ação principal se deu, caracterizando oração subordinada adverbial temporal."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'Aquele jovem atleta correu com tanta destreza quanto um felino ágil', a oração subordinada introduzida por 'quanto' expressa:",
        "alternativas": {
            "a": "causa da corrida.",
            "b": "comparação analógica entre a corrida do jovem e a agilidade do felino.",
            "c": "concessão esportiva.",
            "d": "consequência do preparo físico.",
            "e": "finalidade da competição."
        },
        "gabarito": "b",
        "resolucao": "Estruturas comparativas como 'tanto... quanto' ou 'mais... do que' estabelecem confronto analógico entre dois termos, atuando como oração subordinada adverbial comparativa."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "As orações subordinadas substantivas são ligadas à oração principal principalmente por meio de:",
        "alternativas": {
            "a": "pronomes relativos como cujo e onde.",
            "b": "conjunções subordinativas integrantes ('que' e 'se').",
            "c": "conjunções coordenativas adversativas.",
            "d": "preposições acidentais puras.",
            "e": "interjeições exclamativas de ordem."
        },
        "gabarito": "b",
        "resolucao": "As conjunções integrantes 'que' e 'se' são os conectivos canônicos que introduzem as orações subordinadas substantivas na língua portuguesa."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Assinale a alternativa que contém uma oração subordinada adjetiva introduzida pelo pronome relativo 'cujo':",
        "alternativas": {
            "a": "'O escritor cujo livro foi premiado participou da feira literária.'",
            "b": "'O escritor afirmou que o livro foi premiado na feira.'",
            "c": "'O escritor estava seguro de que o livro seria premiado.'",
            "d": "'Embora o livro fosse elogiado, o escritor não compareceu.'",
            "e": "'O escritor comemorou quando o livro foi anunciado vencedor.'"
        },
        "gabarito": "a",
        "resolucao": "O pronome relativo 'cujo' estabelece relação de posse entre dois substantivos ('escritor' e 'livro') e introduz oração subordinada adjetiva restritiva ('cujo livro foi premiado')."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Na oração 'Sabe-se que a educação de qualidade transforma sociedades', a oração subordinada substantiva classifica-se como:",
        "alternativas": {
            "a": "subjetiva, pois funciona como sujeito paciente do verbo 'saber' apassivado pela partícula 'se'.",
            "b": "objetiva direta do verbo transitivo direto sabe.",
            "c": "predicativa com elipse do verbo ser.",
            "d": "completiva nominal de qualidade.",
            "e": "apositiva de sociedades."
        },
        "gabarito": "a",
        "resolucao": "Na voz passiva sintética ('Sabe-se ISSO' = 'ISSO é sabido'), a oração introduzida por 'que' desempenha sintaticamente a função de sujeito paciente da oração principal (subordinada substantiva subjetiva)."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o impacto da pontuação no seguinte dispositivo contratual:\nTexto 1: 'Os associados que quitaram as anuidades terão direito a voto.'\nTexto 2: 'Os associados, que quitaram as anuidades, terão direito a voto.'\nSobre as consequências jurídicas e semânticas de cada formulação, é correto afirmar:",
        "alternativas": {
            "a": "em ambos os textos o direito a voto é conferido a todos os associados sem distinção financeira.",
            "b": "no Texto 1, apenas a fração de associados adimplentes poderá votar (adjetiva restritiva); no Texto 2, a oração explicativa generaliza o fato para a totalidade do quadro associativo, pressupondo que todos quitaram a anuidade e garantindo direito de voto indistinto.",
            "c": "o Texto 2 apresenta erro grosseiro de pontuação que anula a validade do contrato.",
            "d": "o Texto 1 pressupõe que nenhum associado quitou a anuidade até a data estipulada.",
            "e": "a inserção das vírgulas não altera em nada o alcance semântico da regra estatutária."
        },
        "gabarito": "b",
        "resolucao": "A oração restritiva (Texto 1, sem vírgulas) limita o direito de voto unicamente aos que quitaram a anuidade. A oração explicativa (Texto 2, com vírgulas) atribui a quitação como verdade universal a todos os associados, estendendo o voto à totalidade dos membros."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Analise a predicação e a regência no período: 'O advogado estava convicto de que o tribunal reformaria a decisão de primeira instância.' Na língua formal culta, a manutenção da preposição 'de' justifica-se porque:",
        "alternativas": {
            "a": "o verbo reformaria exige complemento indireto preposicionado.",
            "b": "o adjetivo 'convicto' rege obrigatoriamente a preposição 'de', a qual introduz a oração subordinada substantiva completiva nominal.",
            "c": "a preposição 'de' atua como pronome relativo possessivo.",
            "d": "trata-se de uma oração adjetiva explicativa reduzida.",
            "e": "a preposição é facultativa e sua omissão seria recomendada na redação do ENEM."
        },
        "gabarito": "b",
        "resolucao": "O termo 'convicto' é um adjetivo que reclama complemento preposicionado ('convicto de algo'). A oração subsequente funciona como seu complemento nominal e não pode ter a preposição suprimida no registro formal culto."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Examine a distinção entre a causa e a consequência nos períodos a seguir:\nI. 'Como a estiagem prolongou-se por vários meses consecutivos, os reservatórios hidrelétricos atingiram níveis críticos.'\nII. 'A estiagem prolongou-se de tal modo que os reservatórios hidrelétricos atingiram níveis críticos.'\nQuanto à classificação da oração em destaque em I e II, afirma-se com rigor:",
        "alternativas": {
            "a": "ambas são orações subordinadas adverbiais causais.",
            "b": "em I, temos uma oração subordinada adverbial causal (a estiagem é o motivo gerador); em II, temos uma oração subordinada adverbial consecutiva (os níveis críticos são o efeito resultante da intensidade expressa por 'de tal modo').",
            "c": "em I, temos uma oração comparativa; em II, uma oração concessiva.",
            "d": "ambas são coordenadas sindéticas conclusivas.",
            "e": "a oração II expressa condição para a chuva cair."
        },
        "gabarito": "b",
        "resolucao": "Em I, a oração anteposta introduzida por 'como' indica a causa objetiva que motivou o esvaziamento. Em II, a oração introduzida por 'que' em correlação com 'de tal modo' indica a consequência extrema da estiagem."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No parágrafo 'Conquanto as autoridades policiais afirmem a redução dos índices de criminalidade, a sensação de insegurança permanece latente entre os moradores dos bairros periféricos', o conectivo 'Conquanto' expressa circunstância de:",
        "alternativas": {
            "a": "causa.",
            "b": "concessão, equivalendo exatamente a 'embora' ou 'ainda que'.",
            "c": "consequência.",
            "d": "conformidade.",
            "e": "proporção."
        },
        "gabarito": "b",
        "resolucao": "'Conquanto' é conjunção subordinativa concessiva clássica da língua culta, equivalente a 'embora', que expressa um contra-argumento incapaz de anular a asserção principal."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em redações formais, o uso de 'à medida em que' em vez de 'à medida que' é reprovado pelos manuais de estilo. A justificativa gramatical para essa correção reside no fato de que:",
        "alternativas": {
            "a": "'à medida em que' expressa causa e não proporção, devendo ser evitada em contextos de variação proporcional concomitante.",
            "b": "ambas as formas são idênticas e aceitas indiscriminadamente pela Academia Brasileira de Letras.",
            "c": "a locução 'à medida que' só pode ser utilizada no início de períodos simples.",
            "d": "o vocábulo medida exige a preposição de e proíbe a crase.",
            "e": "trata-se de uma conjunção temporal arcaica do português quinhentista."
        },
        "gabarito": "a",
        "resolucao": "A locução consagrada pela norma culta para exprimir variação proporcional é estritamente 'à medida que'. A variante híbrida 'à medida em que' é considerada desvio vicioso por misturar a proporcionalidade com a causal 'na medida em que'."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o período: 'A comissão examinadora não sabia se o candidato possuía os títulos acadêmicos exigidos no edital.' A oração introduzida pela conjunção integrante 'se' atua como:",
        "alternativas": {
            "a": "subordinada adverbial condicional de aprovação.",
            "b": "subordinada substantiva objetiva direta, completando o verbo transitivo direto 'sabia' em contexto de incerteza.",
            "c": "subordinada adjetiva restritiva de edital.",
            "d": "coordenada sindética explicativa de títulos.",
            "e": "subordinada substantiva subjetiva da banca."
        },
        "gabarito": "b",
        "resolucao": "A oração introduzida pelo 'se' completa transitivamente o verbo 'sabia' sem preposição ('não sabia ISSO'). Por expressar dúvida, o 'se' atua como conjunção integrante em oração substantiva objetiva direta."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Analise a função do pronome relativo no período: 'A cidade onde nasci e cresci preserva os mesmos casarões coloniais da minha infância.' O termo 'onde' introduz uma oração subordinada adjetiva e desempenha no interior dela a função sintática de:",
        "alternativas": {
            "a": "sujeito.",
            "b": "objeto direto.",
            "c": "adjunto adverbial de lugar.",
            "d": "complemento nominal.",
            "e": "predicativo do sujeito."
        },
        "gabarito": "c",
        "resolucao": "O pronome relativo 'onde' substitui o antecedente físico 'A cidade' e atua internamente na oração adjetiva como adjunto adverbial de lugar ('nasci e cresci na cidade')."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No fragmento 'Ele agiu consoante as normas estatutárias estabelecidas pelo conselho deliberativo determinavam', a oração subordinada iniciada por 'consoante' classifica-se como:",
        "alternativas": {
            "a": "adverbial conformativa.",
            "b": "adverbial causal.",
            "c": "adverbial comparativa.",
            "d": "adverbial proporcional.",
            "e": "substantiva predicativa."
        },
        "gabarito": "a",
        "resolucao": "O conectivo 'consoante' expressa estrito alinhamento ou concordância com as regras prévias (conformidade), caracterizando oração subordinada adverbial conformativa."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'Apenas desejo isto: que a justiça social prevaleça sobre os interesses particulares', a oração introduzida por dois-pontos exerce a função sintática de:",
        "alternativas": {
            "a": "aposto do pronome demonstrativo 'isto' (subordinada substantiva apositiva).",
            "b": "predicativo do sujeito desejo.",
            "c": "objeto indireto do verbo prevalecer.",
            "d": "adjunto adverbial de causa justa.",
            "e": "sujeito oracional da oração principal."
        },
        "gabarito": "a",
        "resolucao": "A oração desdobra e explica o pronome 'isto', atuando como aposto substantivo da oração principal (oração subordinada substantiva apositiva)."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o período: 'O projeto será homologado pelo conselho diretor desde que todas as exigências ambientais sejam rigorosamente cumpridas.' A locução 'desde que' introduz uma oração subordinada adverbial:",
        "alternativas": {
            "a": "temporal de início de projeto.",
            "b": "condicional, estabelecendo o requisito obrigatório para a homologação.",
            "c": "consecutiva de impacto ambiental.",
            "d": "concessiva de preservação da mata.",
            "e": "final de sustentabilidade ecológica."
        },
        "gabarito": "b",
        "resolucao": "A locução conjuntiva 'desde que' com o verbo no subjuntivo ('sejam cumpridas') expressa uma condição mandatória para que o projeto seja aprovado (adverbial condicional)."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Na passagem 'As florestas tropicais, cuja biodiversidade é incalculável, sofrem ameaças constantes do desmatamento ilegal', a oração subordinada classifica-se como:",
        "alternativas": {
            "a": "subordinada adjetiva restritiva.",
            "b": "subordinada adjetiva explicativa, por vir isolada entre vírgulas e elucidar um atributo próprio das florestas tropicais.",
            "c": "subordinada substantiva completiva nominal de ameaças.",
            "d": "subordinada adverbial causal do desmate.",
            "e": "coordenada assindética ecológica."
        },
        "gabarito": "b",
        "resolucao": "A oração é introduzida pelo pronome relativo 'cuja' e encontra-se isolada entre vírgulas, esclarecendo um atributo inerente a todas as florestas tropicais (adjetiva explicativa)."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No período 'O réu insistiu em que a confissão fora obtida mediante coação física ilegal', a oração introduzida pela preposição 'em' e pela conjunção integrante 'que' exerce o papel de:",
        "alternativas": {
            "a": "objeto indireto do verbo transitivo indireto insistir.",
            "b": "complemento nominal de réu.",
            "c": "adjunto adverbial de modo de falar.",
            "d": "sujeito oracional da passiva.",
            "e": "predicativo do sujeito réu."
        },
        "gabarito": "a",
        "resolucao": "O verbo 'insistir' é transitivo indireto e exige a preposição 'em' (insistir em algo). A oração que o completa é uma subordinada substantiva objetiva indireta."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'Mal o sinal do término da prova tocou, os estudantes entregaram os gabaritos aos fiscais', o conectivo 'Mal' atua como conjunção subordinativa com valor semântico de:",
        "alternativas": {
            "a": "modo imperfeito.",
            "b": "tempo de imediatidade (oração subordinada adverbial temporal).",
            "c": "causa de cansaço dos estudantes.",
            "d": "condição prévia para a entrega.",
            "e": "concessão ao horário estipulado."
        },
        "gabarito": "b",
        "resolucao": "O termo 'mal' atua no período como conjunção subordinativa temporal equivalente a 'assim que' ou 'logo que', indicando imediatidade cronológica."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere a frase: 'O atleta treinou tanto quanto seu concorrente direto nas pistas.' A oração iniciada por 'quanto' estabelece:",
        "alternativas": {
            "a": "comparação de igualdade de esforço entre os atletas.",
            "b": "consequência do treinamento nas pistas.",
            "c": "proporção linear de medalhas obtidas.",
            "d": "causa do rendimento esportivo.",
            "e": "finalidade da vitória na prova."
        },
        "gabarito": "a",
        "resolucao": "A estrutura correlativa 'tanto... quanto' expressa uma comparação de igualdade entre a dedicação do sujeito e a do concorrente (adverbial comparativa)."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No texto 'A diretoria da empresa deliberou para que os funcionários cumprissem jornada híbrida de trabalho', a oração iniciada por 'para que' classifica-se como:",
        "alternativas": {
            "a": "subordinada adverbial final.",
            "b": "subordinada substantiva objetiva indireta.",
            "c": "subordinada adverbial causal.",
            "d": "subordinada adjetiva restritiva de funcionários.",
            "e": "coordenada sindética conclusiva."
        },
        "gabarito": "a",
        "resolucao": "A locução conjuntiva 'para que' expressa a meta, propósito ou finalidade pretendida com a deliberação, caracterizando oração subordinada adverbial final."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Analise o enunciado: 'Convém que mantenhamos a prudência diante de promessas excessivamente vantajosas.' A oração subordinada é classificada como:",
        "alternativas": {
            "a": "substantiva subjetiva, pois atua como sujeito do verbo unipessoal 'convém'.",
            "b": "substantiva objetiva direta do verbo convém.",
            "c": "substantiva predicativa de prudência.",
            "d": "adjetiva restritiva de promessas.",
            "e": "adverbial condicional de vantagem."
        },
        "gabarito": "a",
        "resolucao": "Verbos unipessoais como 'convém', 'cumpre', 'importa' e 'urgir' constroem-se na 3ª pessoa do singular tendo a oração subordinada substantiva como seu sujeito oracional (subjetiva)."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'A medida provisória beneficiou os agricultores familiares que cultivam produtos orgânicos sem agrotóxicos', a oração adjetiva é restritiva porque:",
        "alternativas": {
            "a": "esclarece uma condição universal partilhada por todos os agricultores do planeta.",
            "b": "restringe o universo dos beneficiados especificamente àqueles agricultores familiares que praticam a produção orgânica sustentável.",
            "c": "deveria ter sido pontuada com vírgulas de modo obrigatório.",
            "d": "atua como aposto explicativo do governo federal.",
            "e": "elimina o sentido da oração principal antecedente."
        },
        "gabarito": "b",
        "resolucao": "Sem vírgulas, a oração restringe o alcance da lei: não são todos os agricultores familiares que serão beneficiados, mas exclusivamente a parcela que cultiva produtos orgânicos."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No fragmento 'Ainda que o plenário rejeite o parecer da comissão, os deputados debaterão o projeto em sessões extraordinárias', a oração destacada expressa circunstância de:",
        "alternativas": {
            "a": "concessão (oração subordinada adverbial concessiva).",
            "b": "causa da rejeição do parecer.",
            "c": "condição irrevogável de debate.",
            "d": "consequência do calendário legislativo.",
            "e": "proporcionalidade de votos partidários."
        },
        "gabarito": "a",
        "resolucao": "A locução conjuntiva 'Ainda que' introduz uma concessão (reconhece um obstáculo sem impedir o debate parlamentar), atuando como subordinada adverbial concessiva."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'O candidato falou com tanta arrogância que irritou até seus apoiadores mais fiéis', a oração iniciada por 'que' classifica-se como:",
        "alternativas": {
            "a": "adverbial consecutiva.",
            "b": "adverbial causal.",
            "c": "adverbial comparativa.",
            "d": "substantiva objetiva direta.",
            "e": "adjetiva restritiva."
        },
        "gabarito": "a",
        "resolucao": "A conjunção 'que' articulada com o elemento intensificador 'tanta' na oração principal introduz o efeito consecutivo ou consequência da arrogância (adverbial consecutiva)."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Assinale a opção em que a oração destacada é subordinada substantiva predicativa:",
        "alternativas": {
            "a": "'É necessário que todos colaborem com a limpeza.'",
            "b": "'A verdade era que ninguém esperava por aquele desfecho trágico.'",
            "c": "'O réu declarou que não cometeu o delito fiscal.'",
            "d": "'Tínhamos esperança de que os tempos melhorassem logo.'",
            "e": "'Aconselhei apenas isto: que mantivesse a calma no debate.'"
        },
        "gabarito": "b",
        "resolucao": "Em B, a oração 'que ninguém esperava por aquele desfecho' atua como predicativo do sujeito 'A verdade', unindo-se a ele pelo verbo de ligação 'era' (substantiva predicativa)."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - Resolução em Duas Etapas
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'O Cortiço' (1890), de Aluísio Azevedo, o narrador afirma: 'Os operários que moravam no cortiço trabalhavam sem descanso desde o amanhecer até a noite fechada.' A respeito da ausência de vírgulas na oração adjetiva e do seu efeito ideológico no Naturalismo, afirma-se:",
        "alternativas": {
            "a": "a ausência de vírgulas é uma falha de pontuação da edição original do romance.",
            "b": "trata-se de uma oração subordinada adjetiva restritiva que particulariza os trabalhadores submetidos às condições degradantes da habitação coletiva, reforçando a tese determinista de que o meio físico corrompe e escraviza o destino humano.",
            "c": "a oração deveria vir isolada entre vírgulas para indicar que toda a classe trabalhadora carioca habitava cortiços.",
            "d": "o termo 'que' atua como conjunção integrante que introduz oração substantiva subjetiva.",
            "e": "a oração possui valor concessivo de superação do meio social."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração 'que moravam no cortiço' é introduzida pelo pronome relativo 'que' e não traz vírgulas, configurando tecnicamente uma oração subordinada adjetiva restritiva.\n- **Etapa 2:** No projeto ideológico naturalista de Aluísio Azevedo, essa restrição é cirúrgica: não são os operários em geral que são focalizados, mas especificamente aquele subgrupo moldado e aviltado pelo meio promíscuo do cortiço, servindo de comprovação empírica para a tese do determinismo geográfico e social."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o período composto por múltiplas subordinações extraído de uma proposta de redação do ENEM nota máxima: 'É imperativo que o poder público promova campanhas educativas a fim de que os jovens identifiquem a desinformação quando navegam pelas redes sociais.' A dissecação sintática desse período revela a presença articulada de:",
        "alternativas": {
            "a": "três orações coordenadas sindéticas aditivas.",
            "b": "uma oração subordinada substantiva subjetiva ('que o poder público promova...'), uma oração subordinada adverbial final ('a fim de que os jovens identifiquem...') e uma oração subordinada adverbial temporal ('quando navegam...').",
            "c": "duas orações adjetivas explicativas e uma subordinada substantiva apositiva.",
            "d": "três orações subordinadas adverbiais consecutivas encadeadas.",
            "e": "um período simples com dois adjuntos adnominais preposicionados."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração principal é 'É imperativo' (verbo de ligação + predicativo); a oração 'que o poder público promova campanhas...' desempenha o papel de sujeito da oração principal (substantiva subjetiva).\n- **Etapa 2:** Essa primeira oração subordinada rege uma adverbial de finalidade ('a fim de que os jovens identifiquem...'), que por sua vez subordina uma circunstância temporal de navegação ('quando navegam...'), demonstrando o domínio da arquitetura de subordinação em três níveis hierárquicos."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Na redação de uma lei municipal sobre concessão de benefícios fiscais, o texto legislativo apresenta a seguinte cláusula: 'As empresas instaladas no polo industrial, que gerarem mais de cem empregos diretos, receberão isenção temporária de impostos.' A análise jurídica e gramatical da presença das vírgulas indica que:",
        "alternativas": {
            "a": "as vírgulas tornam a oração adjetiva explicativa, conferindo o direito à isenção tributária a absolutamente todas as empresas do polo industrial, independentemente de criarem ou não os cem postos de trabalho.",
            "b": "as vírgulas restringem o benefício apenas àquelas companhias que comprovadamente contratarem os funcionários.",
            "c": "a redação é plenamente neutra e não afeta a aplicação da renúncia fiscal.",
            "d": "a oração isolada por vírgulas é uma subordinada adverbial causal que impõe multa às empresas.",
            "e": "o pronome 'que' atua como conjunção integrante que introduz oração substantiva subjetiva."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Ao isolar 'que gerarem mais de cem empregos diretos' entre vírgulas, o legislador transformou o sintagma em uma oração subordinada adjetiva explicativa.\n- **Etapa 2:** Na semântica gramatical, a oração explicativa universaliza o predicado para todos os membros do antecedente ('todas as empresas instaladas geram cem empregos'); logo, a presença indevida das vírgulas estenderia a isenção tributária a todo o polo, inclusive àquelas que não geraram os postos exigidos, gerando grave insegurança fiscal."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Examine a sutileza da articulação no período: 'O advogado estava plenamente convencido de que o magistrado acataria as alegações da defesa.' A correta análise morfológica e sintática do conectivo 'de que' aponta que:",
        "alternativas": {
            "a": "'de' é preposição obrigatória regida pelo adjetivo participial 'convencido' e 'que' é conjunção integrante, introduzindo uma oração subordinada substantiva completiva nominal.",
            "b": "'de que' é uma locução conjuntiva subordinativa adverbial causal de convencimento.",
            "c": "'que' é pronome relativo que exerce função de sujeito de acataria.",
            "d": "o termo preposicionado exerce função de objeto indireto do verbo estava.",
            "e": "a preposição 'de' é vício formal de linguagem que deveria ser eliminado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O termo 'convencido' atua como predicativo do sujeito na oração principal e rege preposição 'de' (convencido de algo).\n- **Etapa 2:** O conectivo 'que' é conjunção integrante substantiva que introduz a oração que preenche o sentido do adjetivo (completiva nominal). A fusão da preposição regida pelo nome com a conjunção integrante forma a estrutura canônica 'de que'."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No romance 'Memórias Póstumas de Brás Cubas', de Machado de Assis, lê-se: 'A verdade é que eu não me casei com Virgília.' A análise da estrutura sintática dessa oração comprova:",
        "alternativas": {
            "a": "uma oração subordinada substantiva subjetiva invertida pelo verbo de ligação.",
            "b": "uma oração subordinada substantiva predicativa, na qual 'que eu não me casei com Virgília' cumpre o papel de predicativo do sujeito 'A verdade', intermediado pelo verbo de ligação 'é'.",
            "c": "uma oração coordenada sindética explicativa da solteirice do narrador.",
            "d": "uma oração subordinada adjetiva restritiva de verdade.",
            "e": "um período composto por coordenação com elipse do pronome pessoal reto."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração principal apresenta o sujeito simples 'A verdade' acompanhado do verbo de ligação 'é' na 3ª pessoa do singular.\n- **Etapa 2:** A oração introduzida pela conjunção integrante 'que' atua como núcleo predicativo que qualifica o sujeito 'A verdade' ('A verdade é ISSO'), constituindo tecnicamente uma oração subordinada substantiva predicativa."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o período: 'Embora a constituição federal assegure formalmente a igualdade jurídica entre todos os indivíduos, a realidade cotidiana das periferias revela disparidades gritantes de acesso à cidadania plena.' O valor retórico e pragmático da oração concessiva nesse contexto é:",
        "alternativas": {
            "a": "anular a autoridade da carta constitucional brasileira.",
            "b": "conceder legitimidade à premissa do direito formal para demonstrar com maior contundência que ela é insuficiente diante da contradição prática vivida pela sociedade civil.",
            "c": "substituir a relação de causa por uma comparação de igualdade jurídica.",
            "d": "estabelecer uma oração subordinada consecutiva de descumprimento de dever estatal.",
            "e": "converter a tese do autor em uma oração coordenada assindética de dúvida."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração concessiva ('Embora a constituição assegure...') acolhe uma verdade documental incontestável (a igualdade prescrita em lei) como ponto de partida da argumentação.\n- **Etapa 2:** Sob a perspectiva retórica, admitir essa premissa através da concessão desarma antecipadamente objeções formalistas do leitor, potencializando a força crítica da oração principal ao evidenciar o abismo entre a norma abstrata e a segregação real."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'A comunidade científica realizou conferências internacionais a fim de que os líderes mundiais firmassem acordos vinculantes sobre emissões de carbono', a oração adverbial final caracteriza-se por:",
        "alternativas": {
            "a": "exigir obrigatoriamente o verbo no modo imperativo afirmativo.",
            "b": "apresentar o verbo flexionado no modo subjuntivo ('firmassem'), uma vez que a finalidade projeta uma meta prospectiva cuja concretização permanece no campo do desejo e da intencionalidade.",
            "c": "atuar como complemento nominal do substantivo acordos.",
            "d": "estabelecer uma correlação proporcional de redução de temperatura.",
            "e": "ser uma oração reduzida de gerúndio de valor causal."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A locução 'a fim de que' introduz uma oração subordinada adverbial final que expressa o objetivo pretendido pela realização das conferências.\n- **Etapa 2:** Em razão de seu valor modal de plano ou expectativa futura não consumada no momento da ação, a oração final reclama imperativamente a flexão verbal no modo subjuntivo ('firmassem', pretérito imperfeito do subjuntivo)."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Analise a estrutura do período: 'Não restam dúvidas de que a persistência das queimadas ilegais compromete o equilíbrio hidrológico do continente.' A função da oração 'de que a persistência das queimadas ilegais compromete...' é:",
        "alternativas": {
            "a": "objeto indireto do verbo restar.",
            "b": "complemento nominal do substantivo abstrato 'dúvidas', que atua como sujeito simples da oração principal.",
            "c": "sujeito oracional do verbo comprometer.",
            "d": "adjunto adnominal de continente.",
            "e": "aposto explicativo de queimadas."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** Na oração principal 'Não restam dúvidas', o termo 'dúvidas' desempenha a função de sujeito simples posposto ('Dúvidas não restam').\n- **Etapa 2:** O sintagma oracional preposicionado completa o substantivo abstrato de valor cognoscitivo 'dúvidas' ('dúvidas DISTO'), funcionando categoricamente como oração subordinada substantiva completiva nominal."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Examine a relação proporcional no período: 'À proporção que o debate público se polariza em torno de pautas identitárias radicais, o consenso institucional sobre temas econômicos estruturantes torna-se inviável.' A respeito da morfossintaxe do período, afirma-se:",
        "alternativas": {
            "a": "a locução 'À proporção que' atua como conectivo subordinativo proporcional que estabelece uma taxa de variação concomitante entre a radicalização política e o esfacelamento do consenso.",
            "b": "a oração destacada é coordenada sindética consecutiva por expressar o desfecho das eleições.",
            "c": "a ausência de crase na locução proporcional caracteriza desvio gramatical.",
            "d": "o verbo polarizar deveria ter sido conjugado no modo imperativo.",
            "e": "trata-se de uma oração subordinada substantiva subjetiva da polarização."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução conjuntiva 'À proporção que' estabelece uma relação matemática de dependência direta entre duas grandezas sociais variáveis (aumento da polarização versus decréscimo do consenso).\n- **Etapa 2:** Essa articulação define rigorosamente a oração subordinada adverbial proporcional, mantendo a grafia correta com crase no elemento feminino 'proporção'."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o texto: 'Os relatórios de auditoria financeira demonstraram que os diretores agiram como os pareceres da assessoria jurídica recomendavam.' As orações subordinadas que compõem o período são, na ordem de ocorrência:",
        "alternativas": {
            "a": "uma subordinada substantiva objetiva direta ('que os diretores agiram...') e uma subordinada adverbial conformativa ('como os pareceres... recomendavam').",
            "b": "duas orações coordenadas sindéticas aditivas.",
            "c": "uma subordinada adverbial causal e uma subordinada adjetiva restritiva.",
            "d": "uma subordinada substantiva subjetiva e uma subordinada comparativa.",
            "e": "uma subordinada substantiva completiva nominal e uma adverbial final."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A primeira oração subordinada completa o verbo transitivo direto 'demonstraram' ('demonstraram ISSO'), sendo substantiva objetiva direta.\n- **Etapa 2:** Dentro dessa oração, o verbo 'agiram' é complementado pelo conector 'como' com valor de 'conforme' ou 'segundo' ('conforme os pareceres recomendavam'), caracterizando uma oração subordinada adverbial conformativa."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No fragmento 'Ainda que o projeto encontre resistências parlamentares na câmara baixa, o governo insistirá em sua votação integral', a oração 'Ainda que o projeto encontre resistências...' desempenha papel de:",
        "alternativas": {
            "a": "subordinada adverbial condicional de votação.",
            "b": "subordinada adverbial concessiva, cuja função semântica é antecipar um contra-argumento factual e reafirmar a determinação política da oração principal.",
            "c": "subordinada substantiva apositiva de câmara baixa.",
            "d": "coordenada sindética adversativa com conectivo deslocado.",
            "e": "subordinada adverbial proporcional de votos."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A locução 'Ainda que' introduz uma oração subordinada adverbial concessiva com verbo no subjuntivo ('encontre').\n- **Etapa 2:** O papel discursivo da concessão é estratégico: ela admite a existência da oposição parlamentar mas esvazia sua capacidade de bloqueio, fortalecendo a firmeza da ação prometida na oração principal."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Analise a função sintática do pronome relativo 'quem' no período: 'O comitê homenageou o cientista a quem todos deviam a descoberta do tratamento inovador.' Na oração subordinada adjetiva, o pronome 'a quem' atua como:",
        "alternativas": {
            "a": "sujeito.",
            "b": "objeto direto.",
            "c": "objeto indireto do verbo deviam.",
            "d": "complemento nominal de tratamento.",
            "e": "agente da passiva oracional."
        },
        "gabarito": "c",
        "resolucao": "- **Etapa 1:** A oração subordinada adjetiva restritiva é 'a quem todos deviam a descoberta do tratamento inovador'.\n- **Etapa 2:** O verbo 'dever' é transitivo direto e indireto: 'todos' é o sujeito, 'a descoberta...' é o objeto direto e 'a quem' (substituindo o cientista preposicionado: deviam a ele) exerce internamente a função de objeto indireto."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o período: 'A taxa de evasão escolar caiu tanto durante o primeiro semestre letivo que a secretaria estadual de educação superou a meta fixada para o ano.' A respeito da oração iniciada por 'que', é correto afirmar que:",
        "alternativas": {
            "a": "é uma oração subordinada adverbial causal que gerou a queda da evasão.",
            "b": "é uma oração subordinada adverbial consecutiva que expressa o efeito ou desfecho derivado do alto grau de queda indicado pelo intensificador 'tanto'.",
            "c": "funciona como objeto direto do verbo caiu.",
            "d": "é uma oração adjetiva explicativa de evasão escolar.",
            "e": "atua como oração subordinada substantiva subjetiva da secretaria."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração principal contém o advérbio intensificador 'tanto' associado ao verbo intransitivo 'caiu'.\n- **Etapa 2:** O conectivo 'que' introduz a consequência factual gerada por essa intensidade extraordinária de queda (superação da meta), caracterizando inequivocamente a oração subordinada adverbial consecutiva."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'A defesa de que as liberdades individuais devem prevalecer sobre a censura estatal orientou o voto do ministro relator', a oração 'de que as liberdades individuais devem prevalecer...' desempenha a função de:",
        "alternativas": {
            "a": "objeto indireto do verbo orientou.",
            "b": "complemento nominal do substantivo abstrato 'defesa'.",
            "c": "adjunto adnominal de ministro.",
            "d": "sujeito simples de orientou.",
            "e": "predicativo do objeto direto voto."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O núcleo do sujeito da oração principal é o substantivo abstrato 'A defesa' (quem defende, defende algo).\n- **Etapa 2:** O sintagma oracional preposicionado completa a valência semântica aberta por esse nome abstrato ('A defesa DISTO orientou o voto'), classificando-se como oração subordinada substantiva completiva nominal."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No texto 'O atleta competiu com desprendimento heroico, como se estivesse disputando a final de um campeonato mundial', a oração iniciada por 'como se' expressa circunstância de:",
        "alternativas": {
            "a": "conformidade com o regulamento esportivo.",
            "b": "comparação hipotética (adverbial comparativa-condicional).",
            "c": "causa de cansaço extremo.",
            "d": "consequência do preparo muscular.",
            "e": "tempo transcorrido da partida."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A locução 'como se' acompanhada do verbo no imperfeito do subjuntivo ('estivesse disputando') constrói uma analogia figurada.\n- **Etapa 2:** Trata-se de uma oração subordinada adverbial comparativa com matiz de hipótese imaginária (comparação hipotética), confrontando a conduta real com uma final de campeonato mundial."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o período: 'A expectativa dos analistas de mercado era de que os juros caíssem na reunião ordinária do comitê.' A classificação sintática da oração subordinada introduzida pela preposição e pela conjunção integrante é:",
        "alternativas": {
            "a": "subordinada substantiva objetiva indireta.",
            "b": "subordinada substantiva predicativa preposicionada.",
            "c": "subordinada substantiva completiva nominal de analistas.",
            "d": "subordinada adverbial final de redução de juros.",
            "e": "subordinada adjetiva restritiva de mercado."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O período possui como sujeito 'A expectativa dos analistas de mercado' e como verbo de ligação 'era'.\n- **Etapa 2:** A oração subordinada preenche a função de atributo do sujeito intermediado pelo verbo de ligação ('A expectativa era DISTO'), caracterizando uma oração subordinada substantiva predicativa (com preposição facultativa ou expressiva de ligação)."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Examine a frase: 'Visto que as negociações salariais não avançaram entre as categorias patronal e operária, o sindicato deflagrou a greve geral.' A oração subordinada classifica-se como:",
        "alternativas": {
            "a": "adverbial causal, cuja locução 'Visto que' explicita o motivo fático gerador da deflagração da paralisação operária.",
            "b": "adverbial consecutiva do acordo salarial.",
            "c": "adverbial concessiva de recusa patronal.",
            "d": "adverbial condicional de assembleia.",
            "e": "substantiva subjetiva de sindicato."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução conjuntiva 'Visto que' é causal clássica, equivalente a 'já que', 'como' ou 'posto que causal'.\n- **Etapa 2:** A oração expressa o evento real anterior que funcionou como causa suficiente para desencadear a greve na oração principal (oração subordinada adverbial causal)."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Em 'O projeto de lei que disciplina a inteligência artificial foi aprovado pelo plenário da câmara dos deputados', a oração 'que disciplina a inteligência artificial' é adjetiva restritiva. Sua transformação em explicativa exigiria:",
        "alternativas": {
            "a": "a substituição do pronome que pelo pronome cujo.",
            "b": "o isolamento obrigatório da oração adjetiva entre vírgulas ('O projeto de lei, que disciplina a inteligência artificial, foi aprovado...'), passando a atribuir a disciplina da IA como explicação universal e unívoca daquele projeto.",
            "c": "a troca do verbo disciplina por disciplinasse no modo subjuntivo.",
            "d": "a introdução da locução prepositiva a fim de que.",
            "e": "a eliminação do agente da passiva câmara dos deputados."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração original restringe a aprovação a um projeto específico entre vários (aquele que disciplina a inteligência artificial, sem vírgulas).\n- **Etapa 2:** A inserção das duas vírgulas ('O projeto de lei, que disciplina..., foi aprovado') converte a oração em subordinada adjetiva explicativa, tratando o conteúdo como um esclarecimento apositivo sobre um projeto já pré-definido e único no contexto."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "No fragmento 'A jovem pesquisadora realizou testes bioquímicos minuciosos para que os efeitos colaterais do medicamento fossem mapeados', a oração final cumpre a função de:",
        "alternativas": {
            "a": "objeto indireto do verbo realizar.",
            "b": "adjunto adverbial de finalidade, explicitando o objetivo ou meta pretendida com a execução dos ensaios clínicos.",
            "c": "complemento nominal de efeitos colaterais.",
            "d": "consequência incontrolável da reação química.",
            "e": "aposto explicativo de medicamento."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A locução 'para que' introduz uma oração com verbo no subjuntivo ('fossem mapeados') articulada à oração principal.\n- **Etapa 2:** Essa estrutura expressa de forma inequívoca o propósito intencional ou telos da ação de pesquisar, configurando uma oração subordinada adverbial final."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "subordinadas-substantivas-adjetivas-adverbiais",
        "enunciado": "Considere o período: 'Não obstante as empresas de tecnologia alegassem sigilo corporativo estrito, a auditoria governamental exigiu a abertura completa dos códigos-fonte dos algoritmos.' A respeito da locução 'Não obstante' e da relação subordinada expressa, é correto afirmar:",
        "alternativas": {
            "a": "atua como conjunção subordinativa concessiva (acompanhada de verbo no modo subjuntivo), veiculando um obstáculo que não impediu a exigência formulada na oração principal.",
            "b": "atua como operador coordenativo conclusivo de auditoria.",
            "c": "trata-se de uma conjunção causal equivalente a porque.",
            "d": "expressa comparação de velocidade tecnológica.",
            "e": "introduz uma oração subordinada substantiva apositiva."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução conjuntiva 'Não obstante' seguida do verbo no imperfeito do subjuntivo ('alegassem') atua como conjunção subordinativa concessiva (equivalente a 'embora', 'conquanto', 'ainda que').\n- **Etapa 2:** O papel da oração concessiva é admitir o argumento do sigilo alegado pelas empresas sem permitir que essa barreira anule o poder fiscalizatório da auditoria pública, revelando a complexidade da argumentação no período composto por subordinação."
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
    
    print("Distribuição de Gabarito Cap 17:", {k.upper(): v for k, v in contagem.items()})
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
    linhas.append('objeto_de_conhecimento: "Período Composto por Subordinação: Orações Subordinadas Substantivas, Adjetivas e Adverbiais"')
    linhas.append('ebook_fonte: "em-lp-c17-obj1-subordinadas-substantivas-adjetivas-adverbiais.md"')
    linhas.append('habilidades: "EM13LP02, EM13LP08"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Período Composto por Subordinação\n")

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
    linhas.append("- ROCHA LIMA, Carlos Henrique da. *Gramática Normativa da Língua Portuguesa*. 53. ed. Rio de Janeiro: José Olympio, 2016.")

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
    draft_path = os.path.join(os.path.dirname(__file__), "temp_draft_lp_em_c17.md")
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Draft salvo com sucesso em: {draft_path}")

    # 6. Chamar validador_educamob.py
    destino_final = os.path.join(
        os.path.dirname(__file__),
        "content", "medio", "volume-unico", "lingua-portuguesa",
        "cap-17-periodo-composto-subordinacao", "ebooks",
        "em-lp-c17-obj1-subordinadas-substantivas-adjetivas-adverbiais-exercicios.md"
    )
    cmd = ["python", "validador_educamob.py", draft_path, destino_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        raise RuntimeError(f"Validador falhou com exit code {res.returncode}")
    print(f"🏆 SUCESSO: Capítulo 17 100% Validado e Salvo em {destino_final}")

if __name__ == "__main__":
    validar_e_gerar()

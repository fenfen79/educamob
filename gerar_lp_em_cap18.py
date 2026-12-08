# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 18: Orações Reduzidas no Período Composto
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
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período: 'É fundamental preservar os recursos hídricos para as futuras gerações.' A oração 'preservar os recursos hídricos' caracteriza-se como reduzida de infinitivo porque:",
        "alternativas": {
            "a": "apresenta o verbo na forma nominal de infinitivo e não é introduzida por conjunção integrante.",
            "b": "possui conectivo subordinativo elíptico após o adjetivo fundamental.",
            "c": "atua como oração coordenada sindética aditiva de preservação.",
            "d": "o verbo preservar encontra-se flexionado no modo imperativo afirmativo.",
            "e": "funciona como uma oração absoluta sem predicado próprio."
        },
        "gabarito": "a",
        "resolucao": "Uma oração é classificada como reduzida quando seu verbo se encontra em uma das três formas nominais (infinitivo, gerúndio ou particípio) e não vem introduzida por conectivos gramaticais explícitos."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Ao desdobrar a oração reduzida 'Ao chegar à escola, o aluno procurou a coordenação pedagógica', obtém-se a seguinte oração desenvolvida com correlação temporal adequada:",
        "alternativas": {
            "a": "'Quando chegava à escola, o aluno procurou a coordenação.'",
            "b": "'Quando chegou à escola, o aluno procurou a coordenação pedagógica.'",
            "c": "'Caso chegue à escola, o aluno procurou a coordenação.'",
            "d": "'Para que chegasse à escola, o aluno procurou a coordenação.'",
            "e": "'Embora chegasse à escola, o aluno procurou a coordenação.'"
        },
        "gabarito": "b",
        "resolucao": "A locução prepositiva 'ao + infinitivo' expressa tempo. Como o verbo da oração principal está no pretérito perfeito ('procurou'), o desdobramento correto é 'Quando chegou à escola'."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Na frase 'A testemunha afirmou desconhecer os envolvidos no tumulto', a oração reduzida de infinitivo 'desconhecer os envolvidos no tumulto' classifica-se como:",
        "alternativas": {
            "a": "subordinada substantiva subjetiva.",
            "b": "subordinada substantiva completiva nominal.",
            "c": "subordinada substantiva objetiva direta.",
            "d": "subordinada adjetiva restritiva.",
            "e": "subordinada adverbial causal."
        },
        "gabarito": "c",
        "resolucao": "A oração completa o sentido do verbo transitivo direto 'afirmou' sem preposição ('afirmou ISSO' = 'afirmou que desconhecia'), atuando como substantiva objetiva direta reduzida de infinitivo."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Observe o período: 'Terminada a assembleia geral, os associados deixaram o auditório em silêncio.' A oração 'Terminada a assembleia geral' classifica-se como subordinada adverbial:",
        "alternativas": {
            "a": "concessiva reduzida de infinitivo.",
            "b": "causal reduzida de gerúndio.",
            "c": "temporal reduzida de particípio.",
            "d": "condicional reduzida de particípio.",
            "e": "final reduzida de gerúndio."
        },
        "gabarito": "c",
        "resolucao": "A oração apresenta o verbo na forma nominal de particípio ('Terminada') e equivale a 'Quando a assembleia geral foi terminada', caracterizando oração subordinada adverbial temporal reduzida de particípio."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Saindo da sala de reuniões, o gestor atendeu aos telefonemas urgentes', a oração reduzida de gerúndio expressa circunstância de:",
        "alternativas": {
            "a": "tempo (equivalente a 'Quando saía da sala de reuniões...').",
            "b": "consequência.",
            "c": "proporção.",
            "d": "concessão.",
            "e": "finalidade."
        },
        "gabarito": "a",
        "resolucao": "O gerúndio 'Saindo' situa cronologicamente o momento em que o gestor realizou as ligações, exercendo papel de oração subordinada adverbial temporal."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No período 'O motorista foi multado por exceder o limite de velocidade permitido na rodovia', a preposição 'por' combinada ao infinitivo estabelece valor de:",
        "alternativas": {
            "a": "causa (oração subordinada adverbial causal reduzida de infinitivo).",
            "b": "finalidade.",
            "c": "concessão.",
            "d": "condição.",
            "e": "modo."
        },
        "gabarito": "a",
        "resolucao": "A estrutura 'por + infinitivo' expressa o motivo ou razão da punição (equivale a 'porque excedeu o limite'), caracterizando oração subordinada adverbial causal reduzida de infinitivo."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Na frase 'Ele comprou um livro interessante para ler durante o fim de semana prolongado', a oração reduzida de infinitivo 'para ler durante o fim de semana' funciona como:",
        "alternativas": {
            "a": "subordinada substantiva objetiva indireta.",
            "b": "subordinada adjetiva restritiva (equivalente a 'que pudesse ler').",
            "c": "subordinada adverbial consecutiva.",
            "d": "coordenada sindética explicativa.",
            "e": "subordinada substantiva subjetiva."
        },
        "gabarito": "b",
        "resolucao": "A oração reduzida de infinitivo subordina-se diretamente ao substantivo 'livro', qualificando-o como adjunto adnominal ('livro que possa ser lido'), configurando oração subordinada adjetiva."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o enunciado: 'Os pesquisadores reuniram-se para analisar as variáveis do experimento científico.' A oração iniciada por 'para' é classificada como:",
        "alternativas": {
            "a": "adverbial causal.",
            "b": "adverbial final reduzida de infinitivo.",
            "c": "adverbial concessiva.",
            "d": "substantiva predicativa.",
            "e": "adjetiva explicativa."
        },
        "gabarito": "b",
        "resolucao": "A preposição 'para' com verbo no infinitivo expressa o objetivo, meta ou propósito da reunião (equivale a 'a fim de que analisassem'), caracterizando oração subordinada adverbial final reduzida."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Apesar de estudar com regularidade diária, o candidato não conseguiu a pontuação de corte', a locução prepositiva 'Apesar de' confere à oração reduzida o valor de:",
        "alternativas": {
            "a": "concessão (oração subordinada adverbial concessiva reduzida de infinitivo).",
            "b": "causa.",
            "c": "condição.",
            "d": "tempo.",
            "e": "conformidade."
        },
        "gabarito": "a",
        "resolucao": "'Apesar de + infinitivo' expressa uma quebra de expectativa ou contra-argumento incapaz de anular a asserção principal (equivale a 'Embora estudasse com regularidade...'), atuando como adverbial concessiva reduzida."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No período 'A persistirem essas divergências partidárias, o projeto de lei não será votado neste semestre', a expressão 'A persistirem...' expressa circunstância de:",
        "alternativas": {
            "a": "tempo.",
            "b": "condição (equivalente a 'Se persistirem essas divergências...').",
            "c": "modo.",
            "d": "consequência.",
            "e": "proporção."
        },
        "gabarito": "b",
        "resolucao": "A construção arcaica/erudita 'A + infinitivo' (no caso, flexionado 'persistirem') formula uma hipótese ou condição indispensável para o resultado futuro (adverbial condicional reduzida)."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "A respeito do infinitivo flexionado (pessoal), é obrigatório o seu emprego quando:",
        "alternativas": {
            "a": "o verbo da oração reduzida possui sujeito próprio e diferente do sujeito da oração principal.",
            "b": "o verbo compõe uma locução verbal após um verbo auxiliar.",
            "c": "o verbo vem antecedido de preposição e tem o mesmo sujeito da oração principal.",
            "d": "o verbo atua como verbo de ligação.",
            "e": "a oração reduzida expressa modo de ação imediata."
        },
        "gabarito": "a",
        "resolucao": "A flexão do infinitivo é imperativa e obrigatória quando a oração subordinada possui um sujeito próprio que difere do sujeito da oração principal, evitando ambiguidade na identificação do agente."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Assinale a alternativa em que a flexão do infinitivo constitui um erro gramatical manifesto segundo a norma padrão:",
        "alternativas": {
            "a": "'O professor deu instruções para os alunos entrarem na sala.'",
            "b": "'Os alunos devem estudarem para a prova bimestral.'",
            "c": "'Para nós alcançarmos a meta, é necessária dedicação.'",
            "d": "'O comitê permitiu aos pesquisadores realizarem a consulta.'",
            "e": "'Os deputados reuniram-se para debaterem as reformas.'"
        },
        "gabarito": "b",
        "resolucao": "Em locuções verbais ('devem estudar'), apenas o verbo auxiliar é flexionado. Flexionar o infinitivo principal ('devem estudarem') é erro grosseiro na língua padrão."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Na fala coloquial e no telemarketing, frases como 'Vou estar transferindo a sua ligação' exemplificam o vício estilístico conhecido como:",
        "alternativas": {
            "a": "gerundismo, que consiste no emprego artificial e prolixo de três verbos para indicar uma ação pontual futura.",
            "b": "anacoluto oracional.",
            "c": "silepse de número comercial.",
            "d": "particípio absoluto incorreto.",
            "e": "pleonasmo sintático arcaico."
        },
        "gabarito": "a",
        "resolucao": "O chamado gerundismo consiste na expansão artificial de locuções perifrásticas ('vou estar fazendo') para indicar ações instantâneas que deveriam ser formuladas pelo futuro simples ('vou fazer' ou 'farei')."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "A oração 'Concluído o relatório de auditoria, o gestor enviou o documento aos conselheiros' apresenta um particípio com sujeito próprio anteposto, estrutura denominada:",
        "alternativas": {
            "a": "gerúndio imperfeito.",
            "b": "particípio absoluto.",
            "c": "infinitivo pessoal substantivado.",
            "d": "aposto adjetivo reduzido.",
            "e": "predicativo do objeto direto."
        },
        "gabarito": "b",
        "resolucao": "O particípio absoluto é a construção reduzida em que o particípio possui sujeito próprio e autônomo ('o relatório de auditoria'), situando-se isolado no início do período com valor temporal/causal."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Não tendo recursos financeiros suficientes, o cidadão recorreu aos serviços da defensoria pública', a oração reduzida de gerúndio desdobra-se em:",
        "alternativas": {
            "a": "'Quando não tinha recursos financeiros suficientes...'",
            "b": "'Visto que não tinha recursos financeiros suficientes...'",
            "c": "'Embora não tivesse recursos financeiros suficientes...'",
            "d": "'Para que não tivesse recursos financeiros suficientes...'",
            "e": "'Se não tivesse recursos financeiros suficientes...'"
        },
        "gabarito": "b",
        "resolucao": "A falta de recursos é a causa motivadora do recurso à defensoria pública. O desdobramento correto é com conjunção causal ('Visto que não tinha recursos...')."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No fragmento 'A jovem atleta chorou até perder o fôlego', a forma verbal 'perder' encontra-se no infinitivo impessoal (não flexionado). O uso do infinitivo impessoal justifica-se porque:",
        "alternativas": {
            "a": "o sujeito da oração reduzida é o mesmo da oração principal ('A jovem atleta').",
            "b": "o verbo perder é impessoal na língua portuguesa.",
            "c": "trata-se de uma locução verbal de gerúndio.",
            "d": "a oração é coordenada assindética.",
            "e": "o sujeito é obrigatoriamente indeterminado."
        },
        "gabarito": "a",
        "resolucao": "Quando a oração de infinitivo regida de preposição possui o mesmo sujeito da oração principal, o padrão culto recomenda o emprego do infinitivo impessoal (não flexionado)."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Qual dos seguintes períodos apresenta uma oração subordinada substantiva apositiva reduzida de infinitivo?",
        "alternativas": {
            "a": "'O paciente mantinha um único propósito: recuperar a plena saúde física.'",
            "b": "'É urgente recuperar a plena saúde física dos pacientes.'",
            "c": "'O paciente desejava recuperar a plena saúde física rapidamente.'",
            "d": "'Ao recuperar a plena saúde física, o atleta retornou aos treinos.'",
            "e": "'Apesar de recuperar a plena saúde física, o atleta optou pela aposentadoria.'"
        },
        "gabarito": "a",
        "resolucao": "Em A, a oração 'recuperar a plena saúde física' vem após dois-pontos e explica o substantivo 'um único propósito', atuando como apositiva reduzida de infinitivo."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Na oração 'Ela andava pelas ruas da cidade cantarolando antigas canções populares', a oração reduzida de gerúndio 'cantarolando antigas canções populares' expressa circunstância de:",
        "alternativas": {
            "a": "modo ou simultaneidade da ação de andar.",
            "b": "causa de andar pelas ruas.",
            "c": "consequência do cansaço urbano.",
            "d": "finalidade do passeio.",
            "e": "tempo transcorrido da música."
        },
        "gabarito": "a",
        "resolucao": "O gerúndio expressa a maneira pela qual a ação de andar se desenvolvia e indica concomitância/simultaneidade de ações (adverbial de modo/simultaneidade)."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'O parecer técnico elaborado pela comissão especial de juristas foi publicado no diário oficial', a oração 'elaborado pela comissão especial de juristas' é:",
        "alternativas": {
            "a": "reduzida de particípio com função adjetiva restritiva (equivalente a 'que foi elaborado...').",
            "b": "reduzida de infinitivo de valor final.",
            "c": "reduzida de gerúndio de valor causal.",
            "d": "substantiva completiva nominal.",
            "e": "coordenada sindética explicativa."
        },
        "gabarito": "a",
        "resolucao": "A oração reduzida de particípio subordina-se ao substantivo 'parecer técnico', funcionando como adjunto adnominal adjetivo ('parecer que fora elaborado pela comissão')."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período: 'A equipe trabalhou sem descansar durante todo o fim de semana.' A oração reduzida 'sem descansar' expressa:",
        "alternativas": {
            "a": "modo ou condição de trabalho.",
            "b": "finalidade da equipe.",
            "c": "tempo futuro.",
            "d": "consequência do descanso.",
            "e": "comparação de esforço."
        },
        "gabarito": "a",
        "resolucao": "A construção 'sem + infinitivo' indica o modo contínuo ou a ausência de interrupção (circunstância de modo/condição) com que o trabalho foi realizado."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Analise a ambiguidade sintática provocada pelo gerúndio no enunciado:\n'O policial avistou o suspeito pulando o muro do condomínio.'\nSobre esse período, a crítica textual aponta que:",
        "alternativas": {
            "a": "o período é perfeitamente claro e atribui a ação de pular exclusivamente ao policial.",
            "b": "ocorre anfibologia (duplo sentido), pois não se pode definir se quem pulava o muro era o policial (sujeito) ou o suspeito (objeto direto).",
            "c": "trata-se de uma oração subordinada substantiva subjetiva truncada por vírgula.",
            "d": "o gerúndio deveria ter sido flexionado no plural para concordar com condomínio.",
            "e": "o verbo avistar é intransitivo e não admite complementos oracionais."
        },
        "gabarito": "b",
        "resolucao": "A colocação da oração reduzida de gerúndio no fim do período gera ambiguidade referencial: tanto pode qualificar o sujeito ('O policial, pulando o muro, avistou...') quanto o objeto ('...o suspeito que pulava o muro')."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No contexto dos verbos causativos e sensitivos (*mandar, fazer, deixar, ver, ouvir, sentir*), a sintaxe do infinitivo apresenta particularidades. Observe a frase:\n'O diretor mandou os estagiários sair mais cedo.'\nQuanto à ausência de flexão no verbo 'sair', a explicação gramatical rigorosa é:",
        "alternativas": {
            "a": "trata-se de um erro da linguagem oral que deveria ser corrigido para 'saírem'.",
            "b": "diante de verbos causativos acompanhados de sujeito acusativo ('os estagiários'), a norma culta tradicional consagra o infinitivo impessoal (não flexionado: 'sair').",
            "c": "o verbo sair concordou com o núcleo diretor por atração sintática.",
            "d": "o infinitivo não admite flexão em nenhuma hipótese na língua portuguesa.",
            "e": "a oração é impessoal e não possui sujeito determinado."
        },
        "gabarito": "b",
        "resolucao": "Com verbos causativos e sensitivos, o termo 'os estagiários' atua como objeto direto do verbo principal e sujeito acusativo do infinitivo, sendo consagrado o infinitivo não flexionado ('mandou-os sair')."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Examine a transposição da oração reduzida para a desenvolvida no seguinte excerto:\n'Apesar de haver divergências profundas entre os relatores, o parecer foi votado.'\nO desdobramento sintático correto e harmônico desse período é:",
        "alternativas": {
            "a": "'Embora houvessem divergências profundas entre os relatores, o parecer foi votado.'",
            "b": "'Embora houvesse divergências profundas entre os relatores, o parecer foi votado.'",
            "c": "'Porque havia divergências profundas entre os relatores, o parecer foi votado.'",
            "d": "'Para que houvesse divergências profundas entre os relatores, o parecer foi votado.'",
            "e": "'Se houvessem divergências profundas entre os relatores, o parecer foi votado.'"
        },
        "gabarito": "b",
        "resolucao": "A locução 'Apesar de' desdobra-se na conjunção concessiva 'Embora'. Como o verbo 'haver' no sentido de existir é impessoal, ele deve permanecer rigorosamente no singular ('Embora houvesse divergências...')."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período: 'Para os alunos compreenderem a matéria complexa, o docente elaborou mapas conceituais.' O emprego do infinitivo flexionado 'compreenderem' justifica-se porque:",
        "alternativas": {
            "a": "o sujeito do infinitivo ('os alunos') está explícito e anteposto ao verbo, sendo diferente do sujeito da oração principal ('o docente').",
            "b": "trata-se de uma locução verbal obrigatória de terceira pessoa.",
            "c": "o verbo compreender rege complemento indireto de matéria.",
            "d": "a oração atua como sujeito paciente da voz passiva.",
            "e": "a preposição 'para' atrai a flexão plural de forma facultativa."
        },
        "gabarito": "a",
        "resolucao": "A flexão do infinitivo ('compreenderem') é imperativa porque seu sujeito ('os alunos') é diferente do sujeito da oração principal ('o docente') e encontra-se expressamente anteposto ao verbo na oração reduzida."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No texto 'Superadas as dificuldades orçamentárias iniciais, a diretoria iniciou a contratação de novos especialistas', o termo 'Superadas as dificuldades orçamentárias iniciais' constitui um particípio absoluto. Essa construção caracteriza-se por:",
        "alternativas": {
            "a": "ter sujeito próprio e autônomo ('as dificuldades orçamentárias iniciais') isolado por vírgula no início do período, equivalendo a uma oração temporal.",
            "b": "funcionar como predicativo do sujeito diretoria.",
            "c": "ser uma oração adjetiva explicativa sem pronome relativo.",
            "d": "apresentar verbo impessoal desprovido de sujeito.",
            "e": "expressar uma oração coordenada sindética adversativa."
        },
        "gabarito": "a",
        "resolucao": "O particípio absoluto é herdeiro do ablativo absoluto latino: a oração de particípio possui sujeito próprio ('as dificuldades...'), diferente do sujeito da oração principal ('a diretoria'), abrindo o período com valor adverbial temporal."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Analise a função da oração reduzida em 'O réu manifestou a intenção de colaborar com as investigações policiais'. A oração 'de colaborar com as investigações policiais' classifica-se como:",
        "alternativas": {
            "a": "substantiva completiva nominal, completando o substantivo abstrato intenção.",
            "b": "substantiva objetiva indireta do verbo manifestou.",
            "c": "adjetiva restritiva de investigações.",
            "d": "adverbial causal de colaboração.",
            "e": "substantiva subjetiva de réu."
        },
        "gabarito": "a",
        "resolucao": "A oração reduzida de infinitivo completa o substantivo abstrato 'intenção' presente no objeto direto ('intenção DISTO'), atuando como oração subordinada substantiva completiva nominal."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Mesmo sabendo dos riscos da travessia marítima, os marinheiros zarparam do porto', a oração reduzida de gerúndio exerce papel de:",
        "alternativas": {
            "a": "adverbial concessiva (equivalente a 'Embora soubessem dos riscos...').",
            "b": "adverbial causal de partida.",
            "c": "adverbial condicional de viagem.",
            "d": "adjetiva explicativa de marinheiros.",
            "e": "substantiva objetiva direta."
        },
        "gabarito": "a",
        "resolucao": "O termo 'Mesmo' associado ao gerúndio 'sabendo' explicita uma oposição que não anula a ação principal ('Embora soubessem...'), configurando oração subordinada adverbial concessiva reduzida."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período: 'A persistir o desmatamento na Amazônia, o regime de chuvas do Centro-Oeste sofrerá alterações severas.' Ao desdobrar a oração condicional reduzida, obtém-se:",
        "alternativas": {
            "a": "'Quando persistir o desmatamento...'",
            "b": "'Se persistir o desmatamento na Amazônia...'",
            "c": "'Embora persista o desmatamento...'",
            "d": "'Para que persista o desmatamento...'",
            "e": "'À medida que persista o desmatamento...'"
        },
        "gabarito": "b",
        "resolucao": "A estrutura 'A + infinitivo' expressa condição hipotética no futuro, desdobrando-se com a conjunção condicional 'se' e o verbo no futuro do subjuntivo: 'Se persistir o desmatamento...'"
    },
    {
        "id": "q29",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No texto 'O atleta treinou exaustivamente a ponto de desmaiar na linha de chegada', a oração reduzida de infinitivo introduzida por 'a ponto de' classifica-se como:",
        "alternativas": {
            "a": "adverbial consecutiva.",
            "b": "adverbial final.",
            "c": "adverbial proporcional.",
            "d": "substantiva predicativa.",
            "e": "adjetiva explicativa."
        },
        "gabarito": "a",
        "resolucao": "A locução prepositiva 'a ponto de + infinitivo' indica o resultado extremo ou a consequência da intensidade do treino (equivale a 'tanto que desmaiou'), sendo adverbial consecutiva reduzida."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Assinale a opção em que a oração destacada é subordinada adjetiva reduzida de infinitivo:",
        "alternativas": {
            "a": "'É necessário comprar novos equipamentos hospitalares.'",
            "b": "'Ele não tinha nenhum motivo **para desconfiar dos parceiros**.'",
            "c": "'Ao terminar o discurso, o orador foi ovacionado.'",
            "d": "'O jovem confessou ter cometido o equívoco.'",
            "e": "'Os funcionários saíram da fábrica sem reclamar.'"
        },
        "gabarito": "b",
        "resolucao": "Em B, a oração 'para desconfiar dos parceiros' completa e restringe o substantivo 'motivo' (equivale a 'motivo que justificasse desconfiar'), exercendo função adjetiva de adjunto adnominal."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Os deputados aprovaram a medida provisória acreditando na rápida recuperação da economia', a oração reduzida de gerúndio desempenha papel de:",
        "alternativas": {
            "a": "adverbial causal (equivalente a 'porque acreditavam na rápida recuperação...').",
            "b": "adverbial consecutiva de votação.",
            "c": "substantiva subjetiva de deputados.",
            "d": "adjetiva explicativa de medida.",
            "e": "coordenada conclusiva."
        },
        "gabarito": "a",
        "resolucao": "A crença na recuperação econômica é a causa ou motivação que levou os parlamentares a votarem favoravelmente, atuando a oração reduzida de gerúndio como adverbial causal."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período: 'Não convém aos administradores públicos tomarem decisões sem respaldo técnico.' Sobre a flexão do infinitivo 'tomarem', a avaliação gramatical correta é:",
        "alternativas": {
            "a": "a flexão é permitida para dar ênfase ao agente plural ('os administradores'), embora o infinitivo impessoal 'tomar' seja a forma preferencial da tradição gramatical para orações subjetivas.",
            "b": "trata-se de um erro que invalida a oração perante a norma padrão.",
            "c": "a flexão do infinitivo é proibida porque o verbo convém está no singular.",
            "d": "o verbo tomarem concorda com o predicativo técnico.",
            "e": "o termo administradores públicos funciona como objeto direto acusativo."
        },
        "gabarito": "a",
        "resolucao": "Em orações subjetivas com sujeito oracional, a norma culta prefere o infinitivo impessoal ('convém tomar'), mas aceita a flexão enfática ('tomarem') quando se deseja evidenciar o agente plural do termo preposicionado ('aos administradores')."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No fragmento 'Aprovada pelo plenário do Senado, a lei seguiu para a sanção presidencial', a oração reduzida de particípio equivale sintaticamente a:",
        "alternativas": {
            "a": "'Assim que foi aprovada pelo plenário do Senado...'",
            "b": "'Para que fosse aprovada pelo plenário do Senado...'",
            "c": "'Embora fosse aprovada pelo plenário do Senado...'",
            "d": "'Se fosse aprovada pelo plenário do Senado...'",
            "e": "'À proporção que era aprovada pelo plenário do Senado...'"
        },
        "gabarito": "a",
        "resolucao": "O particípio 'Aprovada' expressa o marco temporal de consumação do ato legislativo antecedente à sanção, desdobrando-se em oração adverbial temporal ('Assim que foi aprovada...')."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Ela estava certa de conseguir a aprovação no exame de suficiência', a oração reduzida de infinitivo exerce o papel de:",
        "alternativas": {
            "a": "completiva nominal do adjetivo 'certa'.",
            "b": "objetiva indireta do verbo estava.",
            "c": "predicativa de exame.",
            "d": "adverbial causal de aprovação.",
            "e": "sujeito oracional de suficiência."
        },
        "gabarito": "a",
        "resolucao": "A oração preposicionada 'de conseguir a aprovação' completa o adjetivo 'certa' (certa DISTO), caracterizando oração subordinada substantiva completiva nominal reduzida de infinitivo."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Analise a construção: 'O conferencista falou durante duas horas sem consultar seus apontamentos teóricos.' A oração 'sem consultar seus apontamentos teóricos' atua como:",
        "alternativas": {
            "a": "adverbial de modo reduzida de infinitivo.",
            "b": "adverbial consecutiva de tempo.",
            "c": "adjetiva restritiva de conferencista.",
            "d": "substantiva objetiva direta.",
            "e": "coordenada assindética negativa."
        },
        "gabarito": "a",
        "resolucao": "'Sem + infinitivo' exprime o modo ou a maneira autônoma com que a exposição oral foi conduzida (adverbial de modo reduzida de infinitivo)."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No período 'O réu confessou ter desviado os recursos da instituição pública', a forma verbal composta 'ter desviado' constitui uma oração reduzida de:",
        "alternativas": {
            "a": "infinitivo composto com função substantiva objetiva direta.",
            "b": "particípio absoluto de valor causal.",
            "c": "gerúndio pretérito de desvio.",
            "d": "adjetiva restritiva de réu.",
            "e": "substantiva subjetiva impessoal."
        },
        "gabarito": "a",
        "resolucao": "Trata-se de um infinitivo composto ('ter desviado') que completa o verbo transitivo direto 'confessou' ('confessou ISSO'), atuando como oração subordinada substantiva objetiva direta reduzida."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere a frase: 'Ele não tinha forças para lutar contra a doença.' A oração reduzida 'para lutar contra a doença' classifica-se como:",
        "alternativas": {
            "a": "adjetiva restritiva subordinada ao substantivo forças.",
            "b": "adverbial causal de fraqueza.",
            "c": "substantiva subjetiva de doença.",
            "d": "adverbial proporcional de luta.",
            "e": "coordenada conclusiva."
        },
        "gabarito": "a",
        "resolucao": "A oração determina e restringe o substantivo 'forças' ('forças que fossem capazes de lutar'), atuando como oração subordinada adjetiva restritiva reduzida de infinitivo."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Visto o parecer da comissão, os senadores aprovaram a matéria', a oração reduzida de particípio 'Visto o parecer da comissão' expressa valor de:",
        "alternativas": {
            "a": "causa ou tempo (equivalente a 'Depois de verem o parecer...' ou 'Porque viram o parecer...').",
            "b": "concessão de voto.",
            "c": "proporção legislativa.",
            "d": "finalidade orçamentária.",
            "e": "modo de deliberação."
        },
        "gabarito": "a",
        "resolucao": "A oração reduzida com o particípio irregular 'Visto' exprime a circunstância temporal-causal preliminar que fundamentou a deliberação parlamentar subsequente."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No fragmento 'A diretoria da empresa estabeleceu um único objetivo: expandir a atuação no mercado externo', a oração subordinada é:",
        "alternativas": {
            "a": "substantiva apositiva reduzida de infinitivo.",
            "b": "substantiva predicativa de diretoria.",
            "c": "adverbial final de mercado.",
            "d": "adjetiva explicativa de objetivo.",
            "e": "substantiva objetiva direta."
        },
        "gabarito": "a",
        "resolucao": "A oração que sucede os dois-pontos explica e desdobra o substantivo 'um único objetivo', funcionando como substantiva apositiva reduzida de infinitivo."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Assinale a opção em que a substituição da oração desenvolvida por uma oração reduzida de infinitivo foi realizada com correção gramatical estrita:",
        "alternativas": {
            "a": "'Para que os jovens compreendam o texto' $\\to$ 'Para os jovens compreenderem o texto'.",
            "b": "'Para que os jovens compreendam o texto' $\\to$ 'Para os jovens compreender o texto'.",
            "c": "'Embora os jovens compreendam o texto' $\\to$ 'Apesar os jovens compreender'.",
            "d": "'Quando os jovens compreendem o texto' $\\to$ 'Ao os jovens compreenderem'.",
            "e": "'Se os jovens compreenderem o texto' $\\to$ 'Sem os jovens compreender'."
        },
        "gabarito": "a",
        "resolucao": "Como o sujeito 'os jovens' é explícito e anteposto ao verbo da oração reduzida, o infinitivo deve ser obrigatoriamente flexionado no plural: 'Para os jovens compreenderem o texto'."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - Resolução em Duas Etapas
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No primeiro capítulo de 'Memórias Póstumas de Brás Cubas', de Machado de Assis, lê-se: 'Expulsa a melancolia, tratei de saborear com lentidão os deleites da vida mundana na corte fluminense.' A análise da estrutura sintática e do papel estilístico da oração destacada comprova que:",
        "alternativas": {
            "a": "trata-se de uma oração subordinada adjetiva restritiva de corte fluminense.",
            "b": "trata-se de uma oração subordinada adverbial temporal reduzida de particípio (particípio absoluto com sujeito próprio 'a melancolia'), cuja brevidade sintática mimetiza a rápida e irônica transição do narrador do estado de pesar para a busca do prazer terreno.",
            "c": "é uma oração coordenada assindética que introduz anacoluto machadiano.",
            "d": "o verbo expulsar atua como verbo de ligação com predicativo melancolia.",
            "e": "o termo melancolia atua como objeto direto de tratei de saborear."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração 'Expulsa a melancolia' possui o verbo no particípio e traz sujeito autônomo ('a melancolia'), desdobrando-se em 'Assim que a melancolia foi expulsa...' (adverbial temporal reduzida de particípio / particípio absoluto).\n- **Etapa 2:** Sob a ótica discursiva de Machado de Assis, compactar a superação do luto em uma oração reduzida de duas palavras expõe a superficialidade afetiva e o cinismo elegante de Brás Cubas, que liquida a dor existencial com um simples estalar de dedos narrativo."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período inicial de uma proposta de intervenção social nota 1000 na Redação do ENEM: 'Para assegurar a efetiva inclusão dos povos originários, é dever inadiável do Ministério dos Povos Indígenas demarcar as terras ancestrais e fiscalizar as reservas ambientais.' A análise da oração reduzida inicial aponta:",
        "alternativas": {
            "a": "uma oração subordinada adverbial final reduzida de infinitivo, cuja concisão alivia a densidade sintática e permite ao redator reservar espaço discursivo para o detalhamento dos agentes e dos meios de execução da intervenção.",
            "b": "uma oração subordinada substantiva subjetiva da demarcação.",
            "c": "uma oração subordinada adverbial causal que expressa o atraso nas demarcações.",
            "d": "uma oração coordenada sindética conclusiva de fiscalização.",
            "e": "um período truncado que fere a Competência I do ENEM."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A oração 'Para assegurar a efetiva inclusão...' desdobra-se em 'A fim de que se assegure a efetiva inclusão...' (adverbial final reduzida de infinitivo).\n- **Etapa 2:** No gênero dissertativo-argumentativo do ENEM, abrir o parágrafo conclusivo com uma reduzida de finalidade compacta o efeito social pretendido, liberando espaço textual e tokens para detalhar os cinco elementos mandatários avaliados na Competência V (agente, ação, modo/meio, efeito e detalhamento)."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Examine a ambiguidade no seguinte laudo pericial: 'O delegado surpreendeu o perito fotografando a cena do crime.' A respeito dessa construção e de sua reformulação na linguagem técnica forense, afirma-se:",
        "alternativas": {
            "a": "a oração reduzida de gerúndio no final do período gera anfibologia referencial, pois não se pode determinar se quem fotografava a cena era o delegado ou o perito criminal.",
            "b": "a frase é plenamente unívoca, atribuindo a fotografia obrigatoriamente ao perito criminal.",
            "c": "a ambiguidade decorre do emprego do pretérito perfeito no verbo surpreender.",
            "d": "o problema resolve-se simplesmente colocando uma vírgula antes do verbo fotografando.",
            "e": "trata-se de uma oração subordinada substantiva objetiva indireta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A oração reduzida de gerúndio 'fotografando a cena do crime' colocada imediatamente após dois substantivos humanos gera ambiguidade sintática clássica (anfibologia).\n- **Etapa 2:** Na redação pericial e jurídica formal, a desambiguação exige reestruturação: se quem fotografava era o perito, desdobra-se em adjetiva ('...o perito que fotografava a cena'); se quem fotografava era o delegado, antepõe-se o gerúndio ('Fotografando a cena do crime, o delegado surpreendeu o perito')."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período: 'Superados os entraves burocráticos pelas partes contratantes, o consórcio internacional assinou o memorando de entendimento.' A dissecação da estrutura reduzida comprova que:",
        "alternativas": {
            "a": "o particípio 'Superados' concorda em gênero e número com seu sujeito próprio ('os entraves burocráticos'), configurando um particípio absoluto de valor adverbial temporal-causal.",
            "b": "o termo 'Superados' atua como adjetivo qualificativo do consórcio internacional.",
            "c": "a oração reduzida funciona como objeto direto do verbo assinar.",
            "d": "o termo 'pelas partes contratantes' é adjunto adverbial de lugar contratual.",
            "e": "trata-se de uma oração subordinada substantiva subjetiva passiva."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A oração 'Superados os entraves burocráticos pelas partes contratantes' é formada por verbo no particípio ('Superados') associado a sujeito autônomo ('os entraves burocráticos') e agente da passiva ('pelas partes contratantes').\n- **Etapa 2:** Essa independência sintática interna em relação ao sujeito da principal ('o consórcio') caracteriza a estrutura clássica do particípio absoluto, equivalendo ao desdobramento 'Depois que os entraves burocráticos foram superados pelas partes...'."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'A persistirem os atuais índices de emissão de gases do efeito estufa, o aumento da temperatura média global ultrapassará o limite estipulado no Acordo de Paris', a oração reduzida inicial expressa:",
        "alternativas": {
            "a": "uma relação de causa objetiva já consumada no presente histórico.",
            "b": "uma condição hipotética formal (oração subordinada adverbial condicional reduzida de infinitivo flexionado), articulada com a prótase no subjuntivo ('Se persistirem...') e a apódose no futuro ('ultrapassará').",
            "c": "uma concessão de conferência climática internacional.",
            "d": "uma proporcionalidade linear entre gases e temperatura.",
            "e": "uma oração coordenada sindética conclusiva invertida."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A construção 'A + infinitivo flexionado' ('A persistirem...') opera como marcador de hipótese ou condição mandatória no registro formal culto.\n- **Etapa 2:** O desdobramento revela uma estrutura condicional clássica (prótase 'Se persistirem os índices...' articulada à apódose 'o aumento ultrapassará...'), confirmando a classificação como adverbial condicional reduzida de infinitivo."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No romance 'Vidas Secas', de Graciliano Ramos, relata-se: 'Fabiano sentou-se na calçada, olhando as estrelas que cintilavam no céu seco do sertão.' A oração 'olhando as estrelas...' desempenha a função de:",
        "alternativas": {
            "a": "subordinada substantiva objetiva direta de sentou-se.",
            "b": "subordinada adverbial de modo e simultaneidade reduzida de gerúndio, descrevendo o estado contemplativo que acompanha a ação de sentar-se na poeira sertaneja.",
            "c": "coordenada assindética adversativa de contemplação.",
            "d": "subordinada adjetiva restritiva de calçada.",
            "e": "subordinada adverbial consecutiva de cansaço."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração 'olhando as estrelas...' traz o verbo na forma de gerúndio e vincula-se ao verbo 'sentou-se' da oração principal.\n- **Etapa 2:** Ela qualifica o modo como o vaqueiro se porta fisicamente e demarca a concomitância da ação contemplativa no silêncio da noite sertaneja, atuando como oração subordinada adverbial de modo/simultaneidade reduzida de gerúndio."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Analise a regência e a adequação do desdobramento temporal no período: 'Ao concluir o doutorado em física quântica em 2020, a jovem cientista recebeu convite para chefiar um laboratório no exterior.' Ao desdobrar a oração temporal, a forma verbal resultante deve ser:",
        "alternativas": {
            "a": "'conclui' (presente do indicativo).",
            "b": "'concluiu' (pretérito perfeito do indicativo), em obediência à correlação temporal estrita com a oração principal ('recebeu').",
            "c": "'concluía' (pretérito imperfeito do indicativo).",
            "d": "'concluiria' (futuro do pretérito).",
            "e": "'concluísse' (pretérito imperfeito do subjuntivo)."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** A oração principal apresenta a forma verbal 'recebeu' conjugada no pretérito perfeito do indicativo, situando o fato pontualmente em 2020.\n- **Etapa 2:** O desdobramento da oração de infinitivo 'Ao concluir...' deve harmonizar-se com essa cronologia acabada segundo as regras de consecutio temporum: 'Quando concluiu o doutorado em física quântica em 2020...' (pretérito perfeito do indicativo)."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere a frase: 'O tribunal de contas determinou aos gestores públicos prestarem esclarecimentos sobre o superfaturamento das obras viárias.' A flexão do infinitivo 'prestarem' justifica-se gramaticalmente porque:",
        "alternativas": {
            "a": "o sujeito do infinitivo é diferente do sujeito da oração principal ('O tribunal') e corresponde ao termo plural beneficiário ('aos gestores públicos'), sendo a flexão empregada para tornar clara e inequívoca a autoria da obrigação cívica.",
            "b": "o verbo determinar rege obrigatoriamente a voz passiva no infinitivo.",
            "c": "trata-se de uma locução verbal de dever imperativo.",
            "d": "o infinitivo flexionado concorda com o substantivo obras viárias.",
            "e": "a gramática normativa proíbe o uso do infinitivo não flexionado após a preposição a."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Na oração principal, o sujeito é 'O tribunal de contas' (singular); a ação de prestar esclarecimentos deve ser cumprida pelos 'gestores públicos' (plural).\n- **Etapa 2:** A flexão pessoal do infinitivo ('prestarem') é plenamente legítima e recomendada pela norma culta para afastar qualquer dúvida interpretação textual sobre quem deve prestar os esclarecimentos determinados pelo órgão de controle."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'A despeito de haver enfrentado forte oposição parlamentar na câmara dos deputados, a reforma previdenciária foi finalmente promulgada', a oração reduzida composta apresenta valor semântico de:",
        "alternativas": {
            "a": "concessão pretérita (equivalente a 'Embora tivesse enfrentado...').",
            "b": "causa da promulgação da lei.",
            "c": "consequência do debate parlamentar.",
            "d": "condição irrevogável de reforma.",
            "e": "proporcionalidade de emendas constitucionais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução prepositiva 'A despeito de' é marcadamente concessiva (equivale a 'apesar de', 'não obstante').\n- **Etapa 2:** O infinitivo composto 'haver enfrentado' denota ação anterior consumada no passado em relação à promulgação; seu desdobramento formal é 'Embora tivesse enfrentado forte oposição parlamentar...' (concessiva pretérita)."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Analise a construção jurídica: 'Julgada improcedente a ação civil pública pelo magistrado de piso, o ministério público interpôs recurso de apelação.' A classificação e o desdobramento da oração inicial configuram:",
        "alternativas": {
            "a": "oração subordinada adverbial temporal/causal reduzida de particípio absoluto, desdobrando-se em 'Assim que a ação civil pública foi julgada improcedente pelo magistrado de piso...'.",
            "b": "oração subordinada substantiva subjetiva com verbo em particípio.",
            "c": "oração subordinada adjetiva restritiva de ministério público.",
            "d": "oração coordenada sindética adversativa de improcedência.",
            "e": "oração subordinada adverbial condicional de apelação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A oração 'Julgada improcedente a ação civil pública pelo magistrado de piso' é um particípio absoluto com sujeito próprio ('a ação civil pública') e agente da passiva ('pelo magistrado de piso').\n- **Etapa 2:** No âmbito processual, ela demarca o marco temporal-causal decisório que abriu o prazo para o recurso do MP, desdobrando-se perfeitamente em 'Assim que a ação foi julgada improcedente...' ou 'Porque a ação foi julgada improcedente...'."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No parágrafo 'Trabalhando com método e disciplina diária, o estudante alcançará o domínio dos conteúdos mais complexos', a oração reduzida de gerúndio pode ser desdobrada com equivalência perfeita de sentido na forma:",
        "alternativas": {
            "a": "'Se trabalhar com método e disciplina diária, o estudante alcançará...'",
            "b": "'Embora trabalhe com método e disciplina diária, o estudante alcançará...'",
            "c": "'Porque trabalhou com método e disciplina diária, o estudante alcançará...'",
            "d": "'Para que trabalhasse com método e disciplina diária, o estudante alcançará...'",
            "e": "'Quando trabalhou com método e disciplina diária, o estudante alcançará...'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A oração de gerúndio vincula-se a uma oração principal cujo verbo está no futuro do presente ('alcançará').\n- **Etapa 2:** O gerúndio expressa nesse contexto uma hipótese ou condição indispensável para a obtenção do sucesso nos estudos, desdobrando-se na oração condicional 'Se trabalhar com método e disciplina diária...'."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o enunciado: 'Os manifestantes caminharam pelas avenidas centrais exigindo a revogação do decreto tarifário.' A oração reduzida de gerúndio 'exigindo a revogação do decreto tarifário' atua como:",
        "alternativas": {
            "a": "adverbial de modo e finalidade simultânea (ou coordenada aditiva implicada: 'e exigiam...').",
            "b": "substantiva completiva nominal de avenidas.",
            "c": "adjetiva explicativa de manifestantes.",
            "d": "adverbial concessiva de tarifa.",
            "e": "substantiva predicativa de decreto."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O gerúndio 'exigindo' desenvolve-se concomitantemente ao ato físico de marchar pelas ruas.\n- **Etapa 2:** Sob a análise estilística e sintática, expressa o modo e o objetivo pelo qual caminhavam, equivalendo também à coordenação aditiva de ações simultâneas ('caminharam e exigiam a revogação...')."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Não nos restava outra saída senão aceitar os termos do acordo extrajudicial', a oração reduzida de infinitivo 'aceitar os termos do acordo extrajudicial' classifica-se como:",
        "alternativas": {
            "a": "substantiva apositiva (ou subjetiva em correlação com 'outra saída').",
            "b": "adverbial consecutiva de termos.",
            "c": "adjetiva restritiva de saída.",
            "d": "adverbial proporcional de acordo.",
            "e": "substantiva objetiva direta de restava."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução 'senão' atua como conectivo de exclusão/especificação que introduz a única alternativa existente ('outra saída').\n- **Etapa 2:** A oração de infinitivo desdobra e especifica qual é essa saída única, exercendo a função de aposto explicativo do termo antecedente (substantiva apositiva reduzida de infinitivo)."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Examine a frase: 'O candidato discursou com vigor a ponto de emocionar os eleitores mais céticos da comarca.' A respeito da locução 'a ponto de emocionar', afirma-se com rigor:",
        "alternativas": {
            "a": "é uma oração subordinada adverbial consecutiva reduzida de infinitivo, cujo desdobramento canônico é 'de modo que emocionou os eleitores mais céticos...'.",
            "b": "é uma oração subordinada adverbial final que expressa o objetivo planejado do discurso.",
            "c": "é uma oração substantiva completiva nominal de vigor.",
            "d": "trata-se de uma oração adjetiva explicativa de eleitores.",
            "e": "é uma oração coordenada sindética conclusiva com verbo impessoal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A locução prepositiva 'a ponto de' indica o grau extremo ou resultado palpável alcançado pelo vigor do discurso.\n- **Etapa 2:** Esse valor semântico define a oração subordinada adverbial consecutiva, cujo desdobramento típico emprega conectivo de consequência ('tanto que emocionou...' ou 'de modo que emocionou...')."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No texto 'Terminado o prazo fixado pelo edital de licitação, as propostas lacradas foram abertas pela comissão julgadora', a oração reduzida inicial exerce a função sintática de:",
        "alternativas": {
            "a": "adjunto adverbial de tempo da oração principal (particípio absoluto).",
            "b": "sujeito paciente de foram abertas.",
            "c": "complemento nominal de licitação.",
            "d": "adjunto adnominal de propostas lacradas.",
            "e": "predicativo do sujeito comissão julgadora."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A oração 'Terminado o prazo fixado pelo edital de licitação' traz o verbo no particípio e possui sujeito próprio ('o prazo fixado...').\n- **Etapa 2:** Modifica a oração principal situando o marco temporal indispensável que autorizou a abertura dos envelopes, atuando sintaticamente como adjunto adverbial de tempo (particípio absoluto)."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período: 'A equipe econômica elaborou novos modelos estatísticos de projeção para podermos antecipar as oscilações cambiais.' A respeito da flexão do infinitivo 'podermos', afirma-se corretamente que:",
        "alternativas": {
            "a": "é uma flexão legítima e expressiva, pois o sujeito do infinitivo ('nós', implícito) difere do sujeito da oração principal ('A equipe econômica'), permitindo identificar com clareza os agentes da antecipação.",
            "b": "constitui erro de concordância por não haver sujeito explícito na oração reduzida.",
            "c": "deveria ser obrigatoriamente impessoal por vir antecedido da preposição para.",
            "d": "o verbo poder perde sua transitividade ao ser flexionado no infinitivo.",
            "e": "a flexão é permitida apenas em poesias e textos arcaicos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O sujeito da oração principal é de 3ª pessoa do singular ('A equipe econômica'); a ação de antecipar refere-se à 1ª pessoa do plural ('nós').\n- **Etapa 2:** A flexão pessoal do infinitivo ('podermos') é um traço distintivo de precisão do português, permitindo marcar inequivocamente a mudança de sujeito sem necessidade de expressar o pronome reto."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Em 'Não dispondo de provas materiais robustas, o promotor de justiça absteve-se de oferecer a denúncia criminal', a oração reduzida de gerúndio equivale no plano do desdobramento a uma oração:",
        "alternativas": {
            "a": "subordinada adverbial causal ('Como não dispunha de provas materiais robustas...').",
            "b": "subordinada adverbial concessiva ('Embora não dispusesse de provas...').",
            "c": "subordinada adverbial temporal ('Enquanto não dispunha de provas...').",
            "d": "subordinada adjetiva restritiva de promotor.",
            "e": "subordinada substantiva objetiva direta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A ausência de elementos probatórios constitui a razão jurídica determinante pela qual o promotor não ofereceu a ação penal.\n- **Etapa 2:** Esse nexo causal faz com que o gerúndio 'Não dispondo' se desdobre exatamente em uma oração subordinada adverbial causal ('Como não dispunha...' ou 'Visto que não dispunha...')."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "No fragmento 'A jovem médica sentia a necessidade inadiável de aprofundar seus conhecimentos científicos em infectologia', a oração de infinitivo desempenha a função de:",
        "alternativas": {
            "a": "complemento nominal do substantivo abstrato 'necessidade'.",
            "b": "objeto indireto do verbo sentia.",
            "c": "adjunto adnominal de médica.",
            "d": "sujeito oracional de inadiável.",
            "e": "predicativo do objeto direto necessidade."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O termo 'necessidade' é um substantivo abstrato que rege preposição 'de' (necessidade de algo).\n- **Etapa 2:** A oração reduzida de infinitivo 'de aprofundar seus conhecimentos...' preenche a valência semântica desse nome ('necessidade DISTO'), configurando uma oração subordinada substantiva completiva nominal reduzida de infinitivo."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Considere o período: 'Mesmo avisados da iminência de um deslizamento de encosta, os moradores recusaram-se a deixar as moradias precárias.' A oração reduzida de particípio 'Mesmo avisados da iminência...' classifica-se como:",
        "alternativas": {
            "a": "adverbial concessiva (equivalente a 'Embora tivessem sido avisados...').",
            "b": "adverbial causal de perigo de deslizamento.",
            "c": "adjetiva restritiva de moradores.",
            "d": "substantiva subjetiva de moradias.",
            "e": "adverbial condicional de desocupação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** O termo 'Mesmo' reforça a ideia de contraposição e oposição lógica entre o aviso de perigo e a conduta de permanência no local.\n- **Etapa 2:** O particípio 'avisados' desdobra-se em oração com conector concessivo e verbo no subjuntivo ('Embora tivessem sido avisados...'), caracterizando oração subordinada adverbial concessiva reduzida de particípio."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "oracoes-reduzidas-desdobramento",
        "enunciado": "Na teoria linguística de George Zipf (Princípio do Menor Esforço), a recorrência de orações reduzidas na prosa literária e jornalística culta explica-se pelo fato de que:",
        "alternativas": {
            "a": "as orações reduzidas violam os cânones da gramática normativa com o propósito de empobrecer o léxico.",
            "b": "ao eliminar o excesso mecânico de conjunções integrantes e pronomes relativos ('queísmo') e recorrer a formas nominais sintéticas, o emissor transmite a máxima densidade de significado com economia formal e fluidez cognitiva, reduzindo o custo de processamento mental do leitor.",
            "c": "as formas nominais transformam qualquer período composto em uma oração coordenada sindética explicativa.",
            "d": "o infinitivo flexionado dispensa o uso de pronomes pessoais oblíquos átonos em toda a sintaxe da oração.",
            "e": "o gerúndio substitui obrigatoriamente todas as orações adjetivas explicativas da língua portuguesa."
        },
        "gabarito": "b",
        "resolucao": "- **Etapa 1:** O Princípio do Menor Esforço postula que a linguagem humana busca conciliar clareza informativa com economia de esforço fônico e estrutural.\n- **Etapa 2:** As orações reduzidas cumprem essa lei com perfeição: dispensam conectivos repetitivos (como a proliferação monótona do 'que') e utilizam a concisão das formas nominais para condensar relações lógicas complexas, conferindo agilidade, sofisticação e elegância à prosa culta."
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
    
    print("Distribuição de Gabarito Cap 18:", {k.upper(): v for k, v in contagem.items()})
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
    linhas.append('objeto_de_conhecimento: "Orações Reduzidas no Período Composto: Estrutura, Classificação, Desdobramento e Sintaxe do Infinitivo"')
    linhas.append('ebook_fonte: "em-lp-c18-obj1-reduzidas-infinitivo-gerundio-participio.md"')
    linhas.append('habilidades: "EM13LP08"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Orações Reduzidas no Período Composto\n")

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
    draft_path = os.path.join(os.path.dirname(__file__), "temp_draft_lp_em_c18.md")
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Draft salvo com sucesso em: {draft_path}")

    # 6. Chamar validador_educamob.py
    destino_final = os.path.join(
        os.path.dirname(__file__),
        "content", "medio", "volume-unico", "lingua-portuguesa",
        "cap-18-oracoes-reduzidas-desdobramento", "ebooks",
        "em-lp-c18-obj1-reduzidas-infinitivo-gerundio-participio-exercicios.md"
    )
    cmd = ["python", "validador_educamob.py", draft_path, destino_final]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        raise RuntimeError(f"Validador falhou com exit code {res.returncode}")
    print(f"🏆 SUCESSO: Capítulo 18 100% Validado e Salvo em {destino_final}")

if __name__ == "__main__":
    validar_e_gerar()

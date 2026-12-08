# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 20: Regência Verbal, Regência Nominal, Crase e Pontuação Sintática
Ensino Médio - Língua Portuguesa - Volume Único
Gabarito balanceado: exatamente 12 A, 12 B, 12 C, 12 D, 12 E (Total: 60 questões)
"""

import os
import re
import sys
import subprocess

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# Lista de 60 questões atômicas no padrão-ouro da Educamob
questoes = [
    # -------------------------------------------------------------
    # NÍVEL BÁSICO (Questões 1 a 20)
    # -------------------------------------------------------------
    {
        "id": "q01",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A relação de subordinação sintática em que um termo exige complemento mediado ou não por preposição denomina-se regência. No caso em que o termo subordinante é um verbo, trata-se de:",
        "alternativas": {
            "a": "regência verbal, em que o verbo atua como termo regente de seus complementos diretos ou indiretos.",
            "b": "regência nominal, na qual substantivos e adjetivos determinam a flexão de modo do predicado.",
            "c": "concordância nominal de gênero entre termos associados ao núcleo do sujeito.",
            "d": "colocação pronominal em posição de próclise obrigatória no período.",
            "e": "derivação parassintética na estruturação morfológica dos verbos intransitivos."
        },
        "gabarito": "a",
        "resolucao": "Quando o termo regente (aquele que exige o complemento) é uma forma verbal, estabelece-se a regência verbal. Se o termo regente for um nome (substantivo, adjetivo ou advérbio), temos a regência nominal."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O verbo 'assistir' apresenta diferentes regências conforme o sentido pretendido. Assinale a frase em que esse verbo é empregado na acepção de presenciar ou ver, seguindo a norma culta.",
        "alternativas": {
            "a": "Os jovens assistiram ao documentário sobre sustentabilidade no auditório.",
            "b": "Os jovens assistiram o documentário sobre sustentabilidade no auditório.",
            "c": "A médica assistiu ao paciente durante todo o procedimento de urgência.",
            "d": "Esse direito não assiste aos cidadãos que descumprem a lei eleitoral.",
            "e": "Nós assistimos em São Paulo durante os quatro anos da graduação."
        },
        "gabarito": "a",
        "resolucao": "No sentido de presenciar, ver ou contemplar, o verbo 'assistir' é transitivo indireto e exige a preposição 'a': 'assistiram ao documentário'. No sentido de prestar ajuda, é transitivo direto ('assistiu o paciente')."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O verbo 'visar' exige preposição 'a' quando significa ter como meta ou almejar. Assinale a opção que ilustra essa regência culta.",
        "alternativas": {
            "a": "O projeto comunitário visa à inclusão digital de idosos no bairro.",
            "b": "O projeto comunitário visa a inclusão digital de idosos no bairro.",
            "c": "O atirador de elite visou ao alvo fixado a cinquenta metros de distância.",
            "d": "O gerente visou ao cheque antes de liberar o pagamento no guichê.",
            "e": "O diretor visou aos passaportes de todos os intercambistas da escola."
        },
        "gabarito": "a",
        "resolucao": "No sentido de almejar, ter por objetivo, o verbo 'visar' é transitivo indireto regido pela preposição 'a'. Como 'inclusão' é substantivo feminino determinado, ocorre crase: 'visa à inclusão digital'."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Quanto ao verbo 'aspirar', sua transitividade muda conforme o significado. Assinale a alternativa que o emprega como transitivo direto no sentido de inalar ou respirar.",
        "alternativas": {
            "a": "O atleta aspirou o ar puro da serra antes de iniciar o treinamento matutino.",
            "b": "O atleta aspirou ao ar puro da serra antes de iniciar o treinamento matutino.",
            "c": "A jovem aspirava o cargo de pesquisadora titular no instituto de biologia.",
            "d": "Muitos cidadãos aspiram um país com menos desigualdades econômicas.",
            "e": "Os recém-formados aspiravam uma vaga de estágio na empresa internacional."
        },
        "gabarito": "a",
        "resolucao": "Com o sentido de inalar, sorver ou cheirar, o verbo 'aspirar' é transitivo direto (não rege preposição): 'aspirou o ar puro'. Quando significa desejar ou almejar, é transitivo indireto com a preposição 'a' ('aspirava ao cargo')."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Os verbos 'obedecer' e 'desobedecer' são classificados como transitivos indiretos na norma padrão. Assinale a frase que atende a essa exigência regencial.",
        "alternativas": {
            "a": "Os condutores conscientes obedecem às leis de trânsito em qualquer rodovia.",
            "b": "Os condutores conscientes obedecem as leis de trânsito em qualquer rodovia.",
            "c": "O aluno desobedeceu o regulamento interno da biblioteca ao falar alto.",
            "d": "Ninguém deve desobedecer as normas de segurança estabelecidas no laboratório.",
            "e": "Eles não obedeceram os avisos afixados nas portas das salas de aula."
        },
        "gabarito": "a",
        "resolucao": "Na norma culta, 'obedecer' e 'desobedecer' regem a preposição 'a'. Diante do substantivo feminino 'as leis', a fusão da preposição 'a' com o artigo 'as' gera crase obrigatória: 'obedecem às leis de trânsito'."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A regência nominal estabelece qual preposição relaciona um nome ao seu complemento. Assinale a frase que contém a regência correta do adjetivo 'acessível'.",
        "alternativas": {
            "a": "Os livros didáticos devem ser acessíveis a todos os estudantes da rede pública.",
            "b": "Os livros didáticos devem ser acessíveis com todos os estudantes da rede pública.",
            "c": "Os livros didáticos devem ser acessíveis em todos os estudantes da rede pública.",
            "d": "Os livros didáticos devem ser acessíveis para com todos os estudantes.",
            "e": "Os livros didáticos devem ser acessíveis sobre todos os estudantes da rede."
        },
        "gabarito": "a",
        "resolucao": "O adjetivo 'acessível' rege tradicionalmente a preposição 'a' ('acessível a alguém ou a algo'), estabelecendo conexão harmônica com o complemento nominal."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Na norma padrão, o verbo 'preferir' rejeita termos intensificadores ou conectivos comparativos como 'do que'. Assinale a formulação correta.",
        "alternativas": {
            "a": "Muitos jovens preferem a leitura reflexiva ao consumo rápido de vídeos curtos.",
            "b": "Muitos jovens preferem mais a leitura reflexiva do que vídeos curtos.",
            "c": "Muitos jovens preferem mil vezes a leitura reflexiva que os vídeos rápidos.",
            "d": "Muitos jovens preferem antes a leitura de livros do que navegar na rede.",
            "e": "Muitos jovens preferem a leitura reflexiva do que o consumo rápido de vídeos."
        },
        "gabarito": "a",
        "resolucao": "O verbo 'preferir' é transitivo direto e indireto, regendo preposição 'a' para introduzir o segundo termo: 'preferir algo A outro'. São vedadas expressões como 'mais que', 'do que' ou 'mil vezes'."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A crase é a fusão de duas vogais idênticas (preposição 'a' + artigo definido 'a'). Assinale o caso em que o uso do acento grave é estritamente proibido.",
        "alternativas": {
            "a": "Antes de substantivos masculinos, como em 'andava a pé pelo centro histórico'.",
            "b": "Antes de nomes próprios femininos que admitem artigo definido.",
            "c": "Em locuções prepositivas femininas como 'à procura de soluções'.",
            "d": "Em locuções adverbiais femininas de modo como 'às pressas'.",
            "e": "Em locuções proporcionais femininas como 'à medida que o tempo passa'."
        },
        "gabarito": "a",
        "resolucao": "Substantivos masculinos não admitem artigo definido feminino 'a'. Como não há artigo feminino para se fundir com a preposição, o uso do acento grave indicador de crase é estritamente proibido ('a pé', 'a cavalo', 'a prazo')."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Diante de verbos no infinitivo, o acento grave indicador de crase nunca deve ser utilizado. Assinale a alternativa que exemplifica o emprego correto sem crase.",
        "alternativas": {
            "a": "Os alunos começaram a escrever os rascunhos da redação no início da aula.",
            "b": "Os alunos começaram à escrever os rascunhos da redação no início da aula.",
            "c": "Eles estavam dispostos à colaborar com a organização da feira literária.",
            "d": "A professora convidou a turma à participar do debate sobre cidadania.",
            "e": "Ninguém se recusou à aceitar as diretrizes propostas pela equipe pedagógica."
        },
        "gabarito": "a",
        "resolucao": "Antes de formas verbais no infinitivo ('escrever', 'colaborar', 'participar'), não ocorre artigo definido feminino. Logo, existe apenas a preposição simples 'a', sendo vedado o acento grave."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A crase também é vedada antes da maioria dos pronomes de tratamento. Assinale a alternativa correta quanto a essa regra.",
        "alternativas": {
            "a": "Encaminhamos a Vossa Senhoria as planilhas financeiras atualizadas do mês.",
            "b": "Encaminhamos à Vossa Senhoria as planilhas financeiras atualizadas do mês.",
            "c": "Dirigimo-nos à Vossa Excelência com votos de estima e consideração pública.",
            "d": "O memorial foi entregue à Vossa Magnificência no encerramento da cerimônia.",
            "e": "Solicitamos apoio à Vossa Reverendíssima para o projeto de acolhimento social."
        },
        "gabarito": "a",
        "resolucao": "Pronomes de tratamento (como 'Vossa Senhoria', 'Vossa Excelência') rejeitam artigo definido antecedente. Sem artigo, não há contração, permanecendo apenas a preposição 'a'."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O teste clássico para verificar a ocorrência de crase diante de substantivo feminino consiste em substituir esse substantivo por um correspondente masculino. Se surgir a forma 'ao', haverá crase. Assinale a frase que confirma esse teste.",
        "alternativas": {
            "a": "O aluno dirigiu-se à secretaria. (Substituição: dirigiu-se ao departamento).",
            "b": "O aluno visitou a secretaria. (Substituição: visitou ao departamento).",
            "c": "O aluno conheceu a escola. (Substituição: conheceu ao colégio).",
            "d": "O aluno elogiou a diretora. (Substituição: elogiou ao diretor).",
            "e": "O aluno organizou a sala. (Substituição: organizou ao pátio)."
        },
        "gabarito": "a",
        "resolucao": "O verbo 'dirigir-se' exige preposição 'a' ('dirigir-se a algum lugar'). Ao substituir 'secretaria' por 'departamento', surge 'ao departamento' (preposição a + artigo o), comprovando a existência de crase no feminino: 'à secretaria'."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Com nomes de cidades ou regiões geográficas, aplica-se a rima mnemônica: 'se volto da, craseio o a; se volto de, crase para quê'. Assinale a frase correta segundo essa regra.",
        "alternativas": {
            "a": "Viajaremos à Bahia no próximo recesso escolar de fim de ano.",
            "b": "Viajaremos a Bahia no próximo recesso escolar de fim de ano.",
            "c": "Nas férias passadas, a comitiva retornou à Curitiba após o congresso.",
            "d": "Os pesquisadores foram à Brasília participar de audiência ministerial.",
            "e": "Os atletas seguiram à Campinas para a disputa do campeonato juvenil."
        },
        "gabarito": "a",
        "resolucao": "Diz-se 'volto da Bahia' (preposição de + artigo a); logo, ao usar preposição 'a', ocorre crase: 'vou à Bahia'. Por outro lado, diz-se 'volto de Curitiba', 'de Brasília', 'de Campinas' (sem artigo), portanto 'vou a Curitiba' sem crase."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A crase é facultativa diante de pronomes possessivos femininos singulares que acompanham substantivos. Assinale o período que ilustra essa faculdade gramatical.",
        "alternativas": {
            "a": "Enviei uma carta afetuosa à minha professora de literatura brasileira.",
            "b": "Enviei uma carta afetuosa à minhas professoras de literatura brasileira.",
            "c": "Enviei uma carta afetuosa à qualquer pessoa que estivesse no anfiteatro.",
            "d": "Enviei uma carta afetuosa à ela logo após a cerimônia de encerramento.",
            "e": "Enviei uma carta afetuosa à quem participou do projeto voluntário no bairro."
        },
        "gabarito": "a",
        "resolucao": "Antes de pronomes possessivos femininos no singular seguidos de substantivo ('minha professora'), o uso do artigo definido é facultativo. Logo, tanto 'à minha professora' quanto 'a minha professora' são plenamente corretas."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A vírgula desempenha papel essencial na clareza sintática do período. Assinale a frase em que a vírgula foi empregada para separar termos coordenados em uma enumeração simples.",
        "alternativas": {
            "a": "Compramos canetas, cadernos, réguas e calculadoras para o início das aulas.",
            "b": "Os alunos, estudaram com dedicação para as provas do simulado trimestral.",
            "c": "O professor explicou, que a entrega dos relatórios seria até sexta-feira.",
            "d": "Chegaram ontem à noite, todos os participantes do seminário de história.",
            "e": "A biblioteca municipal, fechou mais cedo devido à falta temporária de energia."
        },
        "gabarito": "a",
        "resolucao": "A vírgula separa elementos com a mesma função sintática dispostos em enumeração assindética ou coordenada: 'canetas, cadernos, réguas e calculadoras' (núcleos do objeto direto)."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Uma das regras mais fundamentais da pontuação sintática proíbe separar o sujeito do seu verbo por vírgula simples. Assinale a frase que comete esse desvio.",
        "alternativas": {
            "a": "Os jovens do terceiro ano do ensino médio, organizaram a feira de ciências.",
            "b": "Os jovens do terceiro ano do ensino médio organizaram a feira de ciências.",
            "c": "Ontem pela manhã, os jovens organizaram as bancadas da feira de ciências.",
            "d": "Os jovens, com entusiasmo e dedicação, organizaram a feira de ciências.",
            "e": "Na quadra central, os estudantes comemoraram o sucesso da apresentação."
        },
        "gabarito": "a",
        "resolucao": "A alternativa 'a' separa indevidamente o sujeito ('Os jovens do terceiro ano do ensino médio') de seu predicado verbal ('organizaram...') por uma vírgula simples, violando a coesão sintática primária do período."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "É vedado pelo padrão culto o emprego de vírgula separando o verbo transitivo direto de seu objeto imediato. Assinale a alternativa em que essa vedação foi respeitada.",
        "alternativas": {
            "a": "A banca examinadora divulgou o resultado oficial do concurso de redação.",
            "b": "A banca examinadora divulgou, o resultado oficial do concurso de redação.",
            "c": "A diretoria comunicou, a todos os pais sobre o calendário de reuniões.",
            "d": "Os estudantes entregaram, os formulários devidamente assinados à coordenação.",
            "e": "O comitê pedagógico aprovou, as propostas encaminhadas pelo grêmio estudantil."
        },
        "gabarito": "a",
        "resolucao": "Entre o verbo transitivo ('divulgou') e seu complemento direto ('o resultado oficial'), não se deve colocar vírgula quando estão na ordem direta sem termos intercalados."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O vocativo é um termo de chamamento que deve ser obrigatoriamente isolado por vírgula. Assinale a alternativa que exemplifica corretamente essa regra.",
        "alternativas": {
            "a": "Atenção, caros colegas, o prazo de inscrição no vestibulinho encerra-se hoje.",
            "b": "Atenção caros colegas o prazo de inscrição no vestibulinho encerra-se hoje.",
            "c": "Caros colegas o prazo de inscrição no vestibulinho encerra-se hoje sem prorrogação.",
            "d": "O prazo de inscrição no vestibulinho encerra-se hoje caros colegas de classe.",
            "e": "Encerra-se hoje caros colegas, o prazo final para a confirmação das matrículas."
        },
        "gabarito": "a",
        "resolucao": "O vocativo 'caros colegas' constitui chamamento direto ao interlocutor, não pertencendo nem ao sujeito nem ao predicado; por isso, deve ser isolado por vírgulas em qualquer posição do período."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O aposto explicativo deve ser delimitado por vírgulas no interior da oração. Assinale a frase que atende a essa exigência normativa.",
        "alternativas": {
            "a": "Machado de Assis, ilustre fundador da Academia Brasileira de Letras, nasceu no Rio.",
            "b": "Machado de Assis ilustre fundador da Academia Brasileira de Letras nasceu no Rio.",
            "c": "Machado de Assis, ilustre fundador da Academia Brasileira de Letras nasceu no Rio.",
            "d": "Machado de Assis ilustre fundador da Academia Brasileira de Letras, nasceu no Rio.",
            "e": "Machado de Assis, ilustre fundador, da Academia Brasileira de Letras nasceu no Rio."
        },
        "gabarito": "a",
        "resolucao": "O termo 'ilustre fundador da Academia Brasileira de Letras' funciona como aposto explicativo que especifica o sujeito 'Machado de Assis', devendo ser demarcado por vírgula antes e depois."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Antes de nomes próprios femininos que representam pessoas do convívio do autor, a crase é facultativa. Assinale o período que ilustra essa faculdade.",
        "alternativas": {
            "a": "Entreguei o caderno de anotações à Mariana durante o intervalo do almoço.",
            "b": "Entreguei o caderno de anotações à uma colega durante o intervalo do almoço.",
            "c": "Entreguei o caderno de anotações à ninguém durante o intervalo do almoço.",
            "d": "Entreguei o caderno de anotações à ela durante o intervalo do recreio escolar.",
            "e": "Entreguei o caderno de anotações à essa menina durante o intervalo do almoço."
        },
        "gabarito": "a",
        "resolucao": "Diante de nomes próprios femininos de pessoas conhecidas ('Mariana'), o artigo definido feminino é de uso facultativo no português brasileiro ('a Mariana' ou 'Mariana'). Assim, o uso do acento grave é opcional: 'à Mariana' ou 'a Mariana'."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP08",
        "dificuldade": "basico",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Assinale a opção em que a pontuação respeita a colocação de vírgula antes de conjunção conclusiva no término do período.",
        "alternativas": {
            "a": "O estudante revisou minuciosamente o conteúdo, portanto obteve nota máxima no teste.",
            "b": "O estudante revisou minuciosamente o conteúdo portanto, obteve nota máxima no teste.",
            "c": "O estudante, revisou minuciosamente o conteúdo portanto obteve nota máxima no teste.",
            "d": "O estudante revisou, minuciosamente o conteúdo portanto obteve nota máxima no teste.",
            "e": "O estudante revisou minuciosamente o conteúdo portanto obteve nota máxima, no teste."
        },
        "gabarito": "a",
        "resolucao": "A conjunção coordenativa conclusiva 'portanto' introduz uma oração conclusiva coordenada, devendo ser precedida de vírgula na oração assindética antecedente: 'o conteúdo, portanto obteve nota máxima'."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Os verbos 'lembrar' e 'esquecer' mudam de transitividade na forma pronominal. Assinale a frase que respeita a norma culta quanto a essa alternância.",
        "alternativas": {
            "a": "O pesquisador lembrou-se dos compromissos acadêmicos assumidos com a universidade.",
            "b": "O pesquisador lembrou dos compromissos acadêmicos assumidos com a universidade.",
            "c": "O pesquisador esqueceu dos compromissos acadêmicos assumidos com a universidade.",
            "d": "O pesquisador esqueceu-se os compromissos acadêmicos assumidos com a instituição.",
            "e": "O pesquisador se lembrou os prazos estabelecidos pelo conselho departamental."
        },
        "gabarito": "a",
        "resolucao": "Quando usados na forma pronominal ('lembrar-se', 'esquecer-se'), esses verbos são transitivos indiretos e regem a preposição 'de' ('lembrou-se dos compromissos'). Na forma não pronominal, são transitivos diretos ('lembrou os compromissos'). Misturar as regências é erro comum."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Na regência dos verbos 'pagar' e 'perdoar', a coisa funciona como objeto direto e a pessoa como objeto indireto. Assinale a alternativa correta.",
        "alternativas": {
            "a": "A instituição pagou o salário devido aos professores no último dia útil do mês.",
            "b": "A instituição pagou ao salário devido aos professores no último dia útil do mês.",
            "c": "A instituição pagou os professores o salário devido no último dia útil do mês.",
            "d": "O conselho comunitário perdoou as dívidas aos moradores inadimplentes sem juros.",
            "e": "O jovem perdoou o colega a ofensa cometida durante a discussão no intervalo."
        },
        "gabarito": "a",
        "resolucao": "Com 'pagar' e 'perdoar', o que se paga ou perdoa é objeto direto sem preposição ('o salário'), e a quem se paga ou perdoa é objeto indireto com a preposição 'a' ('aos professores')."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Os verbos 'simpatizar' e 'antipatizar' regem a preposição 'com' e não admitem pronome reflexivo na norma padrão. Assinale a opção correta.",
        "alternativas": {
            "a": "Todos os colegas de classe simpatizaram de imediato com a nova aluna.",
            "b": "Todos os colegas de classe se simpatizaram de imediato com a nova aluna.",
            "c": "A diretora se antipatizou com as reivindicações apresentadas pelo grêmio.",
            "d": "Os professores se simpatizaram das ideias inovadoras trazidas pelo palestrante.",
            "e": "Ninguém se simpatizou pelo novo formato adotado nas avaliações do curso."
        },
        "gabarito": "a",
        "resolucao": "'Simpatizar' e 'antipatizar' são verbos transitivos indiretos que regem a preposição 'com' e não são pronominais na língua culta. A forma pronominal ('se simpatizou') constitui desvio formal."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Verbos que indicam movimento com destino ('ir', 'chegar', 'voltar') regem a preposição 'a' e não a preposição 'em'. Assinale a alternativa que exemplifica a regência canônica.",
        "alternativas": {
            "a": "A comitiva de estudantes chegou à universidade nas primeiras horas da manhã.",
            "b": "A comitiva de estudantes chegou na universidade nas primeiras horas da manhã.",
            "c": "Os alunos foram no laboratório de ciências para concluir os experimentos práticos.",
            "d": "O grupo de teatro voltará no teatro municipal na próxima semana de apresentações.",
            "e": "Chegamos no colégio exatamente no momento em que o sinal de entrada tocava."
        },
        "gabarito": "a",
        "resolucao": "Na norma culta, o verbo 'chegar' rege a preposição 'a' para indicar destino. Como 'universidade' é palavra feminina com artigo, ocorre crase obrigatória: 'chegou à universidade'. O uso de 'em' ('chegou na') pertence ao registro coloquial."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O verbo 'agradar' pode ser transitivo direto ou indireto conforme o sentido. Assinale a oração em que significa ser agradável e atua como transitivo indireto regendo preposição 'a'.",
        "alternativas": {
            "a": "A nova proposta pedagógica agradou a todos os membros do conselho escolar.",
            "b": "A avó carinhosa agradava o neto nos braços para fazê-lo dormir à noite.",
            "c": "O treinador agradou os atletas com elogios sinceros após a conquista da taça.",
            "d": "A criança agradava o cãozinho de estimação com pequenas carícias no pátio.",
            "e": "A mãe agradou a filha pequena com palavras doces e abraços calorosos."
        },
        "gabarito": "a",
        "resolucao": "No sentido de comprazer, satisfazer ou ser agradável, 'agradar' é transitivo indireto com preposição 'a': 'agradou a todos'. No sentido de acariciar ou mimar, é transitivo direto ('agradava o neto')."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Diante do substantivo 'casa' (com sentido de lar próprio), não ocorre crase a menos que a palavra venha acompanhada de termo modificador determinante. Assinale a frase correta com crase.",
        "alternativas": {
            "a": "Os amigos retornaram à casa dos avós maternos para a ceia de confraternização.",
            "b": "Os amigos retornaram à casa exaustos logo após o término da maratona escolar.",
            "c": "Chegamos à casa no início da noite e fomos direto descansar nos quartos.",
            "d": "Os estudantes voltaram à casa rapidamente antes que a tempestade caísse.",
            "e": "Todos os atletas foram à casa comemorar individualmente com seus familiares."
        },
        "gabarito": "a",
        "resolucao": "A palavra 'casa' sem qualificação não admite artigo ('voltou a casa'). Contudo, quando vem acompanhada de adjunto restritivo/especificador ('casa dos avós maternos'), passa a receber artigo definido, exigindo crase: 'à casa dos avós'."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A respeito do vocábulo 'terra', quando expressa terra firme em oposição a bordo de navio ou aeronave, rejeita artigo definido. Assinale a opção que demonstra a crase correta com termo determinado.",
        "alternativas": {
            "a": "Após anos de exílio na Europa, o poeta retornou à terra dos seus antepassados.",
            "b": "Após duas semanas em alto-mar, os marinheiros finalmente desceram à terra.",
            "c": "A tripulação do cargueiro avisou que todos os passageiros voltariam à terra firme.",
            "d": "Os pescadores da colônia chegaram à terra logo nas primeiras horas do amanhecer.",
            "e": "O navio atracou no porto e os oficiais puderam enfim pisar à terra em segurança."
        },
        "gabarito": "a",
        "resolucao": "Em oposição a bordo ('mar ou ar'), 'terra' não tem artigo ('desceram a terra'). Se a palavra 'terra' estiver especificada (como terra natal, solo pátrio ou 'terra dos seus antepassados'), o artigo surge e ocorre crase: 'retornou à terra dos seus antepassados'."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Ocorre crase mesmo antes de palavra masculina quando se subentende a locução 'à moda de' ou 'à maneira de'. Assinale a alternativa que ilustra esse fato linguístico.",
        "alternativas": {
            "a": "O restaurante serviu um delicioso bife à Oswaldo Aranha no jantar temático.",
            "b": "O restaurante serviu um delicioso bife a Oswaldo Aranha no jantar temático.",
            "c": "O rapaz vestia-se a esportista quando compareceu à recepção oficial do clube.",
            "d": "O escritor redigia cartas a Camões sem utilizar figuras de linguagem arcaicas.",
            "e": "Eles passeavam a cavalo pelos arredores da histórica fazenda de café."
        },
        "gabarito": "a",
        "resolucao": "Na expressão 'à Oswaldo Aranha', a locução feminina 'à moda de' / 'à maneira de' encontra-se implícita antes do nome masculino. Como a locução subentendida é feminina, o acento grave indicador de crase é obrigatório."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A crase ocorre com os pronomes demonstrativos 'aquele(s)', 'aquela(s)', 'aquilo' sempre que o termo regente exigir preposição 'a'. Assinale a alternativa correta.",
        "alternativas": {
            "a": "A comissão dedicou atenção especial àquele relatório apresentado pelo grupo de apoio.",
            "b": "A comissão dedicou atenção especial aquele relatório apresentado pelo grupo de apoio.",
            "c": "Os alunos assistiram aquele documentário histórico sem fazer nenhuma anotação.",
            "d": "O professor elogiou àquele projeto inovador desenvolvido pelos alunos da manhã.",
            "e": "A diretora convocou àqueles professores para a reunião extraordinária de classe."
        },
        "gabarito": "a",
        "resolucao": "A expressão 'dedicou atenção especial' rege a preposição 'a' ('atenção a algo'). A contração dessa preposição com o 'a-' inicial do pronome 'aquele' resulta na forma craseada: 'àquele relatório'."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Após a preposição 'até', o uso da preposição 'a' diante de substantivos femininos determinados é facultativo. Assinale a alternativa que reflete essa possibilidade normativa.",
        "alternativas": {
            "a": "Os manifestantes caminharam pacificamente até à praça central / até a praça central.",
            "b": "Os manifestantes caminharam pacificamente até à pé / até a pé pelas avenidas.",
            "c": "Os manifestantes caminharam pacificamente até às pressas / até as pressas no centro.",
            "d": "Os manifestantes caminharam pacificamente até à falar / até a falar com o prefeito.",
            "e": "Os manifestantes caminharam pacificamente até à ele / até a ele para entregar a pauta."
        },
        "gabarito": "a",
        "resolucao": "Após a preposição 'até', a preposição 'a' pode ou não ser utilizada ('até a' ou apenas 'até'). Diante de palavra feminina determinada ('a praça'), tanto 'até à praça' quanto 'até a praça' são aceitas na norma culta."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Quando o pronome relativo 'cujo' articula termos dependentes de regência verbal, a preposição exigida pelo verbo deve antecedê-lo. Assinale a opção correta.",
        "alternativas": {
            "a": "A lei a cujos preceitos devemos estrita obediência foi promulgada no ano passado.",
            "b": "A lei cujos preceitos devemos estrita obediência a ela foi promulgada no ano passado.",
            "c": "A lei em cujos preceitos devemos estrita obediência foi promulgada recentemente.",
            "d": "A lei por cujos preceitos devemos estrita obediência foi amplamente debatida.",
            "e": "A lei sob cujos preceitos devemos estrita obediência garante direitos aos cidadãos."
        },
        "gabarito": "a",
        "resolucao": "O substantivo 'obediência' rege a preposição 'a' ('obediência a algo'). Essa preposição desloca-se obrigatoriamente para antes do pronome relativo possessivo 'cujo': 'A lei a cujos preceitos devemos obediência'."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Na construção com o pronome relativo 'que', assinale a frase em que a preposição regida pelo verbo foi empregada de acordo com o padrão formal culto.",
        "alternativas": {
            "a": "Estes são os princípios éticos de que nunca devemos nos esquecer na vida pública.",
            "b": "Estes são os princípios éticos que nunca devemos nos esquecer na vida pública.",
            "c": "Estes são os princípios éticos a que nunca devemos nos esquecer na vida pública.",
            "d": "Estes são os princípios éticos em que nunca devemos nos esquecer na vida comunitária.",
            "e": "Estes são os princípios éticos com que nunca devemos nos esquecer nos julgamentos."
        },
        "gabarito": "a",
        "resolucao": "O verbo pronominal 'esquecer-se' é transitivo indireto e rege a preposição 'de' ('esquecer-se de algo'). Essa preposição deve anteceder o pronome relativo 'que': 'de que nunca devemos nos esquecer'."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O adjunto adverbial de extensão considerável, quando anteposto ou intercalado na oração, exige vírgula. Assinale a frase que respeita essa regra.",
        "alternativas": {
            "a": "Durante as primeiras semanas do mês de janeiro, os atletas treinaram intensamente.",
            "b": "Durante as primeiras semanas do mês de janeiro os atletas treinaram intensamente.",
            "c": "Os atletas treinaram intensamente durante, as primeiras semanas do mês de janeiro.",
            "d": "Os atletas durante as primeiras semanas do mês de janeiro, treinaram com dedicação.",
            "e": "Durante, as primeiras semanas do mês de janeiro os atletas treinaram no ginásio."
        },
        "gabarito": "a",
        "resolucao": "Adjuntos adverbiais de longa extensão deslocados para o início do período ('Durante as primeiras semanas do mês de janeiro') demandam obrigatoriamente a vírgula para delimitar o bloco circunstancial."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A vírgula antecedendo conjunções adversativas ('mas', 'porém', 'contudo') é de emprego obrigatório no período composto. Assinale a oração pontuada de forma correta.",
        "alternativas": {
            "a": "Eles se esforçaram bastante nos treinos diários, mas não alcançaram o índice olímpico.",
            "b": "Eles se esforçaram bastante nos treinos diários mas, não alcançaram o índice olímpico.",
            "c": "Eles se esforçaram bastante nos treinos diários mas não alcançaram, o índice olímpico.",
            "d": "Eles se esforçaram, bastante nos treinos diários mas não alcançaram o índice olímpico.",
            "e": "Eles se esforçaram bastante, nos treinos diários mas não alcançaram índice esportivo."
        },
        "gabarito": "a",
        "resolucao": "A conjunção adversativa 'mas' que introduz a oração coordenada sindética adversativa deve ser precedida de vírgula ('nos treinos diários, mas não alcançaram'). Não se coloca vírgula após o 'mas'."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A conjunção explicativa 'pois', quando precede o verbo da oração coordenada, é antecedida de vírgula. Assinale a frase que retrata essa estrutura.",
        "alternativas": {
            "a": "Leve o agasalho antes de sair de casa, pois a temperatura cairá bastante à noite.",
            "b": "Leve o agasalho antes de sair de casa pois, a temperatura cairá bastante à noite.",
            "c": "Leve o agasalho, antes de sair de casa pois a temperatura cairá bastante à noite.",
            "d": "Leve o agasalho antes de sair de casa pois a temperatura, cairá bastante à noite.",
            "e": "Leve o agasalho antes de sair de casa, pois, a temperatura cairá bastante à noite."
        },
        "gabarito": "a",
        "resolucao": "Com valor explicativo ou causal, a conjunção 'pois' vem antes do verbo da oração que encabeça e deve ser precedida por vírgula simples ('de casa, pois a temperatura')."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O emprego de vírgula antes da conjunção aditiva 'e' é recomendado quando as orações coordenadas possuem sujeitos diferentes. Assinale a frase que exemplifica essa regra.",
        "alternativas": {
            "a": "O professor explicou o teorema no quadro, e os estudantes resolveram os exercícios.",
            "b": "O professor explicou o teorema no quadro e os estudantes resolveram os exercícios sem erros.",
            "c": "O professor explicou o teorema no quadro, e depois apagou o conteúdo anotado.",
            "d": "O professor explicou o teorema no quadro, e pediu silêncio absoluto na classe.",
            "e": "O professor explicou o teorema no quadro, e guardou os gizes na caixa de madeira."
        },
        "gabarito": "a",
        "resolucao": "Na primeira oração, o sujeito é 'O professor'; na segunda oração coordenada, o sujeito é 'os estudantes'. Como os sujeitos são diferentes, a tradição gramatical recomenda a vírgula antes do 'e' para clareza."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A presença ou ausência de vírgulas nas orações adjetivas altera profundamente o sentido do período. Assinale a alternativa que interpreta com exatidão a oração adjetiva explicativa entre vírgulas em: 'Os atletas, que treinaram com dedicação, conquistaram as medalhas de ouro.'",
        "alternativas": {
            "a": "A oração entre vírgulas é explicativa, indicando que todos os atletas do grupo treinaram com dedicação e foram premiados.",
            "b": "A oração é restritiva, indicando que somente uma parte dos atletas treinou com afinco e venceu.",
            "c": "As vírgulas foram utilizadas por equívoco do autor e deveriam ser suprimidas para corrigir a sintaxe.",
            "d": "O pronome relativo 'que' atua como conjunção subordinativa consecutiva causal enfática.",
            "e": "A ausência de vírgulas não causaria nenhuma modificação de sentido no contexto da sentença."
        },
        "gabarito": "a",
        "resolucao": "Isolada por vírgulas, a oração adjetiva é explicativa e atribui a característica ('treinaram com dedicação') à totalidade do conjunto dos atletas. Sem as vírgulas, seria restritiva, limitando a ação a apenas alguns deles."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O ponto e vírgula é recomendado para separar orações coordenadas extensas que já possuem vírgulas internas. Assinale a oração que aplica esse sinal de pontuação com precisão.",
        "alternativas": {
            "a": "Os alunos veteranos, com calma, organizaram a recepção; os calouros, tímidos, assistiram à apresentação.",
            "b": "Os alunos veteranos com calma organizaram a recepção, os calouros tímidos assistiram à apresentação.",
            "c": "Os alunos veteranos; com calma organizaram a recepção; os calouros tímidos assistiram à apresentação.",
            "d": "Os alunos veteranos, com calma; organizaram a recepção, os calouros, tímidos assistiram à apresentação.",
            "e": "Os alunos veteranos com calma organizaram; a recepção os calouros tímidos assistiram à apresentação."
        },
        "gabarito": "a",
        "resolucao": "Como as orações coordenadas já contêm intercalações adverbiais e predicativas delimitadas por vírgulas internas ('com calma', 'tímidos'), o ponto e vírgula demarca com nitidez a fronteira entre os dois blocos sintáticos."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Os dois-pontos são empregados para introduzir um aposto enumerativo ou esclarecimento sintático. Assinale a alternativa que exemplifica esse uso.",
        "alternativas": {
            "a": "O diretor solicitou três qualidades essenciais aos candidatos: pontualidade, honestidade e competência.",
            "b": "O diretor solicitou: três qualidades essenciais aos candidatos pontualidade, honestidade e competência.",
            "c": "O diretor: solicitou três qualidades essenciais aos candidatos, pontualidade honestidade e competência.",
            "d": "O diretor solicitou três qualidades essenciais aos candidatos pontualidade: honestidade e competência.",
            "e": "O diretor solicitou três qualidades essenciais: aos candidatos pontualidade honestidade e competência."
        },
        "gabarito": "a",
        "resolucao": "Os dois-pontos introduzem o desdobramento explicativo ou aposto enumerativo ('pontualidade, honestidade e competência'), que especifica o termo antecedente 'três qualidades essenciais'."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP08",
        "dificuldade": "intermediario",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Na regência nominal com complementos coordenados, o paralelismo prepositivo deve ser preservado. Assinale a oração que respeita essa regra.",
        "alternativas": {
            "a": "O cientista manifestou respeito aos povos indígenas e às comunidades tradicionais.",
            "b": "O cientista manifestou respeito aos povos indígenas e as comunidades tradicionais.",
            "c": "O cientista manifestou respeito com os povos indígenas e às comunidades tradicionais.",
            "d": "O cientista manifestou respeito pelos povos indígenas e as comunidades tradicionais.",
            "e": "O cientista manifestou respeito a os povos indígenas e nas comunidades tradicionais."
        },
        "gabarito": "a",
        "resolucao": "O substantivo 'respeito' rege a preposição 'a' ('respeito a algo'). Diante de dois complementos coordenados definidos pelo artigo, o paralelismo exige 'aos povos indígenas' (a + os) e 'às comunidades tradicionais' (a + as)."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - RESOLUÇÃO DETALHADA COM ETAPA 1 E ETAPA 2
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Considere o seguinte enunciado em um artigo jurídico: 'A norma legal a cuja aplicação se referiram os juristas foi sancionada recentemente.' A respeito da sintaxe desse período, assinale a opção correta.",
        "alternativas": {
            "a": "A preposição 'a' antes do pronome 'cuja' é regida pelo verbo 'referir-se', e não ocorre crase porque pronomes relativos não admitem artigo antecedente.",
            "b": "Houve erro de pontuação e de crase, devendo a frase ser redigida como 'A norma legal à cuja aplicação...'.",
            "c": "O verbo 'referir-se' é transitivo direto e dispensa o uso de qualquer conectivo preposicional no início da oração.",
            "d": "A palavra 'juristas' atua como objeto indireto preposicionado da locução verbal apassivadora.",
            "e": "Trata-se de uma oração coordenada sindética adversativa com regência nominal ambígua."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a regência do verbo subordinado: o verbo pronominal 'referir-se' é transitivo indireto e rege a preposição 'a' ('referir-se a algo'). Essa preposição desloca-se obrigatoriamente para a frente do pronome relativo que encabeça a oração dependente: 'a cuja aplicação'.\n- **Etapa 2:** Analisar a proibição do acento grave de crase: os pronomes relativos possessivos ('cujo', 'cuja') não admitem artigo definido antecedente. Como não existe artigo feminino para fundir-se com a preposição regida, o emprego do acento grave é absolutamente indevido, tornando a grafia 'a cuja' plenamente correta."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "No sentido de acarretar ou ter como consequência, o verbo 'implicar' é transitivo direto na norma culta padrão. Assinale a alternativa que aplica essa regência com rigor gramatical.",
        "alternativas": {
            "a": "A aprovação do projeto de lei implicará profundas transformações na estrutura tributária.",
            "b": "A aprovação do projeto de lei implicará em profundas transformações na estrutura tributária.",
            "c": "A aprovação do projeto de lei implicará de profundas transformações na estrutura tributária.",
            "d": "A aprovação do projeto de lei implicará a profundas transformações na estrutura tributária.",
            "e": "A aprovação do projeto de lei implicará sobre profundas transformações na estrutura tributária."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a predicação do verbo 'implicar' no registro culto: no sentido de acarretar, produzir ou resultar em algo, a gramática normativa consagrada estabelece que 'implicar' é transitivo direto, ligando-se diretamente ao seu objeto sem preposição.\n- **Etapa 2:** Descartar o vício da preposição 'em': o emprego de 'implicar em' é frequente na linguagem coloquial e jornalística apressada, mas configura desvio formal no padrão culto e nas redações do ENEM/vestibulares. A forma legítima é 'implicará profundas transformações'."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Nas locuções conjuntivas e prepositivas femininas formadas com substantivo núcleo feminino, o acento grave indicador de crase é de uso obrigatório. Assinale a frase que exemplifica essa exigência normativa.",
        "alternativas": {
            "a": "À medida que os debates avançavam na assembleia, o consenso tornava-se cada vez mais nítido.",
            "b": "A medida que os debates avançavam na assembleia, o consenso tornava-se cada vez mais nítido.",
            "c": "A proporção que o tempo passava, os estudantes demonstravam mais tranquilidade nas provas.",
            "d": "Eles conquistaram a vitória a custa de muito sacrifício pessoal e dedicação contínua.",
            "e": "Ficamos a espera de novas orientações oficiais da comissão de avaliação institucional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a morfologia das locuções conjuntivas proporcionais: a locução conjuntiva 'à medida que' é formada por preposição e substantivo feminino, integrando o rol das locuções cristalizadas que exigem acento grave na norma padrão.\n- **Etapa 2:** Distinguir a locução 'à medida que' da expressão incorreta 'à medida em que': além do uso obrigatório do acento grave, a conjunção proporcional canônica da língua é 'à medida que'. As formulações sem crase ('a proporção que', 'a custa de', 'a espera de') constituem desvios de grafia."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Examine a distinção semântica entre os seguintes enunciados:\nI. O caçador matou a fera à bala.\nII. O caçador matou a fera a bala.\nEm relação ao papel do acento grave indicador de crase na oração I, é correto afirmar:",
        "alternativas": {
            "a": "O acento grave em 'à bala' atua como recurso desambiguador indicando locução adverbial de instrumento, evitando confusão com objeto direto.",
            "b": "Ambos os períodos estão incorretos, pois não se admite acento grave antes do substantivo 'bala' por ser palavra polissêmica.",
            "c": "Na oração I, o termo 'à bala' funciona como sujeito paciente passivo do verbo matar em ordem indireta.",
            "d": "A ausência do acento grave em II transforma o período em uma oração sem predicado significativo próprio.",
            "e": "O acento grave em I decorre exclusivamente da regência do adjetivo 'fera' que atrai a preposição de modo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a função circunstancial do termo 'à bala': trata-se de uma locução adverbial de instrumento/meio feminina ('matar com tiros de projétil').\n- **Etapa 2:** Compreender a função desambiguadora da crase: na tradição da sintaxe portuguesa, o acento grave em locuções adverbiais de instrumento femininas ('à faca', 'à bala', 'à máquina') é consagrado para afastar a leitura de objeto direto e assegurar clareza imediata da intenção comunicativa."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Considere o período: 'Uns trabalhavam com entusiasmo redobrado; outros, com evidente cansaço.' A vírgula empregada na segunda oração coordenada classifica-se estilisticamente como:",
        "alternativas": {
            "a": "vírgula vicária, cuja função sintática é indicar a elipse ou zeugma do verbo 'trabalhavam' já expresso anteriormente.",
            "b": "vírgula de vocativo, utilizada para interpelar diretamente o interlocutor implícito no texto.",
            "c": "vírgula de adjunto adnominal restritivo, delimitando a extensão semântica do pronome 'outros'.",
            "d": "falha de revisão que deveria ser substituída por dois-pontos explicativos no meio da frase.",
            "e": "vírgula assindética que converte a segunda oração em predicativo circunstancial de tempo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a omissão do termo verbal na segunda oração: o período reúne duas orações coordenadas correlativas. Na segunda ('outros, com evidente cansaço'), o verbo 'trabalhavam' foi omitido para evitar repetição enfadonha (figura de sintaxe conhecida como zeugma).\n- **Etapa 2:** Identificar a convenção da pontuação formal: a vírgula que marca a supressão de um verbo anteriormente citado recebe o nome técnico de vírgula vicária (ou vírgula de zeugma), sendo um traço notável de concisão e elegância na prosa culta."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A conjunção 'pois' altera seu valor e pontuação conforme sua posição em relação ao verbo da oração que integra. Assinale a alternativa que exemplifica o emprego do 'pois' conclusivo.",
        "alternativas": {
            "a": "Os documentos foram rigorosamente conferidos; nada impede, pois, a homologação final do processo.",
            "b": "Não deixe de comparecer à reunião de departamento, pois haverá deliberações de grande interesse.",
            "c": "Os alunos comemoraram a vitória com euforia, pois alcançaram a pontuação máxima no torneio.",
            "d": "Aguarde com paciência no saguão de entrada, pois o coordenador já está a caminho da sala.",
            "e": "Ele não aceitou as condições contratuais oferecidas, pois julgou que seus direitos foram desrespeitados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Distinguir a posição sintática da conjunção 'pois': quando posposta ao verbo da oração em que se localiza ('nada impede, pois, a homologação'), a palavra 'pois' assume valor conclusivo (equivalente a 'portanto', 'por conseguinte').\n- **Etapa 2:** Analisar a exigência de pontuação do 'pois' conclusivo: por ser uma conjunção deslocada para o interior do predicado, deve vir obrigatoriamente isolada entre duas vírgulas (ou ponto e vírgula antes e vírgula depois). Quando antecede o verbo, é meramente explicativa/causal."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Diante de pronomes indefinidos substantivos femininos ('qualquer', 'todas', 'cada'), o emprego da crase é vedado pela ausência de artigo definido genérico. Assinale a frase que respeita integralmente essa regra.",
        "alternativas": {
            "a": "O atendimento médico deve ser garantido a qualquer cidadão que necessite de cuidados hospitalares.",
            "b": "O atendimento médico deve ser garantido à qualquer cidadão que necessite de cuidados hospitalares.",
            "c": "A diretora enviou convites individuais à todas as alunas do curso de enfermagem da faculdade.",
            "d": "A comissão avaliadora atribuiu notas de destaque à cada participante que concluiu o percurso.",
            "e": "Não revelamos o conteúdo sigiloso das pesquisas à ninguém durante o andamento dos ensaios."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a natureza dos pronomes indefinidos: pronomes como 'qualquer', 'cada', 'ninguém' e 'todos/todas' em sentido genérico não admitem o artigo definido feminino antecedente.\n- **Etapa 2:** Concluir sobre a ausência de crase: sem o artigo definido feminino 'a', a preposição 'a' permanece isolada, sendo vedado o emprego do acento grave. Portanto, 'garantido a qualquer cidadão' é a única construção formalmente correta."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O verbo 'custar', quando empregado no sentido de ser penoso ou difícil, apresenta regência específica na norma culta padrão. Assinale a alternativa que obedece rigorosamente a essa construção canônica.",
        "alternativas": {
            "a": "Custou ao aluno compreender os postulados da física quântica apresentados no livro.",
            "b": "O aluno custou para compreender os postulados da física quântica apresentados no livro.",
            "c": "Custou o aluno a compreender os postulados da física quântica apresentados no seminário.",
            "d": "O aluno custou em compreender os postulados da física quântica durante as aulas.",
            "e": "Custou no aluno a compreensão dos postulados da física quântica na prova final."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a transitividade clássica de 'custar' no sentido de ser árduo: nessa acepção, a pessoa a quem a ação é penosa atua como objeto indireto com preposição 'a' ('ao aluno' ou 'me', 'lhe').\n- **Etapa 2:** Identificar o sujeito da oração: o sujeito de 'custar' é a oração reduzida de infinitivo ('compreender os postulados'). A construção coloquial 'O aluno custou para compreender' (atribuindo a pessoa como sujeito do verbo custar) é condenada pela gramática normativa formal."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Na avaliação da Competência 1 da redação do ENEM, a ausência de paralelismo sintático na pontuação compromete a fluidez argumentativa. Assinale o período que apresenta estrutura paralela e pontuação impecáveis.",
        "alternativas": {
            "a": "Para enfrentar a evasão escolar, o governo deve investir na melhoria das escolas, incentivar os jovens e valorizar os professores.",
            "b": "Para enfrentar a evasão escolar, o governo deve investir na melhoria das escolas, o incentivo aos jovens e valorizando os professores.",
            "c": "Para enfrentar a evasão escolar, o governo deve investir na melhoria das escolas, incentivar jovens, e a valorização docente.",
            "d": "Para enfrentar a evasão escolar, o governo deve: investir na melhoria das escolas incentivar os jovens e com a valorização de mestres.",
            "e": "Para enfrentar a evasão escolar o governo deve investir em escolas, incentivando jovens, e valorizar professores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a harmonia morfossintática das orações subordinadas reduzidas: em 'a', todas as ações mantêm a mesma estrutura coordenada no infinitivo regido pelo auxiliar deve: 'investir...', 'incentivar...' e 'valorizar...'.\n- **Etapa 2:** Validar a pontuação de enumeração coordenada: o adjunto adverbial oracional inicial é delimitado por vírgula ('Para enfrentar a evasão escolar,'), e os membros paralelos da enumeração são coordenados de modo límpido e equilibrado, demonstrando domínio pleno da Competência 1."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "A regência nominal de substantivos derivados de verbos transitivos herda com frequência a preposição do verbo primitivo. Assinale a alternativa que exemplifica a regência nominal correta.",
        "alternativas": {
            "a": "A obediência às leis fundamentais e o respeito aos direitos humanos garantem a paz social.",
            "b": "A obediência com as leis fundamentais e o respeito com os direitos humanos garantem a paz.",
            "c": "A obediência das leis fundamentais e o respeito pelos os direitos humanos garantem a ordem.",
            "d": "A obediência sobre as leis fundamentais e o respeito em relação aos direitos humanos garantem o bem.",
            "e": "A obediência nas leis fundamentais e o respeito com os direitos civis estruturam a nação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a regência de 'obediência': o substantivo 'obediência' deriva do verbo 'obedecer', que rege a preposição 'a'. Diante de 'as leis', a contração resulta em crase obrigatória: 'obediência às leis fundamentais'.\n- **Etapa 2:** Analisar a regência de 'respeito': o substantivo 'respeito' rege a preposição 'a' (ou 'por'). Com o substantivo masculino plural 'direitos humanos', temos 'respeito aos direitos humanos'. A frase mantém paralelismo perfeito e correção absoluta."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Na indicação de horas exatas sem preposições adicionais antecedendo o horário, ocorre crase antes do numeral. Contudo, na presença de outras preposições ('para as', 'desde as', 'após as'), a crase não ocorre. Assinale a frase correta.",
        "alternativas": {
            "a": "A reunião foi agendada para as 14 horas, mas os membros da comissão já aguardavam desde as 13 horas.",
            "b": "A reunião foi agendada para às 14 horas, mas os membros da comissão já aguardavam desde às 13 horas.",
            "c": "A reunião foi agendada para as 14 horas, mas os membros da comissão já aguardavam desde às 13 horas.",
            "d": "A reunião começará às 14 horas, ficando suspensa até às 15 horas sem justificativa plausível.",
            "e": "A conferência estendeu-se após às 18 horas, quando os portões principais foram trancados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a fusão na indicação pura de horas: em 'A reunião começará às 14 horas', a preposição 'a' funde-se com o artigo 'as' que determina as horas, exigindo o acento grave indicador de crase.\n- **Etapa 2:** Analisar a presença de outras preposições: quando já existe uma preposição antecedendo a indicação temporal (como 'para', 'desde', 'após'), a preposição 'a' não ocorre, existindo apenas o artigo definido feminino 'as'. Logo, é erro colocar acento grave em 'para às' ou 'desde às'."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O travessão duplo pode ser empregado para substituir a vírgula dupla ou os parênteses em intercalações explicativas. Assinale a afirmativa correta sobre o efeito estilístico do travessão.",
        "alternativas": {
            "a": "O travessão duplo confere maior destaque enfático e visibilidade ao comentário intercalado do que os parênteses ou vírgulas.",
            "b": "O uso de travessões duplos é restrito a diálogos ficcionais e não deve constar em ensaios acadêmicos.",
            "c": "A utilização de travessões obriga o redator a eliminar todas as vírgulas da oração principal.",
            "d": "Os travessões sinalizam que o termo intercalado possui função sintática de sujeito agente da oração.",
            "e": "A pontuação com travessões duplos anula a concordância verbal entre o sujeito e o predicado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar as três formas de intercalação sintática: os parênteses atenuam e colocam a informação em plano secundário; as vírgulas mantêm o fluxo neutro e integrado do período.\n- **Etapa 2:** Determinar o valor estilístico do travessão duplo: os travessões duplos isolam a oração ou termo intercalado ressaltando seu relevo retórico e chamando a atenção do leitor para a reflexão contida na inserção, sem quebrar o encadeamento sintático maior."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Considere a oração: 'É urgente, que todas as escolas recebam conexão estável à internet.' A respeito da pontuação adotada nesse período, assinale a avaliação correta.",
        "alternativas": {
            "a": "A vírgula está incorreta, pois não se deve separar a oração principal da oração subordinada substantiva subjetiva que lhe serve de sujeito.",
            "b": "A vírgula é obrigatória para marcar a respiração natural antes da conjunção integrante 'que'.",
            "c": "O período deveria conter ponto e vírgula após o predicativo 'urgente' para indicar pausa forte.",
            "d": "A ausência de crase em 'à internet' constitui erro imperdoável de regência nominal do adjetivo estável.",
            "e": "A oração subordinada atua como aposto resumitivo e deveria ser introduzida por travessão duplo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a função da oração dependente: em 'É urgente que todas as escolas recebam...', a oração subordinada 'que todas as escolas recebam conexão' atua como oração subordinada substantiva subjetiva, funcionando como sujeito do predicado 'É urgente'.\n- **Etapa 2:** Aplicar o princípio de inviolabilidade sintática: assim como não se separa sujeito de verbo por vírgula no período simples, é vedado usar vírgula entre a oração principal e a oração subjetiva subordinada. A vírgula em 'É urgente,' viola gravemente a coesão sintática."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Com a palavra 'distância', o emprego do acento grave indicador de crase depende da determinação da medida. Assinale a alternativa que exemplifica a regra correta.",
        "alternativas": {
            "a": "O vigia noturno acompanhava a movimentação dos pedestres à distância de vinte metros.",
            "b": "O vigia noturno acompanhava a movimentação dos pedestres à distância sem intervir.",
            "c": "Os alunos assistiam às aulas à distância durante os meses de confinamento na cidade.",
            "d": "A universidade inaugurou um moderno centro de ensino à distância para a comunidade.",
            "e": "Todos os veículos devem manter-se à distância nas rodovias sob neblina intensa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a expressão 'a distância' indeterminada: quando a distância não vem especificada numericamente ('ensino a distância', 'olhava a distância'), não ocorre crase na norma clássica padrão porque falta o artigo definido particularizador.\n- **Etapa 2:** Analisar a expressão com distância especificada: quando a medida da distância vem determinada por numeral ou adjunto ('à distância de vinte metros'), o substantivo recebe artigo definido determinativo, ocorrendo crase obrigatória."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "No meio jurídico e acadêmico, ocorre por vezes o desvio sintático conhecido como 'vírgula quebra-queixo' (inserção indevida de vírgula entre sujeito extenso e verbo). Assinale o enunciado que não comete esse desvio.",
        "alternativas": {
            "a": "A rápida evolução das tecnologias digitais de inteligência generativa transformou radicalmente a produção de conteúdos acadêmicos.",
            "b": "A rápida evolução das tecnologias digitais de inteligência generativa, transformou radicalmente a produção de conteúdos acadêmicos.",
            "c": "A comissão formada por especialistas independentes de renome internacional, divulgou o laudo pericial conclusivo.",
            "d": "O aumento sistemático dos índices de desmatamento na floresta tropical úmida, provocou fortes reações globais.",
            "e": "A necessidade premente de reformas estruturais nos modelos tributários vigentes, impulsionou os novos debates no congresso."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o fenômeno da 'vírgula quebra-queixo': quando o sujeito é muito longo ou composto por múltiplos adjuntos preposicionados, o redator sente uma pausa respiratória e tende a inserir uma vírgula antes do verbo.\n- **Etapa 2:** Aplicar o rigor da regra sintática: a extensão do sujeito não altera a regra gramatical categórica de que não se separa sujeito de predicado por vírgula. Portanto, a alternativa 'a' é a única que preserva a integridade estrutural sem inserir a vírgula indevida."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "O verbo 'atender' apresenta dupla possibilidade de regência no português formal quando aplicado a coisas ou pedidos. Assinale a afirmativa correta.",
        "alternativas": {
            "a": "São legítimas tanto as construções 'O secretário atendeu aos pedidos dos alunos' quanto 'O secretário atendeu os pedidos dos alunos'.",
            "b": "O verbo 'atender' só admite regência com preposição 'a' quando o complemento for um substantivo feminino plural.",
            "c": "A regência direta com coisas ('atendeu os pedidos') é considerada erro grosseiro na avaliação formal de redação.",
            "d": "O verbo 'atender' é classificado como intransitivo puro e rejeita complementos diretos ou indiretos.",
            "e": "A forma indireta exige obrigatoriamente a presença de pronome reflexivo apassivador recíproco."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a regência de 'atender' com referência a coisas: os gramáticos normativos modernos e a tradição dos grandes escritores admitem o verbo 'atender' tanto como transitivo direto ('atender o telefone', 'atender o pedido') quanto como transitivo indireto com preposição 'a' ('atender ao telefone', 'atender aos pedidos').\n- **Etapa 2:** Confirmar a equivalência no padrão culto: ambas as regências encontram-se plenamente chanceladas no vocabulário acadêmico e na norma culta, preservando a exatidão semântica da frase."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Em citações diretas no corpo do texto segundo as normas técnicas e convenções da língua, a pontuação segue regras bem estabelecidas. Assinale a frase pontuada corretamente.",
        "alternativas": {
            "a": "Como advertiu Darcy Ribeiro, 'a crise da educação no Brasil não é uma crise; é um programa'.",
            "b": "Como advertiu Darcy Ribeiro: 'a crise da educação no Brasil não é uma crise; é um programa.'",
            "c": "Como advertiu Darcy Ribeiro 'a crise da educação no Brasil não é uma crise; é um programa',",
            "d": "Como advertiu Darcy Ribeiro, 'a crise da educação no Brasil não é uma crise, é um programa,'",
            "e": "Como advertiu Darcy Ribeiro; 'a crise da educação no Brasil não é uma crise: é um programa'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a oração subordinada adverbial conformativa inicial: 'Como advertiu Darcy Ribeiro,' funciona como oração intercalada que deve vir isolada por vírgula antes da citação direta.\n- **Etapa 2:** Verificar o fechamento das aspas e do ponto final: quando a citação direta faz parte sintática da oração em curso, as aspas delimitam o trecho transcrito e o ponto final fecha a oração completa após as aspas (padrão editorial contemporâneo e ABNT)."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Examine a oração: 'Aos sábados, os estudantes revisavam história; aos domingos, matemática.' A respeito do paralelismo e dos sinais de pontuação empregados, assinale a opção correta.",
        "alternativas": {
            "a": "O ponto e vírgula separa as duas orações coordenadas correlativas, e a vírgula na segunda oração marca a elipse do verbo 'revisavam'.",
            "b": "O período incorre em desvio de pontuação, pois a conjunção aditiva 'e' deveria constar compulsoriamente antes de 'aos domingos'.",
            "c": "A vírgula após 'história' deveria ser substituída por dois-pontos explicativos de enumeração restrita.",
            "d": "A oração apresenta anacoluto grave decorrente da separação do adjunto adverbial de tempo inicial.",
            "e": "O termo 'matemática' funciona como sujeito agente da oração principal em ordem transposta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o emprego do ponto e vírgula: as duas orações coordenadas possuem forte paralelismo antitético/temporal ('Aos sábados...' e 'aos domingos...'). Como já possuem vírgulas internas isolando adjuntos adverbiais, o ponto e vírgula é o sinal perfeito para delimitar as duas proposições.\n- **Etapa 2:** Analisar a vírgula vicária na segunda oração: em 'aos domingos, matemática', a vírgula assinala a supressão do verbo transitivo 'revisavam', garantindo extrema concisão e elegância estilística."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Considere o período: 'Comunique-se aos coordenadores pedagógicos a data definitiva do conselho de classe.' A respeito da regência verbal e função sintática dos termos nessa oração, assinale a análise procedente.",
        "alternativas": {
            "a": "O verbo 'comunicar' é transitivo direto e indireto, a partícula 'se' é apassivadora, 'aos coordenadores' é objeto indireto e 'a data definitiva' atua como sujeito paciente.",
            "b": "O verbo é exclusivamente transitivo indireto e a partícula 'se' atua como pronome recíproco de ação mútua.",
            "c": "O termo 'a data definitiva' atua como objeto direto e a oração não possui sujeito gramatical determinado.",
            "d": "A frase é incorreta, devendo ser alterada para 'Comuniquem-se aos coordenadores' por atração com o substantivo no plural.",
            "e": "A preposição 'a' em 'aos coordenadores' decorre de concordância atrativa com o núcleo do predicativo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a transitividade de 'comunicar': o verbo 'comunicar' é transitivo direto e indireto (comunica-se algo a alguém). O termo 'aos coordenadores pedagógicos' é o objeto indireto preposicionado.\n- **Etapa 2:** Identificar o sujeito paciente na voz passiva sintética: acompanhado da partícula apassivadora 'se', o complemento que seria objeto direto na voz ativa passa a exercer a função de sujeito paciente ('a data definitiva'). Por ser singular, o verbo mantém-se na 3ª pessoa do singular: 'Comunique-se [...] a data definitiva'."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP08",
        "dificuldade": "dificil",
        "objeto": "regencia-crase-pontuacao-sintatica",
        "enunciado": "Em romances de Graciliano Ramos e crônicas modernistas de Clarice Lispector, constata-se frequentemente uma pontuação cortada e sintética, caracterizada por períodos curtos e pausas secas. No confronto com a redação dissertativo-argumentativa do ENEM e dos vestibulares tradicionais, é correto afirmar:",
        "alternativas": {
            "a": "Na literatura ficcional, a pontuação estilística visa a construir ritmos psicológicos e expressivos subjetivos; na dissertação do ENEM, porém, exige-se a pontuação canônica para assegurar clareza lógica, hierarquia oracional e progressão argumentativa.",
            "b": "Os procedimentos pontuais da literatura moderna devem ser integralmente transpostos para a redação formal do ENEM como demonstração de sofisticação poética.",
            "c": "A gramática normativa do ENEM considera nula qualquer pontuação que utilize mais de dois pontos e vírgulas em todo o texto argumentativo.",
            "d": "A ausência de pontuação nos textos líricos modernistas prova que as regras de regência e crase são dispensáveis em qualquer gênero discursivo.",
            "e": "O ENEM e as bancas de concurso prescrevem a utilização prioritária de travessões duplos em detrimento das conjunções subordinativas integrantes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Distinguir a finalidade estética da literatura ficcional: em Graciliano Ramos e Clarice Lispector, a pontuação obedece a fins expressivos, psicológicos e estéticos, mimetizando a aridez do sertão ou o fluxo de consciência da personagem.\n- **Etapa 2:** Compreender a exigência do gênero dissertativo-argumentativo formal: na redação do ENEM e dos grandes vestibulares, a linguagem orienta-se pela clareza referencial, impessoalidade e articulação lógica rigorosa das teses e argumentos. A pontuação deve seguir a sintaxe canônica para estruturar subordinações, coordenações e intercalações sem ambiguidades ou fragmentações inadequadas."
    }
]

# Matriz determinística de gabarito para balanceamento exato (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def rebalancear_gabarito(questoes_lista):
    questoes_rebalanceadas = []
    
    for i, q in enumerate(questoes_lista):
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"].lower()
        if orig == alvo:
            questoes_rebalanceadas.append(q)
            continue
        
        # Troca os textos das alternativas
        novas_alts = q["alternativas"].copy()
        novas_alts[orig], novas_alts[alvo] = novas_alts[alvo], novas_alts[orig]
        
        novo_q = q.copy()
        novo_q["gabarito"] = alvo
        novo_q["alternativas"] = novas_alts
        questoes_rebalanceadas.append(novo_q)
        
    return questoes_rebalanceadas

def validar_e_gerar():
    # 1. Rebalancear
    questoes_finais = rebalancear_gabarito(questoes)

    # 2. Conferir Gabarito
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for q in questoes_finais:
        contagem[q["gabarito"]] += 1
    print(f"Distribuição de Gabarito Cap 20: {contagem}")
    for k, v in contagem.items():
        if v != 12:
            raise ValueError(f"Letra {k} tem {v} questões, esperado exatamente 12!")

    letras = [q["gabarito"] for q in questoes_finais]
    for i in range(len(letras) - 3):
        if letras[i] == letras[i+1] == letras[i+2] == letras[i+3]:
            raise ValueError(f"Gabarito repetido 4 vezes seguidas na posição {i+1} ({letras[i]})")

    # 3. Construir Markdown
    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Língua Portuguesa"')
    linhas.append('objeto_de_conhecimento: "Regência Verbal, Regência Nominal, Teoria da Crase e Pontuação Sintática Canônica"')
    linhas.append('ebook_fonte: "em-lp-c20-obj1-regencia-crase-pontuacao-sintatica.md"')
    linhas.append('habilidades: "EM13LP08"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Regência Verbal, Regência Nominal, Crase e Pontuação Sintática\n")

    for i, q in enumerate(questoes_finais, 1):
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

        linhas.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            linhas.append(f"**Resolução Detalhada:**\n{q['resolucao']}\n")
        else:
            linhas.append(f"**Resolução:** {q['resolucao']}\n")

    linhas.append("## Referências\n")
    linhas.append("- BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2016.")
    linhas.append("- GARCIA, Othon Moacyr. *Comunicação em Prosa Moderna*. 27. ed. Rio de Janeiro: Editora FGV, 2010.")
    linhas.append("- LUFT, Celso Pedro. *Dicionário Prático de Regência Verbal*. 9. ed. São Paulo: Ática, 2010.")

    conteudo = "\n".join(linhas)

    # 4. Validar Blacklist
    padroes_pedantes = [
        r'\bsupracitad[oa]s?\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprecípu[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se\s+que\s+a\s+assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno\s+tocante\s+a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bhegemônic\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bintrínsec\w*\b',
        r'\bdicotomi\w*\b', r'\bprescind\w*\b', r'\binexor[aá]vel\w*\b', r'\bsubjacente\w*\b',
        r'\befêmer\w*\b', r'\bcorrobor\w*\b', r'\bhermen[eê]utic\w*\b', r'\bperpassa\w*\b',
        r'\bfulcral\b', r'\bestribad\w*\b', r'\bamiúde\b', r'\bcondão\b', r'\bexordial\b', r'\bcediço\b'
    ]

    for padrao in padroes_pedantes:
        ocorrencias = re.findall(padrao, conteudo, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")

    # 5. Validar Proibição de Cifrão R$
    if re.search(r'R\$\s*\d+', conteudo):
        raise ValueError("Violação de Moeda detectada: Proibido usar R$!")

    # 6. Salvar em Arquivo Temporário
    temp_file = "temp_draft_lp_em_c20.md"
    dest_file = "content/medio/volume-unico/lingua-portuguesa/cap-20-regencia-crase-pontuacao/ebooks/em-lp-c20-obj1-regencia-crase-pontuacao-sintatica-exercicios.md"

    with open(temp_file, "w", encoding="utf-8") as f:
        f.write(conteudo)

    print(f"[OK] Rascunho salvo temporariamente em: {temp_file}")

    # 7. Executar Validador Mandatório
    cmd = ["python", "validador_educamob.py", temp_file, dest_file]
    print(f"Executando validador: {' '.join(cmd)}")
    resultado = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")

    print(resultado.stdout)
    if resultado.stderr:
        print("STDERR:", resultado.stderr)

    if resultado.returncode != 0:
        raise RuntimeError(f"O validador falhou com código {resultado.returncode}")

    print(f"🏆 SUCESSO: Capítulo 20 validado e salvo com sucesso em {dest_file}!")

if __name__ == "__main__":
    validar_e_gerar()

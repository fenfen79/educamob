# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 26: A Redação do ENEM I: Macroestrutura Dissertativo-Argumentativa e Projeto de Texto Estruturado
"""

import os
import sys
import re
import subprocess

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20) - Reconhecimento e Identificação Direta
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A tipologia textual exigida pela prova de redação do Exame Nacional do Ensino Médio (ENEM) é o texto dissertativo-argumentativo em prosa. Essa modalidade textual caracteriza-se fundamentalmente por:",
        "alternativas": {
            "a": "Defender um ponto de vista (tese) por meio de argumentos consistentes, visando convencer o leitor e propor solução.",
            "b": "Narrar uma sucessão de fatos cronológicos vivenciados por personagens ficcionais em determinado tempo e espaço.",
            "c": "Descrever minuciosamente elementos visuais de uma cena sem apresentar juízos de valor ou propostas de intervenção.",
            "d": "Instruir passo a passo o leitor sobre a execução técnica de uma tarefa cotidiana por meio de verbos imperativos.",
            "e": "Relatar experiências íntimas e subjetivas sem a obrigação de apresentar fundamentação empírica ou teórica formal."
        },
        "gabarito": "a",
        "resolucao": "O texto dissertativo-argumentativo exige a defesa explícita de uma tese por meio de estratégias argumentativas sólidas e a formulação de uma proposta de intervenção social."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A macroestrutura clássica recomendada para a redação do ENEM distribui-se em quatro parágrafos bem delimitados. A função primária do primeiro parágrafo (introdução) é:",
        "alternativas": {
            "a": "Apresentar a contextualização temática, delimitar o tema e explicitar claramente a tese a ser defendida.",
            "b": "Expor de imediato os cinco elementos completos da proposta de intervenção social detalhada.",
            "c": "Apresentar dados estatísticos exaustivos sem relacioná-los a um ponto de vista crítico autoral.",
            "d": "Concluir o raciocínio iniciado nos textos motivadores com uma síntese apaziguadora.",
            "e": "Elencar dúvidas e questionamentos reflexivos em aberto sem indicar posicionamento prévio."
        },
        "gabarito": "a",
        "resolucao": "O parágrafo introdutório cumpre três movimentos retóricos essenciais: contextualização do assunto, problematização/recorte do tema e apresentação da tese explícita."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Em uma redação do ENEM, a 'tese' pode ser conceituada como:",
        "alternativas": {
            "a": "O posicionamento crítico central e a ideia-guia defendida pelo autor ao longo de todo o texto.",
            "b": "Uma citação direta obrigatória de autoridade filosófica retirada da coletânea da prova.",
            "c": "A síntese descritiva de dados demográficos apresentados nos textos motivadores.",
            "d": "A ação prática de intervenção governamental apresentada na última linha do texto.",
            "e": "Um resumo neutro e imparcial das duas visões conflitantes sobre a temática proposta."
        },
        "gabarito": "a",
        "resolucao": "A tese é o núcleo do texto dissertativo-argumentativo: representa a opinião fundamentada que orientará a seleção de todos os argumentos nos parágrafos de desenvolvimento."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "O 'projeto de texto' (avaliado especificamente na Competência 3 do ENEM) consiste em:",
        "alternativas": {
            "a": "O planejamento prévio e a organização estratégica das ideias antes e durante a escrita do texto.",
            "b": "A inclusão de ilustrações, gráficos ou esquemas visuais na folha definitiva de redação.",
            "c": "A cópia literal de trechos dos textos motivadores para comprovar leitura atenta da proposta.",
            "d": "O uso de vocabulário rebuscado e arcaico para demonstrar erudição gramatical ao avaliador.",
            "e": "A divisão mecânica do texto em dez parágrafos curtos de duas linhas cada um."
        },
        "gabarito": "a",
        "resolucao": "O projeto de texto é o plano estratégico consciente em que o estudante seleciona, relaciona, organiza e interpreta informações em defesa de sua tese."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "O tópico frasal, elemento estruturador dos parágrafos de desenvolvimento (D1 e D2), tem como função:",
        "alternativas": {
            "a": "Apresentar a ideia central ou argumento norteador que será desdobrado e comprovado ao longo do parágrafo.",
            "b": "Finalizar o parágrafo indicando a solução prática detalhada para o problema discutido.",
            "c": "Introduzir uma pergunta retórica sem resposta para deixar o corretor em dúvida reflexiva.",
            "d": "Transcrever fielmente os dados numéricos dos gráficos da prova de ciências humanas.",
            "e": "Inserir uma saudação cordial aos examinadores da banca de correção do ENEM."
        },
        "gabarito": "a",
        "resolucao": "O tópico frasal sintetiza em um período inicial a asserção temática do parágrafo, guiando a fundamentação que se seguirá."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Na introdução da redação, o movimento conhecido como 'contextualização' tem como objetivo primário:",
        "alternativas": {
            "a": "Situar a temática por meio de alusão histórica, referência cultural, literária ou filosófica pertinente.",
            "b": "Explicar detalhadamente a biografia completa do autor citado em mais de dez linhas.",
            "c": "Listar os agentes públicos que deverão assinar decretos no parágrafo conclusivo.",
            "d": "Expor os motivos pessoais que levaram o candidato a prestar o vestibular naquele ano.",
            "e": "Copiar a frase-tema integralmente sem apresentar nenhum elemento conectivo introdutório."
        },
        "gabarito": "a",
        "resolucao": "A contextualização ancora o tema em um repertório sociocultural legítimo (história, literatura, sociologia, arte), demonstrando bagagem cultural."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Um erro grave estrutural na introdução da redação do ENEM é o 'tangenciamento temático'. Ele ocorre quando o estudante:",
        "alternativas": {
            "a": "Aborda apenas o assunto geral periférico, ignorando o recorte específico exigido pela frase-tema.",
            "b": "Escreve exatamente quatro períodos completos articulados por conectivos interparágrafos.",
            "c": "Utiliza dados estatísticos oficiais acompanhados da respectiva fonte institucional.",
            "d": "Defende uma tese clara com dois argumentos paralelos distribuídos para o D1 e D2.",
            "e": "Apresenta vocabulário formal alinhado à norma-padrão da Língua Portuguesa escrita."
        },
        "gabarito": "a",
        "resolucao": "O tangenciamento ocorre quando o candidato aborda apenas o tema amplo (ex.: 'cinema' em vez de 'democratização do acesso ao cinema no Brasil'), penalizando gravemente as competências 2 e 3."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A estrutura interna recomendada para cada parágrafo de desenvolvimento (D1 e D2) costuma seguir quatro períodos organizados. A sequência lógica mais eficiente é:",
        "alternativas": {
            "a": "Tópico frasal, repertório/fundamentação, aprofundamento crítico-argumentativo e desfecho reflexivo.",
            "b": "Proposta de intervenção, citação em língua estrangeira, tópico frasal e resumo do texto.",
            "c": "Cópia dos textos motivadores, dados da internet sem fonte, pergunta em aberto e desfecho.",
            "d": "Narração de experiência cotidiana, diálogo com o corretor, descrição de cena e opinião vaga.",
            "e": "Alusão histórica isolada, conclusão antecipada, lista de órgãos públicos e ponto final."
        },
        "gabarito": "a",
        "resolucao": "O modelo padrão de excelência de parágrafo argumentativo estrutura-se em: Tópico Frasal (ideia nuclear) -> Repertório Legitimado (comprovação) -> Análise Crítica (autoria) -> Fecho com reflexão articulada."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "O parágrafo conhecido como 'labirinto' ou monoperiódico constitui uma falha estrutural penalizada no ENEM. Essa falha caracteriza-se por:",
        "alternativas": {
            "a": "Construir um parágrafo inteiro composto por uma única frase longa, sem pontos finais intermediários.",
            "b": "Empregar conectivos interparágrafos diversificados no início de cada unidade textual.",
            "c": "Dividir o parágrafo em três ou quatro períodos curtos e articulados logicamente.",
            "d": "Utilizar termos técnicos de áreas do conhecimento reconhecidas pela comunidade científica.",
            "e": "Manter a concisão sintática e a clareza formal ao longo de toda a argumentação."
        },
        "gabarito": "a",
        "resolucao": "O parágrafo monoperiódico (construído do início ao fim sem pausas de ponto final, apenas com vírgulas ou conjunções truncadas) prejudica gravemente a fluidez e a coesão textual."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A função primordial do parágrafo de conclusão na redação do ENEM, além de articular o fechamento das ideias, é:",
        "alternativas": {
            "a": "Elaborar uma proposta de intervenção social para o problema abordado, respeitando os direitos humanos.",
            "b": "Introduzir um terceiro argumento inédito que não foi debatido nos parágrafos anteriores.",
            "c": "Fazer uma dedicatória aos familiares e professores de redação pela preparação do aluno.",
            "d": "Apontar culpados de forma inflamada sem propor mecanismos práticos de resolução pública.",
            "e": "Copiar a conclusão do texto de apoio presente na folha de questões de Linguagens."
        },
        "gabarito": "a",
        "resolucao": "A conclusão do ENEM é o espaço reservado para a retomada da tese e a apresentação da proposta de intervenção social completa (avaliada na Competência 5)."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Para que um repertório sociocultural seja considerado 'legitimado' pela banca avaliadora do ENEM, é indispensável que:",
        "alternativas": {
            "a": "Tenha respaldo em áreas do saber reconhecidas (filosofia, história, literatura, sociologia, ciência, arte).",
            "b": "Tenha sido inventado pelo candidato com personagens fictícios verossímeis.",
            "c": "Provenha exclusivamente de conversas informais mantidas em redes sociais particulares.",
            "d": "Seja uma anedota ou lenda urbana popular contada de geração em geração sem registro.",
            "e": "Seja copiado textualmente do enunciado de uma questão da prova de matemática do mesmo dia."
        },
        "gabarito": "a",
        "resolucao": "Repertório legitimado provém de áreas consagradas do conhecimento formal e acadêmico, assegurando rigor teórico ao texto."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Além de ser legitimado, o repertório sociocultural na redação do ENEM precisa ser 'pertinente' e 'produtivo'. Um repertório é considerado produtivo quando:",
        "alternativas": {
            "a": "Vincula-se diretamente à discussão em curso, servindo para sustentar e aprofundar a tese defendida.",
            "b": "Ocupa mais de quinze linhas da folha definitiva de redação com dados biográficos.",
            "c": "Não apresenta relação temática com o recorte, servindo apenas como ornamento estilístico.",
            "d": "É citado em língua estrangeira arcaica sem tradução para surpreender a banca examinadora.",
            "e": "Contradiz abertamente a tese sustentada pelo próprio estudante no parágrafo anterior."
        },
        "gabarito": "a",
        "resolucao": "O repertório torna-se produtivo no momento em que o autor estabelece vínculo argumentativo real entre a teoria/dado citado e a problemática em discussão."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A chamada 'tese por binarismo' (ou tese em dois eixos) é uma técnica consagrada na qual o estudante:",
        "alternativas": {
            "a": "Antecipa na introdução dois fatores/causas do problema que serão detalhados separadamente em D1 e D2.",
            "b": "Escreve o texto alternando entre português coloquial e latim clássico em cada parágrafo.",
            "c": "Concorda totalmente com o tema na primeira metade e discorda completamente na segunda metade.",
            "d": "Apresenta apenas frases afirmativas e negativas sem nenhum argumento intermediário.",
            "e": "Redige duas redações distintas no mesmo rascunho para que o corretor escolha a melhor."
        },
        "gabarito": "a",
        "resolucao": "A tese em dois eixos delimita claramente duas frentes argumentativas (ex.: negligência estatal em D1 e apatia social em D2), garantindo clareza e previsibilidade ao projeto de texto."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "O uso de conectivos interparágrafos no início de D1, D2 e Conclusão (como 'Em primeiro lugar', 'Além disso', 'Portanto') cumpre a função de:",
        "alternativas": {
            "a": "Evidenciar a progressão temática e articular logicamente as partes autônomas da macroestrutura.",
            "b": "Aumentar a contagem de palavras sem acrescentar valor semântico à argumentação.",
            "c": "Substituir a necessidade de pontuação interna dentro de cada um dos períodos.",
            "d": "Transformar o texto dissertativo em um roteiro instrucional com tópicos enumerados.",
            "e": "Indicar que o texto foi escrito por mais de uma pessoa em turnos alternados de escrita."
        },
        "gabarito": "a",
        "resolucao": "Os conectivos interparágrafos amarram as grandes seções do texto, demonstrando coesão sequencial e domínio das conexões lógicas (Competência 4)."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Na introdução, a ponte entre a contextualização cultural e a apresentação da tese costuma ser realizada por:",
        "alternativas": {
            "a": "Um período de problematização que relaciona a referência conceitual à realidade brasileira contemporânea.",
            "b": "Uma advertência ao leitor de que a obra artística citada não deve ser lida por menores.",
            "c": "Um anúncio formal de que o candidato irá passar em primeiro lugar no curso desejado.",
            "d": "A cópia literal de todas as instruções técnicas da folha de rosto da prova do ENEM.",
            "e": "Uma prece ou mensagem de agradecimento aos deuses pelo bom andamento da prova."
        },
        "gabarito": "a",
        "resolucao": "A problematização faz o elo indispensável: retira a referência cultural do plano abstrato e a conecta com o problema social concreto vivido no Brasil de hoje."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Em relação à extensão física dos parágrafos em uma dissertação nota 1000 de 30 linhas, o equilíbrio macroestrutural recomendado é:",
        "alternativas": {
            "a": "Aproximadamente 6 a 7 linhas para Introdução, 7 a 8 para D1, 7 a 8 para D2 e 6 a 7 para Conclusão.",
            "b": "20 linhas para a Introdução e 3 linhas distribuídas de forma comprimida nos parágrafos restantes.",
            "c": "1 linha para cada parágrafo totalizando trinta parágrafos em forma de poema modernista.",
            "d": "25 linhas para a Proposta de Intervenção e 5 linhas para toda a fundamentação teórica.",
            "e": "Uma distribuição totalmente aleatória com parágrafos de tamanhos discrepantes sem critério."
        },
        "gabarito": "a",
        "resolucao": "O equilíbrio visual e estrutural reflete planejamento: blocos proporcionais garantem que introdução, desenvolvimento e intervenção tenham densidade adequada."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A presença de 'marcas de autoria' ou juízos de valor em um texto argumentativo manifesta-se tipicamente por meio de:",
        "alternativas": {
            "a": "Adjetivos, advérbios e substantivos expressivos que revelam posicionamento crítico sobre o fato relatado.",
            "b": "Uso obrigatório de verbos em primeira pessoa do singular acompanhados da expressão 'eu acho'.",
            "c": "Invenção de palavras inexistentes no dicionário para demonstrar genialidade estilística.",
            "d": "Colocação de assinaturas pessoais e pseudônimos ao final de cada período da dissertação.",
            "e": "Repetição da palavra 'coisa' para designar todas as instituições públicas do país."
        },
        "gabarito": "a",
        "resolucao": "Modalizadores discursivos, léxico avaliativo e adjetivação precisa (ex.: 'cenário alarmante', 'inércia estatal', 'avanços incipientes') evidenciam autoria crítica sem perder a impessoalidade."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "O recurso da 'circularidade textual' ocorre na macroestrutura da redação quando o autor:",
        "alternativas": {
            "a": "Retoma no parágrafo conclusivo a mesma alusão ou metáfora utilizada na abertura da introdução.",
            "b": "Repete os mesmos argumentos de D1 no D2 sem acrescentar nenhuma informação nova.",
            "c": "Escreve as frases em formato circular na folha oficial para inovar o design visual.",
            "d": "Termina o texto exatamente com a mesma frase que abriu o primeiro parágrafo sem alterar nada.",
            "e": "Faz o leitor voltar repetidamente ao início por não conseguir entender o sentido do texto."
        },
        "gabarito": "a",
        "resolucao": "A circularidade (ou moldura) fecha o ciclo argumentativo com elegância retórica, retomando na conclusão o repertório de abertura e demonstrando projeto de texto impecável."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A atitude do candidato diante dos textos motivadores da prova de redação do ENEM deve ser de:",
        "alternativas": {
            "a": "Leitura reflexiva para compreender o tema e extrair pistas analíticas, sem jamais copiar trechos literais.",
            "b": "Cópia integral das frases dos textos de apoio para preencher o espaço mínimo de linhas da prova.",
            "c": "Ignorar completamente a coletânea sem sequer ler as instruções ou as fontes dos gráficos.",
            "d": "Reescrever o texto motivador com sinônimos banais mantendo exatamente a mesma estrutura.",
            "e": "Criticar agressivamente os autores dos textos de apoio chamando-os de incompetentes no texto."
        },
        "gabarito": "a",
        "resolucao": "Os textos motivadores servem de trampolim e balizador temático. Trechos copiados são desconsiderados na contagem de linhas e penalizados na Competência 2."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A fuga total ao tema acarreta qual consequência oficial na correção da redação do ENEM?",
        "alternativas": {
            "a": "Nota zero automática na redação, impossibilitando a avaliação de qualquer outra competência.",
            "b": "Perda de apenas 40 pontos na Competência 2, mantendo as demais notas inalteradas.",
            "c": "Bonificação especial por demonstrar criatividade e coragem para inovar o assunto proposto.",
            "d": "Obrigatoriedade de refazer a prova em uma segunda chamada especial na semana seguinte.",
            "e": "Desconto proporcional de pontos apenas se o candidato não tiver citado filósofos gregos."
        },
        "gabarito": "a",
        "resolucao": "A fuga total ao tema é critério sumário de anulação (nota zero) em todo o exame, pois o texto não cumpre a tarefa comunicativa solicitada."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Análise de Aplicação e Mecanismos
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Considere o seguinte trecho introdutório de redação:\n'Na obra Modernidade Líquida, o sociólogo Zygmunt Bauman argumenta que a fragilização dos laços humanos gera insegurança e individualismo. De maneira análoga, no Brasil hodierno, o estigma associado às doenças mentais reflete essa fragmentação da solidariedade, evidenciando tanto a negligência estatal em promover atendimento psicológico quanto a desinformação enraizada na sociedade.'\nEm relação ao projeto de texto e macroestrutura, os elementos destacados no final do período cumprem a função de:",
        "alternativas": {
            "a": "Apresentar a tese com dois eixos argumentativos delimitados que orientarão respectivamente o D1 e o D2.",
            "b": "Formular a proposta de intervenção social com os cinco elementos exigidos pelo INEP antecipadamente.",
            "c": "Justificar a biografia do sociólogo Zygmunt Bauman como modelo de liderança moral.",
            "d": "Encerrar o debate temático sem a necessidade de continuidade nos parágrafos subsequentes.",
            "e": "Exemplificar um caso clínico individual vivenciado pelo candidato em sua rotina escolar."
        },
        "gabarito": "a",
        "resolucao": "Ao apontar 'tanto a negligência estatal [...] quanto a desinformação enraizada', o estudante estabelece uma tese bipartite, prometendo ao leitor que D1 discutirá o Estado e D2 a sociedade."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Analise a estrutura deste parágrafo de desenvolvimento:\n'Em primeiro lugar, cabe pontuar que a ausência de políticas públicas efetivas perpetua a invisibilidade dos grupos vulneráveis. De acordo com o filósofo Thomas Hobbes, o Estado foi criado para garantir segurança e bem-estar aos cidadãos, cabendo-lhe proteger a dignidade humana. Contudo, quando o poder público se omite na garantia do registro civil, rompe-se esse pacto primordial, condenando milhares de brasileiros à marginalização social e à perda de direitos fundamentais. Desse modo, urge superar essa inércia administrativa.'\nA articulação interna dos períodos demonstra que o autor:",
        "alternativas": {
            "a": "Conectou topicamente a ideia central ao filósofo clássico e extraiu uma consequência crítica aplicada à realidade brasileira.",
            "b": "Limitou-se a resumir o pensamento hobbesiano sem aplicar a teoria ao problema contemporâneo abordado.",
            "c": "Cometeu erro de pontuação ao usar conectivos adversativos e conclusivos em posições oracionais proibidas.",
            "d": "Substituiu indevidamente a fundamentação argumentativa por uma proposta de intervenção governamental prematura.",
            "e": "Produziu um parágrafo monoperiódico confuso que prejudicou a clareza da tese defendida na introdução."
        },
        "gabarito": "a",
        "resolucao": "O parágrafo apresenta organicidade exemplar: tópico frasal claro, repertório legítimo (Hobbes), vínculo produtivo com a quebra do pacto social e fecho com senso crítico."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Observe a seguinte tentativa de introdução sobre o tema 'Desafios para a valorização de comunidades e povos tradicionais no Brasil':\n'O Brasil é um país muito bonito e grande, cheio de florestas e povos indígenas que vivem em paz na natureza desde a época do descobrimento em 1500 por Pedro Álvares Cabral.'\nDo ponto de vista da macroestrutura dissertativa exigida no ENEM, esse parágrafo apresenta falha crítica porque:",
        "alternativas": {
            "a": "Apresenta caráter puramente descritivo e romântico, omitindo a problematização crítica e a formulação de uma tese explícita.",
            "b": "Ultrapassou o limite máximo de trinta linhas permitido na folha oficial de resposta da prova.",
            "c": "Utilizou vocabulário excessivamente rebuscado que impede a compreensão do leitor médio contemporâneo.",
            "d": "Apresentou proposta de intervenção social detalhada em desacordo com as diretrizes do Ministério da Educação.",
            "e": "Citou uma data histórica que não possui registro nos anais da historiografia oficial brasileira."
        },
        "gabarito": "a",
        "resolucao": "O parágrafo recai na descrição ingênua e idealizada, sem reconhecer conflitos, sem problematizar os desafios reais (violência, esbulho de terras, preconceito) e sem expor uma tese fundamentada."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Em relação à organicidade do projeto de texto, quando o candidato promete na introdução discutir as causas 'X' (omissão governamental) e 'Y' (herança cultural patriarcal), mas desenvolve no D2 a 'influência dos algoritmos nas redes digitais', ocorre:",
        "alternativas": {
            "a": "Uma quebra de coerência no projeto de texto, penalizada na Competência 3 por falta de cumprimento do plano prometido.",
            "b": "Uma valorização automática pela capacidade demonstrada de surpreender o leitor com tópicos novos.",
            "c": "A anulação sumária de todo o texto com atribuição imediata de nota zero em todas as competências.",
            "d": "A perda de pontos na Competência 1 em razão de desvio das regras formais de ortografia e pontuação.",
            "e": "Uma compensação automática na Competência 5 pelo acréscimo de elementos tecnológicos avançados."
        },
        "gabarito": "a",
        "resolucao": "O projeto de texto avalia o planejamento estratégico: se o candidato planeja abordar Y e aborda Z, fica patente o extravio de foco argumentativo e a quebra do plano textual previamente arquitetado."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Leia o parágrafo a seguir:\n'Além disso, a alienação social funciona como catalisadora da problemática. Consoante o filósofo Theodor Adorno, a Indústria Cultural padroniza comportamentos e anestesia a capacidade de reflexão crítica dos indivíduos. Nessa lógica, manipulada por estímulos comerciais e pela desinformação em massa, grande parcela da população banaliza as desigualdades históricas, adotando uma postura de apatia coletiva diante do sofrimento alheio. Assim, perpetua-se um ciclo de conformismo que inviabiliza mudanças estruturais.'\nO termo 'Nessa lógica' desempenha no texto a função de:",
        "alternativas": {
            "a": "Operador coesivo anafórico que articula o conceito teórico citado à realidade da passividade social analisada.",
            "b": "Marcador temporal que indica acontecimentos passados ocorridos durante a Idade Média europeia.",
            "c": "Conjunção concessiva que contradiz frontalmente a teoria de Adorno apresentada no período anterior.",
            "d": "Elemento catafórico que anuncia a proposta de intervenção detalhada que será feita na conclusão.",
            "e": "Recurso estilístico puramente poético sem qualquer função no encadeamento lógico do argumento."
        },
        "gabarito": "a",
        "resolucao": "'Nessa lógica' retoma a premissa de Adorno (anestesia crítica) e projeta sua aplicação causal direta no comportamento apático da população brasileira contemporânea."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Na construção do parágrafo de desenvolvimento, a técnica da 'contra-argumentação' (ou concessão argumentativa) consiste em:",
        "alternativas": {
            "a": "Reconhecer um argumento contrário inicial para, em seguida, refutá-lo com dados e justificativas mais robustas.",
            "b": "Mudar de opinião no meio do parágrafo e concordar inteiramente com a tese oposta à sua.",
            "c": "Atacar a integridade moral das pessoas que pensam de maneira diferente da defendida pelo autor.",
            "d": "Listar dez argumentos desfavoráveis sem responder a nenhum deles ao longo de toda a dissertação.",
            "e": "Escrever duas versões antagônicas do mesmo argumento separadas por uma barra inclinada."
        },
        "gabarito": "a",
        "resolucao": "A concessão retórica enriquece o projeto de texto: o autor antecipa uma objeção plausível ('Embora avanços legislativos tenham ocorrido...') para refutá-la firmemente com a realidade concreta ('a prática ainda se mostra ineficaz')."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Considere duas alusões utilizadas por candidatos ao discutir o tema da manipulação do comportamento do usuário pelo controle de dados na internet:\nCandidato 1: 'Isso lembra o livro 1984, de George Orwell, onde o Grande Irmão vigiava todo mundo com telas.'\nCandidato 2: 'Na distopia 1984, de George Orwell, a teletela simboliza a onipresença do Estado na vigilância comportamental. De maneira análoga, os algoritmos das grandes corporações tecnológicas monitoram as preferências individuais, convertendo dados privados em ferramentas invisíveis de direcionamento do consumo e da opinião pública.'\nA comparação entre os dois usos evidencia que:",
        "alternativas": {
            "a": "O Candidato 2 transformou a referência em repertório produtivo e legítimo, enquanto o Candidato 1 fez menção superficial e imprecisa.",
            "b": "O Candidato 1 foi mais eficiente por ser sintético e evitar o uso de palavras difíceis de ler.",
            "c": "Ambos os candidatos serão penalizados porque livros de ficção literária são proibidos na prova do ENEM.",
            "d": "O Candidato 2 cometeu plágio da obra orwelliana por descrever com exatidão a função da teletela.",
            "e": "O Candidato 1 demonstrou maior domínio da norma culta ao utilizar a palavra 'onde' com sentido abstrato."
        },
        "gabarito": "a",
        "resolucao": "O repertório do Candidato 2 articula a obra literária com a dinâmica real dos algoritmos digitais (produtividade argumentativa), enquanto o Candidato 1 apenas lançou a obra de forma vaga e com desvio de regência/coesão ('onde')."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "O conceito de 'tese implícita' em redações de estudantes costuma ser apontado como fragilidade por corretores porque:",
        "alternativas": {
            "a": "Obriga o leitor a inferir o posicionamento do autor, enfraquecendo a clareza e a assertividade do texto dissertativo.",
            "b": "Garante automaticamente nota 1000 por criar um enigma poético estimulante na leitura da introdução.",
            "c": "Transgride as regras gramaticais de concordância verbal prescritas pelos manuais de sintaxe.",
            "d": "Impede o uso de citações filosóficas nos parágrafos centrais de fundamentação teórica.",
            "e": "Resulta sempre na perda total dos pontos da Competência 1 destinada à norma culta escrita."
        },
        "gabarito": "a",
        "resolucao": "No texto dissertativo-argumentativo do ENEM, a tese deve ser explícita, clara e objetiva. Textos com tese diluída ou implícita perdem densidade e geram dúvidas avaliativas na Competência 3."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Leia o seguinte período formulado para finalizar um parágrafo de desenvolvimento:\n'Dessa forma, enquanto o poder público persistir em tratar a educação profissional como prioridade secundária, o país permanecerá refém do subdesenvolvimento socioeconômico.'\nA estratégia retórica utilizada nesse fecho de parágrafo é:",
        "alternativas": {
            "a": "Construir uma oração condicional/temporal que projeta uma consequência grave da inação, reforçando a tese.",
            "b": "Apresentar uma solução técnica imediata com verbas orçamentárias descritas em algarismos romanos.",
            "c": "Pedir desculpas ao leitor pelo tom enfático utilizado nas frases anteriores do mesmo parágrafo.",
            "d": "Realizar uma consulta popular direta sobre as prioridades educacionais das prefeituras brasileiras.",
            "e": "Encerrar a discussão afirmando que não existem soluções possíveis para os problemas do país."
        },
        "gabarito": "a",
        "resolucao": "O fecho com estrutura correlativa ('enquanto... permanecerá...') denuncia o custo social da inércia pública, amarrando a análise com forte impacto retórico e autoria."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Quando um candidato utiliza a seguinte estratégia argumentativa: D1 aborda as 'causas históricas e estruturais' do problema, e D2 aborda os 'efeitos sociais e cotidianos na vida dos cidadãos', ele está empregando uma relação lógica de:",
        "alternativas": {
            "a": "Causa e consequência (ou etiologia e impacto), que confere consistência complementar ao projeto de texto.",
            "b": "Metáfora e metonímia poética para transformar a dissertação acadêmica em um soneto clássico.",
            "c": "Contradição irreconciliável que anula os argumentos apresentados em ambas as partes do texto.",
            "d": "Narração de ficção científica ambientada em um futuro distópico pós-apocalíptico.",
            "e": "Descrição física de paisagens naturais com vocabulário de botânica e zoologia aplicada."
        },
        "gabarito": "a",
        "resolucao": "A estrutura de causa (D1) e consequência/impacto (D2) é uma das relações lógicas mais sólidas e consagradas para demonstrar domínio analítico e progressão temática consistente."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Um estudante iniciou seu texto com a menção ao artigo 6º da Constituição Federal de 1988 ('São direitos sociais a educação, a saúde, a alimentação...'). Para garantir que essa citação não seja taxada como 'repertório coringa' improdutivo, o estudante deve obrigatoriamente:",
        "alternativas": {
            "a": "Demonstrar pontualmente de que maneira o problema da frase-tema representa um descompasso entre a letra da lei e a realidade factual.",
            "b": "Copiar todos os artigos subsequentes da Constituição até preencher o primeiro parágrafo inteiro.",
            "c": "Afirmar que a Constituição brasileira de 1988 não possui valor jurídico perante o direito internacional.",
            "d": "Citar o nome completo de todos os deputados constituintes que participaram da Assembleia de 1987.",
            "e": "Usar a expressão em latim 'dura lex, sed lex' repetidamente ao longo de todo o texto dissertativo."
        },
        "gabarito": "a",
        "resolucao": "A Carta Magna só se torna produtiva quando contrastada com a prática (teoria da 'cidadania de papel' de Gilberto Dimenstein): o direito constitucional existe no papel, mas é negado na vida concreta dos vulneráveis."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Analise a formulação do tópico frasal a seguir:\n'Sob essa perspectiva, urge destacar a negligência familiar na mediação do consumo digital de crianças.'\nEsse período cumpre com precisão as normas da boa escrita argumentativa porque:",
        "alternativas": {
            "a": "É conciso, direto, expressa com clareza o agente causador do debate e ancora-se em léxico avaliativo firme.",
            "b": "Apresenta mais de seis linhas ininterruptas com enumeração exaustiva de marcas de aparelhos celulares.",
            "c": "Faz uso de gírias juvenis para se aproximar emocionalmente do público infantil mencionado.",
            "d": "Isola-se do restante do parágrafo por não admitir nenhum desdobramento analítico posterior.",
            "e": "Contém erros de regência verbal deliberados para demonstrar proximidade com a linguagem oral."
        },
        "gabarito": "a",
        "resolucao": "O tópico frasal exemplar caracteriza-se pela concisão e clareza: afirma sem rodeios a tese parcial daquele parágrafo ('negligência familiar na mediação do consumo digital')."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A transição harmoniosa entre D1 e D2 exige recursos coesivos adequados. Assinale a opção que apresenta um conectivo interparágrafo com valor de ADIÇÃO e PROGRESSÃO lógica:",
        "alternativas": {
            "a": "'Além disso, convém enfatizar que a omissão do meio comunitário agrava esse cenário...'",
            "b": "'No entanto, todos os problemas anteriormente citados foram completamente solucionados...'",
            "c": "'Portanto, cabe às famílias transferir toda a responsabilidade de cuidado para as escolas...'",
            "d": "'Por exemplo, no século XVIII os animais domésticos não possuíam vacinação adequada...'",
            "e": "'Em suma, nada do que foi discutido no primeiro parágrafo possui relação com o tema...'"
        },
        "gabarito": "a",
        "resolucao": "'Além disso' (assim como 'Em segundo lugar', 'Paralelamente a isso') marca a soma aditiva de um segundo vetor causal independente, impulsionando a progressão textual."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A ausência de aprofundamento crítico em um parágrafo que apenas relata fatos históricos sem interpretá-los sob a ótica do tema acarreta penalização principalmente porque o texto:",
        "alternativas": {
            "a": "Assume caráter predominantemente expositivo/informativo, enfraquecendo a função dissertativo-argumentativa.",
            "b": "Deixa de atingir o número mínimo de palavras em língua portuguesa exigido pelo edital do exame.",
            "c": "Incorre em crime de plágio contra os historiadores que registraram os acontecimentos narrados.",
            "d": "Obriga a banca avaliadora a consultar livros didáticos de ensino fundamental para checar datas.",
            "e": "Demonstra falta de patriotismo ao lembrar episódios difíceis da memória nacional coletiva."
        },
        "gabarito": "a",
        "resolucao": "A redação do ENEM não é uma prova de conhecimentos gerais nem um texto expositivo enciclopédico. Informações históricas sem análise crítica configuram mera exposição, reduzindo a nota da Competência 3."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Em temas que envolvem termos polissêmicos ou abrangentes (como 'invisibilidade', 'estigma', 'democratização'), o estudante nota 1000 costuma realizar na introdução:",
        "alternativas": {
            "a": "A delimitação conceitual precisa da palavra-chave, ancorando o sentido exato que conduzirá a argumentação.",
            "b": "A supressão do termo para evitar que o corretor perceba a complexidade do assunto debatido.",
            "c": "A substituição do conceito por desenhos ilustrativos no canto superior da folha definitiva.",
            "d": "A acusação de que a banca elaborou uma prova injusta com palavras desconhecidas pelos jovens.",
            "e": "O uso de definições dicionarizadas literais com indicação de páginas e editora do dicionário."
        },
        "gabarito": "a",
        "resolucao": "Definir conceitualmente as palavras nucleares da proposta afasta ambiguidades, impede o tangenciamento e garante foco argumentativo rigoroso."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "O fechamento do parágrafo de introdução com a fórmula: 'Cabe, portanto, analisar as causas governamentais e a negligência social que sustentam esse quadro deplorável' funciona tecnicamente como:",
        "alternativas": {
            "a": "Um roteiro antecipatório explícito que orienta o pacto de leitura entre o autor e a banca examinadora.",
            "b": "Uma tentativa ingênua de encerrar a redação no primeiro terço da folha oficial de resposta.",
            "c": "Uma cópia disfarçada do parágrafo de conclusão elaborado pelos avaliadores do INEP.",
            "d": "Um pedido formal de reconsideração da nota final antes mesmo do início da leitura do texto.",
            "e": "Um artifício estilístico que elimina a necessidade de construir parágrafos de desenvolvimento."
        },
        "gabarito": "a",
        "resolucao": "O roteiro antecipatório explicita o contrato de leitura: anuncia as duas balizas que serão rigorosamente cumpridas em D1 e D2, conferindo clareza e previsibilidade ao projeto."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Ao estruturar o D2 por meio de uma comparação analógica (ex.: 'De modo similar ao que ocorre na área da saúde pública...'), o autor deve assegurar que:",
        "alternativas": {
            "a": "Haja correspondência lógica e estrutural relevante entre os dois elementos confrontados na reflexão.",
            "b": "Os dois elementos comparados sejam exatamente idênticos em todas as suas propriedades físicas.",
            "c": "A analogia ocupe mais de vinte linhas do texto para demonstrar capacidade enciclopédica.",
            "d": "O corretor pertença à mesma profissão ou formação acadêmica do exemplo evocado na reflexão.",
            "e": "A comparação descarte totalmente o tema original da proposta para focar no novo tema."
        },
        "gabarito": "a",
        "resolucao": "Uma analogia argumentativa válida apoia-se em princípios de simetria funcional: o raciocínio aplicado a um domínio bem conhecido ilumina os mecanismos do problema em pauta."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Na redação do ENEM, o uso de perguntas retóricas ao final dos parágrafos de desenvolvimento:",
        "alternativas": {
            "a": "Deve ser evitado ou usado com extrema cautela, pois respostas não explicitadas transmitem incompletude argumentativa.",
            "b": "É obrigatório em todos os parágrafos para demonstrar humildade socrática perante o conhecimento.",
            "c": "Garante automaticamente nota máxima na Competência 4 pela criatividade demonstrada na sintaxe.",
            "d": "Substitui com vantagens pedagógicas o uso de repertórios socioculturais legitimados e comprovados.",
            "e": "Faz com que a redação seja convertida automaticamente para o gênero textual entrevista jornalística."
        },
        "gabarito": "a",
        "resolucao": "Perguntas retóricas soltas fragilizam o texto dissertativo, pois transferem ao leitor o ônus argumentativo que cabe exclusivamente ao autor do texto."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A clareza dos períodos depende diretamente da pontuação e da sintaxe. O truncamento de períodos ocorre quando:",
        "alternativas": {
            "a": "Uma oração subordinada é isolada por ponto final, separando-se indevidamente de sua oração principal.",
            "b": "O candidato utiliza travessões duplos para intercalar uma explicação de natureza conceitual.",
            "c": "O texto apresenta períodos compostos por coordenação unidos pela conjunção aditiva 'e'.",
            "d": "O autor encerra o texto com ponto final exatamente na linha limite da folha de respostas.",
            "e": "O estudante cita versos poéticos com indicação de quebra de estrofes por barras inclinadas."
        },
        "gabarito": "a",
        "resolucao": "O truncamento oracional é uma falha sintática clássica: o estudante põe ponto final onde caberia vírgula, deixando uma oração subordinada (ex.: 'Porque o Estado se omite.') desamparada de sentido autônomo."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "O conceito retórico clássico de 'dispositio' (organização das partes do discurso), formulado por pensadores como Quintiliano e Cícero, manifesta-se no ENEM contemporâneo como:",
        "alternativas": {
            "a": "A macroestrutura em blocos coesos (exórdio/introdução, narração/desenvolvimento e peroração/conclusão).",
            "b": "O ritmo corporal e a gesticulação expressiva utilizados durante a apresentação oral do estudante.",
            "c": "A escolha de figuras de som como aliterações e assonâncias para compor trocadilhos bem-humorados.",
            "d": "A memorização mecânica de todas as fórmulas matemáticas para aplicação em cálculos métricos.",
            "e": "O tom teatral adotado pelos oradores ao declamar poesias épicas em festivais comemorativos."
        },
        "gabarito": "a",
        "resolucao": "A 'dispositio' retórica é a raiz direta da macroestrutura moderna: organizar o pensamento em partes lógicas ordenadas que conduzem a adesão gradativa do auditório à tese proposta."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em 2 Etapas Obrigatórias
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Considere o seguinte rascunho de parágrafo introdutório para o tema 'Caminhos para combater a intolerância religiosa no Brasil':\n'A intolerância religiosa é um problema muito sério que atinge diversas religiões no Brasil e precisa acabar logo. Muitas pessoas sofrem preconceito todos os dias nas ruas e templos por causa de suas crenças. Para combater isso, o governo deve criar leis mais duras e a mídia fazer campanhas educativas para que todos possam ter paz e respeito mútuo.'\nAvalie a fragilidade macroestrutural desse parágrafo sob a ótica da Matriz do INEP.",
        "alternativas": {
            "a": "O texto antecipa precipitadamente a proposta de intervenção detalhada na introdução, omitindo a contextualização com repertório sociocultural legitimado e a formulação de uma tese analítica estruturada.",
            "b": "O candidato cometeu erro de concordância verbal ao empregar o sujeito coletivo acompanhado de predicativo nominal flexionado no singular.",
            "c": "A introdução está perfeita e alinhada ao nível 5 da Competência 3 por apresentar soluções práticas logo nas primeiras linhas.",
            "d": "O parágrafo apresenta vocabulário excessivamente rebuscado que ultrapassa a capacidade de julgamento dos corretores de redação.",
            "e": "Houve plágio evidente da Constituição Federal de 1988 sem a devida referência ao número de registro no Diário Oficial."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a funcionalidade orgânica da introdução na macroestrutura dissertativa: seu papel é contextualizar tematicamente (com repertório de base legitimado) e recortar o problema delimitando a tese, jamais esgotar a intervenção prática nas linhas iniciais.\n- **Etapa 2:** Diagnosticar a anomalia estrutural do trecho: o autor gastou metade da introdução descrevendo soluções operacionais que pertencem ao parágrafo de conclusão, resultando em ausência de fundamentação teórica e comprometimento do projeto de texto."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Leia com atenção este desenvolvimento 1 (D1):\n'Em primeiro lugar, a indiferença governamental potencializa o drama da insegurança alimentar. De acordo com o sociólogo Boaventura de Sousa Santos, o Estado contemporâneo muitas vezes atua como um produtor ativo de não existências, invisibilizando demandas básicas de parcelas marginalizadas. Com efeito, ao destinar recursos orçamentários insuficientes para programas de distribuição de renda e agricultura familiar, o poder público condena milhões à miséria calada, transformando o direito à alimentação digna em privilégio restrito. Desse modo, rompe-se o compromisso cívico que deveria assegurar cidadania plena a todos.'\nAponte a razão técnica que torna esse parágrafo um modelo de excelência argumentativa.",
        "alternativas": {
            "a": "A articulação harmoniosa entre asserção temática, repertório sociológico produtivo com transposição conceitual e análise crítica vigorosa das causas concretas.",
            "b": "O uso de linguagem informal que aproxima o leitor da dura realidade vivida pelas famílias de baixa renda do interior.",
            "c": "A presença de dados estatísticos quantitativos extraídos da prova de matemática do mesmo dia do exame.",
            "d": "A substituição total da norma culta da língua por figuras de estilo poéticas que emocionam a banca corretora.",
            "e": "A ausência deliberada de conectivos oracionais para permitir leituras múltiplas e interpretações subjetivas livres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmontar os quatro períodos constituintes: período 1 traz o tópico frasal (indiferença governamental e fome); período 2 legitima com Boaventura ('produção de não existências'); período 3 estabelece o vínculo produtivo com verbas públicas e agricultura familiar; período 4 conclui criticando o rompimento do compromisso cívico.\n- **Etapa 2:** Concluir pela maturidade retórica: o candidato não apenas citou o pensador, mas usou o conceito sociológico como lente analítica para explicar a mecânica da omissão orçamentária brasileira."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Em uma redação sobre 'Os impactos da inteligência artificial no mercado de trabalho brasileiro', o estudante redige no D1:\n'A inteligência artificial surgiu há muito tempo com Alan Turing durante a Segunda Guerra Mundial quando ele quebrou a máquina Enigma na Inglaterra e depois disso os computadores evoluíram muito chegando aos celulares e aos programas modernos como o ChatGPT que hoje todo mundo usa para conversar e fazer trabalhos escolares.'\nQual é a falha preponderante de projeto de texto constatada nesse segmento?",
        "alternativas": {
            "a": "Predomínio de narração informativa e anedótica desvinculada do impacto socioeconômico no emprego, resultando em argumentação improdutiva.",
            "b": "Ausência de concordância verbal entre o verbo 'surgir' e o substantivo composto 'inteligência artificial'.",
            "c": "Falta de citação expressa do valor em dinheiro cobrado pelas assinaturas de ferramentas digitais no mercado.",
            "d": "Defesa explícita de crimes cibernéticos com apologia a invasões de sistemas governamentais sigilosos.",
            "e": "Uso de termos em língua inglesa sem a devida certidão consular emitida pelo tribunal regional competente."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a função exigida no parágrafo argumentativo: espera-se a análise dos efeitos da IA sobre a precarização, requalificação ou extinção de postos de trabalho no Brasil contemporâneo.\n- **Etapa 2:** Identificar o desvio tipológico: o texto degenerou em uma linha do tempo histórica enciclopédica (Turing, Segunda Guerra, celulares), sem formular argumento, sem apontar consequências para os trabalhadores e sem relacionar o fato à realidade brasileira."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Analise a relação de causa e consequência formulada neste período:\n'O aumento exponencial da circulação de notícias falsas nas redes sociais (causa) decorre diretamente da falta de criticidade dos usuários aliada aos algoritmos de engajamento predatório (fatores condicionantes), gerando como consequência a corrosão dos consensos democráticos fundamentais.'\nPara transformar essa reflexão em um projeto de texto bilateral perfeito, o candidato deve estruturar seu plano em:",
        "alternativas": {
            "a": "D1 dedicado à arquitetura dos algoritmos que priorizam conflito (fator econômico-tecnológico) e D2 dedicado à fragilidade educacional na leitura crítica da mídia (fator sociocultural).",
            "b": "D1 defendendo o fechamento imediato da internet e D2 propondo a proibição de aparelhos de telefone móvel para todos os cidadãos.",
            "c": "D1 elogiando os avanços das redes digitais e D2 repetindo exatamente as mesmas frases com ponto de exclamação.",
            "d": "D1 transcrevendo artigos de leis eleitorais revogadas e D2 solicitando desculpas aos dirigentes das redes sociais.",
            "e": "Dois parágrafos de introdução sucessivos sem nenhum espaço para parágrafos de fundamentação analítica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmembrar as variáveis explicativas: a polarização digital tem base dual — por um lado, o modelo de negócios das plataformas que mercantiliza a desinformação; por outro, a vulnerabilidade cognitiva do cidadão sem letramento midiático.\n- **Etapa 2:** Harmonizar com a macroestrutura: destinar D1 para a responsabilidade das corporações/algoritmos e D2 para a dimensão formativa/educacional assegura cobertura analítica exaustiva e sem sobreposições."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Considere o seguinte parágrafo conclusivo:\n'Infere-se, portanto, que medidas são necessárias para reduzir os problemas da saúde mental juvenil. Assim, a escola, como ambiente formador, deve promover oficinas periódicas com psicólogos, mediante verbas governamentais, a fim de orientar os estudantes e identificar sinais precoces de sofrimento psíquico, garantindo o acolhimento necessário. Desse modo, o Brasil poderá assegurar a seus jovens o pleno florescimento humano.'\nSob o prisma da micro e macroestrutura, o período final ('Desse modo, o Brasil...') desempenha a função de:",
        "alternativas": {
            "a": "Fecho de ouro ou frase de efeito que arremata a dissertação, conectando a eficácia da intervenção ao retorno do equilíbrio social prometido na introdução.",
            "b": "Segundo tópico frasal do parágrafo conclusivo que reinicia o ciclo de debates em busca de novas divergências.",
            "c": "Anulação da proposta de intervenção anterior por demonstrar pessimismo infundado com a educação escolar.",
            "d": "Elemento de detalhamento exclusivo do agente escolar que substitui a necessidade de verbo de ação.",
            "e": "Cópia não autorizada do preâmbulo da declaração de independência dos Estados Unidos da América."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a anatomia clássica da conclusão nota 1000: retoma a tese inicial -> apresenta a proposta de intervenção social com os cinco elementos -> conclui com um fecho reflexivo (fecho de ouro).\n- **Etapa 2:** Avaliar a potência do período final: ele devolve a perspectiva transformadora à sociedade brasileira, selando a coerência interna do texto e fechando o circuito comunicativo da dissertação."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Um candidato comete a seguinte falha em seu D2:\n'Outro fator relevante é a desigualdade educacional no Brasil. Em 1930, a Revolução de 30 mudou a política brasileira. Getúlio Vargas assumiu o poder e criou as leis trabalhistas. Isso foi bom para os trabalhadores urbanos. Hoje em dia ainda tem muita gente que não consegue estudar direito.'\nDo ponto de vista da progressão tópica e coesão referencial, esse parágrafo apresenta:",
        "alternativas": {
            "a": "Grave fragmentação temática e ruptura de pertinência argumentativa, pois o repertório de Vargas não sustenta nem dialoga com o tópico da desigualdade escolar contemporânea.",
            "b": "Excelente domínio histórico com demonstração de conhecimentos enciclopédicos dignos de premiação acadêmica internacional.",
            "c": "Adequação plena ao modelo do INEP por apresentar frases curtas com verbos no pretérito perfeito do indicativo.",
            "d": "Uso impecável de operadores argumentativos de contraposição que facilitam a compreensão dos fatos relatados.",
            "e": "Erro exclusivo de pontuação decorrente da ausência de reticências após as datas históricas citadas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Rastrear a conexão lógica entre os períodos: o tópico anuncia 'desigualdade educacional'; em seguida salta para Getúlio Vargas e direitos trabalhistas sem mediação; finaliza com uma constatação genérica e desconectada.\n- **Etapa 2:** Identificar a penalização: na Competência 3, repertórios sem vínculo temático ou analítico com o foco da discussão são classificados como 'não pertinentes' e 'improdutivos', despencando a nota para os níveis inferiores."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Ao planejar a redação, o estudante adota o seguinte esquema gráfico mental:\n- Introdução: Cidadania Mutilada (Milton Santos) + Tese (Omissão Governamental e Desinformação Popular)\n- D1: Omissão Governamental + Teoria da Banalidade do Mal (Hannah Arendt adaptada à burocracia estatal)\n- D2: Desinformação Popular + Conceito de Habitus (Pierre Bourdieu na naturalização de desigualdades)\n- Conclusão: Ministério competente + Ações estruturais + Retomada de Milton Santos\nEsse arranjo conceitual é classificado tecnicamente na grade de correção como:",
        "alternativas": {
            "a": "Projeto de texto estratégico, consistente e com autoria, no qual todas as partes se articulam de maneira orgânica e produtiva.",
            "b": "Agrupamento mecânico de nomes de autores que inviabiliza a originalidade discursiva do candidato.",
            "c": "Esquema falho por utilizar pensadores estrangeiros para interpretar desafios da realidade brasileira.",
            "d": "Tentativa inadequada de transformar a prova de redação em uma tese de doutorado em ciência política.",
            "e": "Estrutura reprovada pela banca por não apresentar citações diretas com as páginas dos livros citados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a simetria arquitetônica: a tese anunciada na introdução encontra desdobramento perfeito em D1 e D2 com autores pertinentes e complementares, culminando em fechamento circular na conclusão.\n- **Etapa 2:** Validar a conformidade com o Nível 5 da Competência 3: projeto de texto com marcas claras de autoria, hierarquia rigorosa de ideias e sem lacunas argumentativas."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Leia a introdução produzida por um estudante:\n'A escritora Carolina Maria de Jesus, em sua obra Quarto de Despejo, relata a crueza da fome e o abandono enfrentado pelos moradores da favela do Canindé na década de 1950. Fora da literatura, a contemporaneidade brasileira ainda assiste à persistência dessa vulnerabilidade, que se perpetua tanto pela insuficiência de investimentos estruturais na habitação digna quanto pelo preconceito territorial que estigmatiza as periferias.'\nQual elemento assegura a transição impecável da referência literária para o tema factual?",
        "alternativas": {
            "a": "O operador de transposição analógica 'Fora da literatura, a contemporaneidade brasileira ainda assiste...', estabelecendo paralelismo entre ficção/memória e realidade presente.",
            "b": "A inclusão de algarismos arábicos para indicar a década precisa em que o livro foi originalmente editado.",
            "c": "O uso de adjetivos superlativos absolutos para descrever a genialidade artística da autora homenageada.",
            "d": "A menção ao nome do bairro paulistano Canindé como comprovação de veracidade documental.",
            "e": "A ausência de subordinação sintática nos períodos que compõem o encerramento do primeiro parágrafo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Observar como autores experientes cruzam repertório cultural com a realidade concreta: é preciso um conector ou expressão de ancoragem que diga ao leitor 'a metáfora acabou, vamos ao Brasil real'.\n- **Etapa 2:** Identificar a expressão-chave: 'Fora da literatura, a contemporaneidade brasileira ainda assiste...' constrói essa ponte conceitual de forma fluida, tornando o repertório de Carolina Maria de Jesus perfeitamente legítimo e produtivo."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Considere as afirmações sobre a construção da 'autoria' na redação do ENEM:\nI. A autoria manifesta-se pela escolha consciente de vocabulário preciso e modalizadores que indicam criticidade, sem recorrer a clichês ou frases feitas.\nII. A autoria exige que o candidato use obrigatoriamente a primeira pessoa do singular ('eu penso', 'no meu ver') para atestar originalidade.\nIII. A autoria revela-se no modo como os repertórios socioculturais são subordinados ao argumento do autor, e não o contrário.\nEstá correto o que se afirma em:",
        "alternativas": {
            "a": "I e III, apenas.",
            "b": "II, apenas.",
            "c": "I, II e III.",
            "d": "II e III, apenas.",
            "e": "Nenhuma das afirmações está correta."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Julgar os itens conceituais: o item I é verdadeiro, pois autoria reside na densidade estilística e crítica; o item III é verdadeiro, pois o candidato maduro comanda o repertório, usando-o como ferramenta e não como muleta expositiva.\n- **Etapa 2:** Identificar o erro do item II: a tradição do texto dissertativo do ENEM privilegia a impessoalidade (terceira pessoa do singular ou primeira do plural comedida); o uso de 'eu acho/eu penso' empobrece o registro formal e é desaconselhado."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Analise a falha argumentativa conhecida como 'abismo lógico' (non sequitur) no seguinte trecho:\n'O descarte incorreto de lixo eletrônico polui rios e contamina solos com metais pesados. Prova disso é que os jovens contemporâneos não leem livros clássicos da literatura brasileira.'\nPor que esse parágrafo compromete fatalmente a Competência 3?",
        "alternativas": {
            "a": "Porque a premissa sobre poluição ambiental por lixo eletrônico não possui conexão de causalidade, correlação ou implicação lógica com os hábitos literários da juventude.",
            "b": "Porque afirma falsamente que livros clássicos de literatura não são lidos por estudantes do ensino médio.",
            "c": "Porque emprega a expressão de transição 'Prova disso é que' no início de um período oracional independente.",
            "d": "Porque não especifica quais elementos químicos pesados foram detectados nas amostras de água de rios urbanos.",
            "e": "Porque desrespeita as normas de preservação do patrimônio histórico e artístico nacional estabelecidas pelo IPHAN."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a inferência lógica: um argumento de sustentação deve apresentar vínculo de causa, efeito, analogia ou evidência com a asserção inicial que pretende demonstrar.\n- **Etapa 2:** Evidenciar o abismo lógico (non sequitur): ler ou não Machado de Assis não explica nem comprova a taxa de descarte de baterias de celular em aterros; a quebra brutal de nexo destrói a coerência interna do parágrafo."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Leia o seguinte período formulado para abrir a discussão em um D1 sobre mobilidade urbana:\n'De início, vale ressaltar que a priorização histórica do modal rodoviário em detrimento do transporte público ferroviário e metroviário gerou cidades segregadas e congestionadas.'\nSob o ponto de vista da morfossintaxe e da retórica argumentativa, a expressão 'em detrimento de' funciona como:",
        "alternativas": {
            "a": "Locução prepositiva que expressa ideia de prejuízo/desvantagem comparativa, demarcando com precisão a escolha política criticada pelo autor.",
            "b": "Conjunção coordenativa explicativa que introduz a solução prática para as obras de infraestrutura municipal.",
            "c": "Advérbio de modo que caracteriza a velocidade média alcançada pelos trens metropolitanos urbanos.",
            "d": "Pronome indefinido que substitui a menção nominal aos prefeitos responsáveis pelas vias de circulação.",
            "e": "Expressão arcaica proscrita pela gramática padrão moderna por gerar dúvidas de interpretação no leitor."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar o significado e a função de 'em detrimento de': equivale a 'com prejuízo de', 'com dano a'. Denota que a expansão das rodovias se deu com o abandono proposital de ferrovias e metrôs.\n- **Etapa 2:** Avaliar o ganho argumentativo: o termo estabelece um juízo de valor crítico e fundamentado sobre o planejamento urbano excludente, conferindo precisão semântica ao tópico frasal."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Em uma redação sobre 'O papel do trabalho voluntário na transformação social', o candidato redige em D1:\n'O voluntariado é maravilhoso porque ajuda as pessoas e quando você ajuda o próximo você se sente bem consigo mesmo e Deus abençoa sua família trazendo muitas coisas boas e felicidade para todos os que praticam o bem sem olhar a quem.'\nAvaliando esse trecho pelos padrões do texto acadêmico e da redação do ENEM, constata-se que:",
        "alternativas": {
            "a": "O texto recai em discurso moralista, emotivo e de fundo confessional/religioso, esvaziando a densidade analítica e sociológica indispensável à dissertação laica e argumentativa.",
            "b": "O candidato demonstrou alta erudição teórica ao transcrever provérbios populares de sabedoria ancestral.",
            "c": "O parágrafo deve receber pontuação máxima por incentivar a harmonia espiritual entre os povos da terra.",
            "d": "A frase comete crime constitucional inafiançável ao citar a palavra Deus em exame público oficial.",
            "e": "Houve erro imperdoável de ortografia na grafia do substantivo 'próximo' que deveria ser grafado com dois esses."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Lembrar o gênero e o contexto comunicativo: a redação do ENEM é uma dissertação acadêmico-cidadã laica, que exige argumentos racionais, empíricos, sociológicos e de direitos humanos.\n- **Etapa 2:** Diagnosticar o viés confessional: apelos de natureza religiosa ('Deus abençoa', 'praticar o bem sem olhar a quem') são subjetivos e não constituem fundamentação argumentativa válida em uma análise de políticas públicas e cidadania."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Analise a estratégia de 'fecho de parágrafo' aplicada em D1:\n'Assim, enquanto a invisibilidade do trabalho de cuidado realizado pelas mulheres for encarada como vocação natural e não como motor econômico não remunerado, a equidade de gênero no país continuará sendo mera ilusão retórica.'\nEssa formulação atinge o nível máximo de proficiência porque:",
        "alternativas": {
            "a": "Sintetiza a discussão com forte poder analítico, denuncia a naturalização ideológica do problema e reforça a tese com vocabulário expressivo e coeso.",
            "b": "Elimina a necessidade de apresentar propostas de intervenção governamental na conclusão do texto.",
            "c": "Apresenta dados orçamentários secretos que não eram de conhecimento da comunidade acadêmica brasileira.",
            "d": "Substitui com vantagens estilísticas o uso de verbos no modo subjuntivo por formas nominais isoladas.",
            "e": "Utiliza termos de gíria que modernizam o debate sobre os papéis sociais masculinos e femininos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar os conceitos mobilizados: o período desmonta a falácia da 'vocação biológica', resgatando o conceito econômico do trabalho reprodutivo não pago.\n- **Etapa 2:** Examinar a forma sintática: a correlação 'enquanto... continuará sendo...' fecha o parágrafo com contundência e elegância, provando controle de projeto de texto e apuro estilístico."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Leia este período de uma redação sobre patrimônio histórico:\n'A negligência na preservação dos museus nacionais — evidenciada de modo trágico no incêndio do Museu Nacional no Rio de Janeiro em 2018 — revela o descaso histórico do poder público com a memória coletiva e o patrimônio cultural do povo brasileiro.'\nO trecho intercalado entre travessões duplos desempenha a função retórica de:",
        "alternativas": {
            "a": "Exemplificação factual de alto impacto empírico que valida e sustenta a asserção sobre o descaso governamental.",
            "b": "Retificação gramatical de um termo que havia sido incorretamente grafado no período precedente.",
            "c": "Supressão de conteúdo proibido para evitar o desrespeito aos direitos humanos consagrados em lei.",
            "d": "Homenagem fúnebre aos funcionários da instituição sem relação com o debate da proposta temática.",
            "e": "Citação indireta do roteiro de um documentário cinematográfico de ficção científica nacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o recurso estilístico-sintático: o uso de travessões explicativos serve para intercalar uma evidência empírica incontestável sem quebrar a harmonia da oração principal.\n- **Etapa 2:** Julgar a função argumentativa: o incêndio de 2018 funciona como prova documental concreta (argumento por evidência) de que o descaso não é retórico, mas custou um acervo científico insubstituível."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Considere a tese formulada a seguir:\n'Nesse contexto, torna-se imperioso analisar de que modo a conivência institucional e o individualismo contemporâneo perpetuam a precarização das condições de vida dos trabalhadores informais no Brasil.'\nCaso o candidato redija o D1 abordando o individualismo contemporâneo e o D2 abordando a conivência institucional, ocorrerá:",
        "alternativas": {
            "a": "Uma ligeira inversão na ordem planejada que, embora não anule o texto, enfraquece a perfeita simetria espelhada do projeto de texto ideal.",
            "b": "A imediata atribuição de nota zero por fuga completa ao projeto de texto anunciado na introdução.",
            "c": "Uma bonificação especial por demonstrar que a ordem dos fatores não altera a verdade filosófica.",
            "d": "A perda obrigatória de todos os pontos atribuídos nas Competências 1, 4 e 5 da matriz de avaliação.",
            "e": "Um processo administrativo de auditoria na prova para averiguar suspeita de fraude caligráfica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar o contrato retórico da introdução: ao anunciar 'Fator A e Fator B', o leitor espera naturalmente encontrar D1=A e D2=B.\n- **Etapa 2:** Analisar o impacto da inversão: inverter para D1=B e D2=A gera uma leve dissonância de paralelismo; os argumentos continuam válidos, mas a elegância da simetria espelhada do projeto é sutilmente arranhada na Competência 3."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Analise a estrutura do parágrafo abaixo:\n'A princípio, é imperioso constatar que a herança escravocrata brasileira reverbera nas estruturas laborais contemporâneas. De acordo com o intelectual Silvio Almeida em sua obra Racismo Estrutural, o preconceito racial não é um desvio isolado de conduta, mas a própria regra que constitui as instituições sociais e econômicas do país. Sob essa ótica, a sobrerrepresentação de pessoas negras nos postos mais precarizados e nos menores estratos de renda é o reflexo direto de séculos de desumanização jamais reparados pelo Estado. Torna-se urgente, portanto, desmantelar essa engrenagem de exclusão.'\nAssinale a opção que atesta com rigor a adequação argumentativa e a articulação das ideias desse trecho.",
        "alternativas": {
            "a": "O parágrafo exibe encadeamento exemplar, conectando organicamente o conceito sociológico de racismo estrutural à realidade factual do mercado de trabalho brasileiro.",
            "b": "O parágrafo está gramaticalmente nulo em razão do uso da palavra 'reverbera', que só admite sentido sonoro no dicionário.",
            "c": "O conceito de Silvio Almeida foi falsificado pelo candidato, uma vez que a obra citada trata unicamente de direito penal.",
            "d": "O fechamento do parágrafo é inválido por usar o verbo 'desmantelar', que pertence exclusivamente ao vocabulário mecânico.",
            "e": "O texto deveria ter sido escrito em versos alexandrinos para garantir nota máxima na Competência 1."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a progressão lógica interna do parágrafo: o tópico frasal delimita a tese parcial (herança escravocrata e trabalho), ancorando-se no conceito de racismo estrutural de Silvio Almeida.\n- **Etapa 2:** Analisar a organicidade discursiva: a fundamentação teórica serve de suporte para interpretar dados concretos de desigualdade salarial, arrematando com um fecho propositivo coeso e sem desvios da norma-padrão."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A respeito do uso de alusões históricas em redações sobre avanços tecnológicos recentes (como clonagem, edição genética ou transplante de órgãos), qual procedimento garante máxima produtividade argumentativa?",
        "alternativas": {
            "a": "Articular o fato histórico ou o mito clássico (como Prometeu e a apropriação do fogo) aos dilemas éticos contemporâneos de limites da bioética e dignidade humana.",
            "b": "Listar minuciosamente todas as datas de nascimento dos cientistas responsáveis pelas descobertas biomédicas.",
            "c": "Afirmar que na Idade Média não existiam doenças porque as pessoas se alimentavam exclusivamente de frutas frescas.",
            "d": "Copiar a tabela periódica de elementos químicos na folha de rascunho para impressionar os avaliadores de exatas.",
            "e": "Descrever o roteiro completo de um filme de terror sobre zumbis sem relacioná-lo à medicina preventiva."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a função da alusão em temas de ciência e bioética: o mito de Prometeu ou de Frankenstein ilustra a hubris humana — a ambição desmedida que domina a técnica antes de ponderar a responsabilidade moral.\n- **Etapa 2:** Estabelecer a produtividade: ao traçar esse paralelo com a edição genética moderna (CRISPR), o candidato ilumina a necessidade urgente de marcos regulatórios que protejam a dignidade humana contra abusos eugenistas."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Considere o seguinte defeito frequente em redações de estudantes: o 'D2 eco' ou tautológico. Esse problema ocorre quando:",
        "alternativas": {
            "a": "O segundo parágrafo de desenvolvimento apenas reescreve com outras palavras o mesmo argumento e os mesmos exemplos já apresentados no D1, sem avançar na reflexão.",
            "b": "O candidato repete a mesma palavra de cinco letras no início de três períodos consecutivos do mesmo texto.",
            "c": "O estudante cita a teoria física da acústica e da propagação de ondas sonoras no vácuo espacial.",
            "d": "O texto apresenta um parágrafo que rima com o parágrafo anterior como se fosse uma trova medieval.",
            "e": "O corretor escuta a própria voz lendo a redação em voz alta na sala de correção do exame."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a exigência de progressão textual (Competência 3): cada unidade parágrafa deve acrescentar um vetor novo e complementar de sentido ao edifício da tese.\n- **Etapa 2:** Identificar a tautologia do 'D2 eco': se D1 tratou da falta de recursos na educação e D2 trata da ausência de dinheiro nas escolas públicas dizendo a mesma coisa com sinônimos, há estagnação argumentativa e perda severa de pontos."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "Analise a adequação da proposta de fechamento conclusivo a seguir:\n'Em síntese, para que o Brasil supere a exclusão digital nas comunidades ribeirinhas da Amazônia, é imperioso que o Ministério das Comunicações instale torres de transmissão via satélite movidas a energia solar nas escolas locais, por meio de parcerias público-privadas e aplicação de fundos de universalização, a fim de conectar alunos e professores à rede mundial de computadores, democratizando o conhecimento. Somente assim a cidadania prometida na Constituição deixará de ser miragem geográfica.'\nQuanto à técnica de fechamento, o último período ('Somente assim...') cumpre o papel de:",
        "alternativas": {
            "a": "Retomada conclusiva e circularidade perfeita, recuperando o conceito constitucional de cidadania plena e coroando o projeto de texto.",
            "b": "Criação de um novo problema que exigirá um segundo texto dissertativo anexo na folha de respostas.",
            "c": "Cancelamento da proposta de intervenção em razão do elevado custo orçamentário dos painéis fotovoltaicos.",
            "d": "Acusação nominal de negligência aos professores das comunidades ribeirinhas amazônicas.",
            "e": "Desvio da norma culta em decorrência do uso de metáfora visual ('miragem geográfica') na conclusão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar os componentes da intervenção apresentada: Agente (Ministério das Comunicações), Ação (instalar torres via satélite), Meio/Modo (parcerias público-privadas e fundos), Efeito (conectar e democratizar) e Detalhamento da ação (movidas a energia solar nas escolas locais).\n- **Etapa 2:** Avaliar o fecho de circularidade: a oração final 'Somente assim a cidadania prometida na Constituição deixará de ser miragem geográfica' resgata com impacto poético e sociológico a moldura constitucional, consolidando a nota 1000."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "redacao-enem-estrutura-tese-paragrafos",
        "enunciado": "A redação nota 1000 no ENEM é descrita pela banca do INEP como um texto que não apresenta 'lacunas de argumentação'. Uma lacuna de argumentação caracteriza-se textualmente por:",
        "alternativas": {
            "a": "Deixar asserções polêmicas ou afirmações contundentes sem a devida comprovação, explicação causal ou vínculo com a tese defendida.",
            "b": "Deixar espaços em branco de cinco centímetros entre as linhas pautadas da folha oficial de redação.",
            "c": "Escrever a redação em apenas 28 linhas em vez de utilizar rigorosamente todas as trinta linhas disponíveis.",
            "d": "Deixar de citar no mínimo dois artigos do Código Tributário Nacional em temas sobre cultura e lazer.",
            "e": "Utilizar períodos simples em vez de períodos compostos por subordinação adjetiva restritiva."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir o conceito técnico de 'lacuna argumentativa' segundo a grade do INEP: trata-se de um 'buraco explicativo' no qual o autor afirma que algo é prejudicial ou urgente, mas não explica por que nem como essa consequência se opera na prática.\n- **Etapa 2:** Avaliar o efeito no julgamento da banca: textos com lacunas argumentativas não conseguem demonstrar projeto de texto plenamente articulado, ficando bloqueados nos níveis 3 ou 4 da Competência 3."
    }
]

# Matriz determinística para gabarito balanceado em exatamente 12 A, 12 B, 12 C, 12 D, 12 E
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3  # 60 questões: 12 de cada letra

def rebalancear_gabarito(questoes):
    questoes_rebalanceadas = []
    for i, q in enumerate(questoes):
        letra_desejada = GABARITO_ALVO[i]
        alt_atual = q["alternativas"]
        gab_atual = q["gabarito"]
        
        texto_correto = alt_atual[gab_atual]
        outras_letras = [l for l in ['a', 'b', 'c', 'd', 'e'] if l != letra_desejada]
        outros_textos = [alt_atual[l] for l in ['a', 'b', 'c', 'd', 'e'] if l != gab_atual]
        
        novas_alternativas = {}
        novas_alternativas[letra_desejada] = texto_correto
        for letra, texto in zip(outras_letras, outros_textos):
            novas_alternativas[letra] = texto
            
        novas_alternativas = {l: novas_alternativas[l] for l in ['a', 'b', 'c', 'd', 'e']}
        
        nova_q = dict(q)
        nova_q["alternativas"] = novas_alternativas
        nova_q["gabarito"] = letra_desejada
        
        # Ajustar resolução se citar explicitamente letra anterior
        res = nova_q["resolucao"]
        nova_q["resolucao"] = res
        questoes_rebalanceadas.append(nova_q)
        
    return questoes_rebalanceadas

def gerar_markdown(questoes):
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for q in questoes:
        contagem[q["gabarito"]] += 1
    print(f"Distribuição de Gabarito Cap 26: {contagem}")
    
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "A Redação do ENEM I: Macroestrutura Dissertativo-Argumentativa e Projeto de Texto Estruturado"')
    md.append('ebook_fonte: "em-lp-c26-obj1-redacao-enem-estrutura-tese-paragrafos.md"')
    md.append('habilidades: "EM13LP01, EM13LP05, EM13LP15"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---\n")
    
    # Nível Básico
    md.append("## Nível Básico (Questões 1-20)\n")
    for i in range(20):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Nível Intermediário
    md.append("## Nível Intermediário (Questões 21-40)\n")
    for i in range(20, 40):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Nível Difícil
    md.append("## Nível Difícil (Questões 41-60)\n")
    for i in range(40, 60):
        q = questoes[i]
        num = i + 1
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**Questão {num:02d}** - {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        md.append(f"**Resolução Detalhada:**")
        md.append(f"{q['resolucao']}\n")
        
    # Referências
    md.append("## Referências\n")
    md.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Ensino Médio. Brasília: MEC, 2018.")
    md.append("- BRASIL. Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (INEP). A redação do ENEM 2024: cartilha do participante. Brasília: INEP, 2024.")
    md.append("- GARCIA, Othon Moacyr. Comunicação em prosa moderna: aprenda a escrever, aprendendo a pensar. 27. ed. Rio de Janeiro: FGV, 2010.")
    md.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e escrever: estratégias de produção textual. 2. ed. São Paulo: Contexto, 2011.")
    md.append("- MARCUSCHI, Luiz Antônio. Produção textual, análise de gêneros e compreensão. São Paulo: Parábola Editorial, 2008.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = rebalancear_gabarito(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # Validação rigorosa de Blacklist antes de salvar
    blacklist = [
        r'\bdicotomi\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bhegem[oô]nic\w*\b',
        r'\bprerrogativ\w*\b', r'\bsupracitad\w*\b', r'\boutrossim\b',
        r'\bdestarte\b', r'\bmormente\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bontol[oó]gic\w*\b',
        r'\baxiol[oó]gic\w*\b', r'\bvern[aá]cul\w*\b', r'\bintr[ií]nsec\w*\b',
        r'\bprescind\w*\b', r'\binexor[aá]vel\w*\b', r'\bsubjacente\w*\b',
        r'\bef[eê]mer\w*\b', r'\benseja\w*\b', r'\bcorrobor\w*\b',
        r'\bhermen[eê]utic\w*\b', r'\bperpass\w*\b', r'\bfulcral\b',
        r'\bestribad\w*\b', r'\bami[uú]de\b', r'\bcond[aã]o\b',
        r'\bexordial\b', r'\bcedi[cç]o\b', r'\bademais\b',
        r'\bidiossincrasi\w*\b', r'\bauferir\b', r'\bassertiva\b',
        r'\bmitig\w*\b'
    ]
    
    for padrao in blacklist:
        ocorrencias = re.findall(padrao, conteudo_md, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c26.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-26-redacao-enem-macroestrutura-projeto-texto/ebooks/em-lp-c26-obj1-redacao-enem-estrutura-tese-paragrafos-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador oficial falhou com exit code {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 26 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

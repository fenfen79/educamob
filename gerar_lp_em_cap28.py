# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 28: A Proposta de Intervenção Social na Redação ENEM: Os Cinco Elementos Obrigatórios e os Direitos Humanos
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
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A proposta de intervenção social exigida na prova de redação do ENEM é avaliada na Competência 5 e deve conter obrigatoriamente quantos elementos constitutivos para alcançar a nota máxima?",
        "alternativas": {
            "a": "Cinco elementos: Agente, Ação, Meio/Modo, Efeito e Detalhamento.",
            "b": "Três elementos: Agente público, verba monetária e prazo de início.",
            "c": "Dois elementos: Nome do presidente e lista de ministérios envolvidos.",
            "d": "Quatro elementos: Introdução, desenvolvimento, citação e conclusão.",
            "e": "Seis elementos: Agente, ação, culpado, testemunha, data e carimbo."
        },
        "gabarito": "a",
        "resolucao": "A grade oficial da Competência 5 é analítica e pontua exatamente 5 elementos (40 pontos cada): Agente, Ação, Meio/Modo, Efeito e Detalhamento."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Na estrutura da intervenção, o elemento 'Agente Social' responde primariamente a qual pergunta orientadora?",
        "alternativas": {
            "a": "Quem executará a ação de intervenção?",
            "b": "Quanto custará a implementação da proposta?",
            "c": "Em que dia e hora o projeto começará a funcionar?",
            "d": "Por que o problema inicial surgiu na sociedade?",
            "e": "Qual filósofo clássico inspirou a criação da medida?"
        },
        "gabarito": "a",
        "resolucao": "O Agente Social é a entidade, instituição ou grupo responsável pela execução prática da proposta, respondendo à pergunta 'Quem executa?'."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Assinale a opção que apresenta um exemplo de 'Agente Nulo' ou inválido segundo os critérios oficiais do INEP:",
        "alternativas": {
            "a": "'Alguém precisa tomar uma atitude urgente...'",
            "b": "'O Ministério da Educação deve reformular as diretrizes...'",
            "c": "'As secretarias municipais de saúde precisam ampliar as equipes...'",
            "d": "'O Poder Judiciário deve agilizar o julgamento dos processos...'",
            "e": "'As organizações não governamentais ambientalistas devem promover...'"
        },
        "gabarito": "a",
        "resolucao": "Pronomes indefinidos ou termos genéricos desprovidos de responsabilidade institucional ('alguém', 'a sociedade em geral', 'todos nós') recebem zero ponto como agente."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O elemento 'Ação Interventiva' corresponde a qual componente da proposta?",
        "alternativas": {
            "a": "Àquilo que será efetivamente realizado na prática para enfrentar a problemática.",
            "b": "Ao orçamento público em reais destinado à contratação de servidores.",
            "c": "À punição penal rigorosa aplicada aos infratores da legislação.",
            "d": "Ao resumo dos argumentos apresentados ao longo do primeiro parágrafo.",
            "e": "À transcrição literal da frase-tema da proposta de redação."
        },
        "gabarito": "a",
        "resolucao": "A Ação é o núcleo prático da intervenção: expressa o que deve ser feito (ex.: 'criar campanhas educativas', 'construir ciclovias', 'aprovar marco regulatório')."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Qual dos seguintes operadores discursivos é tipicamente empregado para introduzir o elemento 'Meio ou Modo' da intervenção?",
        "alternativas": {
            "a": "'Por meio de' ou 'mediante'.",
            "b": "'A fim de que' ou 'com o objetivo de'.",
            "c": "'Contudo' ou 'todavia'.",
            "d": "'Embora' ou 'conquanto'.",
            "e": "'Em primeiro lugar' ou 'inicialmente'."
        },
        "gabarito": "a",
        "resolucao": "'Por meio de', 'mediante', 'por intermédio de' e 'com o apoio de' são locuções que introduzem o meio ou modo operacional da ação proposta."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O elemento 'Efeito Social ou Finalidade' expressa na proposta de intervenção:",
        "alternativas": {
            "a": "O objetivo, a consequência positiva esperada ou o impacto visado pela implementação da ação.",
            "b": "A lista de pessoas que discordaram da realização da medida proposta.",
            "c": "O nome das empresas fornecedoras que venceram a licitação pública.",
            "d": "A data exata em que o candidato pretende ingressar na faculdade.",
            "e": "O tempo de duração em minutos de cada reunião ministerial."
        },
        "gabarito": "a",
        "resolucao": "O Efeito responde à pergunta 'Para quê?': demarca a finalidade social esperada, ligada ao restabelecimento de direitos e superação do problema."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O quinto elemento avaliado na Competência 5 é o 'Detalhamento'. Ele consiste essencialmente em:",
        "alternativas": {
            "a": "Uma informação explicativa, exemplificativa ou qualificadora adicional sobre um dos outros quatro elementos.",
            "b": "Uma cópia em tamanho reduzido do mapa geográfico do território brasileiro.",
            "c": "A assinatura do fiscal de sala confirmando a presença do estudante.",
            "d": "A menção ao preço em moeda corrente das passagens de transporte público.",
            "e": "O número de telefone de contato da ouvidoria geral do Ministério Público."
        },
        "gabarito": "a",
        "resolucao": "O Detalhamento especifica ou aprofunda qualquer um dos elementos (agente, ação, meio ou efeito), garantindo concretude e densidade à proposta."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O respeito aos Direitos Humanos é critério obrigatório na redação do ENEM. A formulação de propostas que defendem tortura, vingança privada ou linchamento tem como efeito direto:",
        "alternativas": {
            "a": "Nota zero automática e exclusiva na Competência 5.",
            "b": "Perda de apenas 20 pontos na Competência 1 por uso de termos violentos.",
            "c": "Bonificação por originalidade na defesa da ordem pública estatal.",
            "d": "Anulação de todas as provas objetivas de matemática e ciências da natureza.",
            "e": "Revisão compulsória do diploma de conclusão do ensino médio do aluno."
        },
        "gabarito": "a",
        "resolucao": "Propostas que ferem os Direitos Humanos recebem nota zero estrita na Competência 5, conforme jurisprudência do STF e edital oficial do INEP."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A sigla mnemônica 'GOMIFES', muito utilizada no treinamento para a redação do ENEM, reúne quais agentes sociais clássicos?",
        "alternativas": {
            "a": "Governo, ONGs, Mídia, Indivíduo/Família, Escola e Sociedade organizada.",
            "b": "Geografia, Ortografia, Morfologia, Intertextualidade, Fonologia e Sintaxe.",
            "c": "Grécia Antiga, Olimpíadas, Monarquias, Impérios, Feudalismo e Socialismo.",
            "d": "Garantia, Obrigação, Meio, Intervenção, Finalidade e Execução social.",
            "e": "Governo, Oposição, Milícias, Indústria bélica, Fazendeiros e Senado."
        },
        "gabarito": "a",
        "resolucao": "O acrônimo GOMIFES sintetiza os 6 grandes setores que podem atuar como agentes sociais na proposta: Governo, ONGs, Mídia, Indivíduo/Família, Escola e Sociedade."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A frase 'É preciso que as pessoas se conscientizem' é considerada uma ação válida pela banca do INEP?",
        "alternativas": {
            "a": "Não, pois constitui mero desejo ou constatação genérica sem conteúdo prático executável.",
            "b": "Sim, pois a conscientização individual é a única causa de mudança social concreta.",
            "c": "Apenas se for acompanhada da assinatura de um abaixo-assinado virtual registrado.",
            "d": "Sim, garantindo 40 pontos no elemento Ação por apelar à ética do cidadão.",
            "e": "Não, porque a palavra conscientizar não existe no dicionário oficial de língua portuguesa."
        },
        "gabarito": "a",
        "resolucao": "A mera fórmula 'conscientizar' ou 'ter consciência' é classificada como 'não ação' (ação nula) pelo INEP, por ser vaga e desprovida de operacionalização prática."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Na redação do ENEM, qual conectivo é o mais apropriado para introduzir o parágrafo reservado à proposta de intervenção?",
        "alternativas": {
            "a": "'Portanto,' ou 'Em suma,'.",
            "b": "'A princípio,' ou 'Em primeiro lugar,'.",
            "c": "'Entretanto,' ou 'Não obstante,'.",
            "d": "'Por exemplo,' ou 'Isto é,'.",
            "e": "'Embora,' ou 'Ainda que,'."
        },
        "gabarito": "a",
        "resolucao": "Conectivos conclusivos ('Portanto', 'Dessarte', 'Logo', 'Em suma') marcam o encerramento do raciocínio e a abertura da proposta na conclusão."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Qual dos seguintes atos representa uma violação direta aos Direitos Humanos na proposta de intervenção?",
        "alternativas": {
            "a": "Propor que moradores de rua sejam expulsos à força da cidade e internados sem consentimento.",
            "b": "Propor que o Ministério do Trabalho aumente a fiscalização contra o trabalho análogo à escravidão.",
            "c": "Propor campanhas de conscientização nas escolas sobre a preservação de nascentes de rios.",
            "d": "Propor parcerias público-privadas para expansão de redes de esgoto e saneamento básico.",
            "e": "Propor a distribuição gratuita de livros didáticos em comunidades vulneráveis."
        },
        "gabarito": "a",
        "resolucao": "Higienismo social forçado, internação compulsória violenta e privação arbitrária de liberdade ferem a dignidade humana e a Constituição, zerando a C5."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Se um candidato apresenta em sua proposta o Agente, a Ação, o Meio e o Efeito, mas NÃO apresenta nenhum detalhamento, sua pontuação na Competência 5 será:",
        "alternativas": {
            "a": "160 pontos (Nível 4).",
            "b": "200 pontos (Nível 5).",
            "c": "120 pontos (Nível 3).",
            "d": "80 pontos (Nível 2).",
            "e": "Zero pontos."
        },
        "gabarito": "a",
        "resolucao": "Quatro elementos válidos garantem 4 x 40 = 160 pontos. A ausência de detalhamento impede o alcance da nota máxima de 200 pontos."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O detalhamento do AGENTE pode ser realizado formalmente por meio de qual recurso sintático?",
        "alternativas": {
            "a": "Um aposto explicativo que defina a função ou o papel institucional do órgão citado.",
            "b": "Uma conjunção adversativa colocada logo após o ponto final da oração.",
            "c": "Uma oração subordinada adverbial condicional de valor futurístico.",
            "d": "Um ponto de exclamação colocado ao lado do nome do ministro responsável.",
            "e": "O uso de letras maiúsculas em todas as consoantes do nome da instituição."
        },
        "gabarito": "a",
        "resolucao": "O aposto explicativo (ex.: 'o Ministério da Educação, órgão responsável pelas diretrizes pedagógicas nacionais...') é a forma mais canônica e elegante de detalhar o agente."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O detalhamento da AÇÃO pode ser concretizado tipicamente por meio de:",
        "alternativas": {
            "a": "Uma exemplificação que especifique os conteúdos práticos ou desdobramentos da atividade proposta.",
            "b": "Uma crítica enfática aos governos dos séculos passados pela demora na aplicação da lei.",
            "c": "A repetição da palavra 'ação' em negrito para facilitar a leitura dos corretores.",
            "d": "O uso de rimas consonantes entre o verbo principal e o substantivo paciente.",
            "e": "A transcrição da letra do hino nacional brasileiro na íntegra."
        },
        "gabarito": "a",
        "resolucao": "Exemplificar a ação (ex.: 'promover palestras e oficinas temáticas, tais como debates sobre respeito religioso e direitos civis...') valida com perfeição o detalhamento."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A respeito do detalhamento do MEIO/MODO, um procedimento eficaz e aceito pelo INEP é:",
        "alternativas": {
            "a": "Especificar os instrumentos técnicos, ferramentas, veículos ou recursos operacionais utilizados na execução.",
            "b": "Afirmar que o meio será o mais rápido e barato possível sem indicar nenhum instrumento.",
            "c": "Dizer que o meio é secreto e não pode ser divulgado por razões de segurança de Estado.",
            "d": "Colocar reticências após a locução 'por meio de' para deixar em aberto a imaginação.",
            "e": "Pedir que o leitor pesquise na internet qual seria o meio mais adequado para a obra."
        },
        "gabarito": "a",
        "resolucao": "Explicar como o meio opera tecnicamente (ex.: 'mediante veiculação de comerciais em emissoras de rádio e TV aberta, com o uso de linguagem acessível e legenda em Libras') qualifica o meio."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O detalhamento do EFEITO/FINALIDADE pode ser estruturado mediante:",
        "alternativas": {
            "a": "O desdobramento de um segundo efeito ou a projeção de impacto transformador a longo prazo.",
            "b": "A inclusão de uma queixa pessoal do candidato sobre o trânsito da sua cidade.",
            "c": "A alteração da ordem alfabética das palavras que compõem o período final.",
            "d": "O encerramento do texto com o desenho de uma árvore frondosa no rodapé.",
            "e": "A afirmação de que nada no mundo poderá jamais alcançar a perfeição plena."
        },
        "gabarito": "a",
        "resolucao": "O efeito detalhado desdobra a consequência: 'a fim de combater o preconceito e, com isso, garantir que futuras gerações cresçam em um ambiente de pluralidade democrática'."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A relação entre a proposta de intervenção e a tese defendida nos parágrafos de desenvolvimento exige:",
        "alternativas": {
            "a": "Coerência temática estrita, de modo que a intervenção atue diretamente sobre as causas discutidas no texto.",
            "b": "Ineditismo total, abordando um problema completamente diferente do que foi debatido no D1 e D2.",
            "c": "Contradição proposital para demonstrar que nenhuma teoria resiste à aplicação prática real.",
            "d": "Apenas propostas de âmbito internacional aplicadas aos países do continente europeu.",
            "e": "Omissão voluntária dos culpados para não constranger autoridades presentes no exame."
        },
        "gabarito": "a",
        "resolucao": "A proposta não é um adendo descolado: ela precisa solucionar ou enfrentar exatamente os nós críticos debatidos na introdução e no desenvolvimento (Competências 3 e 5 integradas)."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Em redações que apresentam duas propostas de intervenção separadas na conclusão, como a banca calcula a nota da Competência 5?",
        "alternativas": {
            "a": "Avalia as duas e atribui a nota daquela que contiver o maior número de elementos válidos.",
            "b": "Soma os elementos das duas propostas e divide a nota final obrigatoriamente por três.",
            "c": "Penaliza o candidato com nota zero por ter escrito mais do que o estritamente solicitado.",
            "d": "Sorteia qual das duas propostas será corrigida por meio de um sistema randômico.",
            "e": "Exige que o participante compareça à sede do INEP para escolher qual proposta prefere."
        },
        "gabarito": "a",
        "resolucao": "A regra é analítica e favorável ao candidato: se houver duas propostas, a banca avalia cada uma isoladamente e considera a nota da mais completa."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP15",
        "dificuldade": "basico",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A presença de expressões como 'de modo urgente', 'rapidamente' ou 'com carinho' pontua como detalhamento na Competência 5?",
        "alternativas": {
            "a": "Não, pois são meros advérbios vagos que não acrescentam conteúdo prático nem especificam os elementos da intervenção.",
            "b": "Sim, pois indicam a celeridade administrativa que todo órgão público deve perseguir.",
            "c": "Apenas se o candidato escrever as palavras entre aspas duplas de estilo formal.",
            "d": "Sim, garantindo automaticamente 40 pontos no quesito de detalhamento da ação.",
            "e": "Não, porque advérbios de modo são proibidos em textos dissertativos acadêmicos."
        },
        "gabarito": "a",
        "resolucao": "O INEP adverte expressamente: expressões modais genéricas ('de forma rápida', 'com urgência', 'de maneira eficaz') NÃO configuram detalhamento válido."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Análise de Aplicação e Mecanismos
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Analise a seguinte proposta de intervenção:\n'Portanto, o Ministério da Saúde (1), órgão federal gestor do SUS (2), deve disponibilizar vacinas contra a gripe em postos volantes em bairros periféricos (3), por meio de parcerias com associações comunitárias e uso de vans adaptadas (4), a fim de imunizar a população vulnerável e reduzir internações hospitalares (5).'\nIdentifique a classificação sequencial correta dos elementos numerados:",
        "alternativas": {
            "a": "(1) Agente, (2) Detalhamento do agente, (3) Ação, (4) Meio/Modo e (5) Efeito.",
            "b": "(1) Ação, (2) Agente, (3) Detalhamento, (4) Efeito e (5) Meio/Modo.",
            "c": "(1) Efeito, (2) Meio/Modo, (3) Agente, (4) Ação e (5) Detalhamento.",
            "d": "(1) Agente, (2) Ação, (3) Meio/Modo, (4) Detalhamento e (5) Efeito.",
            "e": "(1) Detalhamento, (2) Agente, (3) Efeito, (4) Ação e (5) Meio/Modo."
        },
        "gabarito": "a",
        "resolucao": "A proposta traz os 5 elementos com clareza exemplar: (1) Agente = Ministério da Saúde; (2) Detalhamento do agente = aposto explicativo; (3) Ação = disponibilizar vacinas; (4) Meio/Modo = mediante parcerias e vans; (5) Efeito = a fim de imunizar e reduzir internações."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere as seguintes propostas de estudantes sobre segurança pública:\nCandidato X: 'A polícia deve prender e torturar os suspeitos em praça pública para servir de exemplo.'\nCandidato Y: 'O Ministério da Justiça deve aparelhar as polícias com inteligência investigativa e câmeras corporais para reduzir a violência e garantir investigações justas.'\nSob o prisma da Matriz do INEP e dos Direitos Humanos:",
        "alternativas": {
            "a": "O Candidato X zera compulsoriamente a Competência 5 por propor tortura, enquanto o Candidato Y atinge pontuação plena ao defender o devido processo legal.",
            "b": "Ambos os candidatos perdem pontos por tratar de temas policiais em exame de redação.",
            "c": "O Candidato X deve ser bonificado por defender o combate rápido ao crime organizado nas ruas.",
            "d": "O Candidato Y cometeu heresia jurídica ao exigir câmeras no uniforme dos agentes da lei.",
            "e": "Nenhum dos candidatos pontua porque segurança pública é atribuição exclusiva do Poder Judiciário."
        },
        "gabarito": "a",
        "resolucao": "A proposta do Candidato X é atentatória à dignidade humana e aos direitos fundamentais (CF/88, art. 5º, III), resultando em zero na C5. O Candidato Y respeita os direitos humanos e formula proposta técnica."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Leia o seguinte trecho conclusivo:\n'Cabe às escolas públicas e privadas realizar debates sobre a preservação ambiental, por meio de palestras semanais ministradas por biólogos convidados, com o intuito de formar cidadãos ecologicamente responsáveis.'\nQuantos elementos válidos estão presentes e qual a pontuação desse fragmento na Competência 5?",
        "alternativas": {
            "a": "Quatro elementos válidos (Agente, Ação, Meio e Efeito), somando 160 pontos pela ausência de detalhamento.",
            "b": "Cinco elementos válidos, totalizando 200 pontos plenos com detalhamento implícito.",
            "c": "Três elementos válidos, totalizando 120 pontos por ausência de verbo de ação no infinitivo.",
            "d": "Dois elementos válidos, somando 80 pontos pela generalidade do agente escolar citado.",
            "e": "Zero ponto, pois debates em escolas não possuem eficácia comprovada no combate à poluição."
        },
        "gabarito": "a",
        "resolucao": "Temos: 1) Agente (escolas públicas e privadas); 2) Ação (realizar debates sobre preservação); 3) Meio (por meio de palestras ministradas por biólogos); 4) Efeito (com o intuito de formar cidadãos responsáveis). Não há detalhamento adicional -> 4 x 40 = 160 pontos."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O filósofo alemão Hans Jonas, em sua obra O Princípio Responsabilidade, formula um imperativo ético segundo o qual devemos agir de modo que os efeitos de nossas ações sejam compatíveis com a permanência de uma vida autêntica na Terra. Na conclusão do ENEM, essa reflexão filosófica se conecta perfeitamente ao elemento:",
        "alternativas": {
            "a": "Efeito Social / Finalidade, ao projetar o impacto das medidas para a preservação de direitos das futuras gerações.",
            "b": "Agente Social, ao exigir que Hans Jonas seja nomeado ministro extraordinário do meio ambiente.",
            "c": "Ação Interventiva, ao obrigar o candidato a redigir o texto em língua alemã clássica.",
            "d": "Detalhamento, ao exigir que o candidato informe o ano exato de falecimento do filósofo citado.",
            "e": "Meio/Modo, ao condicionar todas as soluções à suspensão temporária da tecnologia digital."
        },
        "gabarito": "a",
        "resolucao": "A ética do Princípio Responsabilidade de Hans Jonas volta-se aos efeitos de longo prazo e ao dever com a posteridade, articulando-se com máxima potência ao elemento Efeito/Finalidade na conclusão."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere a intervenção formulada por um candidato:\n'Portanto, o governo precisa agir. As pessoas devem mudar de mentalidade e a televisão fazer programas melhores para que o país seja feliz.'\nDo ponto de vista da matriz analítica do INEP, esse conjunto de frases:",
        "alternativas": {
            "a": "Apresenta agentes genéricos ('governo', 'as pessoas', 'a televisão'), ações vagas e efeito ingênuo, resultando em pontuação mínima ou nula na Competência 5.",
            "b": "Garante nota máxima de 200 pontos pela concisão e objetividade com que cobriu três áreas distintas.",
            "c": "Zera a redação inteira por infringir a proibição de mencionar veículos de comunicação de massa.",
            "d": "Recebe 160 pontos pela presença de três agentes cooperativos em prol da harmonia nacional.",
            "e": "É desconsiderada apenas na contagem de linhas por não apresentar verbos no modo subjuntivo."
        },
        "gabarito": "a",
        "resolucao": "Propostas superficiais, repletas de clichês ('o governo precisa agir', 'as pessoas devem mudar de mentalidade') e sem meios ou detalhamentos operacionais caem para os níveis residuais (nível 1 ou 2: 40 ou 80 pontos)."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Em uma redação cujo D1 abordou 'a falta de leitos hospitalares' e o D2 tratou da 'desinformação da população sobre vacinas', qual arranjo conclusivo demonstra melhor projeto de texto articulado?",
        "alternativas": {
            "a": "Uma proposta com o Ministério da Saúde expandindo a infraestrutura hospitalar (respondendo ao D1) acompanhada de ações educativas em redes para conscientização vacinal (respondendo ao D2).",
            "b": "Uma proposta que sugere a construção de pontes em rodovias estaduais para facilitar o escoamento de soja.",
            "c": "Uma proposta que propõe o cancelamento de todos os vestibulares de medicina no território nacional.",
            "d": "A ausência deliberada de propostas para deixar o leitor livre para decidir como resolver a saúde pública.",
            "e": "Uma proposta que responsabiliza exclusivamente os laboratórios farmacêuticos pelo preço dos remédios."
        },
        "gabarito": "a",
        "resolucao": "O projeto de texto de excelência (Competências 3 e 5) amarra a conclusão aos problemas levantados no corpo da dissertação: solucionar tanto a infraestrutura material (D1) quanto a dimensão educativa (D2)."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Observe a oração: '...por meio de campanhas digitais veiculadas em redes sociais parceiras, com influenciadores engajados na causa...'. O trecho 'com influenciadores engajados na causa' funciona como:",
        "alternativas": {
            "a": "Detalhamento do meio ou modo de realização da intervenção.",
            "b": "Novo agente público independente responsável pela fiscalização tributária.",
            "c": "Ação principal isolada sem dependência com o verbo precedente.",
            "d": "Efeito colateral indesejado da divulgação institucional de campanhas.",
            "e": "Desvio grave de pontuação sintática pelo emprego indevido de preposição."
        },
        "gabarito": "a",
        "resolucao": "O trecho especifica como as campanhas digitais serão conduzidas (com influenciadores da causa), qualificando o meio/modo e pontuando com perfeição como detalhamento."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere o tema 'A persistência da violência contra a mulher na sociedade brasileira'. Um estudante sugere:\n'Os homens que agredirem mulheres devem ser executados em cadeira elétrica imediatamente.'\nEssa formulação acarreta:",
        "alternativas": {
            "a": "Nota zero automática na Competência 5, por propor pena de morte em desacordo frontal com a Constituição Federal e com os Direitos Humanos.",
            "b": "Nota máxima de 200 pontos por demonstrar rigor implacável no combate à violência doméstica.",
            "c": "Desconto de apenas 40 pontos na Competência 1 pelo uso de vocabulário considerado agressivo.",
            "d": "Encaminhamento da redação para o plenário do Supremo Tribunal Federal para sanção imediata.",
            "e": "Anulação de todas as questões objetivas de linguagens do caderno amarelo de provas."
        },
        "gabarito": "a",
        "resolucao": "A pena de morte é vedada pela Constituição de 1988 (salvo em caso de guerra declarada) e viola expressamente a Carta dos Direitos Humanos. Propor execuções zera sumariamente a C5."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Qual das seguintes construções apresenta um exemplo de AGENTE com especificação institucional válida?",
        "alternativas": {
            "a": "'O Ministério do Meio Ambiente e Mudança do Clima, em articulação com o IBAMA...'",
            "b": "'A população de boa vontade que não compactua com a destruição...'",
            "c": "'Qualquer cidadão que passeie pelos parques nos finais de semana...'",
            "d": "'Nós, seres humanos conscientes que habitamos o terceiro milênio...'",
            "e": "'Os anjos da guarda que zelam pela preservação da natureza silvestre...'"
        },
        "gabarito": "a",
        "resolucao": "O Ministério do Meio Ambiente e o IBAMA são órgãos da administração pública com atribuições legais precisas, sendo agentes institucionais válidos e valorizados na grade."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Analise o fragmento: '...a fim de que as crianças tenham infâncias saudáveis e protegidas de abusos econômicos, permitindo seu pleno desenvolvimento cívico.'\nO trecho 'permitindo seu pleno desenvolvimento cívico' exerce a função de:",
        "alternativas": {
            "a": "Detalhamento do efeito social por meio do desdobramento de seu impacto transformador.",
            "b": "Agente intermediário que substituirá a presença da equipe pedagógica escolar.",
            "c": "Meio orçamentário destinado ao pagamento de bolsas assistenciais de estudo.",
            "d": "Oração coordenada assindética que anula a finalidade anteriormente declarada.",
            "e": "Figura de estilo hiperbólica com intenção meramente decorativa e sem valor textual."
        },
        "gabarito": "a",
        "resolucao": "O segundo efeito ('permitindo seu pleno desenvolvimento cívico') desdobra a consequência inicial, funcionando tecnicamente como detalhamento do efeito/finalidade."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Ao conectar a intervenção social com preceitos do Direito Constitucional, o candidato que fundamenta a ação estatal no Artigo 3º da Constituição de 1988 (objetivos fundamentais da República) confere à proposta:",
        "alternativas": {
            "a": "Solidez ética e densidade republicana, demonstrando repertório produtivo e visão cidadã alinhada à BNCC.",
            "b": "Excesso de juridicismo que torna a leitura entediante para os professores de língua portuguesa.",
            "c": "Nulidade imediata por infringir as normas que proíbem o debate de temas políticos no exame.",
            "d": "Uma penalidade na Competência 4 pela repetição de palavras encontradas na legislação brasileira.",
            "e": "Obrigação legal de comparecer como testemunha em processos administrativos federais."
        },
        "gabarito": "a",
        "resolucao": "Ancorar a proposta na Constituição (erradicação da pobreza, redução de desigualdades, promoção do bem de todos) valoriza a intervenção, demonstrando competência cidadã e compromisso democrático."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere o seguinte erro comum na redação do ENEM:\nO candidato dedica 12 linhas da conclusão escrevendo três propostas diferentes, porém em todas elas apresenta apenas Agente e Ação vaga, sem indicar Meio, Efeito ou Detalhamento.\nQual será o impacto dessa estratégia na nota da Competência 5?",
        "alternativas": {
            "a": "A nota ficará limitada ao nível 2 (80 pontos), pois nenhuma das três propostas atingiu os cinco elementos completos.",
            "b": "O candidato receberá 200 pontos pela quantidade acumulada de soluções propostas no texto.",
            "c": "A redação receberá nota zero por excesso de prolixidade e cansaço visual do examinador.",
            "d": "Haverá uma bonificação de 100 pontos transferida para a Competência 1 como compensação.",
            "e": "O sistema do INEP escolherá aleatoriamente uma das propostas e aplicará uma nota misteriosa."
        },
        "gabarito": "a",
        "resolucao": "Como a banca avalia a proposta mais completa e não soma fragmentos incompletos, uma proposta com apenas Agente e Ação vale 2 x 40 = 80 pontos, gerando grande frustração ao estudante."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Para garantir a identificação incontestável do elemento 'Meio ou Modo', a melhor prática discursiva recomendada pelos manuais de redação é:",
        "alternativas": {
            "a": "Empregar marcadores gramaticais explícitos e canônicos como 'por meio de', 'mediante' ou 'por intermédio de'.",
            "b": "Escrever a palavra 'MEIO' em letras maiúsculas dentro de colchetes antes da frase.",
            "c": "Deixar o meio subentendido para que o corretor possa exercitar sua capacidade de interpretação.",
            "d": "Substituir a indicação do meio por uma lista de nomes de deputados federais da base aliada.",
            "e": "Usar apenas provérbios populares rimados que indiquem perseverança e força de vontade."
        },
        "gabarito": "a",
        "resolucao": "O uso de operadores canônicos ('por meio de', 'mediante') torna o elemento imediatamente identificável aos olhos do corretor, eliminando qualquer risco de perda de 40 pontos por ambiguidade."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Uma proposta que visa combater a evasão escolar sugere que as escolas distribuam bolsas de estudo e apoio pedagógico personalizado. No entanto, o estudante NÃO menciona nenhum órgão responsável, iniciando a frase com: 'Deve-se distribuir bolsas...'.\nQual elemento da proposta foi omitido nesse trecho?",
        "alternativas": {
            "a": "O Agente Social, visto que o uso da voz passiva sintética com pronome apassivador omitiu quem executará a medida.",
            "b": "A Ação Interventiva, pois distribuir bolsas não representa uma atitude prática mensurável.",
            "c": "O Efeito Social, pois o combate à evasão escolar não pode ser considerado um objetivo positivo.",
            "d": "O Detalhamento, visto que bolsas de estudo já possuem definição fixa no dicionário.",
            "e": "A gramática formal, pois o verbo dever não aceita colocação pronominal em posição enclítica."
        },
        "gabarito": "a",
        "resolucao": "Ao usar a forma impessoal 'Deve-se distribuir...', o candidato deixa a ação órfã de executor, perdendo os 40 pontos do elemento Agente."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Qual dos seguintes exemplos expressa com maior precisão o elemento 'AÇÃO' em uma proposta voltada ao combate ao analfabetismo funcional?",
        "alternativas": {
            "a": "'...deve instituir polos regionais de reforço em letramento e interpretação textual em horário contraturno...'",
            "b": "'...precisa pensar carinhosamente nos alunos que não sabem ler com muita perfeição...'",
            "c": "'...deve fazer com que a mágica da leitura toque os corações endurecidos da população...'",
            "d": "'...precisa que todos compreendam que os livros são amigos sinceros para a vida inteira...'",
            "e": "'...deve esperar pacientemente que o tempo resolva as deficiências educacionais do país...'"
        },
        "gabarito": "a",
        "resolucao": "A opção A expressa uma ação concreta, técnica, mensurável e institucionalmente viável ('instituir polos regionais de reforço em horário contraturno'), ao contrário das metáforas vazias das outras opções."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere o trecho: '...por intermédio de aplicativos gratuitos desenvolvidos por universidades públicas...'. Em relação à estrutura da Competência 5, esse fragmento contém:",
        "alternativas": {
            "a": "O Meio/Modo ('por intermédio de aplicativos gratuitos') e o Detalhamento do meio ('desenvolvidos por universidades públicas').",
            "b": "Apenas o Agente público primário e a Ação legislativa correspondente.",
            "c": "O Efeito social a curto prazo e a estimativa de custos de manutenção do servidor.",
            "d": "Uma violação aos direitos autorais das universidades citadas sem autorização prévia.",
            "e": "Um erro crasso de concordância nominal entre o particípio e o substantivo masculino."
        },
        "gabarito": "a",
        "resolucao": "A oração traz o meio pelo qual a ação ocorrerá (aplicativos gratuitos) e detalha sua procedência/parceria (desenvolvidos por universidades públicas), pontuando Meio + Detalhamento (80 pts)."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Propostas que defendem censura prévia à imprensa, proibição de circulação de determinados livros ou punição a jornalistas por suas opiniões são penalizadas por:",
        "alternativas": {
            "a": "Violação da liberdade de expressão e dos Direitos Humanos, resultando em nota zero na Competência 5.",
            "b": "Perda de apenas 40 pontos na Competência 3 por falta de argumentos jornalísticos de apoio.",
            "c": "Atribuição de nota máxima na Competência 1 pela erudição demonstrada no controle de vocabulário.",
            "d": "Encaminhamento automático do candidato para prestar depoimento em comissão parlamentar.",
            "e": "Nenhuma penalidade, visto que o edital do ENEM não aborda a atuação dos veículos de imprensa."
        },
        "gabarito": "a",
        "resolucao": "A liberdade de expressão, de manifestação do pensamento e de imprensa são direitos humanos fundamentais protegidos pela CF/88 (art. 5º, IV e IX). Defender censura zera a Competência 5."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Em uma proposta de intervenção, o estudante redige:\n'Portanto, o Ministério da Cultura deve promover a circulação de caravanas de teatro em periferias, mediante editais de fomento comunitário, a fim de democratizar o acesso à arte.'\nPara transformar essa proposta em uma resposta nota 200 na Competência 5, basta acrescentar:",
        "alternativas": {
            "a": "Um detalhamento em qualquer um dos quatro elementos (ex.: detalhar os editais dizendo 'com prioridade para grupos artísticos locais e temas de diversidade cultural').",
            "b": "A cópia integral dos nomes de todos os teatros públicos do país.",
            "c": "O preço exato dos ingressos de espetáculos na cidade de São Paulo.",
            "d": "A assinatura do secretário municipal de cultura na última linha do texto.",
            "e": "Uma crítica enfática aos artistas que cobram cachês elevados por suas apresentações."
        },
        "gabarito": "a",
        "resolucao": "A proposta já possui Agente (MinC), Ação (promover caravanas), Meio (editais de fomento) e Efeito (democratizar o acesso). Ao acrescentar um detalhamento explicativo em qualquer um deles, atinge 200 pontos."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Assinale a opção em que o conectivo finalizador expressa adequadamente o EFEITO transformador da proposta:",
        "alternativas": {
            "a": "'...a fim de que as próximas gerações usufruam de um meio ambiente ecologicamente equilibrado...'",
            "b": "'...embora as próximas gerações usufruam de um meio ambiente ecologicamente equilibrado...'",
            "c": "'...desde que as próximas gerações usufruam de um meio ambiente ecologicamente equilibrado...'",
            "d": "'...conforme as próximas gerações usufruam de um meio ambiente ecologicamente equilibrado...'",
            "e": "'...à medida que as próximas gerações usufruam de um meio ambiente ecologicamente equilibrado...'"
        },
        "gabarito": "a",
        "resolucao": "'A fim de que' é a locução conjuntiva subordinativa final clássica, perfeitamente adequada para marcar o elemento Efeito/Finalidade."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP15",
        "dificuldade": "intermediario",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A respeito da localização física da proposta de intervenção na folha da redação do ENEM, a orientação técnica mais segura é:",
        "alternativas": {
            "a": "Concentrar a proposta no parágrafo conclusivo do texto, fechando o raciocínio iniciado na introdução.",
            "b": "Espalhar partes da proposta ao longo de todo o texto sem qualquer conectivo de encerramento.",
            "c": "Colocar a proposta exclusivamente na primeira linha da folha de respostas antes do título.",
            "d": "Escrever a intervenção em letra minúscula de cabeça para baixo no verso da página.",
            "e": "Enviar a proposta por carta registrada aos diretores de departamento do MEC."
        },
        "gabarito": "a",
        "resolucao": "Embora o INEP admita elementos em outros parágrafos, a convenção padrão e mais eficiente de projeto de texto é posicionar a intervenção articulada na Conclusão."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em 2 Etapas Obrigatórias
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere a seguinte proposta conclusiva formulada por um candidato para o tema dos desafios do combate ao tráfico de animais silvestres:\n'Em suma, para combater o tráfico de animais silvestres no Brasil, cabe ao Instituto Brasileiro do Meio Ambiente e dos Recursos Naturais Renováveis (IBAMA), autarquia federal com poder de polícia ambiental, intensificar as operações de fiscalização nas rotas rodoviárias e em feiras clandestinas, mediante a utilização de cães farejadores treinados e monitoramento de inteligência por drones termais, a fim de interceptar carregamentos ilegais e punir os infratores, protegendo a biodiversidade nativa. Somente assim a fauna nacional deixará de ser mercadoria lucrativa.'\nAnalise o desempenho técnico dessa intervenção sob o prisma da Competência 5.",
        "alternativas": {
            "a": "A intervenção atinge a pontuação máxima de 200 pontos (Nível 5), contemplando os cinco elementos com riqueza de detalhamento técnico do agente e do meio, além de articular fecho de ouro coerente.",
            "b": "A intervenção alcança apenas 120 pontos por omitir a verba monetária exata destinada à alimentação dos cães farejadores.",
            "c": "O texto deve ser zerado por incentivar o uso de animais em operações policiais de risco, violando os direitos dos animais domésticos.",
            "d": "A proposta apresenta erro insanável na escolha do agente, visto que a fiscalização rodoviária cabe unicamente às guardas civis municipais.",
            "e": "Falta a indicação da finalidade social da ação, pois interceptar animais ilegais não possui benefício ambiental direto."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear rigorosamente os 5 elementos da intervenção: 1) Agente = IBAMA; 2) Detalhamento do agente = 'autarquia federal com poder de polícia ambiental'; 3) Ação = intensificar as operações de fiscalização nas rotas rodoviárias e feiras; 4) Meio/Modo = mediante cães farejadores e drones termais (detalhamento instrumental); 5) Efeito = a fim de interceptar carregamentos e proteger a biodiversidade.\n- **Etapa 2:** Confirmar a pontuação máxima: com todos os cinco elementos expressos e fartamente qualificados, a proposta alcança os 200 pontos plenos (Nível 5)."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Em um texto sobre o sistema prisional brasileiro, o candidato redige em sua proposta:\n'Para resolver a superlotação dos presídios, o governo deve restabelecer trabalhos forçados de sol a sol para todos os condenados e proibir a visita de defensores públicos ou parentes aos detentos, deixando-os isolados sem comida.'\nQual a avaliação obrigatória da banca de correção em relação a esse período?",
        "alternativas": {
            "a": "Atribuição compulsória de nota zero na Competência 5 em razão de flagrante violação dos Direitos Humanos, como a imposição de trabalhos forçados e a privação desumana de alimentação e ampla defesa.",
            "b": "Atribuição de nota 200 na Competência 5 em função da firmeza demonstrada na formulação de soluções disciplinares correcionais.",
            "c": "Desconto de apenas 40 pontos na Competência 4 pela ausência de operadores argumentativos de concessão oracional.",
            "d": "Anulação sumária de todas as provas do exame do participante acompanhada de intimação para audiência de custódia.",
            "e": "Penalização exclusiva na Competência 1 pelo uso de expressões coloquiais como 'de sol a sol'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar as restrições éticas e jurídicas da Matriz do ENEM: a Declaração Universal dos Direitos Humanos e o Artigo 5º da CF/88 proíbem expressamente penas cruéis, degradantes ou de trabalhos forçados (art. 5º, XLVII, 'c').\n- **Etapa 2:** Aplicar a regra oficial da C5: a violação aos direitos humanos não zera a redação inteira desde 2017, mas zera de forma irrecorrível a nota da Competência 5."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Analise a seguinte conclusão sobre valorização dos professores no Brasil:\n'Portanto, o Ministério da Educação (1) deve valorizar a carreira docente (2), por meio de medidas governamentais urgentes (3), para que a educação melhore no país (4).'\nAvaliando essa proposta pelos critérios do INEP, a pontuação obtida na Competência 5 será de:",
        "alternativas": {
            "a": "Nível 1 (40 pontos) ou Nível 2 (80 pontos), pois a ação ('valorizar a carreira docente') é vaga e desprovida de operacionalização prática, o meio ('medidas urgentes') é nulo por ser genérico e não há detalhamento.",
            "b": "Nível 5 (200 pontos), pois contempla quatro elementos em sequência lógica irrefutável com vocabulário formal elegante.",
            "c": "Nível 4 (160 pontos), pois apenas faltou o detalhamento formal do agente público citado.",
            "d": "Zero ponto em razão da proibição de citar o Ministério da Educação em temas pedagógicos.",
            "e": "Nível 3 (120 pontos), com bonificação imediata concedida pelo apoio à classe dos professores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Inspecionar a consistência dos elementos: Agente = Ministério da Educação (válido: 40 pts); Ação = 'valorizar a carreira' (excessivamente vaga, beira ação nula); Meio = 'por meio de medidas urgentes' (meio nulo, não diz COMO nem COM O QUÊ); Efeito = 'para que a educação melhore' (genérico); Detalhamento = inexistente.\n- **Etapa 2:** Julgar a faixa da grade: ações e meios genéricos são desconsiderados pela banca examinadora, fazendo a proposta cair para o nível 1 ou 2 (40 a 80 pontos)."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere o tema 'Caminhos para combater o desperdício de água no agronegócio':\n- D1 debateu a falta de tecnologia de irrigação precisa e gotejamento em pequenas e médias lavouras.\n- D2 debateu a ausência de incentivos fiscais e cobrança pelo uso da água bruta em bacias hidrográficas estressadas.\nPara assegurar um projeto de texto perfeito, a conclusão deve formular uma intervenção que:",
        "alternativas": {
            "a": "Combine incentivos e financiamento para instalação de sistemas de irrigação por gotejamento com a modernização regulatória da cobrança pelo uso da água pelas agências de bacia.",
            "b": "Sugira a proibição total da agricultura e pecuária em todo o território nacional para preservar os mananciais.",
            "c": "Proponha a distribuição de baldes e regadores plásticos manuais para todos os agricultores do país.",
            "d": "Conclua afirmando que a chuva é uma dádiva divina que dispensa qualquer política pública governamental.",
            "e": "Ignore os dois parágrafos anteriores e proponha o racionamento de água exclusivamente nas residências urbanas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a harmonia do projeto de texto (C3 + C5): os nós críticos identificados no desenvolvimento devem encontrar correspondência direta na resolução propositiva final.\n- **Etapa 2:** Selecionar a resposta simétrica: a proposta que une tecnologia de irrigação (resolvendo D1) e marcos regulatórios/incentivos de bacia (resolvendo D2) fecha o edifício argumentativo com perfeição analítica."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Leia com atenção este período de detalhamento em uma proposta:\n'...mediante a criação de núcleos municipais de mediação de conflitos — isto é, salas de escuta qualificada coordenadas por assistentes sociais e psicólogos com reuniões quinzenais gratuitas —,...'\nDo ponto de vista sintático e discursivo, a expressão intercalada entre travessões duplos exerce a função de:",
        "alternativas": {
            "a": "Detalhamento explicativo da ação/meio, especificando o funcionamento técnico e os profissionais envolvidos na implementação da medida.",
            "b": "Retificação formal de um erro caligráfico cometido pelo candidato no parágrafo precedente.",
            "c": "Oração coordenada adversativa sindética que anula a necessidade de agente governamental.",
            "d": "Expressão coloquial oralizada que prejudica a avaliação gramatical na Competência 1.",
            "e": "Desvio grave de pontuação por uso proibido de travessões duplos em textos dissertativos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a pontuação e os termos intercalados: o uso de travessões duplos com a locução explicativa 'isto é' delimita uma especificação detalhada da estrutura física e profissional das salas de escuta.\n- **Etapa 2:** Classificar o ganho na Competência 5: trata-se de detalhamento modelo, agregando substância empírica e operacional à intervenção, assegurando os 40 pontos do elemento."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A respeito da violação dos Direitos Humanos na prova de redação do ENEM, qual das seguintes formulações NÃO zera a Competência 5, por se manter dentro dos limites democráticos e legais do Estado de Direito?",
        "alternativas": {
            "a": "'O Congresso Nacional deve debater o endurecimento das penas mínimas previstas no Código Penal para crimes de corrupção, assegurado o devido processo legal e a ampla defesa.'",
            "b": "'A população deve se armar e invadir as prisões para linchar todos os réus sem necessidade de julgamento judicial.'",
            "c": "'Crianças filhas de imigrantes ilegais devem ser separadas de seus pais e mantidas em jaulas até a repatriação.'",
            "d": "'Pessoas que professem religiões de matriz africana devem ter seus terreiros interditados e seus rituais proibidos.'",
            "e": "'Os cidadãos com deficiência visual devem ser impedidos de votar para não atrasar as filas nos dias de eleição.'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Distinguir posições políticas duras de violação a direitos fundamentais: propor endurecimento de penas via debate legislativo constitucional com respeito ao contraditório é manifestação de cidadania legítima.\n- **Etapa 2:** Identificar a violação nos demais itens: linchamento, jaulas para crianças, intolerância religiosa e cassação do voto de deficientes constituem agressões brutais à dignidade da pessoa humana, zerando sumariamente a C5."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere o seguinte trecho:\n'O Ministério das Cidades deve pavimentar as vias periféricas, por meio do repasse de verbas federais aos municípios, a fim de garantir mobilidade urbana. De forma rápida e eficiente.'\nSob a ótica do INEP, o período isolado 'De forma rápida e eficiente' garante os 40 pontos do elemento 'Detalhamento'?",
        "alternativas": {
            "a": "Não, pois locuções adverbiais de modo genéricas não constituem detalhamento válido segundo o manual de corretores do INEP.",
            "b": "Sim, pois expressam a eficiência administrativa exigida pelo Artigo 37 da Constituição Federal.",
            "c": "Apenas se o candidato substituir o ponto final por uma vírgula antes da expressão modal.",
            "d": "Sim, porque a rapidez na execução de obras públicas é um anseio histórico da sociedade brasileira.",
            "e": "Não, exclusivamente em virtude de erro de ortografia na grafia da palavra eficiente."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a exigência de detalhamento pelo INEP: deve ser uma informação adicional de caráter explicativo, justificativo ou exemplificativo sobre o conteúdo do elemento.\n- **Etapa 2:** Desqualificar advérbios vazios: expressões como 'de modo rápido', 'de forma eficiente' e 'com urgência' são meras qualificações subjetivas de estilo, não pontuando como detalhamento oficial."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Na articulação entre o repertório sociocultural da introdução e a conclusão, o candidato que abriu o texto com o conceito de 'Cidadania Ativa' de Hannah Arendt fecha a redação afirmando:\n'Somente com a conjugação dessas medidas institucionais e comunitárias, o Brasil conseguirá resgatar o ideal arendtiano, transformando indivíduos apáticos em cidadãos ativos e conscientes de sua corresponsabilidade política.'\nEssa estratégia de conclusão é classificada na redação como:",
        "alternativas": {
            "a": "Fecho por circularidade perfeita, que retoma o repertório de abertura, coroa o projeto de texto estratégico e reforça a autoria argumentativa.",
            "b": "Tautologia improdutiva que apenas repete nomes próprios estrangeiros para compensar falta de linhas.",
            "c": "Infração da regra da Competência 5 que proíbe o uso de nomes de filósofos no parágrafo conclusivo.",
            "d": "Tentativa indevida de transformar a proposta de intervenção social em um roteiro de peça teatral.",
            "e": "Desvio grave de pontuação motivado pelo uso de adjetivo pátrio derivado de nome próprio."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a macroestrutura e a circularidade: quando o fecho conclusivo resgata a metáfora ou a teoria que abriu a introdução, o texto ganha coesão global e acabamento estético.\n- **Etapa 2:** Julgar a maturidade do projeto (C3 e C5): a circularidade comprova planejamento deliberado, demonstrando ao corretor que o candidato dominava o destino do seu texto desde a primeira linha."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere o seguinte caso em que um participante propõe:\n'Para tanto, as escolas devem organizar feiras culturais. Além disso, as famílias precisam dialogar com seus filhos.'\nEm relação à grade analítica da Competência 5, o texto apresenta:",
        "alternativas": {
            "a": "Duas propostas incompletas que somam apenas Agente e Ação básica cada uma, resultando em pontuação máxima de 80 pontos.",
            "b": "Uma proposta nota 200 por somar quatro agentes diferentes cooperando simultaneamente na comunidade.",
            "c": "Uma falha de coesão textual que zera sumariamente a pontuação em todas as cinco competências.",
            "d": "A presença de todos os cinco elementos oficiais diluídos de forma poética entre as frases.",
            "e": "Uma intervenção de alta complexidade recomendada para publicação pelo Conselho Nacional de Educação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar isoladamente a Proposta 1: Agente (escolas) + Ação (organizar feiras). Faltam meio, efeito e detalhamento -> 80 pts.\n- **Etapa 2:** Avaliar a Proposta 2: Agente (famílias) + Ação (dialogar com filhos). Faltam meio, efeito e detalhamento -> 80 pts. Como a banca não soma pedaços de propostas diferentes, a nota da C5 fica travada em 80 pontos."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Em um texto sobre 'Caminhos para combater a poluição plástica nos oceanos', o autor propõe em D1 a necessidade de substituição de materiais fósseis por bioplásticos biodegradáveis. Na conclusão, propõe:\n'O Ministério do Meio Ambiente deve incentivar a pesquisa de polímeros biodegradáveis, mediante concessão de subsídios a laboratórios universitários, a fim de baratear alternativas ecológicas ao plástico fóssil, tais como embalagens feitas a partir de amido de milho e mandioca.'\nO segmento 'tais como embalagens feitas a partir de amido de milho e mandioca' atua como:",
        "alternativas": {
            "a": "Detalhamento da finalidade / alternativa ecológica, exemplificando com precisão técnica a substituição proposta.",
            "b": "Agente intermediário que substituirá a presença dos pesquisadores e cientistas nos laboratórios.",
            "c": "Proposta de intervenção paralela que desvia o foco do tema da poluição plástica marítima.",
            "d": "Meio orçamentário destinado ao custeio de refeições dos funcionários do ministério citado.",
            "e": "Erro de tipologia que aproxima a dissertação acadêmica de um receituário gastronômico popular."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o conector de exemplificação 'tais como': ele introduz amostras concretas e materiais do conceito genérico precedente ('alternativas ecológicas ao plástico fóssil').\n- **Etapa 2:** Confirmar a função de detalhamento: exemplificar concretamente o produto final confere alta credibilidade técnica, validando o detalhamento e garantindo a nota 200 na C5."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Um participante comete o seguinte deslize na proposta de intervenção:\n'Para conter os crimes cibernéticos, a Polícia Federal deve monitorar fóruns clandestinos, por meio de ferramentas forenses digitais, com o intuito de prender os invasores de dados. Para que todos aprendam a usar computadores.'\nO período isolado 'Para que todos aprendam a usar computadores' apresenta qual fragilidade estrutural e de projeto?",
        "alternativas": {
            "a": "Apresenta truncamento de período (Competência 1) e descompasso lógico com a ação repressiva da polícia (Competência 3), visto que prender hackers criminosos não tem como efeito ensinar informática à população.",
            "b": "Garante nota 200 em todas as competências pela nobreza do objetivo educacional manifestado na oração.",
            "c": "Zera a Competência 5 por desrespeito frontal aos direitos humanos fundamentais da população carcerária.",
            "d": "Substitui com vantagens estilísticas o elemento Agente público pela ação da polícia especializada.",
            "e": "Apresenta erro insanável de ortografia na grafia do substantivo plural computadores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a sintaxe: a oração final introduzida por 'Para que...' é subordinada adverbial final. Isolá-la com ponto final gera truncamento de período, penalizado na C1.\n- **Etapa 2:** Avaliar a coerência argumentativa (C3): há quebra de nexo causal — a prisão de cibercriminosos pela polícia especializada visa desarticular quadrilhas de roubo de dados, e não alfabetizar digitalmente cidadãos."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere as seguintes opções de detalhamento do AGENTE Ministério da Educação:\nI. '...órgão central da administração pública federal responsável pela política educacional do país...'\nII. '...que fica localizado no Distrito Federal na Esplanada dos Ministérios em Brasília...'\nIII. '...o qual possui muitas salas e funcionários que trabalham de segunda a sexta-feira...'\nAvalie qual ou quais desses detalhamentos conferem densidade e relevância ao projeto de texto:",
        "alternativas": {
            "a": "Apenas o item I, pois detalha a competência e a missão institucional do órgão em consonância com a proposta.",
            "b": "Todos os itens são igualmente válidos e excelentes para a redação formal acadêmica.",
            "c": "Apenas o item III, pois valoriza a rotina laborativa dos servidores públicos brasileiros.",
            "d": "Apenas os itens II e III, visto que detalham a geografia física da capital federal.",
            "e": "Nenhum dos itens, pois órgãos públicos são proibidos de receber apostos explicativos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o valor argumentativo do detalhamento: o detalhamento ideal não é mero enchimento de espaço com obviedades físicas, mas a qualificação funcional do agente perante a causa debatida.\n- **Etapa 2:** Contrastar as opções: o item I define a atribuição pedagógica/legal do MEC, enquanto II e III são detalhes anedóticos e irrelevantes sobre arquitetura e horários de repartição."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Em uma proposta sobre acessibilidade para pessoas com deficiência, o candidato sugere:\n'As prefeituras municipais devem adaptar calçadas e ônibus com piso tátil e rampas de acesso, por meio de verbas do Fundo de Mobilidade Urbana, a fim de garantir o direito constitucional de ir e vir de todos os cidadãos, em respeito à Convenção da ONU sobre os Direitos das Pessoas com Deficiência.'\nEm relação ao repertório legitimado, o trecho final ('em respeito à Convenção da ONU...'):",
        "alternativas": {
            "a": "Funciona como repertório produtivo e ancoragem jurídica que legitima a intervenção no plano dos direitos humanos internacionais.",
            "b": "Invalida a intervenção por subordinar a soberania do município brasileiro a organismos internacionais.",
            "c": "Zera a proposta na Competência 5 por não traduzir o nome da ONU para a língua tupi-guarani.",
            "d": "Substitui a necessidade de verbo de ação no infinitivo na oração principal da conclusão.",
            "e": "Constitui cópia não autorizada do preâmbulo do tratado de desarmamento nuclear da Europa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o estatuto jurídico do documento citado: a Convenção da ONU sobre Direitos das Pessoas com Deficiência foi ratificada pelo Brasil com status de Emenda Constitucional (Art. 5º, § 3º da CF/88).\n- **Etapa 2:** Valorizar a produtividade argumentativa: ancorar a finalidade da intervenção em um tratado internacional de direitos humanos reforça a coerência, a legitimidade e a maturidade da dissertação."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Analise a distinção técnica entre 'Meio/Modo' e 'Detalhamento do Meio/Modo' no seguinte exemplo:\n'...por meio de cursos profissionalizantes gratuitos (A), ofertados em centros comunitários em horário noturno com transporte gratuito garantido aos inscritos (B)...'\nAssinale a opção correta sobre os segmentos A e B:",
        "alternativas": {
            "a": "A é o Meio/Modo básico (cursos gratuitos) e B é o seu Detalhamento prático (locais, horários e transporte garantido).",
            "b": "A é o Agente da intervenção e B é o Efeito esperado sobre a economia municipal.",
            "c": "A é a Ação principal e B é uma oração adversativa que cancela o projeto anterior.",
            "d": "Ambos os segmentos são agentes públicos federais que atuam na fiscalização de cursos.",
            "e": "Ambos os segmentos são efeitos finais abstratos desprovidos de aplicação material."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Decompor a estrutura do meio: 'por meio de cursos profissionalizantes gratuitos' responde COMO a ação será feita (Meio/Modo básico: 40 pts).\n- **Etapa 2:** Identificar a especificação suplementar: 'ofertados em centros comunitários em horário noturno com transporte' traz as condições logísticas concretas de realização (Detalhamento do meio: +40 pts)."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere o seguinte argumento: 'A proposta de intervenção social é o momento em que a retórica da dissertação encontra a práxis cidadã.' Essa concepção pedagógica traduz-se no ENEM pelo fato de que a banca:",
        "alternativas": {
            "a": "Exige que o estudante não apenas aponte erros e critique a sociedade, mas demonstre capacidade proativa de projetar soluções democráticas e viáveis.",
            "b": "Obriga o estudante a se filiar a um partido político registrado no Tribunal Superior Eleitoral.",
            "c": "Impede o candidato de fazer qualquer crítica aos governantes do município onde realiza o exame.",
            "d": "Exige que o candidato pague taxas bancárias adicionais para que sua proposta seja avaliada.",
            "e": "Obriga a feitura de projetos arquitetônicos desenhados à mão livre na folha oficial de redação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a finalidade formativa do ENEM: a prova avalia competências para a vida cidadã e democrática, integrando reflexão teórica (C2 e C3) e ação propositiva responsável (C5).\n- **Etapa 2:** Confirmar a relação retórica/práxis: a intervenção exige que o jovem mobilize seu conhecimento de políticas públicas para articular propostas concretas de transformação social."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Um participante formula a intervenção da seguinte maneira:\n'Portanto, cabe às empresas privadas, mediante incentivos fiscais da Lei Rouanet, financiar projetos de preservação do patrimônio arquitetônico histórico, a fim de salvaguardar a memória coletiva brasileira, restaurando casarões e palacetes coloniais tombados.'\nO trecho final 'restaurando casarões e palacetes coloniais tombados' deve ser pontuado tecnicamente como:",
        "alternativas": {
            "a": "Detalhamento da ação de financiar a preservação, especificando quais monumentos materiais serão contemplados pelas obras de restauro.",
            "b": "Novo agente governamental independente com atribuições de tombamento cultural.",
            "c": "Meio orçamentário exclusivo gerido pelo Ministério da Fazenda.",
            "d": "Erro de concordância nominal entre o particípio tombados e o substantivo casarões.",
            "e": "Desvio grave que converte o texto dissertativo em um roteiro turístico de visitação pública."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a ação proposta: 'financiar projetos de preservação do patrimônio arquitetônico histórico'. Trata-se de uma ação macroeconômica e cultural.\n- **Etapa 2:** Identificar a especificação em gerúndio: 'restaurando casarões e palacetes coloniais tombados' aponta a execução prática específica das obras, cumprindo exemplarmente o papel de Detalhamento da ação."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Analise a coerência da proposta com a tese defendida:\n- Introdução: Afirma que a fome no Brasil é causada prioritariamente pela logística arcaica de transporte e perdas no pós-colheita.\n- Proposta de Intervenção: Sugere que o governo crie cursos de meditação e relaxamento para famílias de baixa renda nas praças públicas.\nAvaliando essa relação sob o prisma do Projeto de Texto (Competência 3) e da Intervenção (Competência 5):",
        "alternativas": {
            "a": "Há um abismo de coerência (desconexão causal grave), pois a intervenção sugerida não atua sobre a causa estrutural diagnosticada (logística e perda de alimentos), penalizando C3 e C5.",
            "b": "O texto deve receber 200 pontos em ambas as competências pela promoção da saúde mental e do bem-estar espiritual.",
            "c": "A intervenção é perfeita, visto que a meditação comprovadamente reduz a sensação de fome fisiológica das pessoas.",
            "d": "A penalização é restrita à Competência 1 pela escolha inadequada de substantivos abstratos no período.",
            "e": "Não há qualquer exigência editalícia de que a intervenção dialogue com os argumentos dos parágrafos anteriores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Lembrar a integração sistêmica das competências: a proposta de intervenção avalia a capacidade de 'propor intervenção para o problema abordado' (não para outro aleatório).\n- **Etapa 2:** Diagnosticar a quebra de coerência: diagnosticar falha de logística rodoviária e propor sessões de meditação configura ruptura total do projeto de texto, despencando a nota da C3 e da C5."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "A respeito do uso de agentes combinados (ex.: 'O Ministério da Saúde em parceria com o Ministério da Educação...'), a cartilha do INEP estabelece que:",
        "alternativas": {
            "a": "A parceria intersetorial é plenamente aceita e valorizada, sendo computada como um agente válido (com detalhamento pela indicação da parceria mútua).",
            "b": "O candidato é punido por violar o princípio da singularidade ministerial administrativa.",
            "c": "Apenas o primeiro ministério citado recebe pontuação, sendo o segundo descartado pelo sistema.",
            "d": "O corretor é obrigado a dividir os 40 pontos do agente em duas partes de 20 pontos.",
            "e": "A redação é desclassificada por tentativa de inflacionar a folha de pagamento do Estado."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Consultar as diretrizes do INEP sobre parcerias: a indicação de agentes consorciados ('Ministério A em cooperação com Ministério B') valida o elemento Agente.\n- **Etapa 2:** Identificar a bonificação de detalhamento: especificar o parceiro executor qualifica institucionalmente a ação, sendo frequentemente computado como detalhamento do agente."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "Considere a intervenção formulada por um participante:\n'Portanto, medidas são urgentes. A fim de resolver a evasão escolar, o Ministério da Educação deve destinar recursos para a ampliação de escolas em tempo integral, mediante convênios estaduais, tais como repasses do Fundeb e cessão de terrenos públicos, garantindo formação profissional e refeições aos estudantes. Com isso, assegurando um futuro digno para a juventude.'\nQuanto à pontuação da Competência 5 e à sintaxe do período final, conclui-se que:",
        "alternativas": {
            "a": "A proposta possui os cinco elementos completos (nota 200 na C5), embora o período final isolado com gerúndio ('Com isso, assegurando...') configure truncamento sintático penalizado na Competência 1.",
            "b": "O texto perde pontos na Competência 5 em virtude da citação da sigla Fundeb sem o número da lei correspondente.",
            "c": "A proposta atinge apenas 120 pontos por ausência de verbo no tempo futuro do pretérito do indicativo.",
            "d": "Houve violação direta aos direitos humanos por estender o tempo de permanência dos jovens nas escolas.",
            "e": "O candidato deve ser premiado com nota 1000 imediata sem a necessidade de avaliação pelos outros corretores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Conferir a grade da Competência 5: Agente (MEC), Ação (destinar recursos para ampliação de escolas em tempo integral), Meio (convênios estaduais), Detalhamento (repasses do Fundeb e cessão de terrenos) e Efeito (garantindo formação e refeições) -> 200 pontos plenos na C5.\n- **Etapa 2:** Analisar a Competência 1: a frase 'Com isso, assegurando um futuro digno para a juventude.' é uma oração dependente solta com ponto final, configurando truncamento sintático que desconta pontos na C1."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP15",
        "dificuldade": "dificil",
        "objeto": "proposta-intervencao-cinco-elementos-detalhamento",
        "enunciado": "O fechamento de ouro da redação nota 1000 costuma realizar a síntese entre a eficácia da intervenção e o ideal de sociedade almejado. Assinale a opção que encarna com máxima perfeição esse arremate retórico:",
        "alternativas": {
            "a": "'Dessa maneira, superada a indiferença governamental e o estigma social, o Brasil poderá finalmente honrar o compromisso do Artigo 1º de sua Constituição, convertendo a cidadania de promessa no papel em realidade palpável para todos os seus filhos.'",
            "b": "'E assim tudo terminará bem como nas histórias de contos de fadas que minha avó contava na hora de dormir perto do fogão a lenha.'",
            "c": "'Portanto, que cada um faça a sua parte e não fique esperando tudo do governo porque o governo não dá conta de nada.'",
            "d": "'Espero que os corretores do ENEM gostem da minha redação e me deem nota mil porque eu estudei bastante durante todo o ano.'",
            "e": "'Termino aqui minhas palavras desejando saúde e prosperidade a todos os leitores que tiveram a paciência de ler até o final.'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar os registros formais e estilísticos de fecho: o desfecho de excelência retoma a tese inicial (indiferença governamental e estigma), dialoga com o repertório da cidadania constitucional e projeta o horizonte de transformação coletiva.\n- **Etapa 2:** Descartar as alternativas frágeis: as opções B, C, D e E recaem em oralidade infantil, desabafo cético, apelo pessoal ao corretor ou despedida epistolar, totalmente estranhas ao padrão dissertativo-acadêmico nota 1000."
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
        questoes_rebalanceadas.append(nova_q)
        
    return questoes_rebalanceadas

def gerar_markdown(questoes):
    contagem = {'a': 0, 'b': 0, 'c': 0, 'd': 0, 'e': 0}
    for q in questoes:
        contagem[q["gabarito"]] += 1
    print(f"Distribuição de Gabarito Cap 28: {contagem}")
    
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "A Proposta de Intervenção Social na Redação ENEM: Os Cinco Elementos Obrigatórios e os Direitos Humanos"')
    md.append('ebook_fonte: "em-lp-c28-obj1-proposta-intervencao-cinco-elementos-detalhamento.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP05, EM13LP06, EM13LP15"')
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
    md.append("- BRASIL. Presidência da República. Constituição da República Federativa do Brasil de 1988. Brasília: Planalto, 1988.")
    md.append("- GARCIA, Othon Moacyr. Comunicação em prosa moderna: aprenda a escrever, aprendendo a pensar. 27. ed. Rio de Janeiro: FGV, 2010.")
    md.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. Ler e escrever: estratégias de produção textual. 2. ed. São Paulo: Contexto, 2011.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = rebalancear_gabarito(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # Validação rigorosa de Blacklist e termos proibidos antes de salvar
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
        r'\bmitig\w*\b', r'\bteleol[oó]gic\w*\b'
    ]
    
    for padrao in blacklist:
        ocorrencias = re.findall(padrao, conteudo_md, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c28.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-28-redacao-enem-proposta-intervencao/ebooks/em-lp-c28-obj1-proposta-intervencao-cinco-elementos-detalhamento-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador oficial falhou com exit code {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 28 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

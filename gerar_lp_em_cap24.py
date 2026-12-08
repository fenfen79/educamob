# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 24: Modalização Enunciativa e Recursos de Impessoalização
Ensino Médio - Língua Portuguesa - Volume Único (Eixo II: Produção Textual, Retórica e Redação ENEM)
Gabarito balanceado: exatamente 12 A, 12 B, 12 C, 12 D, 12 E (Total: 60 questões)
"""

import os
import re
import sys
import subprocess

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# 60 questões atômicas no padrão-ouro da Educamob
questoes = [
    # -------------------------------------------------------------
    # NÍVEL BÁSICO (Questões 1 a 20)
    # -------------------------------------------------------------
    {
        "id": "q01",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A modalização enunciativa diz respeito aos recursos linguísticos pelos quais o autor expressa sua atitude, certeza ou julgamento sobre o que diz. Assinale a alternativa que define com exatidão a modalização.",
        "alternativas": {
            "a": "Marcas linguísticas (advérbios, modos verbais, adjetivos) que revelam a postura, grau de adesão ou avaliação do enunciador sobre o conteúdo comunicado.",
            "b": "Regras obrigatórias de métrica e rima que determinam a extensão das estrofes na poesia clássica parnasiana.",
            "c": "Conjunto de convenções ortográficas que normatizam a grafia correta dos substantivos compostos com hífen.",
            "d": "Diagramação técnica que estabelece o espaçamento de parágrafos em relatórios financeiros corporativos.",
            "e": "Classificação morfológica dos numerais ordinais e fracionários segundo a gramática tradicional."
        },
        "gabarito": "a",
        "resolucao": "A modalização enunciativa revela o olhar do locutor sobre seu próprio enunciado: por meio de palavras modalizadoras, ele sinaliza se considera o fato certo, duvidoso, obrigatório, lamentável ou desejável."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Os modalizadores asseverativos indicam certeza e convicção plena sobre o fato declarado. Assinale a alternativa que traz um modalizador de certeza absoluta.",
        "alternativas": {
            "a": "Certamente a preservação do meio ambiente é indispensável para garantir o futuro das próximas gerações.",
            "b": "Provavelmente a preservação do meio ambiente traga alguns benefícios para a qualidade de vida local.",
            "c": "Talvez a preservação do meio ambiente ajude a diminuir os impactos causados pela poluição urbana.",
            "d": "Pode ser que a preservação do meio ambiente sensibilize uma pequena parcela dos grandes empresários.",
            "e": "Supõe-se que a preservação do meio ambiente seja uma preocupação presente na mente dos cidadãos."
        },
        "gabarito": "a",
        "resolucao": "O advérbio 'certamente' atua como modalizador asseverativo afirmativo, manifestando adesão convicta e certeza categórica do enunciador à proposição defendida."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Modalizadores de dúvida ou probabilidade relativizam a asserção, indicando cautela diante dos dados. Assinale a frase que exemplifica essa modalização.",
        "alternativas": {
            "a": "Possivelmente as novas diretrizes pedagógicas serão implementadas no início do segundo semestre.",
            "b": "É indiscutível que as novas diretrizes pedagógicas trarão modernização curricular à escola.",
            "c": "Todos os professores aprovaram sem hesitação as novas diretrizes pedagógicas na assembleia.",
            "d": "As diretrizes pedagógicas foram sancionadas pelo conselho municipal de educação em reunião matutina.",
            "e": "É dever cívico de todos cumprir com rigor as novas diretrizes pedagógicas estabelecidas em lei."
        },
        "gabarito": "a",
        "resolucao": "O modalizador 'possivelmente' situa a declaração no campo da hipótese e da probabilidade, evitando afirmações categóricas e resguardando o autor caso o prazo se altere."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A modalização deôntica expressa obrigação, necessidade ou dever moral. Assinale a alternativa em que essa modalização é formulada.",
        "alternativas": {
            "a": "É imperativo que os governantes priorizem investimentos na rede básica de saneamento público.",
            "b": "É provável que os governantes discutam investimentos na rede básica de saneamento público neste mês.",
            "c": "Os governantes anunciaram a compra de tubulações para obras de saneamento no início do ano.",
            "d": "Infelizmente as obras de saneamento atrasaram devido a problemas técnicos nas bombas de sucção.",
            "e": "Curiosamente as obras de saneamento receberam elogios de moradores de bairros vizinhos ao canteiro."
        },
        "gabarito": "a",
        "resolucao": "A expressão 'É imperativo que' funciona como modalizador deôntico: não relata um fato passado nem cogita uma probabilidade, mas estabelece uma exigência, dever ético e necessidade inegociável."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Modalizadores apreciativos (ou valorativos) revelam sentimentos subjetivos do autor em relação ao evento. Assinale a frase que contém um modalizador apreciativo de pesar.",
        "alternativas": {
            "a": "Lamentavelmente, os índices de evasão escolar no ensino médio continuam elevados em diversas regiões.",
            "b": "Indubitavelmente, os índices de evasão escolar no ensino médio continuam elevados em diversas regiões.",
            "c": "De acordo com o censo escolar, os índices de evasão escolar foram divulgados ontem à tarde.",
            "d": "É necessário reduzir os índices de evasão escolar no ensino médio por meio de bolsas de estudo.",
            "e": "Teoricamente, a oferta de transporte gratuito escolar atrai jovens que residem na zona rural."
        },
        "gabarito": "a",
        "resolucao": "O advérbio 'lamentavelmente' introduz a avaliação afetiva de pesar, pesar e descontentamento do enunciador diante da gravidade do fato comunicado."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP07",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A impessoalização sintática com a partícula 'se' é um recurso clássico para conferir tom objetivo e formal ao texto. Assinale a frase que exemplifica essa estratégia.",
        "alternativas": {
            "a": "Constata-se uma urgente necessidade de modernização tecnológica nos laboratórios de pesquisa.",
            "b": "Eu percebo uma urgente necessidade de modernização tecnológica nos laboratórios de pesquisa.",
            "c": "Nós achamos que a escola deveria comprar novos computadores para os alunos do ensino médio.",
            "d": "No meu modo de ver, os laboratórios escolares precisam de mais verbas da diretoria acadêmica.",
            "e": "Acredito piamente que os alunos aprenderão mais ciências se tiverem microscópios modernos."
        },
        "gabarito": "a",
        "resolucao": "Em 'Constata-se uma urgente necessidade', o uso da voz passiva pronominal com 'se' afasta a pessoalidade subjetiva ('eu acho', 'eu percebo'), transferindo o foco para o fato observado de modo impessoal."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP07",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A voz passiva analítica atua como importante ferramenta de impessoalização ao destacar a ação e o resultado em vez do agente. Assinale a oração que adota essa estrutura.",
        "alternativas": {
            "a": "Foram identificadas inconsistências graves nos relatórios contábeis apresentados pela auditoria.",
            "b": "Eu analisei as planilhas financeiras e descobri erros graves cometidos pelos diretores do clube.",
            "c": "Nós encontramos falhas preocupantes durante a conferência manual das despesas do último ano.",
            "d": "No meu julgamento particular, os administradores anteriores foram irresponsáveis com as verbas.",
            "e": "Acho sinceramente que a prefeitura deveria investigar as contas daquela associação beneficente."
        },
        "gabarito": "a",
        "resolucao": "A voz passiva analítica ('Foram identificadas inconsistências') apaga o agente da primeira pessoa, atribuindo solenidade, gravidade e objetividade técnica ao relato pericial."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP07",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Outro recurso eficiente de impessoalização consiste em atribuir o papel de sujeito gramatical aos dados ou à pesquisa. Assinale a alternativa que exemplifica esse procedimento.",
        "alternativas": {
            "a": "Os levantamentos estatísticos revelam um crescimento expressivo no número de leitores jovens no país.",
            "b": "Eu penso que os jovens estão lendo muito mais livros hoje do que as gerações passadas liam.",
            "c": "No meu ponto de vista, ler romances clássicos nas horas vagas é o melhor passatempo juvenil.",
            "d": "Nós constatamos que a leitura diária transforma a sensibilidade das pessoas em qualquer idade.",
            "e": "Acho fundamental que os pais comprem livros novos para seus filhos todos os meses do ano."
        },
        "gabarito": "a",
        "resolucao": "Ao colocar 'Os levantamentos estatísticos' como sujeito ativo do verbo 'revelam', o autor retira a si próprio do primeiro plano, fazendo com que as próprias evidências científicas falem com autoridade."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Na redação formal do ENEM e dos grandes vestibulares, a linguagem coloquial em primeira pessoa do singular é desaconselhada. Assinale a frase que deve ser evitada em uma dissertação culta.",
        "alternativas": {
            "a": "'Na minha modesta opinião, eu acho que o governo deveria construir mais hospitais públicos.'",
            "b": "'Torna-se imperioso que o Estado amplie a rede hospitalar pública para atender às demandas sociais.'",
            "c": "'A expansão da infraestrutura hospitalar pública é medida necessária para assegurar o direito à saúde.'",
            "d": "'Constata-se a premência de investimentos estruturais contínuos no Sistema Único de Saúde.'",
            "e": "'Os dados do Ministério da Saúde evidenciam a necessidade de novos leitos de internação clínica.'"
        },
        "gabarito": "a",
        "resolucao": "Expressões confidenciais e coloquiais em primeira pessoa ('Na minha opinião', 'eu acho') enfraquecem o rigor do texto formal, devendo ser substituídas por formulações impessoais e precisas."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Advérbios terminados em '-mente' funcionam com frequência como modalizadores do enunciado. Assinale a frase em que o advérbio modifica a oração inteira manifestando julgamento de valor.",
        "alternativas": {
            "a": "Felizmente, a comissão pedagógica reconsiderou a punição aplicada aos estudantes voluntários.",
            "b": "O atleta correu rapidamente pelo corredor lateral da pista para alcançar a linha de chegada.",
            "c": "A secretária digitou pacientemente todas as certidões solicitadas pelos novos professores.",
            "d": "O pesquisador analisou minuciosamente cada lâmina de vidro no microscópio do laboratório.",
            "e": "As portas da biblioteca abriram suavemente com a brisa fresca da manhã de primavera."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', 'Felizmente' não descreve a forma física como a comissão agiu, mas expressa a avaliação moral e o alívio de quem fala sobre o evento como um todo (advérbio modalizador oracional)."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "O modo verbal adotado expressa a modalização básica da atitude do falante. Assinale o modo verbal associado à atitude de certeza factual do enunciador.",
        "alternativas": {
            "a": "Modo Indicativo, que expressa fatos concebidos como certos, reais ou consumados na experiência humana.",
            "b": "Modo Subjuntivo, que expressa desejos, hipóteses incertas, suposições ou eventualidades futuras.",
            "c": "Modo Imperativo, que expressa ordens coercitivas, pedidos, súplicas ou instruções diretas.",
            "d": "Forma Nominal de Infinitivo, que expressa a ação verbal em estado puramente potencial neutro.",
            "e": "Forma Nominal de Gerúndio, que expressa ações em curso de desenvolvimento temporal contínuo."
        },
        "gabarito": "a",
        "resolucao": "O modo indicativo é a matriz da asserção de certeza na língua: retrata as ações como eventos reais, efetivos e objetivos, sendo o modo predominante na argumentação dissertativa e científica."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "O futuro do pretérito do indicativo atua com frequência como recurso modalizador de cortesia ou atenuação. Assinale a oração que ilustra esse emprego polido.",
        "alternativas": {
            "a": "Seria recomendável revisar o cronograma das avaliações antes de publicar o edital definitivo.",
            "b": "O diretor exigiu a revisão imediata do cronograma das avaliações na reunião extraordinária.",
            "c": "Nós revisamos todas as datas do calendário letivo durante o recesso de carnaval deste ano.",
            "d": "Revisem agora mesmo os horários das provas para não causarem transtornos aos candidatos.",
            "e": "A comissão revisará as normas de convivência coletiva assim que as aulas retornarem."
        },
        "gabarito": "a",
        "resolucao": "Em 'Seria recomendável revisar', o futuro do pretérito suaviza a imposição: em vez de uma ordem autoritária ('revise!'), formula uma sugestão polida e prudente de alta elegância diplomática."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "O verbo 'parecer' associado a orações predicativas funciona como modalizador de relativização e prudência. Assinale a frase que adota esse recurso.",
        "alternativas": {
            "a": "A adoção da jornada reduzida parece estimular o rendimento e a criatividade das equipes de trabalho.",
            "b": "A jornada reduzida é a única fórmula matemática capaz de triplicar a produção dos operários industriais.",
            "c": "O horário de trabalho nas fábricas de calçados inicia-se pontualmente às oito horas da manhã.",
            "d": "Todos os sindicatos de trabalhadores assinaram o acordo coletivo anual com os empresários do setor.",
            "e": "As leis trabalhistas em vigor regulamentam o pagamento de horas extras em serviços extraordinários."
        },
        "gabarito": "a",
        "resolucao": "Ao empregar 'parece estimular', o autor modula seu juízo: não fecha a questão como dogma absoluto, mas expõe uma tendência observável com cautela científica e honestidade intelectual."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Modalizadores delimitadores restringem o alcance da proposição a uma esfera específica da atividade humana. Assinale a alternativa que traz um modalizador delimitador.",
        "alternativas": {
            "a": "Economicamente, a reforma tributária trará alívio aos pequenos produtores, embora exija adaptações contábeis.",
            "b": "Certamente a reforma tributária foi debatida no congresso pelos parlamentares da base governista.",
            "c": "Infelizmente a votação da lei de diretrizes orçamentárias atrasou mais de três semanas este ano.",
            "d": "O ministro da fazenda concedeu entrevista coletiva no auditório do palácio do planalto ontem.",
            "e": "Todos os cidadãos conscientes devem recolher os impostos devidos aos cofres públicos municipais."
        },
        "gabarito": "a",
        "resolucao": "O advérbio 'Economicamente,' atua como modalizador de enquadramento ou domínio: delimita a validade da asserção estritamente à esfera econômica, deixando abertas outras perspectivas (sociais, políticas)."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Na construção do texto impessoal, o emprego de adjetivos avaliativos antepostos a orações subjetivas é muito comum. Assinale a opção que exemplifica essa estrutura.",
        "alternativas": {
            "a": "É fundamental que a sociedade participe ativamente das decisões tomadas pelo conselho comunitário.",
            "b": "Eu decidi participar das reuniões do conselho comunitário porque me preocupo com o meu bairro.",
            "c": "O conselho comunitário reúne-se na primeira quinta-feira de cada mês na sede da associação.",
            "d": "Nós organizamos uma caravana com vizinhos para levar reivindicações ao plenário da câmara.",
            "e": "A ata da sessão foi assinada por trinta moradores presentes ao encerramento dos trabalhos."
        },
        "gabarito": "a",
        "resolucao": "Em 'É fundamental que a sociedade participe', o adjetivo modalizador 'fundamental' impõe um juízo valorativo de relevância máxima sem que o autor precise usar 'eu acho' ou 'eu considero'."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP07",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A nominalização pode ser empregada como recurso estilístico para apagar o sujeito agente da oração. Assinale a alternativa que demonstra essa transposição.",
        "alternativas": {
            "a": "'A demolição do antigo prédio histórico gerou protestos' (em vez de 'Os operários demoliram o prédio').",
            "b": "'Os operários usaram tratores pesados para demolir o prédio' (em vez de 'O prédio foi demolido').",
            "c": "'O prefeito visitou as obras da nova praça' (em vez de 'A praça foi elogiada pelos moradores').",
            "d": "'Nós tiramos fotografias da demolição' (em vez de 'Eles filmaram todas as máquinas no pátio').",
            "e": "'Os moradores do bairro vizinho protestaram' (em vez de 'A polícia conteve os manifestantes')."
        },
        "gabarito": "a",
        "resolucao": "A frase 'A demolição do antigo prédio gerou protestos' apaga os agentes físicos diretos (pedreiros, operários, máquinas) e destaca o evento em sua totalidade autônoma através da nominalização."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A linguagem impessoal e objetiva em textos dissertativos não significa desengajamento ou covardia argumentativa. Pelo contrário, ela serve para:",
        "alternativas": {
            "a": "sustentar a tese em evidências, argumentos e princípios universais, e não na autoridade pessoal biográfica do autor.",
            "b": "fingir que o autor não possui nenhuma opinião e que todos os crimes hediondos devem ser perdoados.",
            "c": "impedir que os leitores compreendam o vocabulário empregado nos artigos de divulgação científica.",
            "d": "atender a caprichos burocráticos sem nenhuma relação com a eficácia persuasiva da argumentação.",
            "e": "eliminar todas as propostas de intervenção social exigidas pelas bancas de correção do ENEM."
        },
        "gabarito": "a",
        "resolucao": "A impessoalização não descompromete o autor; ela eleva o debate: uma tese sustentada em dados, leis e argumentos lógicos (logos) é incomparavelmente mais convincente do que um mero 'eu acho' fundamentado em gosto pessoal."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "O uso de aspas em determinadas palavras de um texto de opinião pode atuar como modalizador de distanciamento enunciativo ou ironia. Assinale a frase que exemplifica esse recurso.",
        "alternativas": {
            "a": "O plano de segurança pública revelou-se um verdadeiro 'sucesso', com aumento de 30% nos índices de assaltos.",
            "b": "O cientista afirmou: 'A vacina é a ferramenta mais extraordinária criada pela medicina preventiva'.",
            "c": "A comissão avaliadora publicou o edital no Diário Oficial sob o título de 'Normas do Concurso'.",
            "d": "O livro 'Grande Sertão: Veredas' é considerado a obra-prima inquestionável de Guimarães Rosa.",
            "e": "Os estudantes organizaram uma peça teatral inspirada no poema clássico 'Canção do Exílio'."
        },
        "gabarito": "a",
        "resolucao": "Em 'a', as aspas na palavra 'sucesso' operam como modalizador de distanciamento e ironia: o autor utiliza o termo de modo sarcástico para indicar que os resultados foram, na realidade, um completo fracasso."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Modalizadores volitivos ou optativos expressam desejos, anseios e aspirações do falante. Assinale o período que contém um modalizador volitivo.",
        "alternativas": {
            "a": "Espera-se que as novas gerações encontrem caminhos mais sustentáveis para o desenvolvimento humano.",
            "b": "Os novos maquinários agrícolas foram adquiridos pela cooperativa de produtores rurais de café.",
            "c": "É proibida a circulação de veículos de carga pesada nas avenidas centrais durante os dias úteis.",
            "d": "A assembleia legislativa aprovou o orçamento anual do estado em sessão plenária noturna.",
            "e": "De acordo com os boletins meteorológicos oficiais, o outono será marcado por chuvas esparsas."
        },
        "gabarito": "a",
        "resolucao": "A locução 'Espera-se que' atua como modalizador de desejo e aspiração ética coletiva, projetando um anseio positivo sobre o futuro das próximas gerações."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP07",
        "dificuldade": "basico",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em artigos acadêmicos, o uso do 'plural de modéstia' (ou 'nós acadêmico') é uma forma tradicional de impessoalização. Assinale a opção que ilustra essa prática.",
        "alternativas": {
            "a": "'Neste artigo, propomos uma análise detalhada dos fatores socioeconômicos que determinam a evasão escolar.'",
            "b": "'Neste artigo, eu resolvi escrever sobre as coisas que eu vi acontecendo na minha escola no ano passado.'",
            "c": "'Neste artigo, o leitor encontrará histórias divertidas que eu inventei para prender sua atenção no tema.'",
            "d": "'Neste artigo, eu proíbo terminantemente que qualquer pessoa discorde das teorias que formulei sozinho.'",
            "e": "'Neste artigo, confesso solenemente que não tive tempo suficiente para concluir as leituras indicadas.'"
        },
        "gabarito": "a",
        "resolucao": "O emprego de 'propomos' no lugar de 'eu proponho' dilui o ego do pesquisador no coletivo da comunidade científica, conferindo sobriedade, rigor e discrição acadêmica ao artigo."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A teoria da enunciação classifica a modalização essencialmente em epistêmica e deôntica. Assinale a alternativa que define com exatidão a modalização epistêmica.",
        "alternativas": {
            "a": "Modulação do saber e da crença, expressando o grau de certeza, probabilidade ou dúvida do autor sobre a verdade da proposição.",
            "b": "Expressão categórica de ordens militares que impõem penas disciplinares de prisão a soldados insubordinados.",
            "c": "Conjunto de preceitos que regulam a rima interna nos sonetos decassílabos da tradição poética renascentista.",
            "d": "Diagramação técnica que estabelece a largura das margens em formulários de passaporte internacional.",
            "e": "Sistema de codificação binária utilizado por computadores quânticos para calcular funções trigonométricas."
        },
        "gabarito": "a",
        "resolucao": "A modalidade epistêmica (do grego episteme, saber/conhecimento) relaciona-se com o valor de verdade: certeza ('é certo que'), probabilidade ('provavelmente') ou possibilidade ('pode ser que')."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "No gênero artigo científico, pesquisadores recorrem à técnica da modalização atenuadora (conhecida internacionalmente como 'hedging'). Esse procedimento visa primordialmente a:",
        "alternativas": {
            "a": "evitar afirmações categóricas exageradas, protegendo a reputação do pesquisador caso novas descobertas revelem nuances imprevistas.",
            "b": "demonstrar que a pesquisa científica foi mal elaborada e que os dados estatísticos não possuem nenhuma utilidade prática.",
            "c": "enganar a banca avaliadora com fórmulas confusas que impedem a reprodução do experimento em outros laboratórios.",
            "d": "obedecer a normas diplomáticas que proíbem os cientistas de emitirem pareceres conclusivos sobre qualquer assunto.",
            "e": "aumentar desnecessariamente o número de páginas da tese para atender às exigências burocráticas da universidade."
        },
        "gabarito": "a",
        "resolucao": "O 'hedging' (expressões como 'os dados sugerem', 'é plausível supor', 'as evidências indicam uma correlação provável') é a marca da honestidade científica: evita arrogância epistêmica e protege o autor contra refutações absolutas."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP07",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A impessoalização construída por sujeito oracional neutro apoia-se em construções com verbos unipessoais de 3ª pessoa. Assinale a frase que adota essa arquitetura sintática.",
        "alternativas": {
            "a": "Convém ressaltar que as mudanças climáticas globais exigem cooperação internacional sem precedentes.",
            "b": "Eu quero ressaltar que as mudanças climáticas globais são perigosas para os nossos netos no futuro.",
            "c": "Nós não podemos mais tolerar que as indústrias poluam as águas dos nossos rios sem pagar multas.",
            "d": "A meu ver, todos os cidadãos conscientes deveriam plantar árvores nativas em seus quintais particulares.",
            "e": "Acho fundamental que os governos de todo o mundo assinem tratados de redução de gases estufa."
        },
        "gabarito": "a",
        "resolucao": "Em 'Convém ressaltar que...', o verbo impessoal 'convir' rege uma oração subjetiva subordinada neutra ('ressaltar que...'), garantindo o mais alto patamar de distanciamento e elegância formal."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "O uso da primeira pessoa do plural inclusiva ('devemos combater', 'somos responsáveis') cumpre um papel retórico muito específico quando empregado em artigos de opinião. Esse papel consiste em:",
        "alternativas": {
            "a": "engajar o leitor na responsabilidade cidadã compartilhada, criando uma comunidade de ação ética solidária entre autor e público.",
            "b": "revelar que o articulista não possui capacidade intelectual de assumir suas próprias opiniões isoladamente.",
            "c": "atender a uma imposição da lei eleitoral que obriga todos os textos jornalísticos a utilizarem o plural coletivo.",
            "d": "anular a tese central do texto mediante uma contradição gramatical que destrói a coesão do período.",
            "e": "mascarar a identidade do autor para evitar que ele seja intimado a prestar depoimento nos tribunais de justiça."
        },
        "gabarito": "a",
        "resolucao": "A 1ª pessoa do plural inclusiva constrói um pacto de corresponsabilidade: o autor não se coloca de fora apontando o dedo ('vocês devem'), mas inclui-se fraternalmente junto com a sociedade ('nós precisamos agir')."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em uma reportagem investigativa sobre denúncias não concluídas de corrupção, o repórter escreve: 'Segundo informações preliminares divulgadas por fontes que preferiram o anonimato, haveria irregularidades nos contratos'. A respeito dos modalizadores empregados, é correto afirmar que:",
        "alternativas": {
            "a": "a locução 'segundo informações preliminares' e o verbo no futuro do pretérito ('haveria') protegem a veracidade do jornal, indicando que os fatos ainda estão em fase de apuração.",
            "b": "o repórter cometeu crime de calúnia ao utilizar o verbo haver flexionado em tempo composto hipotético.",
            "c": "o uso do tempo verbal comprova cabalmente a culpa de todos os acusados antes de qualquer perícia judicial.",
            "d": "a matéria jornalística classifica-se como texto puramente lírico desprovido de qualquer compromisso factual.",
            "e": "a ausência de nomes próprios invalida o texto perante as regras gramaticais da língua portuguesa culta."
        },
        "gabarito": "a",
        "resolucao": "No jornalismo ético e rigoroso, o uso do futuro do pretérito ('haveria', 'teria participado') e de expressões de ressalva ('informações preliminares') sinaliza ao público que a alegação é uma suspeita em apuração e não um fato consumado."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A posição de um modalizador na frase pode alterar decisivamente o escopo de seu sentido. Assinale a alternativa em que a alteração da posição do advérbio 'francamente' modifica a sua função de modalizador de atitude do falante para simples advérbio de modo da ação.",
        "alternativas": {
            "a": "'Francamente, ele não tem condições de assumir o cargo' versus 'Ele falou francamente durante toda a entrevista'.",
            "b": "'Ele certamente viajou ontem de manhã' versus 'Certamente ele viajou ontem nas primeiras horas da manhã'.",
            "c": "'Infelizmente o trem atrasou duas horas' versus 'O trem atrasou duas horas, infelizmente para todos nós'.",
            "d": "'Talvez os alunos cheguem no horário' versus 'Os alunos talvez cheguem no horário determinado pela escola'.",
            "e": "'Possivelmente haverá alterações no edital' versus 'Haverá alterações no edital, muito possivelmente'."
        },
        "gabarito": "a",
        "resolucao": "Em 'Francamente, ele não tem condições...', 'francamente' é modalizador da enunciação ('sou sincero ao dizer isto'). Já em 'Ele falou francamente', atua como adjunto adverbial de modo da ação verbal (falou com franqueza/abertura)."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP07",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "O efeito de objetividade produzido por recursos de impessoalização em textos jurídicos e relatórios periciais fundamenta-se na seguinte estratégia enunciativa:",
        "alternativas": {
            "a": "apagar os traços afetivos e preferências pessoais do enunciador para apresentar as conclusões como imposição natural dos fatos e da lei.",
            "b": "provar que o juiz ou o perito não possui sentimentos humanos e atua como uma máquina mecânica sem compaixão.",
            "c": "eliminar qualquer possibilidade de recurso judicial por parte dos advogados de defesa do acusado.",
            "d": "tornar o texto ininteligível para a população com o objetivo de preservar os privilégios da classe jurídica.",
            "e": "dispensar a fundamentação das decisões e substituir o julgamento por decisões sumárias não fundamentadas."
        },
        "gabarito": "a",
        "resolucao": "O rigor formal e a impessoalidade no discurso jurídico não são frieza gratuita: garantem a imparcialidade republicana, demonstrando que a decisão não decorre de simpatias ou caprichos do magistrado, mas da aplicação serena da ordem jurídica."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "O uso descontrolado de modalizadores enfáticos de intensidade ('extremamente', 'completamente', 'absolutamente') em redações dissertativas pode prejudicar o texto ao:",
        "alternativas": {
            "a": "conferir um tom hiperbólico e panfletário que substitui o rigor da argumentação lógica pelo excesso retórico.",
            "b": "garantir nota máxima imediata em todas as competências avaliadas pelos corretores oficiais dos exames.",
            "c": "converter automaticamente a redação dissertativa em um conto fantástico de tradição gótica clássica.",
            "d": "eliminar a exigência de que o candidato apresente propostas de intervenção detalhadas na conclusão.",
            "e": "obrigar a banca examinadora a anular a prova em virtude do uso de palavras com mais de quatro sílabas."
        },
        "gabarito": "a",
        "resolucao": "O excesso de hipérboles ('um absurdo colossal absolutamente intolerável') revela imaturidade discursiva: o texto dissertativo padrão-ouro convence pela precisão dos argumentos e firmeza dos dados, não pelo berro adjetival de intensidade."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Na teoria da argumentação de Oswald Ducrot, a negação polêmica cumpre um papel modalizador decisivo. Essa negação caracteriza-se por:",
        "alternativas": {
            "a": "opor-se a uma afirmação prévia de base presente no ambiente discursivo, refutando a voz de outro enunciador que sustentava o contrário.",
            "b": "declarar que todas as leis da física foram suspensas por decreto presidencial em território soberano.",
            "c": "indicar que o texto não possui autor e que foi produzido por inteligência artificial desprovida de dados.",
            "d": "utilizar a palavra 'não' exatamente três vezes no mesmo período simples para assegurar ritmo compassado.",
            "e": "recusar a entrega da folha de respostas ao fiscal de sala antes do término oficial do tempo da prova."
        },
        "gabarito": "a",
        "resolucao": "Para Ducrot, a negação polêmica ('Este projeto não é um desperdício de verbas') evoca implicitamente a voz de quem afirmava o oposto ('diziam que era desperdício'), refutando essa perspectiva em um movimento polifônico vivo."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP07",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "No discurso político e corporativo de gestão de crises, a omissão deliberada do agente da passiva (como em 'Erros foram cometidos na condução da obra') produz o seguinte efeito discursivo:",
        "alternativas": {
            "a": "reconhece a existência do problema de modo impessoal, evitando responsabilizar diretamente os gestores ou culpados reais pelo ocorrido.",
            "b": "atesta que a obra foi realizada com perfeição absoluta e que nenhum desvio financeiro foi detectado na auditoria.",
            "c": "transfere a culpa jurídica dos desvios diretamente para a população leiga que não participou do planejamento.",
            "d": "constitui erro de concordância sintática que inviabiliza a publicação da nota oficial nos jornais matutinos.",
            "e": "garante que os responsáveis pelo problema sejam punidos sumariamente sem direito a contraditório judicial."
        },
        "gabarito": "a",
        "resolucao": "A famosa fórmula da passivação sem agente ('Mistakes were made' / 'Erros foram cometidos') é uma manobra retórica clássica de desresponsabilização: assume-se abstratamente o fato danoso, mas apaga-se a identidade de quem errou."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em textos legais e normativos (como na Constituição ou no Código Civil), a modalização deôntica é frequentemente materializada pelo presente do indicativo com valor imperativo. Assinale a frase que exemplifica essa força normativa.",
        "alternativas": {
            "a": "'Todos são iguais perante a lei, sem distinção de qualquer natureza, garantindo-se aos brasileiros a inviolabilidade da vida.'",
            "b": "'Seria muito interessante que todos os seres humanos fossem tratados com consideração e respeito pelos vizinhos.'",
            "c": "'Pode ser que algum dia a humanidade alcance um padrão de igualdade jurídica em todas as nações do planeta.'",
            "d": "'Talvez as leis ajudem a melhorar as relações humanas nas grandes metrópoles contemporâneas do país.'",
            "e": "'Gostaríamos de solicitar encarecidamente que os cidadãos evitassem cometer infrações de trânsito nas rodovias.'"
        },
        "gabarito": "a",
        "resolucao": "No texto constitucional ('Todos são iguais perante a lei'), o presente do indicativo ('são') não é uma descrição empírica (sabemos que há desigualdades reais), mas um imperativo normativo deôntico: impõe a regra jurídica soberana que deve imperar."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em manchetes de imprensa sensacionalista, a supressão de modalizadores de probabilidade de um estudo científico pode gerar grave distorção informativa. Essa distorção ocorre ao:",
        "alternativas": {
            "a": "transformar uma correlação preliminar e hipotética em uma certeza absoluta incontestável e alarmista para atrair cliques.",
            "b": "respeitar escrupulosamente os limites estatísticos e as margens de erro apresentadas pelos cientistas no relatório.",
            "c": "divulgar gratuitamente o artigo científico integral nos principais repositórios internacionais de pesquisa médica.",
            "d": "orientar o leitor a consultar médicos especialistas antes de tomar qualquer medicamento sem receita oficial.",
            "e": "comprovar que os laboratórios de pesquisa não possuem autorização sanitária para realizarem ensaios clínicos."
        },
        "gabarito": "a",
        "resolucao": "Se o estudo diz 'Substância X pode estar correlacionada a menor incidência de doença' e o jornal noticia 'Substância X cura a doença', a eliminação do modalizador de cautela ('pode') deturpa a verdade e espalha falsas esperanças perigosas."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A gramática descritiva diferencia adjetivos relacionais de adjetivos qualificadores. Assinale a alternativa que traz um adjetivo puramente relacional (não modalizador, classificatório objetivo).",
        "alternativas": {
            "a": "A comissão avaliou o orçamento federal aprovado pelo parlamento no último exercício fiscal.",
            "b": "A comissão avaliou o orçamento desastroso apresentado pela equipe econômica da prefeitura.",
            "c": "A comissão avaliou o orçamento maravilhoso que transformará as escolas da rede municipal.",
            "d": "A comissão avaliou o orçamento lamentável que cortou as verbas destinadas aos esportes juvenis.",
            "e": "A comissão avaliou o orçamento surpreendente que superou as metas de arrecadação do estado."
        },
        "gabarito": "a",
        "resolucao": "O adjetivo 'federal' é relacional: classifica objetivamente a esfera do orçamento ('da União'), não admitindo grau ('muito federal') nem expressando opinião. Os outros adjetivos ('desastroso', 'maravilhoso', 'lamentável') são qualificadores modalizadores."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP07",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em sua obra seminal 'Problemas de Linguística Geral', Émile Benveniste conceituou a 'enunciação histórica' como aquela na qual os fatos parecem contar-se a si mesmos. Essa modalidade narrativa caracteriza-se por:",
        "alternativas": {
            "a": "apagar deliberadamente os pronomes de primeira e segunda pessoa e os dêiticos do presente, centrando-se na terceira pessoa e no pretérito.",
            "b": "interromper o relato histórico a cada parágrafo para fazer confissões amorosas sobre a juventude do historiador.",
            "c": "utilizar linguagem exclusivamente coloquial recheada de gírias e expressões regionais de circulação espontânea.",
            "d": "inserir perguntas retóricas apelando para que os ouvintes decidam o destino das personagens reais do passado.",
            "e": "substituir todas as palavras por gravuras medievais e fotografias de monumentos históricos restaurados."
        },
        "gabarito": "a",
        "resolucao": "Na enunciação histórica de Benveniste, o historiador retira-se da cena discursiva: o texto constrói-se na terceira pessoa com verbos no aoristo/pretérito perfeito ('César atravessou o Rubicão'), criando a impressão de objetividade histórica pura."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Os verbos performativos realizam a própria ação no ato de serem pronunciados por uma autoridade no contexto apropriado. Assinale a frase que traz um verbo com força performativa deôntica.",
        "alternativas": {
            "a": "'Declaro aberta a trigésima conferência nacional sobre desenvolvimento sustentável e cidadania.'",
            "b": "'A conferência nacional sobre desenvolvimento sustentável reuniu quinhentos delegados de todo o país.'",
            "c": "'Muitas pessoas gostariam de participar dos debates sobre sustentabilidade promovidos pelas ONGs.'",
            "d": "'A conferência terminou ontem à tarde após a votação do relatório final elaborado pelas comissões.'",
            "e": "'Os delegados da conferência viajaram de volta para suas cidades nas primeiras horas da madrugada.'"
        },
        "gabarito": "a",
        "resolucao": "Ao proferir 'Declaro aberta...', a autoridade não está apenas descrevendo algo que já existia; o ato de falar instaura juridicamente a abertura do evento (teoria dos atos de fala de Austin/Searle)."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A comunicação diplomática e corporativa adota frequentemente eufemismos combinados a modalizadores atenuadores. Assinale a frase que traduz a expressão crua 'o funcionário foi demitido' para uma formulação corporativa polida.",
        "alternativas": {
            "a": "'O colaborador foi desligado do quadro de funcionários durante o processo de reestruturação organizacional.'",
            "b": "'O funcionário incompetente foi expulso da empresa por causar prejuízos intoleráveis aos acionistas.'",
            "c": "'Nós mandamos aquele homem embora e proibimos a sua entrada nas dependências da fábrica para sempre.'",
            "d": "'O trabalhador perdeu o emprego e agora terá de procurar sustento em outra cidade do interior do estado.'",
            "e": "'A diretoria demitiu o rapaz sumariamente no meio do expediente sem apresentar nenhuma explicação formal.'"
        },
        "gabarito": "a",
        "resolucao": "A expressão 'foi desligado do quadro durante o processo de reestruturação' atenua o impacto emocional da demissão, adotando a linguagem técnica, polida e impessoal típica da comunicação corporativa contemporânea."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Nas redes sociais digitais, a pontuação expressiva atua como modalizador de estado de ânimo e engajamento. Assinale a avaliação correta sobre o efeito do acúmulo de pontos de exclamação em postagens opinativas.",
        "alternativas": {
            "a": "Intensifica a carga emocional de indignação, urgência ou entusiasmo do autor, mas afasta o texto do rigor e da sobriedade argumentativa culta.",
            "b": "Confere valor puramente matemático à frase, indicando que os dados estatísticos foram multiplicados por dez.",
            "c": "Garante nota máxima imediata na Competência 1 do ENEM em virtude da demonstração de paixão cidadã.",
            "d": "Comprova que o autor utilizou recursos linguísticos exclusivos da língua inglesa contemporânea.",
            "e": "Transforma qualquer mensagem digital em uma oração coordenada sindética explicativa canônica."
        },
        "gabarito": "a",
        "resolucao": "O excesso de exclamações ('Isso é um absurdo!!!') é recurso expressivo típico da oralidade e das redes sociais (marca emotiva), incompatível com o distanciamento sereno e argumentativo exigido na redação formal."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em uma resenha de cinema, o autor escreve: 'A direção de arte é deslumbrante; no entanto, o roteiro é decepcionante, repleto de diálogos clichês e atuações canhestras.' A respeito da modalização nesse fragmento, é correto afirmar:",
        "alternativas": {
            "a": "O resenhador utiliza adjetivos modalizadores de polaridades avaliativas opostas (elogio estético versus censura dramática), articulados por um operador adversativo que orienta o desfecho crítico desfavorável ao filme.",
            "b": "O texto apresenta erro de coesão referencial que inviabiliza a compreensão do público leitor sobre a qualidade da obra.",
            "c": "A resenha classifica-se como artigo científico de ciências exatas por conter termos de catalogação industrial.",
            "d": "O uso de adjetivos é proibido nos gêneros jornalísticos de apreciação crítica de obras artísticas.",
            "e": "O autor demonstrou imparcialidade absoluta ao não emitir nenhum julgamento de valor sobre a produção cinematográfica."
        },
        "gabarito": "a",
        "resolucao": "O crítico equilibra o modalizador positivo ('deslumbrante') com os modalizadores depreciativos ('decepcionante', 'clichês', 'canhestras'), fazendo prevalecer após o 'no entanto' a avaliação crítica negativa do conjunto da obra."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Na redação do ENEM, a Competência 3 penaliza tanto a ausência de posicionamento autoral (mera cópia expositiva dos textos motivadores) quanto o excesso panfletário agressivo. O equilíbrio perfeito alcança-se quando o estudante:",
        "alternativas": {
            "a": "assume uma tese firme amparada em dados objetivos, modalizando o discurso com segurança analítica e vocabulário preciso sem descambar para desabafos pessoais.",
            "b": "escreve uma poesia lírica rimada que agrade emocionalmente à banca avaliadora sem discutir o tema proposto.",
            "c": "declara que não possui opinião sobre o assunto e que todas as visões de mundo são igualmente perfeitas e indiscutíveis.",
            "d": "insulta as autoridades públicas com palavras depreciativas para comprovar seu espírito crítico e rebelde.",
            "e": "reproduz as trinta linhas da prova em língua estrangeira para demonstrar domínio multilíngue avançado."
        },
        "gabarito": "a",
        "resolucao": "A autoria madura na redação do ENEM reside no equilíbrio de ouro: posicionar-se com clareza e combatividade analítica através de argumentos sólidos, sem cair na vulgaridade de ofensas ou no vício do 'eu acho'."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "No chamado 'jornalismo gonzo' (inaugurado por Hunter S. Thompson) e nas crônicas intimistas, a transgressão deliberada do princípio da impessoalidade tem como objetivo:",
        "alternativas": {
            "a": "colocar a própria experiência subjetiva e as emoções viscerais do repórter no centro da narrativa como testemunho autêntico e participante da realidade.",
            "b": "falsificar relatórios policiais com o propósito deliberado de ser condenado por difamação nos tribunais.",
            "c": "atender às diretrizes de neutralidade da Organização das Nações Unidas para a cobertura de guerras civis.",
            "d": "eliminar a literatura da imprensa escrita e substituí-la por boletins meteorológicos automáticos.",
            "e": "provar que a língua portuguesa é incapaz de expressar sentimentos humanos sem o auxílio de outras línguas."
        },
        "gabarito": "a",
        "resolucao": "Em certos gêneros literário-jornalísticos autorais, a primeira pessoa radical é uma escolha estética e política: o repórter recusa a falsa neutralidade asséptica e assume-se como sujeito visceralmente afetado pelo que investiga."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - RESOLUÇÃO DETALHADA COM ETAPA 1 E ETAPA 2
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Ao analisar um relatório corporativo sobre um desastre socioambiental envolvendo o colapso de uma estrutura de contenção de rejeitos, o analista do discurso depara-se com o seguinte trecho: 'Constatou-se, nas primeiras horas da manhã, uma instabilidade imprevista no maciço, tendo ocorrido o desprendimento de material terroso em direção ao vale.' Sob a ótica da manipulação da transitividade e da impessoalização sintática, é correto afirmar:",
        "alternativas": {
            "a": "O texto recorre à passivação com 'se' e a construções com verbos inacusativos ('tendo ocorrido o desprendimento') para apagar os agentes corporativos responsáveis pela negligência na manutenção da barragem, conferindo ao desastre ares de fenômeno natural involuntário.",
            "b": "O fragmento atende plenamente ao dever ético de transparência informativa ao apontar nominalmente todos os diretores culpados pela tragédia.",
            "c": "A expressão 'instabilidade imprevista' constitui um modalizador deôntico que obriga a empresa a indenizar imediatamente todas as vítimas.",
            "d": "A frase é agramatical em razão do emprego de oração reduzida de gerúndio em contexto técnico pericial.",
            "e": "O texto apresenta um projeto puramente lírico destinado a emocionar a comunidade de moradores afetada pelo lamaçal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a arquitetura sintática do apagamento: o uso da voz passiva pronominal ('Constatou-se') e do particípio/gerúndio inacusativo ('tendo ocorrido o desprendimento') apresenta o evento como um processo sem sujeito humano culpável.\n- **Etapa 2:** Desvelar a intenção discursiva e política: a linguagem corporativa mascara a negligência na segurança da barragem, transformando a omissão criminosa de pessoas concretas em um evento impessoal e inevitável ('instabilidade imprevista'), blindando preventivamente os executivos da empresa."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em um periódico biomédico de prestígio internacional, os autores concluem um ensaio clínico sobre uma nova molécula oncológica com a seguinte sentença: 'Os dados preliminares in vitro parecem sugerir uma correlação estatisticamente significativa entre a aplicação da substância e a inibição da proliferação celular, demandando ensaios clínicos mais amplos para confirmação terapêutica definitiva.' A densidade de modalizadores de cautela (hedges) justifica-se porque:",
        "alternativas": {
            "a": "na ciência rigorosa, o respeito aos limites metodológicos da amostra e a recusa da extrapolação prematura são imperativos éticos que protegem a integridade do conhecimento e a segurança dos pacientes.",
            "b": "os pesquisadores não confiam nos próprios resultados laboratoriais e tentam eximir-se de qualquer cobrança futura.",
            "c": "a revista científica exige que todos os artigos acadêmicos concluam pela ineficácia dos medicamentos estudados.",
            "d": "o emprego do verbo parecer é reservado na norma culta exclusivamente aos gêneros líricos e teatrais de comédia.",
            "e": "o vocabulário técnico utilizado demonstra o desconhecimento dos autores acerca das regras básicas da sintaxe de subordinação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a cadeia de modalizadores epistêmicos de prudência: 'dados preliminares in vitro', 'parecem sugerir', 'correlação provável' e 'demandando ensaios para confirmação definitiva'.\n- **Etapa 2:** Compreender a ética da epistemologia científica: o cientista autêntico não faz promessas sensacionalistas de cura antes de todas as fases de testes em humanos. A modulação prudente preserva a honestidade acadêmica e impede a proliferação de tratamentos ilusórios sem lastro seguro."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP07",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A teoria da enunciação formulada por Émile Benveniste estabelece que a subjetividade é uma propriedade constitutiva da linguagem, pois 'é na linguagem e pela linguagem que o homem se constitui como sujeito'. À luz desse princípio, a chamada 'objetividade e neutralidade absoluta' dos discursos científicos e jornalísticos formais deve ser entendida como:",
        "alternativas": {
            "a": "um efeito de sentido e um projeto retórico construído mediante apagamento intencional das marcas de primeira pessoa, e não como uma ausência existencial real do sujeito enunciador.",
            "b": "uma realidade biológica tangível em que os textos são emitidos diretamente pelo cérebro sem a mediação de palavras ou gramática.",
            "c": "uma falha metodológica que deveria ser punida com a suspensão de todas as publicações acadêmicas da universidade.",
            "d": "uma prova definitiva de que a língua portuguesa é superior a todas as outras línguas faladas no continente europeu.",
            "e": "um recurso exclusivo da poesia barroca para enganar o leitor com paradoxos e antíteses insolúveis."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a tese benvenistiana fundante: todo enunciado brota de um ato de enunciação protagonizado por um 'eu' que se dirige a um 'tu' em um determinado 'aqui' e 'agora'. A presença do sujeito é inerradicável da linguagem humana.\n- **Etapa 2:** Analisar a ilusão de neutralidade: a impessoalidade não é a inexistência do sujeito, mas uma máscara linguística e discursiva meticulosamente planejada (efeito de sentido de objetividade) para fazer a mensagem parecer uma verdade autônoma e incontestável da própria natureza."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Examine a seguinte passagem de um editorial: 'Seria ilusório esperar que medidas meramente paliativas pudessem estancar a escalada inflacionária; torna-se inadiável a adoção de um rígido ajuste fiscal.' A respeito da articulação dos modalizadores nesse período, assinale a opção correta.",
        "alternativas": {
            "a": "O editorial articula um modalizador epistêmico de negação enfática ('Seria ilusório') a um modalizador deôntico de obrigação inegociável ('torna-se inadiável'), conduzindo o leitor a aceitar a tese econômica do jornal como a única saída racional viável.",
            "b": "O autor cometeu um erro de concordância nominal ao empregar a palavra 'inadiável' associada a um substantivo feminino.",
            "c": "O trecho configura uma oração sem sujeito na qual o verbo ser atua como transitivo direto acompanhado de complemento preposicionado.",
            "d": "A frase apresenta caráter meramente descritivo e recusa qualquer manifestação de posicionamento ideológico por parte do jornal.",
            "e": "O conectivo de transição foi omitido propositalmente para permitir que o leitor adote a tese contrária à austeridade fiscal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a primeira parte do enunciado: 'Seria ilusório esperar...' atua como modalizador de desqualificação e descarte peremptório da alternativa concorrente (medidas paliativas), tratando-a como ingênua ou enganosa.\n- **Etapa 2:** Analisar a segunda parte: 'torna-se inadiável a adoção...' emprega modalizador deôntico categórico que fecha qualquer margem para dúvida ou adiamento, legitimando o ajuste fiscal como imposição absoluta e urgente da realidade."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Na redação do ENEM, a elaboração da proposta de intervenção (Competência 5) depende estreitamente do domínio da modalização deôntica. A formulação de excelência na conclusão distingue-se quando o candidato:",
        "alternativas": {
            "a": "utiliza locuções deônticas precisas e operatórias ('cabe ao ministério', 'urge que as secretarias implementem'), articulando ações exequíveis sem cair em apelos piedosos ou desabafos vagos de senso comum.",
            "b": "emprega o verbo poder no futuro do pretérito de forma vaga ('quem sabe alguém poderia fazer alguma coisa se quisesse').",
            "c": "conclui a redação com uma lista telefônica de órgãos estatais sem explicar nenhuma ação ou meio prático de execução.",
            "d": "prescreve medidas de censura prévia contra os meios de comunicação em desacordo com as diretrizes constitucionais.",
            "e": "declara que os problemas sociais do Brasil são insolúveis e que a intervenção humana é completamente inútil."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a exigência pragmática da Competência 5: a intervenção exige clareza prescritiva de comando público (ação executável, agente competente, meio/modo viável e detalhamento).\n- **Etapa 2:** Analisar o papel da modalização deôntica correta: expressões como 'É imperioso que o Ministério X...', 'Cabe à sociedade...', 'Urge implementar...' conferem força institucional, seriedade executiva e vigor propositivo à solução desenhada, alcançando a nota máxima."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em um debate parlamentar sobre a reforma da previdência, o orador declara: 'Não se trata de retirar direitos consagrados dos trabalhadores mais humildes, como bradam os oposicionistas demagógicos, mas de garantir a sustentabilidade atuarial do sistema para os nossos filhos.' Do ponto de vista da teoria polifônica de Oswald Ducrot, a estrutura 'Não se trata de X, mas de Y' cumpre a função de:",
        "alternativas": {
            "a": "uma negação polêmica que deslegitima a interpretação do adversário (X) rotulando-a como demagogia, para sobrepor com autoridade soberana o enquadramento moral favorável à reforma (Y).",
            "b": "um silogismo dedutivo neutro no qual o orador renuncia a qualquer pretensão de convencer o plenário da câmara dos deputados.",
            "c": "uma falha grave de colocação pronominal que invalida a votação do projeto de lei perante o regimento interno.",
            "d": "um pedido formal de perdão aos trabalhadores humildes pelo cancelamento das aposentadorias rurais.",
            "e": "uma citação poética sem nenhuma relação com a matéria tributária em deliberação na sessão legislativa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o confronto de vozes (polifonia): o orador não fala sozinho; seu enunciado traz a voz dos opositores ('estão retirando direitos!') para de imediato carimbá-la como mentirosa e demagógica através do 'Não se trata de...'.\n- **Etapa 2:** Analisar a imposição do novo sentido: com o conector corretivo 'mas de...', ele substitui a imagem negativa do projeto por uma justificativa nobre e altruísta ('sustentabilidade para os nossos filhos'), modulando a adesão emocional e racional dos parlamentares."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP07",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Examine a seguinte cláusula de um contrato de termos de uso de uma grande corporação de inteligência artificial: 'A plataforma não se responsabiliza por eventuais imprecisões nas respostas geradas, cabendo ao usuário a verificação independente de todos os dados antes de qualquer tomada de decisão.' A respeito da articulação entre a negação e a modalização deôntica no texto, assinale a análise correta.",
        "alternativas": {
            "a": "A corporação mobiliza a impessoalização e a isenção deôntica ('não se responsabiliza') para transferir compulsoriamente todo o ônus e risco do erro técnico para o usuário consumidor ('cabendo ao usuário'), operando uma assimetria jurídica favorável à empresa.",
            "b": "O texto comprova que a inteligência artificial é infalível e que qualquer conferência humana constitui perda de tempo desnecessária.",
            "c": "A cláusula é nula de pleno direito por ter sido redigida em português formal sem a presença de termos técnicos em latim arcaico.",
            "d": "A frase apresenta caráter meramente informativo e não possui nenhuma validade jurídica nos tribunais de defesa do consumidor.",
            "e": "A empresa assume a responsabilidade civil objetiva e integral por todos os prejuízos patrimoniais sofridos pelo usuário."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o duplo movimento da modalização contratual: de um lado, a negação da obrigação da empresa ('não se responsabiliza'); de outro, a imposição deôntica da obrigação sobre o elo mais fraco ('cabendo ao usuário').\n- **Etapa 2:** Avaliar a função discursiva do blindamento: a formulação sintética e impessoal naturaliza a transferência de responsabilidade sobre possíveis 'alucinações' ou danos decorrentes de respostas falhas geradas pelo sistema, salvaguardando a corporação contra litígios."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em uma reportagem de perfil político sobre uma figura controversa, o jornalista escreve: 'O líder partidário, conhecido por suas manobras 'patrióticas' de bastidor, declarou ter agido com 'espírito público'.' O uso das aspas nas palavras destacadas cumpre uma função modalizadora de:",
        "alternativas": {
            "a": "distanciamento irônico e ceticismo do enunciador, sinalizando ao leitor que os termos devem ser interpretados no sentido oposto ao seu valor literal consagrado.",
            "b": "respeito reverente e homenagem sincera à grandeza moral e ao desprendimento cívico da autoridade pública citada.",
            "c": "indicação de que as palavras pertencem a um dialeto indígena regional que não possui tradução para a língua portuguesa.",
            "d": "destaque visual recomendado pelas normas técnicas da ABNT para palavras com menos de dez caracteres alfanuméricos.",
            "e": "erro de digitação que deveria ser eliminado para não comprometer a neutralidade absoluta da publicação semanal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o papel das aspas de modalização da enunciação: quando as aspas isolam vocábulos soltos sem indicar citação direta completa, atuam como recurso de recusa da autoria ('essas palavras são dele, não minhas').\n- **Etapa 2:** Interpretar a carga semiótica: ao colocar entre aspas 'patrióticas' e 'espírito público' em um contexto de manobras escusas de bastidor, o jornalista desmascara a hipocrisia do discurso do político, operando uma ironia sutil e devastadora."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "No gênero laudo pericial de engenharia forense, a distinção entre a categoria modal da 'certeza empírica' e da 'probabilidade inferencial' é crucial para a validade do documento em juízo. Assinale a frase que respeita rigorosamente essa separação epistêmica.",
        "alternativas": {
            "a": "'Os ensaios de compressão comprovaram que o concreto apresentava resistência inferior à norma (fato certo); logo, é plausível inferir que essa fragilidade contribuiu para a ruína do pilar (hipótese técnica provável).'",
            "b": "'Acho que o pilar caiu porque o pedreiro com certeza misturou muita água na areia da construção daquele prédio.'",
            "c": "'É óbvio e indiscutível que todos os engenheiros envolvidos naquela obra devem ser presos imediatamente sem julgamento.'",
            "d": "'Não temos certeza de nada do que aconteceu, mas certamente a culpa de tudo recai sobre a diretoria da prefeitura municipal.'",
            "e": "'O concreto parecia bom quando olhamos de longe, portanto os cálculos dos técnicos estão completamente certos sem dúvida.'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a formulação rigorosa da opção 'a': a primeira parte traz constatação factual empírica irrefutável ('ensaios comprovaram resistência inferior à norma' - certeza epistêmica baseada em testes laboratoriais padronizados).\n- **Etapa 2:** Identificar a modulação cautelosa da causa: a segunda parte utiliza o modalizador epistêmico prudente ('é plausível inferir que contribuiu'), evitando afirmar peremptoriamente que foi a causa exclusiva e isolada antes de concluídas todas as perícias complementares."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em ensaios de sociologia e crítica da cultura, pensadores como Darcy Ribeiro e Sérgio Buarque de Holanda alternam o uso da terceira pessoa distante com a primeira pessoa do plural ('somos nós, brasileiros'). Essa alternância deliberada entre distanciamento e engajamento visa a:",
        "alternativas": {
            "a": "combinar o rigor investigativo do método analítico científico com a paixão e a dor ética do intelectual que se reconhece como parte viva do povo que estuda e deseja emancipar.",
            "b": "burlar as normas da Academia Brasileira de Letras para introduzir gírias e regionalismos proibidos pela gramática.",
            "c": "confundir o leitor internacional para que os dados sobre desigualdade não sejam compreendidos por estrangeiros.",
            "d": "provar que a sociologia é um gênero poético ficcional desprovido de qualquer relação com a verdade histórica e política.",
            "e": "demonstrar que o autor não possui formação metodológica sólida e que escreve apenas por impulso emocional momentâneo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o movimento pendular da enunciação ensaística: na análise documental e econômica, o texto apoia-se na terceira pessoa impessoal e no rigor conceitual objetivo.\n- **Etapa 2:** Interpretar a irrupção da primeira pessoa do plural: nos momentos de síntese histórica existencial, o autor assume o 'nós brasileiros', fundindo erudição com compromisso moral e afetivo com os destinos da civilização brasileira (como nos clássicos 'O Povo Brasileiro' e 'Raízes do Brasil')."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em uma reportagem sobre os bastidores de um golpe militar histórico, o jornalista redige: 'Horas antes do anúncio oficial, os generais já haviam traçado o plano que mudaria os rumos do país pelas próximas duas décadas.' No tocante à correlação temporal e modalização, o emprego do futuro do pretérito ('mudaria') produz o efeito de:",
        "alternativas": {
            "a": "onisciente perspectiva retrospectiva (prolepse temporal em relação ao passado narrado), sinalizando ao leitor moderno o impacto decisivo que aquele evento secreto exerceria sobre a história futura.",
            "b": "dúvida cética do repórter, indicando que os acontecimentos relatados podem não ter passado de mera ficção conspiratória.",
            "c": "ordem coercitiva dirigida aos generais do passado para que reconsiderem a execução do plano golpista.",
            "d": "inadequação de tempo verbal que deveria ser corrigida para o presente do indicativo com o fim de unificar o período.",
            "e": "desvinculação completa do texto com o gênero jornalístico, convertendo o artigo em um soneto lírico romântico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a temporalidade complexa da reportagem histórica: o narrador situa-se no presente, olha para o passado ('horas antes do anúncio') e projeta o que viria a acontecer após aquele instante pretérito.\n- **Etapa 2:** Compreender a função do futuro do pretérito relativo: 'mudaria os rumos' atua como futuro do passado (o que era futuro naquele momento pretérito), conferindo dramaticidade, relevo histórico e magnitude épica ao relato dos acontecimentos."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Ao corrigir uma redação sobre o tema 'Combate à intolerância religiosa no Brasil', o examinador deparou-se com a seguinte oração na introdução: 'É uma vergonha abominável que ainda existam fanáticos medievais intolerantes na nossa sociedade moderna.' Quanto à adequação da modalização desse enunciado, assinale a avaliação pedagógica correta.",
        "alternativas": {
            "a": "O período incorre em excesso de modalização valorativa depreciativa e jargão passional ('vergonha abominável', 'fanáticos medievais'), empobrecendo a densidade argumentativa e distanciando o texto da sobriedade analítica exigida na Competência 3.",
            "b": "A frase atinge a excelência argumentativa do ENEM ao expressar com coragem e insultos pessoais a fúria do candidato contra o problema.",
            "c": "O trecho atende perfeitamente ao gênero dissertativo por eliminar qualquer referência à legislação de liberdade de culto.",
            "d": "A frase é perfeita porque a palavra 'abominável' garante nota máxima imediata em vocabulário erudito na Competência 1.",
            "e": "O candidato demonstrou domínio impecável da impessoalização ao utilizar a expressão 'na nossa sociedade moderna'."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diagnosticar o tom do enunciado: expressões como 'vergonha abominável' e 'fanáticos medievais' são rótulos emotivos e agressivos (desabafo moralista em vez de diagnóstico analítico).\n- **Etapa 2:** Propor a modulação autoral adequada: para a nota máxima no ENEM, o estudante deve substituir o desabafo pela análise substantiva: em vez de vociferar adjetivos, apontar as raízes históricas do preconceito religioso, a omissão da fiscalização e o desrespeito ao art. 5º da Constituição de 1988."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em 'Memórias Póstumas de Brás Cubas', o defunto autor escreve ao leitor: 'Tu tens pressa de envelhecer, e o livro anda devagar; tu amas a narração direta e nutrida [...] e o meu estilo é como os ébrios, guina à direita e à esquerda'. A respeito da enunciação e da quebra da impessoalidade nessa passagem, assinale a interpretação correta.",
        "alternativas": {
            "a": "Machado de Assis desmantela a ilusão da narrativa realista tradicional ao interpelar diretamente o leitor fictício ('tu'), transformando a própria arte de narrar e suas escolhas estilísticas em objeto permanente de reflexão crítica metanarrativa.",
            "b": "O autor cometeu um erro de coerência textual ao admitir que escrevia sob efeito de bebidas alcoólicas na redação dos capítulos.",
            "c": "A interpelação direta ao leitor é uma regra obrigatória que todos os romancistas do século dezenove eram obrigados a seguir por lei.",
            "d": "O estilo machadiano caracteriza-se como impessoal puro, no qual não há nenhuma marca de diálogo com o público receptor.",
            "e": "O trecho configura um manifesto político partidário voltado a exigir a reforma do código penal do Império do Brasil."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a ruptura com o Realismo ortodoxo: o Realismo europeu (Flaubert, Eça) pregava a impessoalidade estrita, onde o autor deve ser como Deus no universo, presente em toda parte mas visível em nenhuma.\n- **Etapa 2:** Compreender a genialidade metanarrativa de Machado: Brás Cubas faz o oposto: conversa descaradamente com o leitor, discute o ritmo do livro, ironiza as expectativas de enredo ligeiro e desmascara o artifício ficcional com modernidade desconcertante."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "O emprego inadvertido de quantificadores universais ('todos os políticos são corruptos', 'nenhum jovem se interessa por livros', 'as redes sociais só trazem tragédias') atua na argumentação como uma armadilha perigosa porque:",
        "alternativas": {
            "a": "generalizações absolutas são facilmente refutadas pela apresentação de um único contraexemplo concreto, desmoronando a credibilidade de todo o projeto de texto do autor.",
            "b": "os quantificadores universais são palavras de uso proibido pelo dicionário oficial da Academia Brasileira de Letras.",
            "c": "a gramática normativa prescreve que palavras que indiquem totalidade só podem figurar em parágrafos de conclusão.",
            "d": "o uso dessas palavras obriga a banca examinadora a zerar a redação com base em infração aos direitos humanos universais.",
            "e": "essas palavras transformam o texto em um tratado de geometria euclidiana incompatível com o ensino de linguagens."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a fragilidade lógica dos universais absolutos: afirmar 'todos X são Y' basta que exista um único caso no universo em que X não seja Y para que a afirmação seja fulminada como falsa.\n- **Etapa 2:** Valorizar a modalização de cautela: em redações do ENEM e vestibulares, o redator maduro utiliza modalizadores de reserva ('grande parcela de', 'frequentemente', 'muitos setores'), preservando a verossimilhança e a força de sua tese contra refutações fáceis."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Na comunicação governamental e política, a prática conhecida pelo termo em inglês 'spin' (modulação retórica de danos) recorre frequentemente a eufemismos técnicos. Assinale a frase em que o anúncio de um corte severo em investimentos sociais é camuflado por modalização eufemística.",
        "alternativas": {
            "a": "'O ministério implementará um plano de otimização e readequação de despesas prioritárias para assegurar o equilíbrio fiscal.'",
            "b": "'O governo decidiu cortar pela metade todos os investimentos em hospitais públicos e creches da periferia.'",
            "c": "'As verbas da educação foram canceladas em virtude do desperdício crônico praticado pelos diretores escolares.'",
            "d": "'Nós não temos mais nenhum recurso no caixa do tesouro nacional para pagar as contas das universidades federais.'",
            "e": "'A população sofrerá com o desabastecimento de remédios básicos nos postos de saúde a partir do próximo mês.'"
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o processo de assepsia vocabular no trecho 'a': substitui-se o termo temido ('corte drástico de verbas sociais') por vocábulos com aura técnica e positiva: 'otimização', 'readequação' e 'equilíbrio fiscal'.\n- **Etapa 2:** Desvelar a intenção comunicativa: o 'spin' amortece a reação popular negativa, apresentando uma medida dura e impopular como um procedimento administrativo prudente e benéfico de modernização orçamentária."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Em uma nota oficial emitida pelo Ministério das Relações Exteriores (Itamaraty) sobre um bombardeio ocorrido em fronteira estrangeira, os diplomatas redigem: 'O governo brasileiro manifesta grave preocupação com a escalada militar na região e exorta as partes envolvidas a cessarem as hostilidades, reiterando a necessidade de respeito incondicional ao direito humanitário.' A escolha desses modalizadores reflete:",
        "alternativas": {
            "a": "o padrão milimétrico da linguagem diplomática, que expressa desaprovação formal firme e imperativo de paz ('grave preocupação', 'exorta', 'reiterando a necessidade') sem queimar pontes de mediação ou declarar beligerância.",
            "b": "a total covardia da diplomacia nacional que deveria ter declarado guerra imediata a todos os países do continente vizinho.",
            "c": "um equívoco de redação decorrente da falta de consulta aos dicionários de língua espanhola contemporânea.",
            "d": "a transformação do ministério em um órgão puramente judiciário com poderes de condenação penal internacional sumária.",
            "e": "a ausência de qualquer projeto discursivo, configurando um texto caótico gerado por inteligência artificial desprovida de dados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a gradação dos termos diplomáticos: 'grave preocupação' é uma das fórmulas de censura mais fortes da diplomacia soberana; o verbo 'exorta' atua como modalizador deôntico veemente de apelo à razão pacífica.\n- **Etapa 2:** Reconhecer a função de preservação da paz: a nota preserva o papel histórico do Brasil como mediador pacífico e defensor do direito internacional, combinando autoridade ética e compostura diplomática sem insultos infantis."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP07",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Ao comparar um artigo científico original publicado na revista 'Nature' com uma matéria de divulgação científica sobre a mesma descoberta publicada em uma revista semanal de grande circulação, constata-se a seguinte diferença na modalização e impessoalidade:",
        "alternativas": {
            "a": "O artigo científico original adota impessoalidade severa e abundância de hedges atenuadores de cautela; a matéria de divulgação personifica os cientistas, traz metáforas sensoriais e utiliza modalizadores apreciativos para encantar o leitor comum.",
            "b": "Ambos os textos são rigorosamente idênticos em todas as suas escolhas morfológicas, sintáticas e lexicais.",
            "c": "A matéria de divulgação científica proíbe qualquer tipo de ilustração ou metáfora visual para garantir pureza matemática.",
            "d": "O artigo original na revista Nature é redigido em primeira pessoa do singular de forma coloquial e despojada.",
            "e": "A matéria semanal substitui todos os dados científicos por relatos sobrenaturais sem nenhuma base empírica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender os públicos e esferas de circulação: o artigo acadêmico fala para a comunidade de pares que exige evidências, réplicas e rigor de cautela (impessoalidade e hedges).\n- **Etapa 2:** Analisar a transposição para o grande público: a revista semanal humaniza a pesquisa: conta a jornada do cientista ('a bióloga trabalhou dia e noite'), usa adjetivos vibrantes ('descoberta espetacular') e analogias didáticas para seduzir o leitor não especialista."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "No desenvolvimento de assistentes de inteligência artificial generativa, os engenheiros de alinhamento programam o sistema para responder com expressões de polidez impessoal e neutralidade calculada (como 'Com base nas informações disponíveis, pode-se constatar...'). Sob a ótica da teoria da enunciação, essa formatação produz:",
        "alternativas": {
            "a": "uma 'máscara de objetividade simulada' que constrói um ethos corporativo de autoridade segura e polida, disfarçando o caráter puramente probabilístico e estatístico do mecanismo computacional de base.",
            "b": "a prova definitiva de que o computador desenvolveu sentimentos reais de amor e carinho filial pela humanidade inteira.",
            "c": "uma quebra gravíssima das leis de informática que proíbem os programas de computador de utilizarem a língua portuguesa.",
            "d": "a abolição de todas as regras de colocação pronominal e concordância verbal em territórios de língua neolatina.",
            "e": "a conversão da inteligência artificial em um magistrado togado com plenos poderes para revogar a Carta Magna."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o design discursivo da IA: a máquina não possui sentimentos, moral ou empatia autêntica; suas respostas polidas ('compreendo sua pergunta', 'é recomendável cautela') são diretrizes de moderação inseridas por treino de alinhamento com feedback humano (RLHF).\n- **Etapa 2:** Interpretar o efeito de autoridade: esse tom sereno e corporativo forja uma imagem de imparcialidade e confiabilidade (ethos artificial) que leva o usuário leigo a conferir autoridade científica instantânea à máquina, exigindo letramento crítico redobrado."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "Na fundamentação de uma sentença judicial condenatória, o juiz declara: 'O réu agiu com dolo direto, restando inequivocamente comprovada a materialidade delitiva por laudos periciais irrefutáveis; impõe-se, pois, a fixação da pena no patamar legal cabível.' A respeito dos modalizadores nesse pronunciamento do magistrado, é correto afirmar:",
        "alternativas": {
            "a": "O magistrado fundamenta sua decisão na passagem límpida da certeza epistêmica comprovada pelas perícias ('inequivocamente comprovada') para a necessidade deôntica indeclinável da punição legal ('impõe-se, pois'), cumprindo o dever constitucional de justificação racional das sentenças.",
            "b": "O juiz cometeu uma ilegalidade ao utilizar advérbios terminados em '-mente' na fundamentação de decisões criminais.",
            "c": "A sentença judicial é nula por ter sido proferida sem a presença de adjetivos afetivos que perdoassem as faltas do réu.",
            "d": "A frase é um fragmento lírico de poesia concreta desprovido de qualquer aplicabilidade no processo penal brasileiro.",
            "e": "O magistrado declarou-se suspeito ao afirmar que a pena deve ser fixada de acordo com as leis do código em vigor."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a certeza epistêmica: 'inequivocamente comprovada' e 'laudos irrefutáveis' ancoram a culpa no terreno da verdade empírica e técnica pericial inabalável (afastando a dúvida razoável).\n- **Etapa 2:** Analisar a decorrência deôntica: o conectivo conclusivo 'pois' e a locução deôntica 'impõe-se' demonstram que a aplicação da pena não é vingança pessoal do juiz, mas a resposta compulsória e necessária do Estado de Direito em cumprimento à lei."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "modalizadores-epistemica-deontica-impessoalizacao",
        "enunciado": "A apropriação consciente dos mecanismos de modalização enunciativa e de impessoalização sintática capacita o estudante a desvelar as entrelinhas e as intenções veladas dos discursos sociais. Essa competência cidadã e crítica assegura que o indivíduo:",
        "alternativas": {
            "a": "não seja manipulado por falsas promessas, discursos de ódio camuflados de neutralidade ou eufemismos corporativos, desenvolvendo autonomia intelectual e autoria reflexiva no mundo.",
            "b": "aprenda a mentir em juízo para enriquecer ilicitamente no mercado financeiro especulativo contemporâneo.",
            "c": "recuse qualquer contato com a modalidade escrita formal para viver isolado de todas as instituições públicas do país.",
            "d": "abandone a leitura de jornais e livros de ciências em favor de crendices mágicas e teorias conspiratórias anônimas.",
            "e": "utilize a linguagem exclusivamente para insultar seus familiares e colegas de classe nas redes sociais digitais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o poder da linguagem na sociedade: as palavras nunca são neutras; os modalizadores moldam a percepção, constroem consensos e apagam responsabilidades nas esferas do poder.\n- **Etapa 2:** Afirmar a emancipação pelo letramento crítico (BNCC): ao dominar a sintaxe da enunciação, o jovem do Ensino Médio enxerga por trás da cortina de fumaça das palavras, tornando-se cidadão lúcido, ético, autônomo e verdadeiramente livre."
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
    print(f"Distribuição de Gabarito Cap 24: {contagem}")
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
    linhas.append('objeto_de_conhecimento: "Modalização Enunciativa e Recursos de Impessoalização: Modos de Dizer, Posicionamento e Rigor Formal"')
    linhas.append('ebook_fonte: "em-lp-c24-obj1-modalizadores-epistemica-deontica-impessoalizacao.md"')
    linhas.append('habilidades: "EM13LP05, EM13LP07"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Modalização Enunciativa e Recursos de Impessoalização\n")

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
    linhas.append("- BENVENISTE, Émile. *Problemas de Linguística Geral I*. Tradução de Maria da Glória Novak e Luiza Neri. 5. ed. Campinas: Pontes Editores, 2005.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- CORACINI, Maria José. *Um Fazer Persuasivo: O Discurso da Ciência*. São Paulo: Pontes Editores, 2007.")
    linhas.append("- KOCH, Ingedore Grunfeld Villaça. *Desvendando os Segredos do Texto*. 8. ed. São Paulo: Cortez, 2011.")
    linhas.append("- MAINGUENEAU, Dominique. *Análise de Textos de Comunicação*. 6. ed. São Paulo: Cortez, 2013.")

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
        r'\bfulcral\b', r'\bestribad\w*\b', r'\bamiúde\b', r'\bcondão\b', r'\bexordial\b',
        r'\bcediço\b', r'\baxiol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b', r'\bademais\b'
    ]

    for padrao in padroes_pedantes:
        ocorrencias = re.findall(padrao, conteudo, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada: padrão '{padrao}', ocorrências: {ocorrencias}")

    # 5. Validar Proibição de Cifrão R$
    if re.search(r'R\$\s*\d+', conteudo):
        raise ValueError("Violação de Moeda detectada: Proibido usar R$!")

    # 6. Salvar em Arquivo Temporário
    temp_file = "temp_draft_lp_em_c24.md"
    dest_file = "content/medio/volume-unico/lingua-portuguesa/cap-24-modalizacao-enunciativa-impessoalizacao/ebooks/em-lp-c24-obj1-modalizadores-epistemica-deontica-impessoalizacao-exercicios.md"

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

    print(f"🏆 SUCESSO: Capítulo 24 validado e salvo com sucesso em {dest_file}!")

if __name__ == "__main__":
    validar_e_gerar()

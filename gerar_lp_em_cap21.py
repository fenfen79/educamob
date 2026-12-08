# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 21: Tipologias Textuais e Gêneros Discursivos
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
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A linguística textual estabelece uma clara distinção teórica entre tipo textual e gênero discursivo. Assinale a alternativa que define com exatidão o conceito de tipologia textual.",
        "alternativas": {
            "a": "Estrutura linguística sequencial caracterizada por marcas gramaticais específicas, como narração, descrição e dissertação.",
            "b": "Forma concreta e historicamente situada de comunicação produzida para atender às demandas das esferas sociais.",
            "c": "Classificação exclusiva das obras literárias em prosa e verso desenvolvidas na tradição clássica ocidental.",
            "d": "Conjunto infinito de enunciados verbais que surgem espontaneamente no ambiente digital contemporâneo.",
            "e": "Padrão de diagramação gráfica e visual adotado pelos veículos de imprensa jornalística profissional."
        },
        "gabarito": "a",
        "resolucao": "Tipologia textual (ou tipo textual) refere-se à natureza sequencial e linguística do texto (arranjo sintático e relações gramaticais, como narrar, descrever, dissertar ou prescrever), formando um conjunto finito e universal de categorias teóricas."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A sequência narrativa organiza-se a partir de eventos sucessivos no tempo. Assinale a característica que define a estrutura canônica da tipologia narrativa.",
        "alternativas": {
            "a": "Apresentação de uma sucessão temporal de ações praticadas por personagens em um determinado espaço.",
            "b": "Enumeração simultânea de atributos e características visuais de um determinado objeto físico estático.",
            "c": "Defesa de um ponto de vista com o propósito de convencer o interlocutor por meio de argumentos lógicos.",
            "d": "Instrução prescritiva de procedimentos ordenados que o leitor deve seguir obrigatoriamente.",
            "e": "Exposição neutra de conceitos teóricos desprovida de qualquer referência a agentes ou locais."
        },
        "gabarito": "a",
        "resolucao": "A sequência narrativa fundamenta-se na progressão temporal e causal de acontecimentos: personagens praticam ações encadeadas no tempo e no espaço, partindo de uma situação inicial rumo a um clímax e desfecho."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na tipologia descritiva, o tempo encontra-se suspenso em uma perspectiva de simultaneidade. Assinale o recurso morfossintático predominante nos textos descritivos.",
        "alternativas": {
            "a": "Frequente emprego de adjetivos, locuções adjetivas e verbos de estado no presente ou pretérito imperfeito.",
            "b": "Predomínio de verbos de ação flexionados exclusivamente no pretérito perfeito do indicativo.",
            "c": "Uso obrigatório de conectivos lógicos conclusivos e orações subordinadas concessivas.",
            "d": "Emprego constante de verbos no imperativo afirmativo e formas nominais no infinitivo impessoal.",
            "e": "Ausência completa de qualificadores nominais para garantir a neutralidade conceitual do relato."
        },
        "gabarito": "a",
        "resolucao": "A descrição é estática e simultânea; seu objetivo é delinear seres, cenários ou objetos. Predominam adjetivos, qualificadores sensoriais e verbos de estado (ser, estar, parecer), frequentemente no pretérito imperfeito ou presente."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A dissertação desdobra-se em duas vertentes: expositiva e argumentativa. Assinale a finalidade prioritária do texto dissertativo-argumentativo.",
        "alternativas": {
            "a": "Defender uma tese central mediante apresentação de argumentos sólidos e articulados para persuadir o leitor.",
            "b": "Apresentar dados técnicos e fatos históricos de modo estritamente neutro sem emitir juízo de valor.",
            "c": "Relatar a vida pessoal de figuras públicas ilustres em ordem cronológica linear.",
            "d": "Orientar o comportamento prático do cidadão por meio de comandos regulamentares coercitivos.",
            "e": "Descrever com riqueza de detalhes sensoriais as paisagens naturais de um determinado ecossistema."
        },
        "gabarito": "a",
        "resolucao": "O texto dissertativo-argumentativo visa ao convencimento do interlocutor. O autor explicita uma tese (ponto de vista crítico) e a fundamenta com estratégias argumentativas (dados, repertório, analogias) para persuadir o leitor."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A tipologia injuntiva (ou instrucional) tem por finalidade orientar a conduta do interlocutor. Assinale o gênero discursivo em que essa sequência é predominante.",
        "alternativas": {
            "a": "Manual de instruções para montagem e instalação de equipamentos eletrônicos.",
            "b": "Artigo de opinião publicado em jornal de grande circulação nacional.",
            "c": "Crônica reflexiva sobre as lembranças da infância em uma cidade interiorana.",
            "d": "Reportagem investigativa sobre o consumo consciente de recursos energéticos.",
            "e": "Resenha crítica sobre uma peça teatral em cartaz no centro cultural."
        },
        "gabarito": "a",
        "resolucao": "Manuais de montagem, receitas e bulas orientam ações concretas do leitor passo a passo, utilizando verbos no imperativo ou infinitivo, caracterizando a tipologia injuntiva/instrucional."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Segundo Mikhail Bakhtin, os gêneros discursivos são definidos como tipos relativamente estáveis de enunciados. Essa estabilidade decorre de:",
        "alternativas": {
            "a": "sua produção e circulação no interior de esferas específicas da atividade e comunicação humana.",
            "b": "normas rígidas e imutáveis determinadas pela gramática normativa formal da língua portuguesa.",
            "c": "leis federais que regulam o registro formal de todos os documentos institucionais no país.",
            "d": "critérios matemáticos de extensão vocabular e métrica poética definidos pelas academias de letras.",
            "e": "fórmulas fixas que impedem qualquer transformação ao longo da evolução histórica da sociedade."
        },
        "gabarito": "a",
        "resolucao": "Para Bakhtin, cada esfera da atividade humana (cotidiana, acadêmica, jornalística, jurídica, artística) desenvolve seus próprios tipos relativamente estáveis de enunciados, que se adaptam e evoluem com a sociedade."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na esfera jornalístico-midiática, a notícia destaca-se pelo caráter informativo direto. Assinale a tipologia textual que predomina na estrutura da notícia.",
        "alternativas": {
            "a": "Sequência narrativa focada no relato objetivo de acontecimentos recentes de interesse público.",
            "b": "Sequência argumentativa voltada a convencer o leitor sobre a posição doutrinária do repórter.",
            "c": "Sequência lírica caracterizada pelo predomínio absoluto da função poética da linguagem.",
            "d": "Sequência prescritiva orientada a ordenar as obrigações imediatas da comunidade de leitores.",
            "e": "Sequência puramente dialogal em que não há intervenção de nenhum locutor externo."
        },
        "gabarito": "a",
        "resolucao": "A notícia é predominantemente narrativa: relata um fato novo, respondendo às questões clássicas do lead (o quê, quem, quando, onde, como e por quê), aliando objetividade e dinamismo temporal."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "O editorial jornalístico diferencia-se dos demais gêneros de imprensa por uma característica essencial de autoria e posicionamento. Assinale a opção correta.",
        "alternativas": {
            "a": "Expressa a opinião institucional do veículo de comunicação sobre um tema de grande relevância pública.",
            "b": "Apresenta a opinião estritamente pessoal e subjetiva de um articulista convidado com assinatura individual.",
            "c": "Transcreve literalmente os depoimentos das testemunhas envolvidas em um acidente de trânsito.",
            "d": "Limita-se a relatar fatos comprovados sem manifestar nenhum julgamento crítico ou juízo de valor.",
            "e": "Orienta o consumidor a comprar produtos anunciados nas páginas de classificados do jornal."
        },
        "gabarito": "a",
        "resolucao": "O editorial não é assinado por uma pessoa isolada; ele encarna o posicionamento ideológico e institucional do próprio jornal ou portal sobre fatos marcantes da atualidade."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na esfera acadêmica e escolar, o resumo é um gênero essencial. Assinale o objetivo primordial desse gênero discursivo.",
        "alternativas": {
            "a": "Sintetizar as ideias principais de um texto original com fidelidade, clareza e concisão, sem juízos críticos.",
            "b": "Criticar veementemente a metodologia do autor e propor teorias científicas alternativas.",
            "c": "Narrar a biografia completa do pesquisador desde a sua infância até a conclusão do doutorado.",
            "d": "Copiar integralmente parágrafos selecionados da obra sem identificar a autoria intelectual.",
            "e": "Redigir um poema lírico inspirado nas metáforas conceituais apresentadas pelo ensaio."
        },
        "gabarito": "a",
        "resolucao": "O resumo acadêmico tem caráter condensatório e objetivo: apresenta em extensão reduzida os pontos nodais do texto-fonte, preservando sua fidedignidade sem introduzir comentários pessoais do resumidor."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A publicidade institucional utiliza recursos verbais e visuais para promover causas sociais. Assinale a função discursiva predominante nesse gênero.",
        "alternativas": {
            "a": "Conscientizar o público e mobilizá-lo para a mudança de comportamentos e atitudes coletivas.",
            "b": "Estimular o consumo imediato de bens de luxo mediante ofertas com prazo promocional limitado.",
            "c": "Descrever com exatidão a fórmula química de medicamentos distribuídos na rede hospitalar.",
            "d": "Relatar anedotas cômicas sobre a vida privada dos gestores públicos municipais.",
            "e": "Normatizar penalidades pecuniárias para quem desrespeitar os regulamentos corporativos."
        },
        "gabarito": "a",
        "resolucao": "A propaganda institucional (campanhas de vacinação, economia de água, combate ao preconceito) não visa ao lucro financeiro, mas à transformação de atitudes e à promoção da cidadania."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "O gênero conto caracteriza-se por sua estrutura narrativa concentrada. Assinale a alternativa que indica uma de suas propriedades fundamentais.",
        "alternativas": {
            "a": "Unidade de ação, tempo e espaço reduzidos, com foco dramático convergente para um desfecho impactante.",
            "b": "Multiplicidade de núcleos dramáticos secundários que se desenvolvem paralelamente por décadas.",
            "c": "Obrigatoriedade de conter propostas de intervenção para os dilemas éticos abordados no enredo.",
            "d": "Ausência total de narrador, desenvolvendo-se exclusivamente por rubricas e falas de palco.",
            "e": "Linguagem puramente técnica e fria, incompatível com a exploração de metáforas ou sugestões."
        },
        "gabarito": "a",
        "resolucao": "O conto é uma narrativa breve centrada em um único conflito, com número reduzido de personagens e espaço/tempo concentrados, conduzindo a um clímax e desfecho expressivos."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na esfera jurídica e oficial, os textos de leis e decretos caracterizam-se por uma linguagem específica. Assinale a tipologia predominante nesses textos legais.",
        "alternativas": {
            "a": "Injunção prescritiva, com comandos normativos que impõem deveres, direitos e proibições à sociedade.",
            "b": "Narrativa lírica em primeira pessoa, retratando as angústias pessoais dos legisladores.",
            "c": "Descrição poética das belezas naturais do território sob jurisdição federal.",
            "d": "Dissertação acadêmica aberta a múltiplas interpretações subjetivas e metáforas livres.",
            "e": "Diálogo informal caracterizado por gírias e expressões regionais de circulação espontânea."
        },
        "gabarito": "a",
        "resolucao": "Textos legais e normas administrativas possuem natureza prescritiva (injunção coercitiva): estabelecem regras compulsórias, regulam comportamentos e determinam proibições ou sanções."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na construção da sequência narrativa, a oposição entre o pretérito perfeito e o pretérito imperfeito do indicativo cumpre um papel textual decisivo. Assinale a alternativa correta.",
        "alternativas": {
            "a": "O pretérito perfeito marca as ações pontuais do primeiro plano (enredo), e o imperfeito delineia o cenário de fundo descritivo.",
            "b": "O pretérito imperfeito indica ações que ocorreram no futuro do pretérito com valor de hipótese.",
            "c": "O pretérito perfeito é utilizado exclusivamente para expressar estados contínuos e atemporais.",
            "d": "Ambos os tempos verbais são sinônimos perfeitos e podem ser alternados sem qualquer efeito discursivo.",
            "e": "O pretérito imperfeito impede a ocorrência de qualquer personagem humano na narrativa."
        },
        "gabarito": "a",
        "resolucao": "Em narrativas, o pretérito perfeito expressa as ações pontuais e dinâmicas que fazem a história avançar (primeiro plano), enquanto o pretérito imperfeito indica ações habituais, estados e ambientações de fundo (cenário descritivo)."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Para estruturar a sequência descritiva em um texto, o autor apoia-se frequentemente em marcadores específicos. Assinale a opção que exemplifica esses marcadores.",
        "alternativas": {
            "a": "Marcadores de localização espacial, como 'ao fundo', 'à direita', 'ao lado' e 'em primeiro plano'.",
            "b": "Conectivos de oposição lógica, como 'contudo', 'todavia' e 'em contrapartida'.",
            "c": "Marcadores temporais de sucessão histórica, como 'em seguida', 'logo após' e 'anos mais tarde'.",
            "d": "Operadores discursivos de causa e efeito, como 'porque', 'visto que' e 'consequentemente'.",
            "e": "Verbos transitivos no modo imperativo dirigidos à segunda pessoa do singular."
        },
        "gabarito": "a",
        "resolucao": "A descrição organiza-se no espaço; portanto, apoia-se em operadores e adjuntos adverbiais de localização espacial ('à frente', 'ao lado', 'ao redor', 'no horizonte') para conduzir o olhar do leitor pela cena."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na tipologia dissertativa, a articulação coerente das ideias depende da presença de conectivos interparágrafos. Assinale a alternativa em que essa função é desempenhada.",
        "alternativas": {
            "a": "Conectores lógicos que introduzem relações de causa, conformidade, contraposição e conclusão entre argumentos.",
            "b": "Interjeições emotivas que revelam o espanto involuntário do autor durante o ato de escrita.",
            "c": "Fórmulas de cortesia diplomática que finalizam correspondências administrativas oficiais.",
            "d": "Numerais cardinais que quantificam a ordem dos ingredientes em receitas culinárias.",
            "e": "Pronomes de tratamento dirigidos a autoridades eclesiásticas ou acadêmicas."
        },
        "gabarito": "a",
        "resolucao": "Textos dissertativos necessitam de operadores argumentativos e conectivos lógicos (portanto, visto que, além disso, todavia) para encadear premissas, teses e conclusões de modo coeso."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A expansão das redes sociais e das mídias digitais impulsionou o surgimento de novos gêneros discursivos. Assinale o exemplo que melhor retrata essa nova realidade.",
        "alternativas": {
            "a": "O podcast informativo, que articula linguagem oral, efeitos sonoros e distribuição digital sob demanda.",
            "b": "O soneto camoniano decassílabo em esquema de rimas fixas de tradição renascentista.",
            "c": "O alvará régio emitido em pergaminho manuscrito pelas autoridades coloniais do século XVIII.",
            "d": "A epopeia em doze cantos celebrando façanhas guerreiras de heróis clássicos antigos.",
            "e": "A carta diplomática lacrada enviada por mensageiro a cavalo entre cortes europeias."
        },
        "gabarito": "a",
        "resolucao": "O podcast, memes, posts de redes e tutoriais em vídeo são exemplos autênticos de gêneros digitais contemporâneos, nascidos da convergência tecnológica e do consumo cultural sob demanda."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Os textos da vida real são marcados pela heterogeneidade tipológica. Isso significa que:",
        "alternativas": {
            "a": "um mesmo gênero discursivo pode abrigar diferentes sequências textuais (narrativas, descritivas e argumentativas).",
            "b": "cada texto é rigorosamente puro e não pode admitir mais de uma sequência linguística em seu interior.",
            "c": "os gêneros discursivos desaparecem quando entram em contato com formatos comunicativos digitais.",
            "d": "as tipologias textuais são exclusivas da língua falada, inexistindo na modalidade escrita formal.",
            "e": "a gramática proíbe a mistura de tempos verbais diferentes em um mesmo parágrafo."
        },
        "gabarito": "a",
        "resolucao": "Raramente um texto é tipologicamente puro. Uma reportagem (gênero), por exemplo, pode narrar um fato, descrever o local, expor dados estatísticos e trazer argumentos de especialistas."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Quando um texto apresenta múltiplas tipologias, a sua classificação macroestrutural é definida:",
        "alternativas": {
            "a": "pela sequência textual dominante que orienta a finalidade comunicativa global do enunciado.",
            "b": "pelo número exato de substantivos masculinos presentes no primeiro parágrafo da introdução.",
            "c": "pela tipologia da última frase do texto, independentemente de todo o desenvolvimento anterior.",
            "d": "pelo tipo de fonte tipográfica e tamanho da margem adotados pelo diagramador na impressão.",
            "e": "pela preferência pessoal do leitor no momento em que realiza a leitura silenciosa."
        },
        "gabarito": "a",
        "resolucao": "A macroestrutura do texto é determinada pela sequência tipológica dominante (ou envolvente): se a finalidade global é narrar uma história, mesmo que haja trechos descritivos, o texto é predominantemente narrativo."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Os interlocutores a quem o texto se destina influenciam diretamente a escolha do gênero e do registro. Assinale a opção que ilustra essa adaptação.",
        "alternativas": {
            "a": "Um cientista utiliza termos técnicos e fórmulas rigorosas em um artigo acadêmico e linguagem simples em um guia comunitário.",
            "b": "O redator deve manter rigorosamente o mesmo jargão técnico hermético para crianças e especialistas.",
            "c": "A escolha das palavras independe de quem lê ou ouve a mensagem em qualquer situação real.",
            "d": "Textos oficiais de utilidade pública devem priorizar construções ambíguas para agradar a todos.",
            "e": "A esfera social de circulação não interfere no nível de formalidade adotado pelos enunciadores."
        },
        "gabarito": "a",
        "resolucao": "A adequação comunicativa ao público-alvo (interlocutor) e à esfera de atividade orienta a escolha do gênero, do vocabulário e do registro de linguagem, garantindo a eficácia da comunicação."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Diferentemente das tipologias textuais (que formam um rol reduzido e finito), os gêneros discursivos são considerados:",
        "alternativas": {
            "a": "dinâmicos, inesgotáveis e historicamente variáveis, surgindo e transformando-se com a evolução social e tecnológica.",
            "b": "fixos e imutáveis, catalogados de forma definitiva desde a antiguidade clássica greco-romana.",
            "c": "restritos a exatamente cinco modelos previstos nos manuais de redação dos grandes jornais.",
            "d": "completamente desprovidos de regularidade formal, dependendo do improviso de cada falante.",
            "e": "inaplicáveis aos discursos orais e às manifestações artísticas populares da sociedade."
        },
        "gabarito": "a",
        "resolucao": "Os gêneros discursivos são infinitos e mutáveis: surgem, adaptam-se e desaparecem conforme mudam as práticas sociais, os suportes materiais e as necessidades comunicativas humanas ao longo da história."
    },

    # -------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------
    {
        "id": "q21",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na teoria de Mikhail Bakhtin, todo gênero discursivo é constituído por três dimensões indissociáveis. Assinale a tríade que compõe essa definição bakhtiniana.",
        "alternativas": {
            "a": "Conteúdo temático, estilo verbal e construção composicional.",
            "b": "Métrica poética, rima consoante e esquema estrófico fixo.",
            "c": "Sujeito, predicado verbal e adjuntos adverbiais de modo.",
            "d": "Introdução, desenvolvimento e proposta de intervenção social.",
            "e": "Próclise, mesóclise e ênclise em relação ao verbo auxiliar."
        },
        "gabarito": "a",
        "resolucao": "Segundo Bakhtin, o enunciado caracteriza-se por três elementos centrais: o conteúdo temático (o que é dito e sobre o que se fala), o estilo verbal (recursos linguísticos e seleções lexicais) e a construção composicional (arquitetura formal do gênero)."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Bakhtin distingue os gêneros discursivos em primários e secundários. Assinale a alternativa que exemplifica adequadamente um gênero discursivo secundário.",
        "alternativas": {
            "a": "O romance literário e a tese acadêmica de doutorado, produzidos em esferas letradas e institucionais complexas.",
            "b": "O bate-papo informal entre amigos durante o almoço em um restaurante da faculdade.",
            "c": "O bilhete apressado deixado na porta da geladeira avisando sobre o horário de retorno.",
            "d": "O diálogo espontâneo entre vizinhos na portaria de um condomínio residencial.",
            "e": "A mensagem curta de texto enviada por aplicativo parabenizando um colega pelo aniversário."
        },
        "gabarito": "a",
        "resolucao": "Gêneros primários são espontâneos, imediatos e cotidianos (diálogos diários, bilhetes). Gêneros secundários são complexos, letrados e institucionais (romances, teses, tratados jurídicos, artigos científicos), frequentemente absorvendo e transmutando gêneros primários."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "No campo jornalístico, a notícia e a reportagem guardam semelhanças, mas diferem substancialmente em profundidade e tratamento. Assinale o traço distintivo da reportagem.",
        "alternativas": {
            "a": "Aprofundamento investigativo dos fatos, com análise contextual, múltiplas fontes e maior liberdade estilística do repórter.",
            "b": "Relato passageiro e telegráfico com foco exclusivo em responder de forma curta ao lead factual.",
            "c": "Ausência completa de apuração em campo, limitando-se a reproduzir notas oficiais de agências governamentais.",
            "d": "Exigência de neutralidade absoluta, sendo vedada qualquer contextualização sociopolítica dos fatos.",
            "e": "Estruturação em versos rimados e estrofes regulares de acordo com a tradição lírica clássica."
        },
        "gabarito": "a",
        "resolucao": "Enquanto a notícia é imediata, concisa e atada ao fato do momento, a reportagem é investigativa, ampla e analítica: contextualiza as causas e consequências, confronta vozes diversas e traz densidade explicativa."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Ao comparar um artigo de opinião com um editorial de jornal, identifica-se uma diferença primordial no que concerne à responsabilidade enunciativa. Assinale-a.",
        "alternativas": {
            "a": "O artigo de opinião traz a assinatura pessoal do articulista, que assume perante a sociedade as ideias defendidas.",
            "b": "O editorial é assinado por todos os jornalistas da redação de forma coletiva e nominativa.",
            "c": "O artigo de opinião reflete obrigatoriamente a posição institucional dos proprietários da empresa de comunicação.",
            "d": "O editorial tem caráter ficcional e expressa as emoções estéticas dos poetas colaboradores do caderno.",
            "e": "O artigo de opinião é um gênero puramente descritivo que rejeita qualquer forma de argumentação racional."
        },
        "gabarito": "a",
        "resolucao": "No artigo de opinião, o autor assina o texto e responde individualmente pela tese sustentada. Já o editorial espelha a posição editorial e corporativa do jornal como instituição, saindo habitualmente sem assinatura individual."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A resenha crítica distingue-se do resumo informativo por uma operação discursiva indispensável. Assinale a característica que define a resenha crítica.",
        "alternativas": {
            "a": "Articula a síntese dos pontos fundamentais da obra à avaliação crítica e valorativa fundamentada do resenhador.",
            "b": "Limita-se a copiar trechos literais da introdução e da conclusão sem adicionar nenhum comentário analítico.",
            "c": "Recusa qualquer referência ao enredo ou aos argumentos do autor para manter o mistério da publicação.",
            "d": "Destina-se exclusivamente a promover a venda comercial da obra nas livrarias com textos publicitários.",
            "e": "Obriga o leitor a ler a obra resenhada antes de ter acesso aos dados bibliográficos básicos."
        },
        "gabarito": "a",
        "resolucao": "A resenha crítica não se contenta em resumir o conteúdo; ela oferece uma leitura analítica e valorativa (julgamento fundamentado sobre méritos, relevância e limites da obra), orientando a recepção crítica do público."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A crônica é um gênero híbrido que transita com naturalidade entre a literatura e o jornalismo. Assinale a alternativa que caracteriza a essência da crônica moderna.",
        "alternativas": {
            "a": "Olhar sensível e reflexivo sobre fatos aparentemente banais do cotidiano, mesclando lirismo, humor e crítica sutil.",
            "b": "Apresentação formal de teses jurídicas e formulação de petições judiciais para os tribunais de justiça.",
            "c": "Exposição científica hermética voltada a demonstrar teoremas matemáticos em congressos especializados.",
            "d": "Relato cronológico e documental exaustivo de acontecimentos históricos de relevância internacional secular.",
            "e": "Coletânea de normas prescritivas obrigatórias sobre a segurança no trânsito das grandes metrópoles."
        },
        "gabarito": "a",
        "resolucao": "Nascida nas páginas transitórias dos jornais, a crônica eleva o detalhe cotidiano (um encontro na rua, uma conversa ouvida) a objeto de reflexão poética, crítica ou bem-humorada com linguagem leve e intimista."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A prova de redação do Exame Nacional do Ensino Médio (ENEM) exige um gênero específico da tipologia dissertativa. Assinale a exigência estrutural exclusiva do modelo ENEM.",
        "alternativas": {
            "a": "A elaboração de uma proposta de intervenção detalhada para o problema social abordado, respeitando os direitos humanos.",
            "b": "A produção obrigatória de um poema em versos livres que sintetize as teses debatidas ao longo da prova.",
            "c": "A narração fictícia em primeira pessoa de uma experiência pessoal vivenciada pelo candidato durante a infância.",
            "d": "A transcrição literal de pelo menos três parágrafos dos textos motivadores sem nenhuma alteração verbal.",
            "e": "A redação de uma carta aberta ao Presidente da República solicitando subsídios para o ensino superior."
        },
        "gabarito": "a",
        "resolucao": "A matriz de competências da redação do ENEM exige a elaboração de uma proposta de intervenção social articulada à tese desenvolvida, contendo agente, ação, meio/modo, efeito e detalhamento, com estrito respeito aos direitos humanos."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "O conceito de hibridismo de gêneros na cultura digital refere-se a enunciados que combinam múltiplos formatos e linguagens. Assinale a opção que ilustra esse hibridismo.",
        "alternativas": {
            "a": "O meme argumentativo, que utiliza imagem de domínio público e texto verbal irônico para criticar uma decisão política.",
            "b": "O livro impresso em papel bíblia encadernado em couro com iluminuras medievais restauradas.",
            "c": "O regulamento interno de uma fábrica escrito exclusivamente em jargão administrativo e afixado no mural.",
            "d": "A certidão de nascimento lavrada em cartório oficial segundo o formulário padronizado nacional.",
            "e": "A placa de sinalização de trânsito contendo unicamente o símbolo universal de velocidade máxima permitida."
        },
        "gabarito": "a",
        "resolucao": "Memes, vlogs reflexivos e threads com infográficos são manifestações do hibridismo contemporâneo: fundem semioses (imagem, texto, som), combinam humor com crítica argumentativa e circulam velozmente no ambiente hipertextual."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A sequência dialogal ou conversacional estrutura-se pela alternância de turnos de fala. Assinale o gênero discursivo em que essa sequência é o pilar estruturante.",
        "alternativas": {
            "a": "O texto dramático teatral, concebido primordialmente para ser encenado por meio dos diálogos das personagens.",
            "b": "O verbete enciclopédico voltado a conceituar as propriedades químicas dos elementos da tabela periódica.",
            "c": "A bula de medicamentos prescrita para detalhar a posologia correta e as reações adversas possíveis.",
            "d": "O laudo de vistoria predial elaborado por engenheiros para atestar a estabilidade estrutural de um edifício.",
            "e": "O edital de convocação para eleições da mesa diretora de uma associação beneficente de bairro."
        },
        "gabarito": "a",
        "resolucao": "O texto dramático (teatro) constrói-se na interlocução direta das personagens (sequência dialogal), acompanhado de rubricas cênicas (indicações de gestos, tom e cenário), dispensando habitualmente o narrador intermediário."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A tipologia injuntiva subdivide-se em injunção prescritiva e injunção instrucional/orientadora. Assinale o exemplo que melhor ilustra a injunção orientadora (não coercitiva).",
        "alternativas": {
            "a": "Uma receita gastronômica que ensina o preparo de um bolo caseiro por meio de etapas recomendadas.",
            "b": "O código de trânsito nacional que impõe multas severas a condutores que desrespeitarem o semáforo.",
            "c": "A lei orçamentária que estipula as despesas obrigatórias de cada ministério no exercício fiscal.",
            "d": "A sentença judicial que determina o cumprimento de prisão em regime fechado para o réu culpado.",
            "e": "O estatuto social de uma corporação que proíbe o ingresso de estranhos nas dependências operacionais."
        },
        "gabarito": "a",
        "resolucao": "Na injunção orientadora (como em receitas culinárias ou manuais de jogos), as instruções funcionam como convite ou recomendação para obter êxito; o leitor é livre para segui-las sem sanção legal. Na injunção prescritiva (leis, editais), o cumprimento é coercitivo e obrigatório."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Segundo o modelo tipológico de Jean-Michel Adam, a sequência explicativa organiza-se com base em um esquema cognitivo específico. Assinale as fases desse esquema.",
        "alternativas": {
            "a": "Constatação de um fenômeno problemático ('por que?'), desdobramento explicativo ('porque...') e conclusão esclarecedora.",
            "b": "Apresentação de situação inicial pacífica, quebra da harmonia por conflito e restauração da ordem social.",
            "c": "Defesa apaixonada de valores religiosos tradicionais mediante conclamação de todos os fiéis presentes.",
            "d": "Enumeração pontual de adjetivos qualificativos ordenados do plano inferior para o plano superior da paisagem.",
            "e": "Alternância ininterrupta de perguntas retóricas sem qualquer compromisso com a formulação de respostas."
        },
        "gabarito": "a",
        "resolucao": "Na análise de Adam, a sequência explicativa parte de uma questão-problema (situação a elucidar: 'como/por que isso ocorre?'), desenvolve a resposta pedagógica ('ocorre por causa de X, Y e Z') e conclui sintetizando o esclarecimento conceitual."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Os operadores argumentativos cumprem a função de orientar o leitor para determinadas conclusões. Assinale a frase que traz um operador de contraposição argumentativa.",
        "alternativas": {
            "a": "O projeto apresentou resultados promissores, no entanto os custos de implementação superaram as previsões.",
            "b": "O projeto apresentou resultados promissores e os custos de implementação mantiveram-se baixos.",
            "c": "O projeto apresentou resultados promissores, por isso foi amplamente celebrado pela diretoria do instituto.",
            "d": "O projeto apresentou resultados promissores caso os pesquisadores recebam as verbas prometidas.",
            "e": "O projeto apresentou resultados promissores à proporção que as semanas de estudo avançavam no campo."
        },
        "gabarito": "a",
        "resolucao": "O operador 'no entanto' (conjunção adversativa) contrapõe o argumento positivo inicial a um fato desfavorável ('custos superaram previsões'), orientando o enunciado para uma conclusão de prudência ou alerta."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na tipologia descritiva, a descrição pode ser objetiva ou subjetiva. Assinale a alternativa que exemplifica uma descrição puramente subjetiva.",
        "alternativas": {
            "a": "A velha casa da fazenda parecia guardar em suas paredes um silêncio triste, feito de lembranças amargas e saudades.",
            "b": "O imóvel possui duzentos metros quadrados de área construída, com três quartos e duas garagens no subsolo.",
            "c": "O terreno retangular mede cinquenta metros de frente por cem metros de fundo, cercado por muros de alvenaria.",
            "d": "A ponte metálica sustenta um peso de até quarenta toneladas, ligando as duas margens do rio caudaloso.",
            "e": "O microscópio eletrônico opera com lentes de aumento de até mil vezes, utilizando iluminação de lâmpadas de LED."
        },
        "gabarito": "a",
        "resolucao": "A descrição subjetiva é filtrada pela sensibilidade emocional e impressões poéticas do observador ('silêncio triste', 'lembranças amargas'), contrapondo-se à descrição objetiva e técnica das demais alternativas."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Em gêneros acadêmicos, a citação de vozes de outros cientistas confere legitimidade ao discurso. A presença dessas múltiplas vozes configura o fenômeno da:",
        "alternativas": {
            "a": "polifonia discursiva, em que diferentes autores e perspectivas dialogam no interior do mesmo texto.",
            "b": "monofonia absoluta, na qual o pesquisador recusa qualquer referência a estudos produzidos anteriormente.",
            "c": "alienação verbal, em virtude da incapacidade do autor de formular juízos analíticos próprios.",
            "d": "transgressão sintática que compromete a coesão referencial exigida nas teses de mestrado.",
            "e": "injunção pedagógica voltada a disciplinar os alunos na ordem cronológica dos fatos históricos."
        },
        "gabarito": "a",
        "resolucao": "A polifonia (conceito bakhtiniano) materializa-se nas citações diretas, indiretas e alusões do texto acadêmico, onde a voz do autor se constrói e ganha solidez no diálogo permanente com a tradição científica e seus pares."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A carta aberta e o manifesto são gêneros discursivos de grande relevância na vida pública e democrática. Assinale a característica que une esses dois gêneros.",
        "alternativas": {
            "a": "Dirigem-se à sociedade ou a autoridades para denunciar um problema coletivo e mobilizar a opinião pública.",
            "b": "Tratam de confidências amorosas privadas destinadas exclusivamente a um único destinatário secreto.",
            "c": "Apresentam linguagem técnica e cifrada para impedir a compreensão dos cidadãos comuns.",
            "d": "São redigidos no anonimato mais absoluto para evitar represálias das instâncias reguladoras.",
            "e": "Limitam-se a prescrever as etapas de segurança a serem adotadas na montagem de máquinas agrícolas."
        },
        "gabarito": "a",
        "resolucao": "A carta aberta e o manifesto têm natureza pública e engajada: expressam o posicionamento de uma comunidade ou categoria sobre questões sociais urgentes, buscando sensibilizar as autoridades e a opinião pública."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "O debate regrado é um gênero discursivo oral formal de grande valor pedagógico e social. Assinale o elemento indispensável para o seu correto funcionamento.",
        "alternativas": {
            "a": "A mediação exercida por um moderador que assegura tempos equitativos de fala e respeito mútuo aos turnos.",
            "b": "A imposição de insultos pessoais contundentes como estratégia legítima para calar os interlocutores.",
            "c": "A obrigatoriedade de que todos os debatedores compartilhem do mesmo ponto de vista ideológico.",
            "d": "A ausência de regras prévias de tempo para garantir a espontaneidade irrestrita das manifestações orais.",
            "e": "A votação secreta antes mesmo da apresentação dos argumentos pelos debatedores convidados."
        },
        "gabarito": "a",
        "resolucao": "O debate regrado depende da mediação imparcial do moderador, que distribui o tempo de intervenção, controla as réplicas e garante o clima ético de confronto de ideias e argumentos, sem agressões pessoais."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A teoria do conto formulada por Edgar Allan Poe sustenta que a narrativa curta deve produzir no leitor o chamado 'efeito de unidade' (ou impressão única). Isso significa que:",
        "alternativas": {
            "a": "todos os elementos narrativos, da primeira palavra ao desfecho, devem convergir para uma sensação emocional única.",
            "b": "o conto deve ser lido necessariamente em capítulos espaçados ao longo de vários meses para criar suspense.",
            "c": "o autor deve incluir pelo menos cinquenta personagens distintos para retratar a diversidade humana.",
            "d": "o enredo deve transcorrer sem conflito dramático para não perturbar a tranquilidade espiritual do leitor.",
            "e": "a narrativa deve ser obrigatoriamente escrita em forma de diálogo teatral com rubricas de cena."
        },
        "gabarito": "a",
        "resolucao": "Para Poe, o conto atinge a excelência quando cada frase é meticulosamente calculada para produzir um efeito emocional único e concentrado na mente do leitor, que deve ser capaz de ler a obra em uma única assentada."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Os infográficos articulam linguagem verbal concisa a recursos imagéticos sofisticados (gráficos, ícones, esquemas). Essa articulação caracteriza os textos:",
        "alternativas": {
            "a": "multissemióticos, nos quais texto verbal e linguagem visual cooperam indissoluvelmente na construção do sentido.",
            "b": "estritamente monomodais, cuja interpretação independe de qualquer estímulo sensorial visual ou gráfico.",
            "c": "puramente ficcionais, destinados a entreter o público leitor com relatos cômicos e caricaturas.",
            "d": "herméticos e inacessíveis ao público leigo em razão da ausência de correspondência visual direta.",
            "e": "obsoletos diante do avanço das mídias impressas e das transmissões radiofônicas analógicas."
        },
        "gabarito": "a",
        "resolucao": "Textos multissemióticos ou multimodais integram múltiplos sistemas de signos (palavras, cores, ícones, diagramação espacial). No infográfico, a informação verbal e a visual complementam-se organicamente para facilitar a compreensão de dados complexos."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "O fenômeno da intergenericidade ocorre quando um texto toma de empréstimo a forma composicional de um gênero para produzir efeitos em outro gênero. Assinale o exemplo que melhor ilustra essa propriedade.",
        "alternativas": {
            "a": "Um poema contemporâneo estruturado sob a forma composicional de uma bula de remédio para falar sobre desilusão amorosa.",
            "b": "Uma notícia de jornal redigida segundo as normas convencionais do jornalismo informativo factual.",
            "c": "Um artigo científico que cumpre com rigor todas as normas da ABNT para citação bibliográfica.",
            "d": "Uma receita culinária tradicional que lista ingredientes e descreve as etapas de forno e fogão.",
            "e": "Uma lei aprovada pelo parlamento contendo artigos, parágrafos, incisos e alíneas numeradas."
        },
        "gabarito": "a",
        "resolucao": "A intergenericidade (ou transgenericidade) dá-se quando um gênero apropria-se do formato de outro: usar a forma de bula, certidão ou receita para fazer poesia ou crítica social produz estranhamento, originalidade e rica expressividade."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A competência discursiva cidadã pressupõe a capacidade de o indivíduo não apenas reconhecer gêneros, mas também utilizá-los de forma autônoma e ética. Assinale a atitude que materializa essa competência no contexto social.",
        "alternativas": {
            "a": "Redigir um abaixo-assinado fundamentado para reivindicar melhorias no transporte público de sua comunidade.",
            "b": "Compartilhar mensagens anônimas em redes sociais sem checar a veracidade das fontes citadas.",
            "c": "Utilizar termos de baixo calão e linguagem violenta em debates públicos sobre temas controversos.",
            "d": "Reproduzir cópias de trabalhos de terceiros sem identificar os autores originais da pesquisa.",
            "e": "Ignorar a formalidade exigida em requerimentos e petições destinados a órgãos oficiais do Estado."
        },
        "gabarito": "a",
        "resolucao": "Dominar os gêneros discursivos capacita o estudante a intervir criticamente na vida pública: redigir um abaixo-assinado, uma carta aberta ou um projeto de lei de iniciativa popular demonstra uso cidadão, consciente e ético da linguagem."
    },

    # -------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60) - RESOLUÇÃO DETALHADA COM ETAPA 1 E ETAPA 2
    # -------------------------------------------------------------
    {
        "id": "q41",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Ao confrontar um panfleto de agitação política do início do século XX com uma postagem patrocinada de ativismo em rede social contemporânea, um analista do discurso identifica semelhanças e rupturas enunciativas. Assinale a alternativa que analisa corretamente essa transformação dos gêneros de mobilização social.",
        "alternativas": {
            "a": "Ambos compartilham o propósito persuasivo e a natureza dialógica engajada; porém, o post digital opera em lógica de hipertexto, fragmentação visual e algoritmo direcionado a nichos específicos.",
            "b": "O panfleto histórico possuía caráter meramente descritivo, ao passo que a postagem digital é exclusivamente um gênero poético-musical desprovido de ideologia.",
            "c": "A postagem digital eliminou qualquer necessidade de argumentação racional, dependendo unicamente de estímulos sonoros subliminares.",
            "d": "O panfleto do século XX circulava em esferas virtuais imateriais, enquanto o post contemporâneo depende da distribuição física impressa de panfletagem.",
            "e": "Não há nenhuma correlação entre as duas formas, visto que a internet decretou a extinção de todas as práticas retóricas de convencimento público."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a invariante discursiva dos gêneros panfletários: tanto o panfleto histórico quanto o post de ativismo nas redes compartilham a mesma matriz retórica: mobilizar paixões e convicções (pathos), fundamentar denúncias (logos) e conclamar o público a uma tomada de posição concreta na esfera pública.\n- **Etapa 2:** Analisar as mutações tecnológicas e as condições de circulação: o meio digital impõe ao ativismo contemporâneo a concisão visual, a interatividade imediata (curtidas, comentários, compartilhamentos) e a segmentação algorítmica por bolhas de interesse, alterando a velocidade e o alcance da mensagem."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Considere o seguinte trecho de um editorial contemporâneo: 'Embora setores conservadores insistam em rotular as reformas de imprudentes, os dados econômicos atestam o acerto da política pública adotada.' Do ponto de vista da arquitetura argumentativa e da interdiscursividade, a oração concessiva inicial cumpre a função de:",
        "alternativas": {
            "a": "antecipar e neutralizar o contra-argumento do adversário discursivo (prolepse), demonstrando que a tese do jornal sustenta-se mesmo após o confronto com a visão oposta.",
            "b": "invalidar o ponto de vista do próprio jornal, revelando a incapacidade do editorialista de sustentar uma posição clara.",
            "c": "desviar a atenção do leitor para aspectos secundários irrelevantes para o debate econômico em pauta.",
            "d": "introduzir uma sequência narrativa lírica que descreve a biografia dos líderes partidários conservadores.",
            "e": "converter o editorial em uma peça de publicidade comercial voltada ao público investidor internacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a estratégia retórica da concessão (prolepse): ao introduzir o argumento contrário com a conjunção 'embora', o enunciador demonstra conhecimento do debate público, admitindo a existência da objeção oposta.\n- **Etapa 2:** Analisar o movimento de superação argumentativa: imediatamente após a concessão, o editorial contrapõe os dados empíricos ('os dados atestam o acerto'), retirando a força do argumento adversário e consolidando a autoridade e superioridade da tese defendida pelo veículo."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Analise a seguinte passagem de uma matéria jornalística sensacionalista: 'O acusado, um homem de semblante sombrio e olhar esquivo que parecia carregar o estigma do crime em seus passos trôpegos, adentrou o tribunal.' No tocante à interpenetração entre tipologias, assinale a avaliação crítica procedente.",
        "alternativas": {
            "a": "A matéria contamina o relato factual com adjetivação descritiva subjetiva e altamente valorativa, violando o compromisso ético de objetividade e induzindo o leitor à condenação prévia.",
            "b": "O texto atende perfeitamente aos mais rigorosos padrões da notícia pura ao priorizar dados matemáticos precisos sobre a biometria facial do réu.",
            "c": "A presença de descrições psicológicas é obrigatória nos relatórios criminais formais expedidos pelas delegacias de polícia.",
            "d": "O trecho caracteriza-se como tipologia puramente injuntiva, pois dita os artigos da lei penal a serem aplicados pelo juiz.",
            "e": "A passagem configura um caso exemplar de editorial institucional, desprovido de qualquer marca de autoria individual."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar os recursos linguísticos empregados no trecho: o texto utiliza adjetivos e expressões fortemente conotativas e pejorativas ('semblante sombrio', 'olhar esquivo', 'estigma do crime', 'passos trôpegos') em vez de fatos neutros apurados.\n- **Etapa 2:** Analisar o impacto ético e discursivo: ao infiltrar uma descrição subjetiva e preconceituosa no corpo da notícia, o veículo abandona a isenção jornalística e julga moralmente o indivíduo antes do devido processo legal, manipulando a percepção da opinião pública."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Em uma redação nota mil do ENEM, a estudante iniciou seu texto com o seguinte parágrafo: 'Na obra clássica Os Sertões, Euclides da Cunha retrata o sofrimento dos habitantes do semiárido diante do descaso estatal. Fora da ficção documental euclidiana, a mesma desassistência persiste na atual crise hídrica do sertão.' A respeito do uso da sequência narrativa e do repertório sociocultural nessa introdução, assinale a análise correta.",
        "alternativas": {
            "a": "A alusão cultural atua como estratégia argumentativa legitimada e produtiva, criando um paralelo histórico que ancora e dá autoridade à tese desenvolvida.",
            "b": "A citação literária constitui fuga parcial ao tema por desrespeitar a exigência de que todo o texto seja estritamente factual.",
            "c": "A menção a Euclides da Cunha incorre em cópia indevida por parafrasear um livro sem autorização da editora responsável.",
            "d": "A introdução transforma a redação em conto literário em virtude da presença de uma personagem de ficção.",
            "e": "O conectivo 'fora da ficção' expressa uma oposição concessiva que anula o valor informativo da tese."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a função do repertório na Competência 2 do ENEM: a citação da obra 'Os Sertões' é legítima (pertence à área de Literatura/Sociologia) e pertinente ao tema de vulnerabilidade social e recursos hídricos.\n- **Etapa 2:** Avaliar o uso produtivo na Competência 3: ao contrapor a obra clássica à realidade contemporânea ('fora da ficção euclidiana, a mesma desassistência persiste'), a autora demonstra domínio analítico excepcional, utilizando a referência literária para fundamentar com solidez sua tese crítica."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "O artigo científico de circulação internacional adota predominantemente a estrutura composicional canônica conhecida pela sigla IMRAD (Introdução, Métodos, Resultados e Discussão). Assinale a correspondência exata entre a seção e sua tipologia textual dominante.",
        "alternativas": {
            "a": "A seção de Métodos é predominantemente procedimental/descritiva (detalha como a pesquisa foi feita), e a Discussão é predominantemente dissertativo-argumentativa (interpreta o significado dos achados).",
            "b": "A Introdução é puramente narrativa lírica e os Resultados são estruturados exclusivamente como diálogos dramáticos.",
            "c": "A seção de Métodos é composta em versos decassílabos e a Discussão rejeita qualquer referência a dados experimentais.",
            "d": "Todas as quatro seções são invariavelmente estruturadas pela tipologia injuntiva prescritiva de normas jurídicas.",
            "e": "A seção de Resultados consiste em um resumo biográfico dos assistentes de laboratório que coletaram as amostras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a arquitetura conceitual do IMRAD: na seção de 'Métodos' (Materials and Methods), a tipologia é descritiva e procedimental detalhando materiais, equipamentos e passos de experimentação para permitir a replicabilidade por outros cientistas.\n- **Etapa 2:** Analisar a seção de 'Discussão': na 'Discussão', a linguagem é dissertativo-argumentativa: o autor confronta seus achados com a literatura existente, sustenta suas hipóteses, pondera limitações e aponta o impacto inovador da descoberta."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Os 'Termos de Serviço' e 'Políticas de Privacidade' das plataformas digitais constituem gêneros jurídicos de circulação massiva na internet. Do ponto de vista da acessibilidade textual e das relações de poder enunciativo, constata-se com frequência que:",
        "alternativas": {
            "a": "a extensão monumental e a densidade técnica da linguagem operam como barreira comunicativa que dificulta o consentimento verdadeiramente esclarecido dos usuários comuns.",
            "b": "a linguagem desses documentos é formulada em quadrinhos bem-humorados para assegurar a compreensão imediata de crianças e idosos.",
            "c": "a ausência de termos jurídicos compromete a validade dos contratos perante o Supremo Tribunal Federal e a comunidade internacional.",
            "d": "as plataformas digitais utilizam exclusivamente a tipologia narrativa para transformar os contratos em crônicas lúdicas de entretenimento.",
            "e": "os termos de serviço são decididos por votação direta entre todos os usuários cadastrados antes de cada login diário."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o gênero textual dos contratos de adesão digital: são textos com alta complexidade jurídica e termos herméticos que demandam leitura exaustiva de dezenas de páginas normativas.\n- **Etapa 2:** Interpretar a dimensão social e crítica do fenômeno (BNCC/Linguagens): essa complexidade calculada cria uma assimetria de poder: a maioria dos usuários clica em 'Aceito' sem ler ou entender as concessões de dados pessoais que está formalizando, demandando avanços em design jurídico claro (legal design)."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "No romance-reportagem e na autoficção contemporânea, as fronteiras entre o gênero documental e o gênero ficcional tornam-se deliberadamente porosas. Assinale a afirmativa que caracteriza essa interseção.",
        "alternativas": {
            "a": "O texto articula a apuração rigorosa de fatos reais à liberdade estética de caracterização psicológica e refinamento estilístico da prosa literária.",
            "b": "O autor declara expressamente a nulidade de todos os acontecimentos históricos reais narrados na trama.",
            "c": "O gênero romance-reportagem é proibido pelos códigos de ética da imprensa por misturar arte e jornalismo.",
            "d": "A autoficção consiste na biografia oficial autorizada elaborada por comitês de historiadores acadêmicos.",
            "e": "O compromisso com os fatos anula qualquer recurso de sonoridade, ritmo ou metáfora na construção dos capítulos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a tradição do New Journalism e romance-reportagem (de Truman Capote com 'A Sangue Frio' a Svetlana Aleksiévitch): o gênero nasce da aliança entre o trabalho minucioso de apuração e investigação documental e as técnicas imersivas da literatura romanesca.\n- **Etapa 2:** Analisar a potência expressiva do hibridismo: ao humanizar os dados brutos da realidade por meio do foco na subjetividade das pessoas, o gênero atinge profundidade dramática superior à notícia protocolar sem trair a verdade dos acontecimentos."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Na crônica moderna de mestres como Rubem Braga, a linguagem parece fluir com a simplicidade e a despretensão de uma conversa de esquina. Sob a ótica da estilística textual, essa aparente facilidade:",
        "alternativas": {
            "a": "é fruto de um rigoroso trabalho de polimento verbal, síntese expressiva e domínio preciso da coloquialidade culta brasileira.",
            "b": "demonstra o descaso do cronista com as normas sintáticas e a falta de preparo para gêneros mais nobres da literatura.",
            "c": "revela que a crônica é um gênero acidental que não requer nenhum esforço intelectual ou projeto criativo consciente.",
            "d": "decorre da transposição mecânica e irrefletida das gravações orais de transeuntes captadas na rua.",
            "e": "impede que a crônica seja apreciada como produção artística e a confina ao rol de textos publicitários menores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmistificar a falsa simplicidade da crônica: o tom leve e descontraído que cativa o leitor não é improviso displicente, mas o resultado de um refinado labor estético sobre a linguagem.\n- **Etapa 2:** Reconhecer o papel de Rubem Braga na prosa nacional: Braga consagrou a crônica como gênero poético supremo do cotidiano ao dosar lirismo sem pieguice, concisão exemplar e o ritmo musical do falar brasileiro autêntico."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Em um relatório de direitos humanos sobre violência no campo, o texto apresenta a fala de latifundiários, declarações de camponeses sem-terra e pareceres técnicos de agrônomos. A confrontação dessas vozes atende ao princípio bakhtiniano de:",
        "alternativas": {
            "a": "dialogismo e polifonia, permitindo que a realidade social seja apreendida em suas contradições por meio da multiplicidade de perspectivas em disputa.",
            "b": "monologismo dogmático, em que a voz do narrador anula as experiências das testemunhas e impõe um discurso único.",
            "c": "anacoluto estilístico, em virtude da descontinuidade gramatical entre as orações subordinadas das citações.",
            "d": "alienação ideológica voluntária, que desautoriza o relatório perante os organismos jurídicos internacionais.",
            "e": "metonímia conceitual, substituindo a totalidade das leis civis por episódios anedóticos isolados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Aplicar a teoria dialógica da linguagem (Bakhtin): a linguagem é essencialmente dialógica; o sentido nasce do embate e da resposta entre diferentes consciências e discursos históricos em permanente interação.\n- **Etapa 2:** Avaliar a função social em relatórios investigativos: ao dar voz aos atores envolvidos em conflito (camponeses, fazendeiros, peritos), o texto corporifica a polifonia das tensões reais no campo, permitindo ao leitor uma compreensão densa e crítica da complexidade da situação."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Uma campanha governamental contra a disseminação de notícias falsas veicula um anúncio em formato de receita culinária: 'Receita para cozinhar um boato: pegue um fato qualquer, tempere com ódio, adicione mentiras a gosto e sirva bem quente nas redes'. Essa estratégia de transgenericidade visa precipuamente a:",
        "alternativas": {
            "a": "produzir estranhamento estético e ironia mordaz para desmascarar a fabricação intencional da desinformação, atraindo a atenção do público de modo instigante.",
            "b": "ensinar o leitor a produzir boatos mais saborosos e eficazes para prejudicar seus concorrentes comerciais.",
            "c": "substituir as aulas de língua portuguesa por oficinas práticas de gastronomia e culinária experimental.",
            "d": "evidenciar a falta de criatividade da equipe de comunicação ao misturar culinária com cidadania digital.",
            "e": "anular a credibilidade do órgão público perante a comunidade de especialistas em segurança da informação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o empréstimo de formato (transgenericidade): a campanha apropria-se da estrutura canônica da receita culinária (lista de ingredientes e modo de preparo) para tratar de um problema social sério.\n- **Etapa 2:** Interpretar a função persuasiva da sátira: a transposição metafórica evidencia que o boato não é fruto do acaso, mas de uma produção deliberada e calculada ('tempere com ódio, adicione mentiras'), provocando impacto reflexivo e mobilizando a autocrítica do usuário com inteligência retórica."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Nos textos de divulgação científica voltados ao grande público, cientistas como Carl Sagan utilizam analogias poéticas e descrições plásticas para explicar teorias complexas (como o cosmos comparado a um 'oceano sem praias'). O uso dessas estratégias comprova que:",
        "alternativas": {
            "a": "a tipologia descritiva e os tropos poéticos atuam como pontes pedagógicas indispensáveis para traduzir o jargão científico sem perder a precisão essencial do conceito.",
            "b": "a ciência só pode ser divulgada se o pesquisador abrir mão integralmente do compromisso com as leis empíricas comprovadas.",
            "c": "textos de divulgação científica não possuem valor formativo e devem ser banidos dos currículos de ensino médio.",
            "d": "as metáforas poéticas servem unicamente para ocultar a incapacidade dos astrônomos de calcular órbitas planetárias.",
            "e": "o público em geral rejeita qualquer aproximação entre o conhecimento científico e a sensibilidade humanística."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender os desafios da transposição didática na divulgação científica: o público leigo não domina a linguagem matemática e os jargões laboratoriais herméticos.\n- **Etapa 2:** Analisar a potência da descrição analógica: Carl Sagan, Stephen Hawking e Marcelo Gleiser utilizam metáforas, recursos visuais e descrições sensíveis para despertar a imaginação e o encantamento, tornando a ciência acessível, democrática e inspiradora."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "O ensaio, gênero inaugurado por Michel de Montaigne e consagrado no Brasil por pensadores como Antonio Candido, diferencia-se da dissertação acadêmica padrão pela seguinte particularidade:",
        "alternativas": {
            "a": "Maior liberdade composicional, natureza reflexiva e aberta, na qual a subjetividade e a erudição do ensaísta conduzem a investigação sem a rigidez das hipóteses fechadas.",
            "b": "Estruturação em versos rimados com contagem silábica estrita em métrica de redondilha maior.",
            "c": "Proibição absoluta de utilizar a primeira pessoa gramatical ou manifestar qualquer juízo valorativo pessoal.",
            "d": "Obrigatoriedade de conter testes empíricos de laboratório devidamente certificados por órgãos governamentais.",
            "e": "Caráter puramente comercial destinado a anunciar promoções em plataformas de comércio eletrônico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a linhagem histórica do gênero ensaio: originário dos 'Essais' de Montaigne, o gênero nasce como 'tentativa', experimentação e reflexão livre sobre o ser humano e a cultura.\n- **Etapa 2:** Distinguir ensaio de tratado/dissertação formal: enquanto o artigo científico obedece a regras rígidas e impessoais de metodologia e hipóteses, o ensaio transita com agudeza crítica, elegância literária e profunda maturidade autoral, permitindo digressões instigantes."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Considere a seguinte proposta de intervenção elaborada por um estudante para a conclusão de sua redação do ENEM: 'Portanto, cabe ao Ministério da Educação, por meio da alocação de verbas prioritárias e parcerias com universidades públicas, implementar oficinas de letramento digital e pensamento crítico nas escolas de ensino médio, a fim de capacitar os jovens contra a manipulação da desinformação, mediante palestras semanais e distribuição de cartilhas didáticas.' A respeito dessa estrutura, é correto afirmar:",
        "alternativas": {
            "a": "A intervenção atende integralmente à pontuação máxima da Competência 5, contendo os cinco elementos constitutivos: agente, meio/modo, ação, efeito e detalhamento.",
            "b": "O candidato incorreu em desvio grave ao não citar nomes próprios de autoridades em exercício nos ministérios.",
            "c": "A proposta é incompleta porque não estabelece sanções de prisão para os criadores de perfis falsos na rede.",
            "d": "A frase é truncada e confusa em razão do uso inadequado de preposições que anulam o paralelismo sintático.",
            "e": "A redação do ENEM veda o uso da palavra 'portanto' em parágrafos de conclusão da intervenção social."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar os cinco elementos obrigatórios da Competência 5: Agente ('Ministério da Educação'), Ação ('implementar oficinas de letramento digital e pensamento crítico nas escolas de ensino médio'), Meio/Modo ('por meio da alocação de verbas prioritárias e parcerias com universidades públicas'), Efeito/Finalidade ('a fim de capacitar os jovens contra a manipulação da desinformação') e Detalhamento ('mediante palestras semanais e distribuição de cartilhas didáticas').\n- **Etapa 2:** Concluir pela conformidade máxima: a articulação sintática límpida e a presença articulada de todos os elementos garantem a nota máxima (200 pontos) na competência avaliada."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "No célebre discurso 'Eu Tenho um Sonho' (I Have a Dream), proferido em 1963 por Martin Luther King Jr., constata-se a reiteração da frase-título no início de parágrafos sucessivos. No âmbito da retórica e da oratória pública, esse recurso denomina-se:",
        "alternativas": {
            "a": "anáfora retórica, empregada para criar ritmo compassado e cativar a emoção coletiva da plateia em torno de um ideal de justiça.",
            "b": "cacofonia involuntária decorrente da falta de repertório vocabular do orador durante a marcha cívica.",
            "c": "pleonasmo vicioso que prejudica a clareza e demonstra despreparo formal na oratória pública.",
            "d": "transgressão sintática que viola o paralelismo e anula a persuasão do discurso democrático.",
            "e": "hipérbato pedante utilizado exclusivamente para afastar a compreensão das massas trabalhadoras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a figura de construção no nível oratório: a repetição da expressão 'Eu tenho um sonho' no início de vários enunciados sucessivos configura a anáfora clássica.\n- **Etapa 2:** Analisar a dimensão retórica e política (ethos e pathos): na oratória pública monumental de Luther King, a anáfora opera como um refrão poético e profético, estruturando a progressão emocional, conferindo musicalidade hipnótica ao discurso e mobilizando a consciência histórica de milhões de pessoas."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A prática do chamado 'clickbait' (título-isca) em portais jornalísticos na internet provoca um ruído conceitual na relação do público com o gênero notícia. Esse fenômeno caracteriza-se por:",
        "alternativas": {
            "a": "manchetes sensacionalistas ou incompletas que geram curiosidade artificial para atrair cliques publicitários, muitas vezes frustrando a expectativa do leitor no corpo do texto.",
            "b": "resumos acadêmicos minuciosos elaborados por especialistas com revisão por pares antes da publicação.",
            "c": "textos poéticos de alta literatura distribuídos gratuitamente em formatos digitais abertos.",
            "d": "manuais de instrução de equipamentos médicos submetidos à chancela da agência sanitária federal.",
            "e": "artigos de opinião devidamente assinados por juristas renomados com vasta fundamentação doutrinária."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir o mecanismo técnico e econômico do clickbait: portais dependentes de tráfego publicitário recorrem a títulos bombásticos, vagos ou enganosos ('Você não vai acreditar no que aconteceu com...') para maximizar visualizações de páginas.\n- **Etapa 2:** Avaliar o impacto crítico no ecossistema informacional: essa mercantilização degrada a integridade do gênero notícia, mina a credibilidade das instituições de imprensa e dissemina meias-verdades e desinformação na sociedade."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "O gênero podcast narrativo (storytelling documental) alcançou enorme prestígio contemporâneo (como em investigações de crimes reais e perfis biográficos). A respeito da sua produção linguística, é correto afirmar que:",
        "alternativas": {
            "a": "a aparente espontaneidade da locução oral repousa sobre uma minuciosa roteirização escrita prévia, desenho sonoro e montagem dramática deliberada.",
            "b": "os podcasts são gravados inteiramente de improviso sem nenhuma pesquisa jornalística ou textual anterior.",
            "c": "o gênero recusa qualquer recurso sonoro musical para não contaminar a pureza matemática da voz humana.",
            "d": "trata-se de uma réplica exata das transmissões radiofônicas da década de 1930, sem nenhuma inovação tecnológica.",
            "e": "a produção de podcasts narrativos é exclusiva de instituições estatais que possuem outorga de rádio pública."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a complexidade da produção textual do podcast de narrativa imersiva: a fala fluida e envolvente dos apresentadores decorre de um roteiro rigorosamente escrito, com marcações de pausas, entonações e indicações de trilhas sonoras.\n- **Etapa 2:** Analisar a multimodalidade sonora: o áudio constrói imagens mentais na mente do ouvinte por meio de ambientações acústicas (ruídos de passos, gravações de época, silêncios dramáticos), aliando literatura, jornalismo investigativo e engenharia de áudio."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Ao comparar a tradicional 'carta do leitor' (publicada na seção específica dos jornais impressos) com a caixa de comentários das páginas de notícias nas redes sociais, constata-se a seguinte mutação na esfera pública:",
        "alternativas": {
            "a": "A carta do leitor passava pela triagem e edição do editor de redação com prazos espaçados; os comentários digitais são instantâneos, fragmentados e frequentemente desregulados por moderação prévia.",
            "b": "A carta do leitor era enviada por mensagens instantâneas e os comentários em redes sociais são enviados exclusivamente por correio postal físico.",
            "c": "Os comentários em redes sociais exigem diploma universitário registrado para que o usuário possa registrar sua opinião.",
            "d": "A carta do leitor expressava unicamente a opinião dos proprietários do jornal, sem participação da sociedade.",
            "e": "Ambos os espaços garantem rigorosamente o mesmo nível de aprofundamento argumentativo e civilidade formal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar as condições materiais da carta de leitor histórica: o leitor redigia seu texto, enviava ao jornal e passava pelo crivo editorial que selecionava, corrigia e organizava as contribuições antes da impressão no dia seguinte.\n- **Etapa 2:** Analisar a horizontalidade e volatilidade das redes sociais: os comentários digitais democratizaram a manifestação pública em tempo real, mas também deram vazão à polarização rápida, agressões verbais e textos truncados com pouca densidade argumentativa."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "A literatura de cordel, patrimônio imaterial da cultura brasileira, articula a tipologia narrativa à métrica poética tradicional (como sextilhas e septilhas em redondilha maior). Essa confluência de tipologia e gênero demonstra que:",
        "alternativas": {
            "a": "a narrativa popular expressa-se com vigor estético mediante regras prosódicas e musicais rígidas transmitidas na tradição oral e no folheto impresso.",
            "b": "o cordel é uma manifestação desprovida de estrutura métrica ou rítmica, fruto de criação ingênua e anárquica.",
            "c": "as tipologias narrativas não podem coexistir com a métrica de versos rimados na teoria dos gêneros discursivos.",
            "d": "o cordel é restrito à reprodução de mitologias gregas antigas, rejeitando fatos do cotidiano social brasileiro.",
            "e": "a literatura popular deve ser banida dos estudos de linguística por não seguir o padrão da epopeia clássica lusitana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a complexidade formal do cordel: os poetas cordelistas dominam esquemas estróficos sofisticados (sextilha, martelo agaloplado, parcela), métrica rigorosa (versos de sete sílabas poéticas - redondilha maior) e rimas perfeitas.\n- **Etapa 2:** Avaliar a função social do gênero: o cordel atua historicamente como veículo de memória coletiva, jornalismo popular e entretenimento lírico e humorístico no sertão e nas grandes cidades, comprovando a riqueza inesgotável da cultura brasileira."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "No debate contemporâneo sobre moderação de conteúdo em redes sociais, juristas e linguistas debatem a demarcação entre crítica política contundente e discurso de ódio. Na análise discursiva dos enunciados sob escrutínio, o critério determinante para caracterizar o discurso de ódio reside em:",
        "alternativas": {
            "a": "incitar diretamente à discriminação, violência, exclusão ou desumanização sistemática contra grupos vulneráveis com base em raça, gênero, etnia ou orientação sexual.",
            "b": "expressar discordância veemente em relação às propostas orçamentárias apresentadas pelo governo eleito.",
            "c": "utilizar termos técnicos e figuras de linguagem em ensaios acadêmicos publicados em periódicos científicos.",
            "d": "apresentar dados estatísticos oficiais do Instituto Brasileiro de Geografia e Estatística em artigos de opinião.",
            "e": "cometer lapsos de concordância verbal ou desvios de pontuação em postagens informais de entretenimento."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar liberdade de expressão de ilícito discursivo: a crítica rigorosa a ideias, governos e instituições políticas é garantida pela Constituição e pelo debate democrático saudável.\n- **Etapa 2:** Caracterizar a natureza do discurso de ódio: o discurso de ódio retira a dignidade do outro, associando grupos historicamente marginalizados à animalidade, criminalidade inata ou promovendo sua eliminação/perseguição física ou simbólica, ultrapassando os limites da proteção constitucional."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "tipologia-narrar-descrever-dissertar-injuncao",
        "enunciado": "Com o advento dos modelos de inteligência artificial generativa capazes de produzir textos com fluência gramatical em diferentes gêneros, impõe-se uma reflexão sobre a autoria humana. À luz da teoria bakhtiniana da enunciação, o diferencial ético insubstituível do autor humano situa-se em:",
        "alternativas": {
            "a": "sua responsabilidade ética e valorativa concreta e tomada de posição ética perante o mundo e seus interlocutores na história real.",
            "b": "sua capacidade superior de memorizar mais verbetes de dicionário do que qualquer banco de dados eletrônico.",
            "c": "sua velocidade inigualável de redigir milhares de caracteres sem cometer nenhum erro de digitação.",
            "d": "sua preferência em escrever textos com caneta de tinta sobre papel pergaminho artesanal.",
            "e": "seu isolamento absoluto da sociedade para criar ideias sem nenhuma influência cultural anterior."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o funcionamento estatístico dos modelos computacionais de linguagem: IAs generativas predizem padrões linguísticos a partir de probabilidades em grandes volumes de dados textuais pré-existentes, sem intenção comunicativa própria nem consciência de seus atos.\n- **Etapa 2:** Resgatar o conceito de 'ato responsável' em Bakhtin: para o filósofo da linguagem, a enunciação humana é irrepetível e comprometida ética e socialmente. O ser humano responde moral, jurídica e politicamente pelo que diz no mundo real — dimensão ética e valorativa e afetiva que máquina alguma pode possuir."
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
    print(f"Distribuição de Gabarito Cap 21: {contagem}")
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
    linhas.append('objeto_de_conhecimento: "Tipologias Textuais e Gêneros Discursivos: Matrizes Sequenciais e a Teoria Bakhtiniana"')
    linhas.append('ebook_fonte: "em-lp-c21-obj1-tipologia-narrar-descrever-dissertar-injuncao.md"')
    linhas.append('habilidades: "EM13LP01, EM13LP05"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Tipologias Textuais e Gêneros Discursivos\n")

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
    linhas.append("- ADAM, Jean-Michel. *Les Textes: Types et Prototypes*. Paris: Armand Colin, 2011.")
    linhas.append("- BAKHTIN, Mikhail. *Estética da Criação Verbal*. 6. ed. São Paulo: Martins Fontes, 2011.")
    linhas.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    linhas.append("- KOCH, Ingedore Grunfeld Villaça; ELIAS, Vanda Maria. *Ler e Compreender os Sentidos do Texto*. 3. ed. São Paulo: Contexto, 2010.")
    linhas.append("- MARCUSCHI, Luiz Antônio. *Produção Textual, Análise de Gêneros e Compreensão*. São Paulo: Parábola Editorial, 2008.")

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
    temp_file = "temp_draft_lp_em_c21.md"
    dest_file = "content/medio/volume-unico/lingua-portuguesa/cap-21-tipologias-generos-discursivos/ebooks/em-lp-c21-obj1-tipologia-narrar-descrever-dissertar-injuncao-exercicios.md"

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

    print(f"🏆 SUCESSO: Capítulo 21 validado e salvo com sucesso em {dest_file}!")

if __name__ == "__main__":
    validar_e_gerar()

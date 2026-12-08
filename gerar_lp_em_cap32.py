# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 32: A Era da Desinformação: Pós-Verdade, Vieses Cognitivos e a Metodologia de Checagem de Fatos (Fact-Checking)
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
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O conceito de 'pós-verdade' (eleito palavra do ano pelo Dicionário Oxford em 2016) define circunstâncias nas quais:",
        "alternativas": {
            "a": "Os fatos objetivos têm menos influência na formação da opinião pública do que os apelos à emoção e às crenças pessoais.",
            "b": "A verdade científica absoluta foi finalmente alcançada por todos os seres humanos do planeta.",
            "c": "Os jornais impressos deixaram de existir por determinação das leis eleitorais internacionais.",
            "d": "As mentiras foram completamente eliminadas das redes sociais por novos algoritmos de inteligência artificial.",
            "e": "A filosofia platônica clássica tornou-se a única matéria obrigatória em todas as escolas públicas."
        },
        "gabarito": "a",
        "resolucao": "Pós-verdade descreve o ambiente comunicativo em que dados empíricos e comprovações científicas perdem relevância diante de convicções subjetivas, afetos ideológicos e preconceitos prévios."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "No modelo tripartite de 'desordem informacional' formulado por Claire Wardle e Hossein Derakhshan, a 'desinformação deliberada' (disinformation) caracteriza-se por:",
        "alternativas": {
            "a": "Informação comprovadamente falsa criada e disseminada de forma intencional para enganar, lucrar ou causar dano.",
            "b": "Um erro honesto e involuntário cometido por um repórter sem nenhuma intenção maldosa de enganar.",
            "c": "Uma informação verdadeira compartilhada em reuniões científicas fechadas de pesquisadores.",
            "d": "Um conto de fadas infantil que utiliza animais falantes para ensinar lições de moral às crianças.",
            "e": "Um poema barroco que utiliza trocadilhos sonoros e jogos de palavras conceptistas."
        },
        "gabarito": "a",
        "resolucao": "A desinformação deliberada (*disinformation*) reúne falsidade factual e dolo: é fabricada intencionalmente para manipular a opinião pública, obter vantagens financeiras ou difamar adversários."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Ainda segundo o modelo de Wardle e Derakhshan, quando uma pessoa repassa uma notícia falsa acreditando genuinamente que ela é verdadeira, sem dolo de prejudicar, ocorre:",
        "alternativas": {
            "a": "Informação incorreta involuntária (misinformation).",
            "b": "Má-informação de vingança (malinformation).",
            "c": "Espionagem militar governamental de Estado.",
            "d": "Infração ao Código de Trânsito Brasileiro.",
            "e": "Plágio de monografia acadêmica universitária."
        },
        "gabarito": "a",
        "resolucao": "A *misinformation* é o compartilhamento equivocado sem intenção deliberada de causar mal: o usuário compartilha por engano, ignorância ou preocupação com familiares, acreditando no boato."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O conceito de 'má-informação' (malinformation) refere-se a situações nas quais:",
        "alternativas": {
            "a": "Informações verdadeiras e reais são vazadas ou descontextualizadas de forma maldosa para destruir a reputação de alguém.",
            "b": "Histórias fictícias são publicadas em livros de literatura infantil para entretenimento de alunos.",
            "c": "Dados meteorológicos alertam com precisão sobre a chegada de chuvas e tempestades de verão.",
            "d": "Relatórios financeiros de empresas listadas na bolsa de valores são auditados com sucesso.",
            "e": "Cientistas descobrem a cura de uma doença infecciosa em testes laboratoriais controlados."
        },
        "gabarito": "a",
        "resolucao": "A *malinformation* baseia-se na realidade, mas com intenção perversa (ex.: vazamento criminoso de mensagens privadas íntimas fora de contexto para destruir a imagem pública da vítima)."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O 'viés de confirmação' (conceito da psicologia cognitiva estudado por Daniel Kahneman) consiste na tendência humana de:",
        "alternativas": {
            "a": "Buscar, interpretar e lembrar com facilidade informações que confirmam crenças prévias, ignorando evidências contrárias.",
            "b": "Duvidar de absolutamente tudo o que lê até conseguir comprovação matemática em laboratório.",
            "c": "Mudar de opinião política imediatamente a cada nova notícia lida em portais de notícias.",
            "d": "Acreditar apenas em informações escritas em línguas estrangeiras que não domina fluentemente.",
            "e": "Memorizar todas as placas de trânsito observadas durante uma viagem rodoviária de férias."
        },
        "gabarito": "a",
        "resolucao": "O viés de confirmação é uma armadilha mental: nosso cérebro adora ter razão e abraça notícias falsas que confirmam nossos preconceitos, descartando dados reais que nos contrariam."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP13",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A técnica de checagem denominada 'leitura lateral' (lateral reading), desenvolvida por pesquisadores da Universidade de Stanford, consiste em:",
        "alternativas": {
            "a": "Sair imediatamente da página duvidosa e abrir múltiplas abas no navegador para verificar o que fontes externas e confiáveis dizem sobre ela.",
            "b": "Ler o texto com a cabeça inclinada para o lado direito para exercitar os músculos do pescoço.",
            "c": "Examinar minuciosamente apenas a página inicial e a seção 'Sobre Nós' do próprio site suspeito.",
            "d": "Imprimir a notícia em folha de papel e girá-la em 90 graus no sentido horário antes da leitura.",
            "e": "Traduzir todas as palavras da página para o latim clássico antes de tomar qualquer decisão."
        },
        "gabarito": "a",
        "resolucao": "Checadores profissionais praticam a leitura lateral: em vez de se perderem no site suspeito (leitura vertical ingênua), abrem abas laterais para saber quem financia o site e qual a sua credibilidade na rede."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A 'busca reversa de imagens' é uma ferramenta tecnológica fundamental do fact-checking que permite ao usuário:",
        "alternativas": {
            "a": "Descobrir a origem primordial de uma fotografia, verificando em quais sites e datas ela foi publicada anteriormente na internet.",
            "b": "Inverter as cores de uma foto colorida transformando-a em uma gravura em preto e branco.",
            "c": "Excluir permanentemente todas as imagens gravadas na memória do telefone celular do usuário.",
            "d": "Criar desenhos animados tridimensionais a partir de comandos de voz em aparelhos domésticos.",
            "e": "Aumentar a velocidade da conexão de rede banda larga durante transmissões de vídeos ao vivo."
        },
        "gabarito": "a",
        "resolucao": "A busca reversa (Google Lens, TinEye) revela se uma foto antiga de uma guerra em outro país está sendo reciclada de forma mentirosa como se fosse um protesto recente no Brasil."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Agências pioneiras de checagem de fatos no Brasil (como Agência Lupa, Aos Fatos e Projeto Comprova) têm como missão institucional:",
        "alternativas": {
            "a": "Monitorar o discurso público e as redes, verificando a exatidão de dados e declarações e classificando-os com selos de checagem.",
            "b": "Prender preventivamente os cidadãos que compartilham boatos em grupos de mensagens familiares.",
            "c": "Cobrar mensalidades obrigatórias de todos os usuários cadastrados em redes sociais do país.",
            "d": "Determinar quais livros didáticos devem ser adotados pelas escolas de ensino fundamental.",
            "e": "Organizar os debates eleitorais transmitidos pelas emissoras de rádio comunitárias da capital."
        },
        "gabarito": "a",
        "resolucao": "As agências de fact-checking apuram dados objetivos com metodologia pública e transparente, conferindo etiquetas (Verdadeiro, Falso, Descontextualizado, Exagerado) ao debate público."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A 'descontextualização' é uma das estratégias mais recorrentes de desinformação. Ela ocorre quando:",
        "alternativas": {
            "a": "Uma imagem, vídeo ou declaração real e verdadeira é apresentada fora de seu contexto temporal, geográfico ou temático original para induzir ao erro.",
            "b": "Um texto é redigido sem o uso de verbos auxiliares no tempo pretérito mais-que-perfeito.",
            "c": "O autor de um artigo de opinião esquece de assinar seu nome completo ao término da página.",
            "d": "Um leitor lê uma notícia na tela de um computador instalado em um ambiente pouco iluminado.",
            "e": "Um jornal impresso publica receitas culinárias na mesma página dos classificados de veículos."
        },
        "gabarito": "a",
        "resolucao": "Descontextualizar é usar a verdade para mentir: pegar um vídeo de treinamento militar de 2015 e dizer que é 'invasão iminente acontecendo agora' é falsidade por manipulação de contexto."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O conceito psicológico de 'dissonância cognitiva', formulado por Leon Festinger, descreve:",
        "alternativas": {
            "a": "O desconforto psíquico vivenciado quando um indivíduo é confrontado com fatos ou evidências que contradizem frontalmente suas crenças consolidadas.",
            "b": "A incapacidade biológica do cérebro humano de reconhecer sons musicais emitidos por violinos.",
            "c": "O prazer imediato sentido por estudantes ao concluírem provas de matemática de vestibular.",
            "d": "A perda momentânea de memória decorrente da ingestão excessiva de água gelada no almoço.",
            "e": "A sensação de alívio experimentada ao terminar a leitura de um livro didático de gramática."
        },
        "gabarito": "a",
        "resolucao": "Dissonância cognitiva é o atrito desconfortável: para se livrar do incômodo de ver seu político favorito desmentido por provas incontestáveis, o indivíduo prefere dizer que 'a imprensa inventou o fato'."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Um indício típico de linguagem e formatação visual que frequentemente acompanha mensagens falsas em aplicativos de mensagens é:",
        "alternativas": {
            "a": "Tom alarmista com apelo à urgência ('recompartilhe antes que apaguem!'), excesso de pontos de exclamação e erros de grafia e concordância.",
            "b": "Linguagem sóbria e técnica acompanhada de links com notas metodológicas de universidades públicas.",
            "c": "Citação rigorosa de normas técnicas da ABNT com indicação de páginas e volumes consultados.",
            "d": "Ausência de adjetivos expressivos e apresentação equilibrada das declarações de múltiplos lados.",
            "e": "Publicação exclusiva no Diário Oficial da União com número de portaria ministerial registrado."
        },
        "gabarito": "a",
        "resolucao": "Mensagens de desinformação viral operam pela urgência emotiva: caixas altas, ameaças de censura imaginária ('URGENTE! A grande mídia não vai mostrar!'), apelo ao medo e sintaxe descuidada."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP13",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A sigla 'URL' (Uniform Resource Locator) refere-se ao endereço virtual de um site. A verificação cuidadosa da URL é importante na checagem porque:",
        "alternativas": {
            "a": "Sites propagadores de golpes e notícias falsas frequentemente clonam o visual de veículos sérios usando domínios parecidos (ex.: g1-noticia-urgente.com).",
            "b": "Permite descobrir o número da conta bancária particular dos diretores da empresa de notícias.",
            "c": "Garante a velocidade máxima da memória interna do aparelho de telefone móvel do usuário.",
            "d": "Obriga o navegador de internet a apagar todos os arquivos salvos na pasta de transferências.",
            "e": "Impede que o leitor visualize fotografias com resolução de imagem superior a dois megapixels."
        },
        "gabarito": "a",
        "resolucao": "Criminosos digitais e propagadores de desinformação criam sites espelho (*typosquatting*): imitam as cores e fontes de grandes jornais, alterando sutilmente a URL para ludibriar o leitor desatento."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O 'efeito de arrastamento' (bandwagon effect) no ambiente digital ocorre quando:",
        "alternativas": {
            "a": "As pessoas passam a acreditar em um boato simplesmente porque ele acumula milhares de curtidas e compartilhamentos nas redes.",
            "b": "Um caminhão de entrega de mercadorias quebra o motor no meio de uma avenida movimentada.",
            "c": "Os computadores de uma empresa são arrastados de uma sala para outra durante uma reforma.",
            "d": "Todos os usuários de uma rede social decidem cancelar suas contas particulares no mesmo dia.",
            "e": "Uma pessoa recusa-se terminantemente a ler qualquer notícia que tenha mais de cinco linhas."
        },
        "gabarito": "a",
        "resolucao": "O efeito manada faz crer que número de engajamento equivale a verdade: o usuário conclui ingenuamente que 'se um milhão de pessoas compartilharam, deve ser verdade'."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A respeito dos chamados 'deepfakes' (vídeos ou áudios ultrafalsificados gerados por inteligência artificial), é correto afirmar que:",
        "alternativas": {
            "a": "Utilizam redes neurais de aprendizado profundo para simular com realismo a voz, as feições e os gestos de pessoas reais dizendo coisas que nunca disseram.",
            "b": "São bonecos de madeira articulados utilizados em apresentações de teatro de fantoches infantil.",
            "c": "Representam desenhos feitos com lápis de cor em cadernos de rascunho de artes visuais escolares.",
            "d": "São gravações de fitas magnéticas analógicas realizadas durante a primeira guerra mundial europeia.",
            "e": "Podem ser detectados apenas por cães farejadores treinados pela guarda civil metropolitana."
        },
        "gabarito": "a",
        "resolucao": "Deepfakes representam a fronteira mais perigosa da desinformação: clonagem hiper-realista de voz e rosto que exige ferramentas periciais e checagem cruzada de contexto para desmascaramento."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O conceito de 'letramento midiático e informacional' (Media Literacy), promovido pela UNESCO e pela BNCC, visa capacitar o estudante para:",
        "alternativas": {
            "a": "Acessar, analisar criticamente, avaliar a credibilidade e produzir conteúdos midiáticos de forma ética e consciente.",
            "b": "Consertar placas de circuitos eletrônicos de televisores de tubo antigos sem auxílio técnico.",
            "c": "Trabalhar obrigatoriamente como apresentador de telejornal de emissoras comunitárias aos sábados.",
            "d": "Memorizar o nome de todos os atores de novelas transmitidas pelas emissoras brasileiras de televisão.",
            "e": "Impedir que outros membros de sua família assistam a canais de notícias na televisão a cabo."
        },
        "gabarito": "a",
        "resolucao": "Letramento midiático é vacina cognitiva: capacita o cidadão a navegar com segurança no ecossistema digital, discernindo fontes idôneas de manipulações e evitando a propagação cega de mentiras."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O 'princípio da falseabilidade' (formulado pelo filósofo da ciência Karl Popper) estabelece que uma teoria é verdadeiramente científica quando:",
        "alternativas": {
            "a": "Pode ser submetida a testes empíricos rigorosos que tenham a possibilidade potencial de refutá-la caso ela esteja errada.",
            "b": "É proclamada como dogma sagrado e inquestionável por um líder religioso de grande autoridade.",
            "c": "Foi publicada em um jornal impresso que circula em cidades com mais de um milhão de habitantes.",
            "d": "Agrada aos sentimentos pessoais de todos os membros de uma assembleia legislativa estadual.",
            "e": "Não pode ser compreendida por nenhum ser humano vivo na época de sua primeira formulação."
        },
        "gabarito": "a",
        "resolucao": "Para Popper, ciência não é certeza dogmática eterna; é abertura ao teste: se uma hipótese não pode ser testada e refutada por fatos do mundo, ela é dogma ou pseudociência, e não ciência."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em investigações de checagem de fatos, o que são os 'metadados' de um arquivo digital (como uma foto ou vídeo)?",
        "alternativas": {
            "a": "Dados técnicos ocultos no arquivo que informam o modelo da câmera, coordenadas de GPS, data e hora exata da captura original.",
            "b": "O preço em moeda corrente internacional cobrado pela empresa fabricante do aplicativo de edição.",
            "c": "O nome de batismo de todas as pessoas que aparecem ao fundo da imagem fotografada.",
            "d": "A quantidade de cores diferentes presentes na composição gráfica da moldura da foto.",
            "e": "As mensagens de texto trocadas pelo fotógrafo com seus familiares durante o momento do clique."
        },
        "gabarito": "a",
        "resolucao": "Metadados (dados EXIF) são as pegadas digitais da imagem: guardam quando, onde e com que câmera a foto foi batida, servindo de prova pericial decisiva para checar se o fato ocorreu onde dizem."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP13",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O hábito de ler apenas o título de uma postagem antes de compartilhá-la em redes digitais constitui uma das principais causas de propagação de boatos porque:",
        "alternativas": {
            "a": "Muitas manchetes usam títulos sensacionalistas chamativos ('clickbaits') que distorcem ou não correspondem ao conteúdo real da matéria.",
            "b": "A língua portuguesa é uma das línguas mais difíceis de serem lidas em telas de aparelhos eletrônicos.",
            "c": "Os títulos de matérias são sempre redigidos por pessoas que não sabem ler o restante do texto.",
            "d": "As redes sociais proíbem que os usuários cliquem em links de notícias durante o período noturno.",
            "e": "A leitura do corpo do texto descarrega a bateria dos aparelhos de telefone celular imediatamente."
        },
        "gabarito": "a",
        "resolucao": "Caça-cliques (*clickbait*) explora a preguiça do leitor: títulos bombásticos prometem escândalos falsos que o próprio texto desmente no terceiro parágrafo, vitimando quem repassa sem abrir o link."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A 'monetização da desinformação' refere-se ao modelo econômico pelo qual páginas de notícias falsas lucram por meio de:",
        "alternativas": {
            "a": "Receitas publicitárias digitais automáticas (AdSense/banners) geradas pelo alto volume de cliques e compartilhamentos de conteúdos sensacionalistas.",
            "b": "Doações diretas em dinheiro de governos estrangeiros registradas no Banco Central da República.",
            "c": "Cobrança de taxas de inscrição para os leitores que desejam participar de sorteios beneficentes.",
            "d": "Venda de livros didáticos de ensino médio impressos em gráficas particulares autorizadas.",
            "e": "Venda de ingressos para espetáculos de ópera encenados nos teatros municipais do país."
        },
        "gabarito": "a",
        "resolucao": "Desinformação é uma indústria bilionária: mentiras ultrajantes geram milhões de cliques; os cliques geram visualizações de anúncios; as redes de anúncios pagam aos criadores do boato."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Quando uma notícia utiliza fontes anônimas genéricas como 'segundo um médico amigo meu' ou 'cientistas de Harvard descobriram', sem citar nomes de pesquisadores ou links de pesquisas, a atitude prudente é:",
        "alternativas": {
            "a": "Desconfiar imediatamente, checar em agências idôneas e não repassar a mensagem até confirmação em veículos com credibilidade formal.",
            "b": "Repassar a mensagem com urgência para todos os contatos da lista telefônica para proteger a saúde de amigos.",
            "c": "Acreditar piamente, pois a Universidade de Harvard nunca comete erros em suas pesquisas científicas.",
            "d": "Comprar todos os medicamentos citados na mensagem nas farmácias do bairro mais próximo.",
            "e": "Enviar flores e cartas de agradecimento aos administradores do canal de mensagens instantâneas."
        },
        "gabarito": "a",
        "resolucao": "Fontes fantasmas ('médico de um hospital renomado', 'estudo de universidade famosa') sem nome, CRM ou link oficial são a assinatura clássica de boatos na área da saúde."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Análise de Aplicação e Mecanismos
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere o seguinte caso de circulação de conteúdo digital:\nDurante uma campanha de vacinação contra a poliomielite, circula em grupos de vizinhos um áudio gravado por uma mulher chorando, dizendo que seu sobrinho teve paralisia após tomar a gota e que 'um médico amigo avisou que o lote está contaminado'. O áudio não cita nomes, hospitais ou datas.\nÀ luz da metodologia de letramento midiático e da psicologia da desinformação, esse áudio é eficaz em enganar as pessoas porque:",
        "alternativas": {
            "a": "Apela diretamente para o gatilho emocional do medo e do instinto protetor parental, usando tom dramático intimista para contornar o pensamento analítico e estimular o repasse por aflição.",
            "b": "Apresenta dados laboratoriais incontestáveis autenticados pelo Ministério da Saúde e pela Anvisa.",
            "c": "Foi periciado por equipes forenses da polícia federal que atestaram a veracidade do sofrimento da mãe.",
            "d": "Utiliza termos em latim eclesiástico que demonstram autoridade espiritual perante os fiéis de igrejas.",
            "e": "Cumpre todas as normas da ABNT para apresentação de artigos científicos em congressos médicos."
        },
        "gabarito": "a",
        "resolucao": "A desinformação em saúde não opera pela razão, mas pelo sequestro emocional: o choro, o drama e a ameaça aos filhos pequenos desligam os filtros céticos das pessoas, provocando pânico e compartilhamento impulsivo."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP13",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Um estudante recebe uma notícia bombástica afirmando que 'o Supremo Tribunal Federal proibiu o uso da palavra mãe nas certidões de nascimento'. Em vez de repassar a mensagem, ele abre outra aba no navegador, digita os termos da notícia no Google e consulta os sites da Agência Lupa e do Fato ou Fake, constatando que se trata de uma mentira antiga já desmentida.\nO estudante aplicou com sucesso a estratégia de:",
        "alternativas": {
            "a": "Leitura lateral e checagem cruzada em agências de fact-checking profissionais independentes.",
            "b": "Censura prévia governamental com invasão de sistemas informáticos de tribunais de justiça.",
            "c": "Engenharia social maliciosa para roubo de dados bancários de servidores públicos federais.",
            "d": "Adesão cega à pós-verdade por recusar a leitura de comentários de usuários anônimos em redes.",
            "e": "Quebra de protocolo ético por não compartilhar a mensagem com seus contatos de escola."
        },
        "gabarito": "a",
        "resolucao": "O estudante executou o protocolo perfeito do cidadão letrado midiaticamente: leitura lateral e checagem em repositórios profissionais antes de qualquer ação, estancando a circulação do boato."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Analise a seguinte situação:\nUm vídeo curto de trinta segundos mostra uma multidão com bandeiras nas ruas, com a legenda: 'Avenida Paulista agora lotada exigindo o fechamento do Congresso! A mídia não mostra!'. Um checador realiza a busca reversa de frames do vídeo e descobre que as imagens foram gravadas em 2013 durante a comemoração do título da Copa Libertadores por um clube de futebol.\nEssa fraude caracteriza-se especificamente como:",
        "alternativas": {
            "a": "Descontextualização temporal e temática de imagens reais com adulteração de legenda para forjar um fato político inexistente.",
            "b": "Criação de um deepfake por inteligência artificial generativa com clonagem tridimensional de corpos.",
            "c": "Homenagem lírica dos torcedores de futebol aos parlamentares do congresso nacional.",
            "d": "Matéria investigativa jornalística premiada por sua precisão cronológica e fidelidade aos fatos.",
            "e": "Erro tipográfico involuntário na impressão dos ingressos da partida esportiva realizada."
        },
        "gabarito": "a",
        "resolucao": "O vídeo é autêntico (festa de futebol em 2013), mas o significado foi cirurgicamente falsificado pela legenda mentirosa. Essa reciclagem descontextualizada é uma das táticas mais fáceis e eficientes da desinformação."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A respeito da relação entre 'nível de escolaridade' e 'vulnerabilidade a fake news', pesquisas acadêmicas contemporâneas (como as de Dan Kahan e David Rand) demonstram que:",
        "alternativas": {
            "a": "Pessoas com alto grau de instrução e diplomas superiores também caem em desinformação quando a mentira coincide com sua identidade política e ideológica, usando sua inteligência para justificar a crença.",
            "b": "Apenas analfabetos caem em notícias falsas, visto que pessoas com diploma são imunes a vieses cognitivos.",
            "c": "Cientistas e professores universitários nunca compartilham dados falsos em suas redes sociais particulares.",
            "d": "A capacidade crítica depende unicamente do modelo de aparelho de telefone celular utilizado pelo usuário.",
            "e": "Estudantes do ensino médio são geneticamente programados para detectar fraudes sem necessidade de instrução."
        },
        "gabarito": "a",
        "resolucao": "O viés político sobrepuja a formação acadêmica: estudos mostram que indivíduos escolarizados utilizam suas habilidades intelectuais de forma enviesada (*motivated reasoning*) para defender a narrativa de sua tribo política."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Na teoria de Daniel Kahneman sobre os dois sistemas de pensamento (Sistema 1: rápido, intuitivo, emocional e automático; Sistema 2: devagar, analítico, reflexivo e com esforço cognitivo), a desinformação prolifera nas redes porque:",
        "alternativas": {
            "a": "As plataformas são projetadas para estimular o Sistema 1 (curtidas e compartilhamentos rápidos), enquanto a checagem de fatos exige a ativação lenta e trabalhosa do Sistema 2.",
            "b": "O cérebro humano não possui neurônios suficientes para realizar leituras em telas de cristal líquido.",
            "c": "O Sistema 2 impede que as pessoas sintam alegria ou empatia durante a navegação em redes digitais.",
            "d": "Os algoritmos de inteligência artificial conseguem desativar permanentemente o Sistema 1 de todos os usuários.",
            "e": "A leitura de livros clássicos ativa exclusivamente o sistema digestivo dos estudantes secundaristas."
        },
        "gabarito": "a",
        "resolucao": "O clique no 'compartilhar' leva 1 segundo (Sistema 1, emocional e impulsivo). Checar a fonte, abrir abas e ler a matéria inteira exige 5 minutos de esforço mental concentrado (Sistema 2, deliberativo)."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere o termo 'guerra cultural' e sua relação com a pós-verdade. Nesse ambiente de disputa polarizada, a verdade dos fatos é tratada pelos grupos em conflito como:",
        "alternativas": {
            "a": "Arma tática de propaganda: acolhe-se o que machuca o adversário político e rejeita-se como 'mentira da mídia' qualquer dado que desabone o próprio grupo.",
            "b": "Patrimônio sagrado imutável que deve ser preservado com auxílio de expedições arqueológicas.",
            "c": "Regra matemática irrecorrível respeitada por todos os parlamentares em plenário legislativo.",
            "d": "Poema modernista recitado em coro pelos cidadãos em praças públicas de grandes capitais.",
            "e": "Documento sigiloso arquivado nos cofres subterrâneos do Banco Mundial em Genebra."
        },
        "gabarito": "a",
        "resolucao": "Na guerra cultural da pós-verdade, o critério de valor não é 'isso é verdadeiro?', mas 'isso favorece o meu lado ou destrói o inimigo?'. A verdade converte-se em mera munição de trincheira ideológica."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP13",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Ao analisar uma imagem viral na internet que mostra uma praia brasileira com montanhas de lixo plástico, um internauta percebe que as placas de trânsito ao fundo têm inscrições em língua tailandesa.\nEssa observação atenta revela qual procedimento elementar de checagem visual?",
        "alternativas": {
            "a": "Análise de consistência contextual e pistas visuais internas (geolocalização e semiótica do cenário).",
            "b": "Uso de telescópios espaciais para medir a distância entre os continentes asiático e americano.",
            "c": "Invasão de servidores diplomáticos da embaixada da Tailândia para solicitação de passaportes.",
            "d": "Confirmação de que todas as praias do território brasileiro estão localizadas no sudeste asiático.",
            "e": "Violação de direitos autorais de fotógrafos especializados em esportes radicais marítimos."
        },
        "gabarito": "a",
        "resolucao": "Pistas visuais internas (idioma de placas, mão inglesa das ruas, modelos de tomadas elétricas, vegetação, clima) são os primeiros indícios fáticos que desmascaram fraudes grosseiras de localização."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "O conceito de 'Infodemia' (declarado pela Organização Mundial da Saúde durante a pandemia de Covid-19) refere-se:",
        "alternativas": {
            "a": "À sobrecarga avassaladora de informações, verdadeiras e falsas misturadas, que dificulta que as pessoas encontrem orientações de saúde confiáveis quando precisam.",
            "b": "A uma infecção biológica contagiosa transmitida por vírus que atacam as telas de telefones celulares.",
            "c": "À escassez absoluta de notícias e ao silêncio total dos meios de comunicação de massa no planeta.",
            "d": "À obrigatoriedade de os médicos publicarem suas receitas em formato de vídeos de dança em redes.",
            "e": "A um novo modelo de vacina sintética produzida unicamente com proteínas de vegetais orgânicos."
        },
        "gabarito": "a",
        "resolucao": "Infodemia é o dilúvio informacional tóxico: excesso de ruído, teorias da conspiração, boatos e meias-verdades que sufocam as orientações da ciência e custam vidas humanas em emergências sanitárias."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A frase 'Repassando como recebi, não custa avisar' é uma das mais utilizadas por propagadores involuntários de desinformação. O problema ético dessa atitude reside no fato de que:",
        "alternativas": {
            "a": "Transfere aos outros o ônus de uma checagem que cabia a quem compartilhou, ajudando a espalhar pânico ou mentiras com falsa sensação de isenção de culpa.",
            "b": "Comete crime militar inafiançável punido com expulsão imediata do território do município.",
            "c": "Garante ao remetente uma bonificação de pontos em programas de fidelidade de companhias aéreas.",
            "d": "Obriga o aplicativo de mensagens a deletar todas as fotografias gravadas na memória do aparelho.",
            "e": "Transforma o usuário em jornalista investigativo profissional diplomado pela associação de imprensa."
        },
        "gabarito": "a",
        "resolucao": "O 'não custa avisar' custa caro à sociedade: legitima a covardia de lavar as mãos e poluir o ecossistema informacional com alarmismos falsos sob a desculpa de boa intenção."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em debates sobre a ciência do clima, a circulação de notícias que afirmam que 'o aquecimento global é uma farsa inventada por cientistas para conseguir bolsas de estudo' apoia-se em qual falácia argumentativa clássica?",
        "alternativas": {
            "a": "Teoria conspiratória ad hominem, que ataca as motivações éticas de toda a comunidade científica sem apresentar dados empíricos que contestem o consenso climatológico mundial.",
            "b": "Silogismo categórico dedutivo irretocável comprovado pelas leis da termodinâmica clássica.",
            "c": "Argumento de autoridade baseado nas publicações oficiais dos relatórios do painel da ONU (IPCC).",
            "d": "Demonstração matemática pura calculada por computadores quânticos de laboratórios federais.",
            "e": "Uso de analogia poética refinada retirada de poemas da literatura barroca portuguesa."
        },
        "gabarito": "a",
        "resolucao": "Em vez de publicar pesquisas que desmintam o aumento de temperatura dos oceanos, a narrativa negacionista ataca a honra dos cientistas acusando-os de conspiração venal (falácia ad hominem / teoria conspiratória)."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A expressão 'Falso Equilíbrio' (Bothsidesism) ocorre na cobertura da imprensa quando o veículo:",
        "alternativas": {
            "a": "Dá o mesmo espaço e peso editorial a um fato cientificamente comprovado e a uma alegação anticientífica sem respaldo, criando a ilusão de que ambos possuem igual validade.",
            "b": "Mede o peso físico de duas edições de jornal em balanças de precisão de farmácias de manipulação.",
            "c": "Ouve dez especialistas da mesma faculdade para garantir que todos concordem com o mesmo parecer.",
            "d": "Proíbe a publicação de entrevistas com esportistas que praticam esportes de equilíbrio em corda bamba.",
            "e": "Publica matérias sobre economia na página de esportes e matérias de esportes na página de economia."
        },
        "gabarito": "a",
        "resolucao": "Dar 'os dois lados' entre astronomia e astrologia, ou entre eficácia de vacinas e terraplanismo, é falso equilíbrio: iguala o consenso rigoroso da ciência ao delírio obscurantista sob pretexto de falsa neutralidade."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP13",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere o seguinte selo de checagem atribuído por agências de fact-checking: 'DESCONTEXTUALIZADO'. Esse selo indica ao leitor que:",
        "alternativas": {
            "a": "A informação original é verdadeira, mas foi recortada, distorcida ou inserida em situação diferente para induzir a uma conclusão errônea.",
            "b": "A notícia é 100% verdadeira em todos os seus detalhes e deve ser adotada como política governamental.",
            "c": "O texto foi inventado integralmente por uma equipe de comediantes de circo para apresentações de humor.",
            "d": "O jornalista responsável pela matéria foi promovido ao cargo de editor executivo do periódico.",
            "e": "O jornal impresso onde a matéria saiu custa mais de dez reais nas bancas de revistas de aeroporto."
        },
        "gabarito": "a",
        "resolucao": "O selo 'Descontextualizado' alerta que o dado existe, mas o sentido foi pervertido: como mostrar uma fila de pessoas em banco em 2020 e dizer que é 'corrida bancária acontecendo hoje'."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A criação de 'perfis inautênticos' e redes de robôs (bots) em redes sociais tem como objetivo primário no ecossistema da desinformação:",
        "alternativas": {
            "a": "Simular artificialmente um apoio popular massivo a determinadas pautas, inflacionando hashtags para alcançar os tópicos mais comentados (Trending Topics).",
            "b": "Ajudar os estudantes de ensino médio a realizarem tarefas de casa de disciplinas de ciências exatas.",
            "c": "Limpar a caixa de entrada de correios eletrônicos de usuários idosos que esqueceram suas senhas.",
            "d": "Distribuir mensagens de bom dia com ilustrações de flores e pássaros para grupos de idosos.",
            "e": "Melhorar a segurança dos sistemas de controle de voo dos aeroportos de grande porte da capital."
        },
        "gabarito": "a",
        "resolucao": "Bots e fazendas de perfis falsos criam a ilusão de consenso (*astroturfing*): fazem parecer que milhões de pessoas reais estão indignadas com um assunto, quando são apenas códigos automatizados multiplicando ruído."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em uma mensagem viral sobre suposta fraude em urnas eletrônicas, afirma-se: 'Um programador anônimo gravou um vídeo provando a fraude, mas o vídeo foi proibido pelo tribunal e apagado da internet'.\nEssa formulação mobiliza qual estratégia discursiva típica de teorias da conspiração?",
        "alternativas": {
            "a": "A ausência de provas é convertida em 'prova' da conspiração, alegando censura oculta para justificar a falta de evidências materiais demonstráveis.",
            "b": "O rigor metodológico da perícia digital computacional auditada por auditores internacionais do MIT.",
            "c": "A apresentação de laudos periciais assinados por engenheiros com registro no Conselho Regional de Engenharia.",
            "d": "O respeito ao princípio da falseabilidade da ciência segundo os critérios da filosofia moderna.",
            "e": "A convocação pacífica dos cidadãos para participarem como mesários voluntários nas eleições."
        },
        "gabarito": "a",
        "resolucao": "Teorias conspiratórias são autorreferenciais e circulares: se não há provas, dizem que 'o sistema apagou as provas'; assim, a falta de evidências vira a confirmação mágica da conspiração."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A respeito do impacto da desinformação na saúde pública durante epidemias, a circulação de curas milagrosas falsas (como beber água sanitária ou ingerir altas doses de vitaminas) produz como consequência direta:",
        "alternativas": {
            "a": "Atraso na busca por tratamento médico comprovado, abandono de medidas preventivas eficazes e risco de intoxicação grave e morte de pacientes.",
            "b": "A cura imediata de todas as infecções virais em menos de vinte e quatro horas comprovada em laboratório.",
            "c": "A redução das filas de espera nos hospitais públicos em virtude da eficácia dos tratamentos caseiros.",
            "d": "A concessão automática de prêmios internacionais aos criadores das receitas compartilhadas.",
            "e": "O aumento da renda das famílias de baixa renda por economia de gastos com farmácias."
        },
        "gabarito": "a",
        "resolucao": "Fake news em saúde matam: o paciente crê no remédio mágico falso, abandona a vacina ou o hospital, e chega à UTI quando o quadro clínico já é irreversível."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A filósofa política Hannah Arendt, em seu ensaio 'Verdade e Política' (1967), antecipou a dinâmica da desinformação contemporânea ao escrever que o objetivo da mentira totalitária na esfera pública não é fazer as pessoas acreditarem em uma mentira específica, mas sim:",
        "alternativas": {
            "a": "Destruir a capacidade das pessoas de distinguirem entre o que é verdadeiro e o que é falso, instalando o cinismo absoluto de que tudo é mentira e ninguém merece confiança.",
            "b": "Obrigar todos os cidadãos a lerem jornais de língua inglesa durante as manhãs de domingo.",
            "c": "Garantir que a matemática seja ensinada com auxílio de jogos eletrônicos em todas as escolas.",
            "d": "Fazer com que todos os seres humanos passem a amar incondicionalmente os governantes estatais.",
            "e": "Eliminar o uso de dinheiro em papel e adotar exclusivamente moedas de ouro maciço no comércio."
        },
        "gabarito": "a",
        "resolucao": "Arendt foi profética: quando a sociedade é inundada por mentiras constantes, o resultado mais destrutivo não é a crença no boato X, mas a erosão do solo da verdade — o cidadão desiste da verdade e cai na apatia cínica."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP13",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Ao se deparar com uma notícia em um site de aparência visual profissional, qual é a atitude de maior maturidade metodológica antes de compartilhar o link?",
        "alternativas": {
            "a": "Checar quem é o responsável editorial, conferir se há expediente claro, verificar a data de publicação original e consultar se o mesmo fato foi noticiado por outros veículos com histórico de credibilidade.",
            "b": "Confiar plenamente na página porque o layout visual possui logotipo bonito e cores harmoniosas.",
            "c": "Copiar o texto e colar imediatamente no grupo de mensagens da família com um ponto de exclamação.",
            "d": "Acreditar na matéria contanto que ela confirme o que o leitor já pensava sobre o governo atual.",
            "e": "Exigir que o administrador do site envie uma cópia autenticada em cartório para a residência do leitor."
        },
        "gabarito": "a",
        "resolucao": "Sites falsos compram templates modernos e logotipos elegantes. O leitor crítico não se deslumbra com a casca: investiga o expediente, o histórico de apuração e a checagem lateral em fontes confiáveis."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A 'sátira ou paródia' (como matérias de jornais de humor, a exemplo do Sensacionalista) pode ser classificada como desordem informacional prejudicial quando:",
        "alternativas": {
            "a": "É descontextualizada e compartilhada como se fosse uma notícia real factual por pessoas que não perceberam o teor humorístico.",
            "b": "É publicada em cadernos de entretenimento identificados com selo de humor explícito.",
            "c": "Utiliza figuras de linguagem como a ironia e a hipérbole para divertir os leitores assinantes.",
            "d": "É encenada por atores cômicos em teatros municipais com venda autorizada de ingressos.",
            "e": "Faz piadas sobre o clima chuvoso das cidades do litoral durante as temporadas de verão."
        },
        "gabarito": "a",
        "resolucao": "O humor é legítimo e saudável; o problema surge quando a piada é recortada por desavisados (ou por oportunistas de má-fé) e repassada como fato real, gerando engano e pânico involuntário."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A respeito do papel dos algoritmos de engajamento das redes sociais na disseminação de fake news, estudos do Instituto de Tecnologia de Massachusetts (MIT) comprovaram que:",
        "alternativas": {
            "a": "Notícias falsas espalham-se 70% mais rápido e atingem um público muito maior do que notícias verdadeiras, porque a novidade bizarra e a indignação moral geram mais cliques e retenção de tela.",
            "b": "As notícias falsas são imediatamente apagadas pelos computadores em menos de um segundo após a postagem.",
            "c": "Os algoritmos das plataformas digitais foram programados com o único objetivo de ensinar história às crianças.",
            "d": "As notícias verdadeiras têm velocidade infinita nas redes sociais e impedem o surgimento de qualquer boato.",
            "e": "O engajamento dos usuários nas redes é medido unicamente por pesquisas de opinião por telefone fixo."
        },
        "gabarito": "a",
        "resolucao": "O estudo célebre de Vosoughi et al. (Science, 2018) demonstrou empiricamente: a mentira viaja mais rápido, mais longe e mais fundo que a verdade, alimentada pelo choque emotivo que maximiza o lucro das plataformas."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A 'vacinação psicológica' (ou técnica de prebunking) consiste em uma estratégia preventiva de combate à desinformação que atua:",
        "alternativas": {
            "a": "Ensinando antecipadamente às pessoas como funcionam as táticas e técnicas de manipulação e falácias mais comuns, para que elas consigam identificar o golpe antes de serem enganadas.",
            "b": "Injetando substâncias químicas biológicas na corrente sanguínea de todos os usuários de redes sociais.",
            "c": "Proibindo que os jovens tenham acesso a telefones celulares antes de completarem vinte e um anos de idade.",
            "d": "Obrigando os estudantes a memorizarem as capitais de todos os países do continente asiático.",
            "e": "Substituindo o uso de computadores por máquinas de datilografia manuais nas redações de jornal."
        },
        "gabarito": "a",
        "resolucao": "Prebunking (vacina cognitiva): em vez de desmentir depois que o estrago foi feito (debunking), expõe-se o truque antes — quando o usuário conhece a tática da falsa urgência e da vítima anônima, ele fica imune ao golpe."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resolução Detalhada em 2 Etapas Obrigatórias
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere o seguinte caso de circulação de desinformação no período eleitoral:\nUma imagem mostra um boletim de urna impresso de uma seção eleitoral isolada no exterior, com vitória de determinado candidato por ampla maioria. Uma postagem viral adiciona a legenda: 'Fraude desmascarada: urna prova vitória esmagadora com 90% dos votos, mas o sistema oficial diz que ele perdeu a eleição nacional! Compartilhe a verdade!'.\nAvalie a falácia lógica de amostragem e a metodologia que uma agência de fact-checking utiliza para desmentir essa alegação.",
        "alternativas": {
            "a": "A alegação comete a falácia de generalização apressada (tomar o resultado de uma única seção particular como se devesse refletir a totalidade de centenas de milhares de urnas do país); a agência demonstra a autenticidade do boletim local, mas contextualiza que a soma nacional dos votos computa todas as seções, desfazendo o boato de fraude.",
            "b": "A imagem foi totalmente gerada por computadores quânticos que clonaram a assinatura digital dos mesários da seção eleitoral.",
            "c": "A postagem está correta e comprova de forma irrefutável que a eleição presidencial foi matematicamente adulterada.",
            "d": "O boletim de urna exibido na foto pertence ao código tributário de um município do interior do estado.",
            "e": "A checagem conclui que as eleições devem ser anuladas com convocação imediata de novos alistamentos eleitorais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o mecanismo da desinformação: o papel fotografado é autêntico (boletim de urna real de uma seção específica que votou majoritariamente no candidato A), mas a conclusão é uma falácia de generalização indutiva absurda.\n- **Etapa 2:** Analisar a metodologia de checagem: a agência valida a existência daquele boletim, explica a matemática da totalização (um bairro ou cidade pode votar 90% em A enquanto o restante do país vota em B) e esclarece que o resultado isolado não anula a contagem global."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP13",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em um experimento de verificação de fatos, estudantes são desafiados a checar a alegação: 'Cientistas de uma universidade famosa provaram que o consumo de casca de banana cura diabetes em sete dias'.\nAponte a sequência metodológica rigorosa de leitura lateral e checagem científica que os estudantes devem seguir para refutar com autoridade o boato.",
        "alternativas": {
            "a": "1) Desconfiar da ausência de autoria e do tom milagroso; 2) Fazer leitura lateral buscando o nome da universidade em bases científicas (como PubMed/SciELO); 3) Consultar o posicionamento oficial da Sociedade Brasileira de Diabetes; 4) Verificar se agências de fact-checking já desmontaram o boato; 5) Concluir pela falsidade e ausência de comprovação clínica.",
            "b": "1) Comprar cascas de banana no supermercado; 2) Ingerir as cascas crus durante sete dias; 3) Postar o resultado em redes sociais; 4) Recomendar o consumo a parentes diabéticos; 5) Desistir de consultar médicos endocrinologistas.",
            "c": "1) Acreditar na mensagem se ela contiver fotos bonitas de bananas maduras; 2) Apagar todas as mensagens do telefone celular; 3) Denunciar as farmácias por venderem insulina; 4) Concluir que a ciência farmacêutica é inútil.",
            "d": "1) Pedir a opinião de amigos em grupos de bate-papo de jogos eletrônicos; 2) Sortear uma moeda para decidir se a notícia é verdadeira ou falsa; 3) Encaminhar para todos os contatos do telefone com ponto de exclamação.",
            "e": "1) Traduzir a receita para o francês; 2) Enviar para laboratórios da Europa por correio tradicional; 3) Aguardar vinte anos por uma resposta postal formal; 4) Desconsiderar qualquer matéria publicada na internet."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a promessa milagrosa: doenças crônicas complexas como diabetes não possuem 'cura mágica em 7 dias'; a linguagem sensacionalista já acende o sinal vermelho de perigo.\n- **Etapa 2:** Aplicar o rigor da leitura lateral: verificar bases médicas indexadas (PubMed), consultar a autoridade temática (Sociedade Brasileira de Diabetes) e recorrer a agências de checagem, fechando o cerco empírico contra a mentira prejudicial."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Matthew d'Ancona, em sua obra 'Pós-Verdade: a nova guerra contra os fatos em tempos de fake news', alerta que o maior perigo da pós-verdade para as democracias constitucionais reside:",
        "alternativas": {
            "a": "Na corrosão da confiança nas instituições mediadoras (imprensa livre, universidades, tribunais e comunidade científica), inviabilizando consensos mínimos sobre a realidade factual necessários à deliberação democrática.",
            "b": "Na queda nas vendas de jornais impressos em papel que prejudica os donos de bancas de revistas de calçadas.",
            "c": "No aumento do preço das conexões de internet fibra óptica cobrado pelas concessionárias privadas.",
            "d": "Na substituição de debates parlamentares por campeonatos mundiais de xadrez disputados pela internet.",
            "e": "Na proibição da publicação de livros de poesia moderna em feiras de literatura internacionais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a tese política de D'Ancona: a democracia pressupõe que as pessoas possam divergir profundamente sobre o que FAZER com a realidade, mas precisam concordar sobre QUAIS SÃO os fatos elementares da realidade.\n- **Etapa 2:** Avaliar a catástrofe da pós-verdade: quando cada grupo inventa sua própria realidade paralela e rejeita a imprensa, os cientistas e as urnas, a linguagem comum da cidadania é destruída, abrindo portas para o autoritarismo e a barbárie."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere o fenômeno da 'polarização algorítmica' e seu impacto na credibilidade de checagens de fatos. Quando uma agência de fact-checking desmente uma fake news venerada por uma ala ideológica fanatizada, os militantes dessa ala frequentemente reagem:",
        "alternativas": {
            "a": "Atacando a própria agência de checagem, acusando os checadores de parcialidade partidária para proteger sua dissonância cognitiva e manter a narrativa identitária intacta.",
            "b": "Agradecendo humildemente aos jornalistas pela correção e pedindo desculpas públicas a todos os seguidores.",
            "c": "Abandonando imediatamente as redes sociais e desinstalando os aplicativos de seus telefones celulares.",
            "d": "Depositando quantias em dinheiro nas contas das agências de checagem para financiar novos relatórios.",
            "e": "Matriculando-se em cursos de pós-graduação em filosofia da ciência em universidades federais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o mecanismo psicológico de defesa da crença: admitir que foi enganado machuca o ego do militante (*backfire effect* / efeito tiro pela culatra).\n- **Etapa 2:** Identificar a reação tática: em vez de aceitar as evidências da checagem, o indivíduo projeta a culpa no mensageiro ('os checadores são comprados'), preservando a ilusão de certeza e aprofundando o isolamento na sua bolha informacional."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Leia o seguinte período de um artigo de divulgação científica sobre letramento midiático:\n'O leitor maduro não é aquele que desconfia cinicamente de tudo como se o mundo fosse uma grande farsa orquestrada, mas aquele que desenvolve um ceticismo metodológico informado: sabe em quais instituições confiar, compreende os protocolos de apuração e validação por pares e sabe exigir evidências proporcionais à gravidade das afirmações apresentadas.'\nA distinção estabelecida pelo autor entre 'cinismo absoluto' e 'ceticismo metodológico' evidencia que:",
        "alternativas": {
            "a": "O ceticismo metodológico preserva a possibilidade do conhecimento e apoia-se em critérios racionais de validação institucional, enquanto o cinismo generalizado destrói a própria ideia de verdade e serve como combustível fértil para teorias conspiratórias.",
            "b": "O cinismo absoluto é a postura mais inteligente e científica que um estudante pode adotar perante as notícias.",
            "c": "Não há qualquer diferença entre cinismo e ceticismo, sendo termos perfeitamente equivalentes em epistemologia.",
            "d": "O ceticismo metodológico exige que o leitor recuse qualquer matéria que contenha números estatísticos.",
            "e": "O autor defende que as pessoas devem acreditar cegamente em tudo o que os influenciadores dizem na internet."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o perigo do cinismo: o cínico diz 'todo mundo mente, nada é real, jornais e cientistas são vendidos'. Esse vazio deixa a mente desprotegida para abraçar qualquer teoria da conspiração delirante.\n- **Etapa 2:** Valorizar o ceticismo metodológico (tradição cartesiana e popperiana): o cético criterioso duvida para buscar provas; ele confia no método, na transparência da apuração e na revisão por pares da comunidade científica."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em uma perícia sobre suposto áudio vazado de um governante negociando propina em uma sala de reuniões, peritos em fonética forense utilizam espectrogramas acústicos de voz e algoritmos de detecção de descontinuidades de frequência.\nEsses procedimentos periciais destinam-se a identificar:",
        "alternativas": {
            "a": "Cortes e edições de montagem na gravação original ou marcas espectrais sintéticas geradas por modelos de clonagem de voz por inteligência artificial (deepfake de voz).",
            "b": "O valor exato dos tributos devidos pela empresa de gravação aos cofres da fazenda pública estadual.",
            "c": "A temperatura ambiente e a umidade do ar da sala de reuniões no momento da conversa sigilosa.",
            "d": "A opinião pessoal do perito criminal sobre o partido político do governante gravado na fita.",
            "e": "O número de telefone celular de todas as pessoas que estavam presentes no prédio vizinho."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a mecânica do espectrograma: a voz humana possui microvariações contínuas de respiração, atrito das cordas vocais e reverberação acústica ambiente.\n- **Etapa 2:** Detectar anomalias de deepfake: algoritmos de voz sintética deixam 'costuras' matemáticas inaudíveis ao ouvido humano, mas flagrantes no espectrograma de frequência, permitindo desmascarar montagens e clonagens com rigor pericial."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP13",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere o fenômeno das 'notícias zumbis' na internet: boatos desmentidos anos atrás que voltam a circular ciclicamente em períodos eleitorais ou crises sociais.\nQual característica do ecossistema das redes digitais possibilita a sobrevivência contínua dessas notícias zumbis?",
        "alternativas": {
            "a": "A ausência de data visível em prints de redes sociais, a rotatividade de novos usuários sem memória histórica do fato e o incentivo algorítmico ao reengajamento de conteúdos que provocam fortes reações emocionais.",
            "b": "A obrigação legal de que os jornais republiquem as mesmas matérias a cada biênio eleitoral de acordo com o código eleitoral.",
            "c": "A intervenção de espíritos sobrenaturais que controlam os cabos submarinos de transmissão de fibra óptica.",
            "d": "A perda involuntária de memória de todos os jornalistas que trabalham em agências de checagem do país.",
            "e": "O pagamento de recompensas em moeda corrente aos usuários que conseguirem enganar os moderadores de conteúdo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Descrever o formato das notícias zumbis: geralmente circulam como prints recortados sem data, sem link e sem contexto, parecendo que acabaram de acontecer.\n- **Etapa 2:** Analisar a mecânica de propagação: como a mentira apela a medos atemporais (fraude em urnas, vacinas perigosas, ameaça às crianças), ela ressurge ciclicamente quando o clima social esquenta, capturando novas levas de cidadãos desavisados."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A filósofa brasileira Lúcia Santaella, em sua obra 'A pós-verdade é verdadeira ou falsa?', adverte que a pós-verdade não se reduz à simples mentira tradicional, mas representa:",
        "alternativas": {
            "a": "Um regime de crença hiper-reativo e tribal, alimentado pela cultura algorítmica das plataformas digitais, no qual a factualidade perde o poder regulador sobre as certezas subjetivas dos grupos de afinidade.",
            "b": "Um gênero poético inovador criado por autores modernistas para homenagear os avanços da engenharia naval.",
            "c": "A vitória definitiva da ciência sobre todas as formas de preconceito e ignorância na sociedade humana.",
            "d": "Um tipo de vírus biológico que se multiplica nas placas de circuitos de computadores quânticos.",
            "e": "A exigência de que todos os estudantes do ensino médio saibam programar em linguagens computacionais binárias."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a tese semiótica e comunicacional de Santaella: mentiras sempre existiram na história humana (propaganda de guerra, boatos medievais).\n- **Etapa 2:** Identificar a novidade da pós-verdade: a novidade é a infraestrutura digital algorítmica, que fecha as pessoas em bolhas de ressonância afetiva onde o dado factual perde totalmente o valor de ancoragem, prevalecendo a narrativa de pertencimento tribal."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em uma situação prática de fact-checking, o checador encontra um texto afirmando que 'a Organização Mundial da Saúde declarou o fim de todas as doenças respiratórias no mundo'. Ele busca o documento oficial no portal da OMS em língua inglesa e constata que a declaração real referia-se apenas ao término de uma emergência sanitária de saúde pública específica.\nO selo analítico correto atribuído pela agência de checagem a essa matéria é:",
        "alternativas": {
            "a": "'EXAGERADO' ou 'DISTORCIDO', pois o texto parte de um anúncio factual real da OMS, mas extrapola hiperbolicamente seu escopo para forjar uma conclusão falsa e irreal.",
            "b": "'VERDADEIRO', visto que qualquer encerramento de emergência equivale à erradicação total de todas as patologias.",
            "c": "'SÁTIRA HUMORÍSTICA', pois todas as declarações de organismos multilaterais possuem intenção cômica de entretenimento.",
            "d": "'SUBJETIVO', por depender unicamente do estado emocional de cada paciente que sofre de problemas pulmonares.",
            "e": "'CONFIDENCIAL', sendo vedada a divulgação pública do teor do documento pelos tratados diplomáticos de Genebra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a distância entre a fonte original e a manchete viral: a OMS anunciou o encerramento da ESPII (Emergência de Saúde Pública de Importância Internacional); o boato extrapolou para 'fim de todas as doenças'.\n- **Etapa 2:** Aplicar o selo técnico das agências: o selo 'Exagerado/Distorcido' aplica-se a informações que usam uma base real, mas hiperbolizam os dados a ponto de transformar uma vitória pontual em uma mentira monumental."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A respeito do 'efeito de verdade ilusória' (illusory truth effect), descoberto em experimentos de psicologia cognitiva por Hasher, Goldstein e Toppino, as pesquisas demonstram que:",
        "alternativas": {
            "a": "A repetição frequente de uma afirmação, mesmo que seja comprovadamente falsa, aumenta a probabilidade de as pessoas acreditarem que ela é verdadeira, em razão da facilidade cognitiva de processamento da memória.",
            "b": "O cérebro humano identifica mentiras com precisão matemática instantânea sem necessidade de reflexão.",
            "c": "As pessoas apenas acreditam em notícias que tenham sido ouvidas uma única vez de forma sussurrada.",
            "d": "A repetição de uma afirmação faz com que ela seja automaticamente apagada dos neurônios cerebrais.",
            "e": "Nenhum ser humano pode ser influenciado pela frequência com que ouve determinadas frases em seu cotidiano."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a fluência cognitiva: quando ouvimos uma frase pela primeira vez, o cérebro faz esforço analítico para processá-la; quando a ouvimos dez vezes, ela soa familiar.\n- **Etapa 2:** Analisar o perigo do efeito de verdade ilusória: o cérebro confunde 'familiaridade' com 'verdade'. É a base do aforismo atribuído à propaganda totalitária: 'uma mentira repetida mil vezes torna-se verdade'."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere o uso de 'títulos apelativos com clickbait' que usam lacunas de curiosidade:\n'VOCÊ NÃO VAI ACREDITAR NO QUE ESSE POLÍTICO FAMOSO FEZ DEPOIS DA VOTAÇÃO! VEJA O VÍDEO ANTES QUE SEJA TARDE!'.\nAo clicar no link, o internauta descobre que o político apenas foi a uma lanchonete comer um pastel com café.\nEsse tipo de manipulação do leitor tem como objetivo no ecossistema da web:",
        "alternativas": {
            "a": "Maximizar a taxa de cliques (CTR) e o tráfego da página para lucrar com anúncios programáticos, explorando o apetite emocional por escândalos sem entregar a revelação prometida.",
            "b": "Ensinar gastronomia popular tradicional aos jovens estudantes de culinária e hotelaria.",
            "c": "Prestar contas dos gastos com alimentação parlamentar perante a controladoria geral da união.",
            "d": "Combater o analfabetismo funcional por meio de exercícios de interpretação de textos jornalísticos.",
            "e": "Exigir que todas as lanchonetes da cidade passem a emitir cupons fiscais eletrônicos obrigatórios."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a anatomia do *clickbait*: explora a 'lacuna de curiosidade' (*curiosity gap*), omitindo o sujeito e a ação concreta e apelando para o choque artificial em caixa alta.\n- **Etapa 2:** Revelar a lógica econômica: o site não quer informar; quer o clique (o 'pageview') para faturar com anúncios exibidos na página, degradando a confiança pública na imprensa."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP13",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em uma oficina escolar de checagem, um grupo de estudantes investiga uma suposta capa da revista Veja com a manchete 'Cientistas afirmam que o oxigênio está acabando no planeta Terra'.\nQuais são os passos essenciais que comprovam de forma rápida se a capa foi forjada?",
        "alternativas": {
            "a": "Consultar o acervo digital oficial da revista no site da publicação, verificar a numeração da edição e a data, e comparar o tipo de fonte tipográfica e o alinhamento gráfico com o padrão visual autêntico da publicação.",
            "b": "Ligar para a polícia militar e exigir a evacuação imediata de todas as cidades do estado federativo.",
            "c": "Comprar balões de oxigênio hospitalar para estocar em quartos fechados em residências familiares.",
            "d": "Deixar de respirar durante trinta segundos para testar a qualidade do ar atmosférico ambiente.",
            "e": "Acreditar na capa se ela tiver sido impressa em papel brilhante de alta gramatura comercial."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Ir à fonte primária do acervo: todas as revistas e jornais tradicionais mantêm acervos históricos públicos de todas as suas capas publicadas.\n- **Etapa 2:** Analisar os elementos tipográficos e de paginação: capas falsas costumam usar fontes erradas, desalinhamentos grotescos de caixas de texto e números de edição que não correspondem à data indicada, denunciando a montagem amadora."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A teoria da 'Câmara de Eco' (Echo Chamber) no ciberespaço descreve um ambiente comunicativo no qual:",
        "alternativas": {
            "a": "As opiniões e crenças de um grupo são amplificadas e reforçadas pela repetição contínua no interior de um sistema fechado, enquanto vozes dissidentes são censuradas, ridicularizadas ou excluídas.",
            "b": "Os sons acústicos emitidos por instrumentos musicais ecoam com perfeição em salas de concertos sinfônicos.",
            "c": "Todos os usuários de redes sociais conversam amigavelmente e chegam a consensos universais perfeitos.",
            "d": "O silêncio absoluto reina em todas as salas de aula de ensino fundamental durante o horário de almoço.",
            "e": "Os aparelhos de rádio transmissores perdem o sinal quando operados no interior de túneis rodoviários."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a metáfora da 'câmara de eco': na câmara fechada, o próprio som do grupo bate nas paredes e volta multiplicado, parecendo que o mundo inteiro pensa daquela forma.\n- **Etapa 2:** Identificar a patologia cognitiva e informacional: quem vive na câmara de eco desaprende a lidar com o contraditório; qualquer pessoa que apresente dados divergentes é rotulada como 'inimiga' ou 'mentirosa'."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere a advertência do educador Neil Postman sobre a 'ecologia da mídia': as mudanças tecnológicas não são aditivas, mas ecológicas (uma nova tecnologia não apenas se soma à cultura anterior, mas altera todas as relações da cultura).\nAplicando esse princípio à emergência das redes sociais digitais, conclui-se que a crise da verdade contemporânea resulta de:",
        "alternativas": {
            "a": "Uma mutação estrutural profunda na ecologia da comunicação, na qual a quebra do monopólio dos mediadores tradicionais descentralizou a produção de discursos sem criar novos filtros de responsabilização ética pública.",
            "b": "Um defeito temporário na fabricação dos processadores de silício que será solucionado na próxima geração tecnológica.",
            "c": "A decisão voluntária de todos os professores de língua portuguesa de abandonarem o ensino de gramática formal.",
            "d": "A obrigatoriedade de que todos os cidadãos brasileiros tenham que possuir contas em plataformas digitais.",
            "e": "Uma conspiração secreta de engenheiros de telecomunicações para extinguir o alfabeto latino do ocidente."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o conceito de ecologia da mídia de Postman: colocar o smartphone na mão de 5 bilhões de pessoas não foi apenas 'adicionar' um telefone novo; revolucionou como a humanidade se informa, ama, odeia e faz política.\n- **Etapa 2:** Avaliar o descompasso contemporâneo: qualquer pessoa hoje tem poder de emissão em massa com alcance global, mas sem as responsabilidades legais, editoriais e éticas que antes regulavam a imprensa profissional."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A respeito do 'princípio de transparência metodológica' exigido pela Rede Internacional de Checagem de Fatos (International Fact-Checking Network - IFCN), as agências certificadas devem obrigatoriamente:",
        "alternativas": {
            "a": "Explicar passo a passo como o fato foi checado, disponibilizar os links de todas as fontes consultadas e tornar pública sua política de correções de eventuais erros cometidos pela equipe.",
            "b": "Manter todas as fontes em segredo absoluto para evitar que os leitores possam verificar os dados por si mesmos.",
            "c": "Declarar voto antecipado nos candidatos favoritos de seus diretores executivos durante as eleições gerais.",
            "d": "Cobrar taxas financeiras dos cidadãos que solicitarem a checagem de matérias publicadas em redes sociais.",
            "e": "Proibir que pesquisadores de universidades federais analisem os métodos de trabalho dos checadores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Consultar o Código de Princípios da IFCN: a credibilidade da checagem reside no 'método aberto' (reprodutibilidade).\n- **Etapa 2:** Confirmar as exigências de certificação: o leitor tem o direito de ver todas as fontes abertas, conferir os links, entender a matemática utilizada e exigir errata formal e transparente caso o checador tenha cometido um deslize."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em uma mensagem de áudio compartilhada durante uma crise de abastecimento, uma voz grave afirma:\n'Amigos caminhoneiros, acabei de sair de uma reunião com os generais do exército. As refinarias vão parar amanhã cedo e não vai ter comida nos mercados na semana que vem. Corram para os postos e estoquem combustível agora mesmo!'.\nSob o prisma dos gêneros da desordem informacional, esse áudio é um exemplo de:",
        "alternativas": {
            "a": "Boato apócrifo de pânico artificial com falsa autoridade militar, voltado a provocar corrida desenfreada a postos e desabastecimento real gerado pelo medo coletivo.",
            "b": "Boletim meteorológico oficial emitido pelo serviço de proteção ao voo da força aérea brasileira.",
            "c": "Relatório executivo auditado apresentado aos acionistas minoritários de refinarias de petróleo.",
            "d": "Poema modernista composto por caminhoneiros para celebrar a beleza das rodovias brasileiras.",
            "e": "Instrução técnica de engenharia mecânica para troca de óleo de motores a combustão interna."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a retórica do boato: fonte sem nome ('uma voz anônima'), apelo a falsas autoridades de alto escalão ('reunião com generais') e indução à histeria imediata ('corram e estoquem').\n- **Etapa 2:** Apontar a profecia autorrealizável (*self-fulfilling prophecy*): o combustível não ia faltar, mas quando 100 mil pessoas correm aos postos no mesmo dia por pânico causado pelo áudio falso, o combustível acaba de verdade, fabricando a crise que o boato anunciou."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP13",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Considere o termo 'Agnotologia' (campo de estudos fundado pelos historiadores da ciência Robert Proctor e Londa Schiebinger). A agnotologia investiga cientificamente:",
        "alternativas": {
            "a": "A produção deliberada, estratégica e cultural da ignorância e da dúvida (como as campanhas da indústria do tabaco para criar falsa dúvida sobre o câncer e as campanhas petroleiras contra a ciência do clima).",
            "b": "A quantidade de água potável consumida pelos animais ruminantes durante as estações de seca prolongada.",
            "c": "O desenvolvimento de novos materiais cerâmicos utilizados na construção de foguetes espaciais.",
            "d": "A gramática descritiva dos dialetos regionais falados pelos habitantes das ilhas do oceano pacífico.",
            "e": "A história da cunhagem de moedas de prata durante o império romano clássico na bacia do mediterrâneo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir a Agnotologia (estudo da ignorância induzida): a ignorância muitas vezes não é falta espontânea de estudo; é fabricada como produto de mercado por grupos de interesse.\n- **Etapa 2:** Ilustrar o caso clássico: memorandos internos da indústria do tabaco nos anos 1950 diziam textualmente 'A dúvida é o nosso produto'. Ao financiar pseudocientistas para dizer que 'não há certeza sobre fumo e câncer', atrasaram regulações por 40 anos."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "A respeito do 'Efeito Dunning-Kruger' na psicologia da desinformação, esse fenômeno cognitivo descreve a tendência de indivíduos com pouco conhecimento sobre um assunto complexo:",
        "alternativas": {
            "a": "Superestimarem desmedidamente sua própria competência, acreditando saber mais do que especialistas e rejeitando com arrogância pareceres científicos consolidados.",
            "b": "Reconhecerem com humildade suas limitações e buscarem cursos de capacitação técnica em universidades públicas.",
            "c": "Cederem sempre a vez de falar para que os cientistas mais experientes emitam seus pareceres na televisão.",
            "d": "Sofrerem de perda de memória imediata sempre que consultam livros didáticos de física quântica.",
            "e": "Desistirem voluntariamente de expressar opiniões em grupos de mensagens de aplicativos familiares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a curva de Dunning-Kruger: a ignorância gera confiança com mais frequência do que o conhecimento. Quem leu 3 postagens no WhatsApp acha que 'desvendou a virologia mundial'.\n- **Etapa 2:** Avaliar o perigo no debate público: o indivíduo ignora a própria ignorância, sentindo-se plenamente autorizado a desqualificar médicos e cientistas que dedicaram 40 anos de vida ao estudo rigoroso da matéria."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Em um julgamento histórico sobre a disseminação de fake news e desinformação no Brasil, o Supremo Tribunal Federal assentou que a garantia constitucional da liberdade de expressão:",
        "alternativas": {
            "a": "Não abrange a liberdade de cometer crimes contra as instituições democráticas, difamar com mentiras orquestradas ou incitar a violência e o ódio contra grupos sociais.",
            "b": "Permite que qualquer pessoa possa publicar mentiras sem nunca poder ser responsabilizada perante as leis civis e penais.",
            "c": "Obriga o fechamento definitivo de todos os portais de checagem de fatos mantidos por jornalistas independentes.",
            "d": "Confere imunidade diplomática internacional a todos os influenciadores digitais cadastrados no país.",
            "e": "Proíbe a atuação da justiça eleitoral na fiscalização de gastos de campanhas publicitárias de candidatos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Consultar a jurisprudência constitucional brasileira e internacional: nenhum direito fundamental é absoluto (não existe direito à destruição da democracia).\n- **Etapa 2:** Confirmar os limites constitucionais: a liberdade de manifestação do pensamento é plena, mas responde civil e criminalmente pelos abusos cometidos, não servindo de escudo para calúnias, golpes e ameaças criminosas."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "desinformacao-pos-verdade-metodologia-checagem",
        "enunciado": "Ao concluir os estudos sobre a Era da Desinformação e o Fact-Checking no Ensino Médio, o estudante deve compreender que o antídoto mais eficaz contra a corrosão da esfera pública reside:",
        "alternativas": {
            "a": "Na combinação entre fortalecimento do jornalismo investigativo profissional, regulação democrática e transparente das plataformas digitais e promoção contínua do letramento midiático cidadão nas escolas.",
            "b": "Na proibição do acesso à internet para todos os cidadãos brasileiros que não possuam títulos de doutorado.",
            "c": "Na criação de um ministério governamental da verdade com poderes absolutos para censurar todas as opiniões discordantes.",
            "d": "Na extinção de todas as leis e tribunais de justiça para permitir que as redes sociais decidam os rumos do país.",
            "e": "Na adoção obrigatória de cartas escritas em papel jornal como único meio de comunicação admitido pela constituição."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a complexidade sistêmica do problema: a desinformação não se resolve com uma única canetada mágica nem com censura autoritária de Estado.\n- **Etapa 2:** Confirmar a tríade democrática: a solução envolve 1) imprensa forte e plural que investigue com independência; 2) transparência algorítmica e responsabilização das big techs; 3) educação para os multiletramentos, formando cidadãos críticos imunes à manipulação."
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
    print(f"Distribuição de Gabarito Cap 32: {contagem}")
    
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "A Era da Desinformação: Pós-Verdade, Vieses Cognitivos e a Metodologia de Checagem de Fatos (Fact-Checking)"')
    md.append('ebook_fonte: "em-lp-c32-obj1-desinformacao-pos-verdade-metodologia-checagem.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP03, EM13LP05, EM13LP12, EM13LP13"')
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
    md.append("- D'ANCONA, Matthew. Pós-verdade: a nova guerra contra os fatos em tempos de fake news. Tradução de Carlos Alberto Medeiros. Barueri: Faro Editorial, 2018.")
    md.append("- KAHNEMAN, Daniel. Rápido e devagar: duas formas de pensar. Tradução de Cássio de Arantes Leite. Rio de Janeiro: Objetiva, 2012.")
    md.append("- SANTAELLA, Lúcia. A pós-verdade é verdadeira ou falsa? São Paulo: Estação das Letras e Cores, 2018.")
    md.append("- WARDLE, Claire; DERAKHSHAN, Hossein. Desordem da informação: em direção a uma estrutura interdisciplinar para pesquisa e formulação de políticas. Estrasburgo: Conselho da Europa, 2017.")
    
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
    draft_path = "temp_draft_lp_em_c32.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-32-pos-verdade-fake-news-fact-checking/ebooks/em-lp-c32-obj1-desinformacao-pos-verdade-metodologia-checagem-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador oficial falhou com exit code {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 32 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 09
Objeto: A Grande Reportagem: Enquadramento Investigativo, Polifonia, Recursos Multissemióticos e Análise de Infográficos Digitais
Habilidades BNCC: EF67LP08, EF07LP01, EF69LP06, EF69LP07
"""

import sys
import difflib
import re

gabaritos = [
    # 01-05
    'A', 'B', 'C', 'D', 'E',
    # 06-10
    'B', 'C', 'D', 'E', 'A',
    # 11-15
    'C', 'D', 'E', 'A', 'B',
    # 16-20
    'D', 'E', 'A', 'B', 'C',
    # 21-25
    'E', 'A', 'B', 'C', 'D',
    # 26-30
    'A', 'C', 'E', 'B', 'D',
    # 31-35
    'B', 'D', 'A', 'C', 'E',
    # 36-40
    'C', 'E', 'B', 'D', 'A',
    # 41-45
    'D', 'A', 'C', 'E', 'B',
    # 46-50
    'E', 'B', 'D', 'A', 'C',
    # 51-55
    'A', 'B', 'D', 'C', 'E',
    # 56-60
    'E', 'D', 'C', 'B', 'A'
]

counts = {k: gabaritos.count(k) for k in 'ABCDE'}
assert counts == {'A': 12, 'B': 12, 'C': 12, 'D': 12, 'E': 12}, f"Desbalanceado: {counts}"

raw_questions = [
    # -------------------------------------------------------------
    # BÁSICO (Q01 - Q20)
    # -------------------------------------------------------------
    # Q01 (A)
    (
        "Como se caracteriza o gênero jornalístico da Grande Reportagem em relação à notícia rápida?",
        [
            "Gênero de fôlego longo que investiga causas, consequências e histórias humanas com profundidade.",
            "Texto curto e urgente que relata um acontecimento imediato sem qualquer análise.",
            "Poema satírico que critica a rotina dos cidadãos da cidade por meio de rimas.",
            "Documento oficial assinado por juízes para determinar a prisão de criminosos.",
            "Manual técnico que explica o conserto de máquinas fotográficas digitais."
        ],
        "A grande reportagem distingue-se da notícia pelo tempo dilatado de apuração e investigação aprofundada dos fatos."
    ),
    # Q02 (B)
    (
        "O que significa dizer que uma reportagem possui caráter 'polifônico'?",
        [
            "Que foi transmitida por aparelhos de rádio antigos com interferência sonora.",
            "Que reúne múltiplas vozes sociais, como especialistas, vítimas, autoridades e cidadãos.",
            "Que o texto foi escrito sem parágrafos nem pontuação sintática.",
            "Que a matéria foi elaborada exclusivamente pela opinião isolada do editor-chefe.",
            "Que o repórter proibiu a inclusão de fotografias na publicação impressa."
        ],
        "Polifonia (do grego 'muitas vozes') refere-se à presença equilibrada de diversos pontos de vista sobre o mesmo assunto."
    ),
    # Q03 (C)
    (
        "Como o leitor reconhece o uso do discurso direto nas declarações de entrevistados em uma reportagem?",
        [
            "Pelo uso de letras minúsculas no início dos nomes próprios de pessoas.",
            "Pela ausência de verbos de elocução em todas as frases do período.",
            "Pelo emprego de aspas delimitando a fala literal dita pelo entrevistado.",
            "Pelo uso exclusivo de termos em línguas estrangeiras arcaicas.",
            "Pela obrigatoriedade de grifar todas as palavras em vermelho escuro."
        ],
        "O discurso direto reproduz fielmente as palavras da fonte entre aspas acompanhadas por verbo de dizer."
    ),
    # Q04 (D)
    (
        "Ao contrário do discurso direto, como se estrutura o discurso indireto na voz do repórter?",
        [
            "O repórter copia a fala idêntica sem colocar nenhuma pontuação.",
            "O repórter grava o áudio da pessoa e publica sem transcrever nada.",
            "O repórter inventa uma conversa imaginária para agradar ao leitor jovem.",
            "O repórter parafraseia com suas próprias palavras o conteúdo informado pela fonte.",
            "O repórter utiliza apenas desenhos e caricaturas para expor a fala."
        ],
        "No discurso indireto, o jornalista resume ou expressa o sentido da fala da fonte usando sua própria voz textual."
    ),
    # Q05 (E)
    (
        "O que é um 'lide narrativo' no início de uma grande reportagem?",
        [
            "A lista de assinantes do jornal impresso em ordem alfabética.",
            "O sumário com os preços dos anúncios comerciais da revista semanal.",
            "A página final que traz as correções dos erros da edição anterior.",
            "Uma fórmula matemática utilizada para calcular o número de leitores diários.",
            "Uma introdução em tom de história que descreve uma cena marcante ou personagem real."
        ],
        "Diferente da notícia clássica, a grande reportagem costuma abrir com um lide em tom narrativo e descritivo envolvente."
    ),
    # Q06 (B)
    (
        "Qual é o papel dos infográficos integrados às páginas de uma grande reportagem?",
        [
            "Preencher espaços em branco quando o repórter não consegue escrever o texto.",
            "Traduzir dados estatísticos, mapas e processos complexos de forma visual e intuitiva.",
            "Substituir todos os títulos por ilustrações cômicas e caricatas.",
            "Aumentar o valor das assinaturas digitais por conter animações sonoras.",
            "Excluir os leitores que preferem a leitura linear dos jornais clássicos."
        ],
        "Os infográficos associam linguagem verbal e não verbal para facilitar a compreensão imediata de dados densos."
    ),
    # Q07 (C)
    (
        "Por que o repórter inclui depoimentos de especialistas acadêmicos em sua apuração jornalística?",
        [
            "Para criar polêmicas artificiais nas redes sociais dos patrocinadores.",
            "Para cumprir uma exigência de patrocínio de empresas multinacionais.",
            "Para conferir autoridade técnica, credibilidade científica e rigor analítico aos fatos.",
            "Para diminuir o tamanho dos parágrafos de introdução histórica da matéria.",
            "Para evitar que cidadãos comuns possam expressar seus sentimentos reais."
        ],
        "A fala de peritos e cientistas atua como argumento de autoridade, embasando as análises técnicas da matéria."
    ),
    # Q08 (D)
    (
        "Em uma reportagem sobre saneamento básico, qual destes elementos representa um recurso multissemiótico?",
        [
            "O ponto final colocado no encerramento de cada parágrafo.",
            "O papel sulfite utilizado na impressão física do jornal comunitário.",
            "A caneta esferográfica que o jornalista utilizou durante a entrevista.",
            "Um mapa temático colorido mostrando as regiões sem acesso à água tratada.",
            "O crachá de identificação funcional pendurado no pescoço do fotógrafo."
        ],
        "Recursos multissemióticos combinam diferentes sistemas de signos, como mapas, cores, fotos e gráficos estatísticos."
    ),
    # Q09 (E)
    (
        "Qual verbo de elocução expressa maior neutralidade ao introduzir a fala de uma autoridade pública?",
        [
            "admitiu",
            "confessou",
            "desabafou",
            "insinuou",
            "afirmou"
        ],
        "'Afirmou' ou 'disse' expressa postura neutra; verbos como 'confessou' ou 'admitiu' carregam juízos de culpa prévia."
    ),
    # Q10 (A)
    (
        "O que define o conceito de 'enquadramento' (ou framing) no jornalismo investigativo?",
        [
            "A escolha do ângulo ou perspectiva pela qual o fato será investigado e narrado.",
            "A moldura de madeira utilizada para pendurar a reportagem premiada na parede.",
            "A quantidade exata de fotografias que cabem na capa de uma revista semanal.",
            "A proibição de entrevistar pessoas de classes sociais menos favorecidas.",
            "O tamanho em centímetros da coluna reservada ao editorial do jornal."
        ],
        "O enquadramento é o prisma analítico escolhido pelo jornalista para abordar determinado tema na sociedade."
    ),
    # Q11 (C)
    (
        "Em uma matéria investigativa sobre enchentes, ouvir os moradores atingidos cumpre o papel ético de:",
        [
            "Atrair anúncios de empresas de seguros contra desastres urbanos.",
            "Substituir o trabalho de socorro da defesa civil e dos bombeiros locais.",
            "Dar voz à dimensão humana do problema, mostrando o impacto cotidiano das perdas.",
            "Tornar o texto mais longo para justificar o preço da publicação em banca.",
            "Impedir que engenheiros possam emitir pareceres sobre as obras pluviais."
        ],
        "Ouvir as vítimas valoriza o drama real e aproxima o leitor da realidade vivida pela comunidade afetada."
    ),
    # Q12 (D)
    (
        "Qual é a diferença entre uma notícia sobre um incêndio e uma grande reportagem sobre o mesmo evento?",
        [
            "A notícia investiga a história dos bombeiros e a reportagem só relata o número de feridos.",
            "A notícia é publicada em livros de ficção e a reportagem em jornais de bairro.",
            "A notícia é sempre ilustrada por charges e a reportagem por poemas épicos rimados.",
            "A notícia informa o que aconteceu na hora; a reportagem investiga causas, leis e fiscalizações.",
            "Não existe nenhuma diferença entre os dois gêneros em nenhum veículo de imprensa."
        ],
        "A notícia foca no acontecimento imediato; a reportagem aprofunda as raízes do problema e as falhas estruturais."
    ),
    # Q13 (E)
    (
        "No discurso direto, qual sinal de pontuação costuma introduzir a citação exata da fala da fonte?",
        [
            "Ponto de interrogação.",
            "Ponto e vírgula.",
            "Reticências continuadas.",
            "Parênteses simples curvos.",
            "Dois-pontos seguidos de aspas."
        ],
        "A estrutura padrão do discurso direto em textos jornalísticos utiliza dois-pontos e abertura de aspas."
    ),
    # Q14 (A)
    (
        "Identifique a opção em que a fala de uma autoridade foi inserida em discurso indireto:",
        [
            "O secretário municipal garantiu que as obras de contenção terão início no próximo mês.",
            "O secretário municipal declarou: 'As obras de contenção terão início no próximo mês'.",
            "'As obras de contenção terão início no próximo mês', garantiu o secretário municipal.",
            "— As obras de contenção terão início no próximo mês — afirmou o secretário à imprensa.",
            "'Iniciaremos tudo no próximo mês', ressaltou em tom enfático o secretário de obras."
        ],
        "O discurso indireto utiliza oração subordinada integrante ('garantiu que...') sem o emprego de aspas."
    ),
    # Q15 (B)
    (
        "O que representa a legenda de uma fotojornalismo em uma grande reportagem?",
        [
            "Um texto poético com versos rimados sobre a beleza da luz solar.",
            "Um texto explicativo curto que contextualiza quem, onde e quando a imagem foi registrada.",
            "A biografia completa do inventor da máquina fotográfica empregada no registro.",
            "Uma crítica negativa aos profissionais que trabalham na redação do jornal.",
            "Um anúncio publicitário de lentes fotográficas importadas da Europa."
        ],
        "A legenda ancora o sentido da imagem, situando o leitor sobre a cena e garantindo a veracidade do registro."
    ),
    # Q16 (D)
    (
        "Por que as reportagens investigativas utilizam dados estatísticos oficiais em suas matérias?",
        [
            "Para tornar a leitura cansativa e afastar os leitores menos concentrados.",
            "Para substituir os depoimentos de personagens humanas reais da matéria.",
            "Para demonstrar habilidades matemáticas avançadas da equipe de diagramação.",
            "Para conferir solidez factual e evidenciar que o problema não é um caso isolado.",
            "Para cumprir uma determinação dos sindicatos de gráficos e editores de arte."
        ],
        "Estatísticas comprovam a abrangência coletiva do fenômeno, respaldando as denúncias com base em evidências."
    ),
    # Q17 (E)
    (
        "Qual é a atitude esperada de um leitor crítico ao ler uma reportagem de grande circulação?",
        [
            "Acreditar cegamente em tudo sem questionar quem financiou a publicação.",
            "Compartilhar a manchete nas redes sem conferir o conteúdo dos parágrafos.",
            "Repassar mensagens alarmistas imediatamente para seus grupos de contatos.",
            "Recusar a leitura de qualquer gráfico por considerar números irrelevantes.",
            "Verificar as fontes citadas, comparar versões e analisar a coerência dos dados expostos."
        ],
        "A leitura crítica exige checagem de fontes, percepção de enquadramentos e avaliação do rigor informativo."
    ),
    # Q18 (A)
    (
        "Em relação à temporalidade, como a Grande Reportagem se comporta em comparação à Notícia?",
        [
            "Possui maior durabilidade e permanência, pois analisa questões estruturais da sociedade.",
            "Fica obsoleta e perde o interesse em menos de duas horas após o lançamento.",
            "Só pode ser lida durante os finais de semana por ser mais extensa.",
            "Desaparece da memória social assim que outro fato imediato ocorre.",
            "Não tem nenhuma ligação com o tempo cronológico por ser um texto de pura ficção."
        ],
        "Grandes reportagens mantêm interesse histórico e analítico por meses ou anos devido ao seu fôlego investigativo."
    ),
    # Q19 (B)
    (
        "O que chamamos de 'infotenimento' (infotainment) no design de dados jornalísticos?",
        [
            "A utilização de papel ecológico de alta gramatura na impressão de jornais.",
            "O risco de transformar informações sérias em mero espetáculo visual superficial.",
            "A proibição do uso de tabelas matemáticas em revistas destinadas a adolescentes.",
            "A realização de concursos de desenho livre entre os repórteres investigativos.",
            "A criação de jogos eletrônicos que não possuem ligação com a realidade fática."
        ],
        "O infotenimento ocorre quando a busca por entretenimento e atratividade visual compromete o rigor da apuração."
    ),
    # Q20 (C)
    (
        "Por que o jornalista deve ouvir o 'outro lado' ao realizar denúncias contra uma instituição?",
        [
            "Para receber gratificações financeiras das duas partes envolvidas no processo.",
            "Para aumentar o volume de texto impresso e cobrar mais caro por anúncio de página.",
            "Para cumprir o princípio ético do contraditório, assegurando imparcialidade e equilíbrio.",
            "Para evitar que a matéria seja lida por advogados especializados em direito cível.",
            "Para converter a denúncia em uma peça publicitária de promoção institucional mútua."
        ],
        "O contraditório é pilar ético do bom jornalismo, permitindo que os citados apresentem sua versão dos fatos."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Analise: (1) 'O acusado declarou que agiu em legítima defesa' e (2) 'O acusado alegou que agiu em legítima defesa'. O verbo 'alegou':",
        [
            "Confirma com certeza absoluta que a versão do réu é verdadeira.",
            "Elimina qualquer dúvida jurídica sobre a inocência do depoente na causa.",
            "Representa uma falha gramatical grave de regência de verbo transitivo.",
            "Transforma a matéria jornalística em um poema épico sobre justiça.",
            "Sinaliza distanciamento crítico do repórter, indicando que a versão ainda não foi comprovada."
        ],
        "O verbo de elocução 'alegar' expressa reserva do jornalista em relação à veracidade incontestável da afirmação."
    ),
    # Q22 (A)
    (
        "Em uma matéria sobre poluição marinha, o repórter abre com a rotina de um pescador artesanal. Esse recurso visa:",
        [
            "Humanizar o tema abstrato por meio de um lide narrativo com personagem empático.",
            "Demonstrar que a poluição afeta unicamente pessoas idosas em praias desertas.",
            "Desviar a atenção dos leitores para que não percebam a falta de dados estatísticos.",
            "Substituir os relatórios dos oceanógrafos pela crença popular local.",
            "Criticar a atividade da pesca tradicional em benefício das frotas industriais."
        ],
        "O lide centrado em um indivíduo real cria identificação afetiva no leitor, humanizando o problema ecológico."
    ),
    # Q23 (B)
    (
        "Como a presença de um infográfico interativo beneficia o leitor na versão digital de uma reportagem?",
        [
            "Impedindo que o usuário precise ler os textos escritos pelo jornalista.",
            "Permitindo explorar diferentes camadas de dados de acordo com seu próprio interesse e ritmo.",
            "Eliminando a necessidade de conexão à internet para acessar as páginas do site.",
            "Substituindo todas as fotografias reais por ilustrações geradas aleatoriamente.",
            "Obrigando o usuário a responder a questionários escolares para avançar na leitura."
        ],
        "A infografia digital interativa oferece navegação não linear por camadas ricas de informações e filtros personalizados."
    ),
    # Q24 (C)
    (
        "Qual é o impacto ético de suprimir as aspas em uma declaração e alterar as palavras da fonte sem autorização?",
        [
            "Aumenta a elegância do texto ao corrigir termos populares e gírias regionais.",
            "Permite ao repórter concorrer a prêmios literários de ficção contemporânea.",
            "Viola a integridade do depoimento, podendo distorcer o sentido pretendido pela fonte.",
            "Economiza espaço gráfico nas páginas impressas das edições de grande circulação.",
            "Melhora a relação de amizade entre o jornalista e a autoridade entrevistada."
        ],
        "As aspas garantem a literalidade da citação; alterá-la unilateralmente viola a ética e a confiança do leitor."
    ),
    # Q25 (D)
    (
        "Em duas reportagens sobre desmatamento, uma foca nas 'perdas econômicas do agronegócio' e a outra no 'impacto nos povos indígenas'. Isso evidencia:",
        [
            "Que uma das duas reportagens é totalmente falsa e deve ser banida.",
            "Que os povos indígenas não se preocupam com a preservação das florestas.",
            "Que os repórteres esqueceram de consultar os dados do satélite do governo.",
            "Diferentes enquadramentos jornalísticos que priorizam ângulos distintos sobre a mesma realidade.",
            "A impossibilidade de realizar investigações sérias sobre o meio ambiente."
        ],
        "O enquadramento determina quais aspectos da realidade serão iluminados e quais ficarão em segundo plano."
    ),
    # Q26 (A)
    (
        "Observe o trecho: 'De acordo com o relatório da ONU, mais de 2 bilhões de pessoas sofrem com estresse hídrico'. Esse segmento cumpre o papel de:",
        [
            "Aporte de autoridade institucional internacional que valida a dimensão global da crise.",
            "Opinião pessoal subjetiva formulada pelo repórter sem qualquer comprovação.",
            "Hipótese duvidosa rejeitada pela comunidade científica contemporânea.",
            "Recurso literário de hipérbole para impressionar leitores infantis.",
            "Anúncio publicitário de venda de filtros e equipamentos purificadores de água."
        ],
        "A referência a órgãos multilaterais (como a ONU) atua como fonte primária confiável de dados em escala planetária."
    ),
    # Q27 (C)
    (
        "Ao ler uma reportagem investigativa, como o estudante de 7º ano pode diferenciar fato de opinião?",
        [
            "Os fatos vêm sempre escritos em letras maiúsculas e as opiniões em notas de rodapé.",
            "As opiniões são dados verificáveis na realidade e os fatos são sentimentos da equipe.",
            "Fatos são dados concretos e comprováveis; opiniões são juízos de valor e interpretações de emissores.",
            "Não existe nenhuma distinção real entre fatos e opiniões nos textos de jornais sérios.",
            "Todos os fatos são proibidos de aparecer em matérias investigativas de fôlego longo."
        ],
        "Fato é o acontecimento verificável na realidade; opinião é a avaliação subjetiva ou julgamento de valor sobre o fato."
    ),
    # Q28 (E)
    (
        "Por que uma reportagem deve confrontar dados divulgados por empresas poluidoras com relatórios de órgãos de fiscalização?",
        [
            "Para gerar escândalos que aumentem a venda de ingressos para palestras do repórter.",
            "Para obedecer às ordens de patrocinadores comerciais concorrentes da empresa acusada.",
            "Para demonstrar que relatórios governamentais são sempre incorretos e desatualizados.",
            "Para transformar o jornalismo em um tribunal sem direito à defesa das instituições.",
            "Para exercer a checagem rigorosa de informações e evitar a reprodução ingênua de discursos oficiais."
        ],
        "O jornalismo investigativo tem a missão ética de auditar o poder econômico e estatal por meio do cruzamento de dados."
    ),
    # Q29 (B)
    (
        "No discurso direto, qual é o efeito de sentido ao manter marcas de oralidade na fala de um trabalhador simples entrevistado?",
        [
            "Ridicularizar o vocabulário da pessoa diante de leitores cultos da capital.",
            "Preservar a identidade sociocultural e a autenticidade humana da personagem da comunidade.",
            "Demonstrar que o jornalista não sabe aplicar as regras de concordância da língua.",
            "Cumprir uma penalidade imposta pela justiça do trabalho ao veículo de comunicação.",
            "Tornar o texto incompreensível para leitores que residem em outros estados do país."
        ],
        "Preservar a fala espontânea valoriza a voz autêntica da personagem, revelando sua realidade social com respeito."
    ),
    # Q30 (D)
    (
        "Em um infográfico sobre a cadeia do lixo urbano, uma linha do tempo ilustrada tem como função primordial:",
        [
            "Substituir o trabalho de coleta de resíduos realizado pelos garis municipais.",
            "Exibir desenhos decorativos sem conexão com as etapas do processo de reciclagem.",
            "Obrigar os leitores a calcularem o custo de manutenção de aterros sanitários.",
            "Mostrar a sequência cronológica das etapas do descarte até a reciclagem de forma clara e linear.",
            "Promover marcas comerciais de refrigerantes e alimentos industrializados."
        ],
        "A linha do tempo infográfica organiza espacialmente etapas sucessivas de um processo em ordem cronológica compreensível."
    ),
    # Q31 (B)
    (
        "Qual é a postura correta de uma equipe editorial quando descobre que publicou um dado incorreto em uma reportagem?",
        [
            "Apagar o arquivo do servidor e fingir que a matéria nunca existiu na história do jornal.",
            "Publicar uma errata transparente corrigindo o erro e explicando a retificação aos leitores.",
            "Processar judicialmente os leitores que apontaram o equívoco nas redes sociais.",
            "Culpar exclusivamente o diagramador novato pela confusão de números estatísticos.",
            "Reescrever o texto em formato de piada para amenizar a seriedade da denúncia."
        ],
        "A publicação de errata clara é obrigação ética do jornalismo profissional que preza pela verdade e pelo leitor."
    ),
    # Q32 (D)
    (
        "Considere: 'A cientista alertou: Novos vírus podem surgir se o desmatamento continuar'. O verbo 'alertou' denota:",
        [
            "Dúvida ou desconfiança sobre a veracidade da afirmação biológica.",
            "Alegria incontida diante da destruição de florestas tropicais úmidas.",
            "Concordância passiva e resignada com a degradação ambiental do planeta.",
            "Aviso de gravidade ou advertência preventiva emitida por uma fonte qualificada.",
            "Ordem judicial de prisão contra os madeireiros ilegais que atuam na mata."
        ],
        "'Alertar' introduz a fala como um aviso solene sobre perigos iminentes, orientando o tom interpretativo do leitor."
    ),
    # Q33 (A)
    (
        "Ao incluir fotos reais de protestos de rua, qual elemento deve constar obrigatoriamente junto à imagem?",
        [
            "O crédito do fotógrafo ou da agência de notícias e a legenda contextualizadora.",
            "O número do telefone particular dos manifestantes que aparecem em primeiro plano.",
            "A lista dos livros favoritos do fotojornalista que registrou o acontecimento.",
            "Um poema parnasiano rimado descrevendo a cor das faixas dos participantes.",
            "O preço de mercado da máquina fotográfica e das lentes utilizadas na captura."
        ],
        "O crédito do autor da foto e a legenda são itens indispensáveis de respeito aos direitos autorais e à verdade factual."
    ),
    # Q34 (C)
    (
        "Em uma matéria de fôlego sobre tecnologia, a expressão 'inteligência artificial' é retomada por 'ferramentas algorítmicas'. Esse recurso visa:",
        [
            "Confundir leitores novatos que não possuem conhecimentos de computação quântica.",
            "Eliminar a necessidade de incluir gráficos comparativos nas páginas da matéria.",
            "Enriquecer o vocabulário por meio de paráfrase conceitual sem repetir os mesmos termos.",
            "Criticar os desenvolvedores de sistemas eletrônicos que trabalham no exterior.",
            "Substituir os depoimentos dos engenheiros de software pela opinião do repórter."
        ],
        "A substituição lexical sofisticada garante fluência, coesão referencial e variedade terminológica ao texto."
    ),
    # Q35 (E)
    (
        "Por que reportagens investigativas frequentemente combinam depoimentos em discurso direto e em discurso indireto?",
        [
            "Porque os repórteres não sabem aplicar as regras de pontuação de forma consistente.",
            "Porque o discurso indireto só é aceito em matérias sobre esportes radicais.",
            "Porque as leis de trânsito exigem alternância de estilos nas publicações governamentais.",
            "Porque as aspas são proibidas de aparecer mais de duas vezes na mesma página do jornal.",
            "Para dosar o ritmo da narrativa, alternando a síntese ágil do jornalista com a emoção autêntica da fonte."
        ],
        "A mescla entre a síntese do repórter (indireto) e a força expressiva da fonte (direto) dinamiza a leitura da reportagem."
    ),
    # Q36 (C)
    (
        "Em um infográfico comparativo de gastos públicos, gráficos de barras são ideais para:",
        [
            "Esconder as diferenças numéricas entre os orçamentos de ministérios concorrentes.",
            "Substituir as legendas explicativas por ilustrações abstratas sem significado.",
            "Comparar visualmente quantidades e proporções relativas entre diferentes setores ou anos.",
            "Impedir que crianças em idade escolar compreendam a aplicação dos tributos sociais.",
            "Criar ilusões ópticas que aumentem artificialmente a arrecadação do governo."
        ],
        "Gráficos de barras proporcionam comparação visual imediata e intuitiva de grandezas e volumes proporcionais."
    ),
    # Q37 (E)
    (
        "Como a grande reportagem atua na formação da cidadania dos estudantes da Educação Básica?",
        [
            "Estimulando a memorização mecânica de números isolados para testes de múltipla escolha.",
            "Obrigando os alunos a concordarem com a linha partidária dos donos dos grandes jornais.",
            "Incentivando o consumo desenfreado de produtos tecnológicos anunciados nos encartes.",
            "Substituindo as aulas de ciências humanas por leituras recreativas sem compromisso crítico.",
            "Desenvolvendo a capacidade investigativa, o pensamento crítico e a compreensão das complexidades sociais."
        ],
        "A grande reportagem educa para a cidadania ao desvelar a complexidade dos problemas contemporâneos e suas soluções coletivas."
    ),
    # Q38 (B)
    (
        "No discurso direto, quando o depoimento da fonte contém um erro gramatical coloquial, o repórter ético deve:",
        [
            "Zombar publicamente da escolaridade da pessoa em notas laterais da reportagem.",
            "Manter a fala com respeito ou optar pelo discurso indireto sem constranger a testemunha.",
            "Inventar palavras difíceis e inseri-las entre aspas fingindo que a pessoa as pronunciou.",
            "Cancelar a publicação da matéria investigativa e destruir as gravações de áudio.",
            "Chamar peritos criminais para atestar que a testemunha cometeu um delito gramatical."
        ],
        "O repórter deve agir com respeito e empatia: se a fala coloquial puder estigmatizar a fonte, a paráfrase indireta é o caminho ético."
    ),
    # Q39 (D)
    (
        "Em 'Pesquisas recentes indicam que 60% dos jovens consom notícias exclusivamente pelas redes', a fonte indicada é:",
        [
            "Um depoimento anônimo de um estudante em uma roda de conversa recreativa.",
            "Uma frase de efeito inventada pelo diagramador para ilustrar a abertura da página.",
            "Uma dedução intuitiva do repórter baseada em suas próprias preferências de leitura.",
            "Uma referência genérica a levantamentos estatísticos que deveria ser devidamente nomeada.",
            "Um decreto legislativo promulgado pelo congresso nacional para proibir o uso de celulares."
        ],
        "A expressão 'Pesquisas recentes' sem citar a instituição responsável enfraquece a credibilidade da apuração jornalística."
    ),
    # Q40 (A)
    (
        "Qual é a principal função do título (ou manchete) de uma grande reportagem?",
        [
            "Sintetizar o tema central com impacto, clareza e poder de atração, sem recorrer a sensacionalismo falso.",
            "Confundir o leitor com enigmas misteriosos para que ele compre a revista em bancas.",
            "Exibir a assinatura em letras douradas do proprietário da gráfica do jornal diário.",
            "Listar todos os patrocinadores comerciais que investiram recursos na edição da matéria.",
            "Contar detalhadamente todas as conclusões do texto antes mesmo do primeiro parágrafo."
        ],
        "O título deve despertar a curiosidade do leitor e sintetizar o tema com honestidade e vigor expressivo."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: 'O porta-voz confessou que as metas não foram atingidas'. Qual é o efeito crítico do verbo de elocução 'confessou'?",
        [
            "Trata-se de um verbo neutro que expressa apenas a transmissão objetiva do comunicado.",
            "O verbo isenta totalmente a instituição de qualquer responsabilidade pelas falhas operacionais.",
            "O verbo comprova que o porta-voz agiu com heroísmo e deve ser elogiado pelos cidadãos.",
            "O verbo sugere culpa, erro prévio ou vergonha, quebrando a neutralidade estrita do relato factual.",
            "O verbo foi utilizado com erro de conjugação verbal no pretérito perfeito do indicativo."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Verbos de elocução (de dizer) não são meros conectivos mecânicos; eles carregam conotações semânticas que orientam a interpretação do leitor.\n>\n"
            "> - **Etapa 2:** O vocábulo 'confessou' evoca a ideia de delito, culpa ou falha assumida; ao adotá-lo no lugar de 'declarou' ou 'informou', o repórter imprime juízo de valor implícito."
        )
    ),
    # Q42 (A)
    (
        "Considere: (1) O lide narrativo com uma família sem teto e (2) Os gráficos de investimento público da prefeitura. Como eles se articulam?",
        [
            "A história particular humaniza o drama; os dados estatísticos comprovam a dimensão sistêmica do problema.",
            "O lide familiar anula os dados estatísticos, tornando a reportagem puramente ficcional.",
            "Os gráficos de investimentos provam que as famílias mentiram ao repórter durante as entrevistas.",
            "A articulação entre texto e números é uma anomalia que a norma jornalística condena com rigor.",
            "O jornalista deveria ter eliminado a família para manter apenas tabelas orçamentárias impessoais."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A história pessoal da família sensibiliza o leitor por meio da empatia e da narrativa concreta de perdas reais.\n>\n"
            "> - **Etapa 2:** Os gráficos orçamentários mostram que a vulnerabilidade não é um fato isolado, mas fruto de políticas públicas estruturais, unindo o micro ao macrossocial."
        )
    ),
    # Q43 (C)
    (
        "Observe: 'Enquanto o prefeito afirma que o hospital está pronto, médicos relatam falta de insumos básicos'. O que o recurso revela?",
        [
            "Que o repórter esqueceu de entrevistar a direção do sindicato dos trabalhadores da saúde.",
            "Que o prefeito e os médicos combinaram um discurso conjunto para agradar aos eleitores da cidade.",
            "O confronto investigativo de versões divergentes (contraditório) por meio de orações subordinadas adverbiais.",
            "Uma falha na apuração que deveria ter censurado as queixas dos médicos antes da impressão.",
            "A presença de uma voz passiva recíproca que une os dois sujeitos em um acordo pacífico."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A oração iniciada pela conjunção proporcional/temporal 'Enquanto' contrapõe a fala oficial do gestor público ao relato cotidiano dos profissionais que atendem a população.\n>\n"
            "> - **Etapa 2:** Esse procedimento garante na prática o contraditório factual investigativo, revelando a discrepância entre o discurso de gabinete e a realidade do serviço público."
        )
    ),
    # Q44 (E)
    (
        "Em um infográfico sobre o aquecimento global, as áreas mais quentes foram coloridas em vermelho escuro. Essa escolha visual baseia-se em:",
        [
            "Uma exigência legal dos órgãos de censura cinematográfica da imprensa escrita.",
            "Um sorteio aleatório de cores realizado pelo software de edição gráfica no computador.",
            "Uma tentativa deliberada de irritar os olhos dos leitores para que desistam da leitura.",
            "Uma coincidência cromática sem qualquer relação com a temperatura atmosférica real.",
            "Convenções socioculturais multissemióticas que associam cores quentes (vermelho) a perigo e altas temperaturas."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Recursos visuais em infográficos não operam no vácuo; eles mobilizam códigos semióticos compartilhados culturalmente pela sociedade.\n>\n"
            "> - **Etapa 2:** A gradação cromática de tons frios (azul) a quentes (vermelho intenso) orienta a cognição do leitor de forma rápida, associando vermelho a estresse térmico e alerta."
        )
    ),
    # Q45 (B)
    (
        "Analise: 'A diretora sustentou que os recursos foram aplicados legalmente, mas não apresentou as notas fiscais solicitadas'. O que a frase evidencia?",
        [
            "Apoio incondicional do repórter à transparência absoluta da instituição examinada.",
            "Apuração crítica que registra a declaração da autoridade contrapondo-a à ausência de documentos comprobatórios.",
            "Erro de sintaxe oracional decorrente da inserção da conjunção adversativa entre os períodos.",
            "Vontade do jornalista de difamar a diretora sem permitir que ela emitisse sua versão dos fatos.",
            "Que a diretora entregou todos os recibos e o jornal cometeu calúnia deliberada na edição."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A primeira oração respeita a versão oficial da fonte ('sustentou que...').\n>\n"
            "> - **Etapa 2:** A segunda oração adversativa introduzida por 'mas' cumpre a verificação factual de documentos exigidos pela apuração, apontando a lacuna de provas com objetividade."
        )
    ),
    # Q46 (E)
    (
        "Em uma matéria de fôlego, o repórter insere um gráfico circular (de pizza) com fatias imperceptíveis e números ilegíveis. Esse erro ilustra:",
        [
            "O uso exemplar de técnicas avançadas de jornalismo de dados recomendado pelos manuais.",
            "A aplicação perfeita da linguagem poética surrealista às páginas de economia e negócios.",
            "A vitória incontestável da clareza informativa sobre a superficialidade do design contemporâneo.",
            "Uma tentativa bem-sucedida de educar os leitores para utilizarem lupas e microscópios.",
            "O risco do infotenimento, no qual a preocupação estética vazia destrói a comunicabilidade e a utilidade do dado."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Gráficos e elementos infográficos devem ter função prioritariamente comunicativa e explicativa, primando pela legibilidade imediata das proporções.\n>\n"
            "> - **Etapa 2:** Quando o layout prejudica a compreensão dos números para criar desenhos ornamentais confusos, incorre-se no defeito do infotenimento estético inútil."
        )
    ),
    # Q47 (B)
    (
        "Considere a citação direta: 'Nós não temos água nem para cozinhar, desabafou dona Maria'. Qual o papel ético das aspas?",
        [
            "Sinalizar ironia ou desconfiança do jornalista em relação ao sofrimento da moradora.",
            "Garantir a fidedignidade da voz literal da entrevistada, preservando a autoria e a emoção de seu relato.",
            "Separar orações coordenadas sindéticas explicativas em textos narrativos ficcionais.",
            "Indicar que a declaração foi extraída de um romance clássico do século dezenove.",
            "Omitir o nome de dona Maria para proteger a comunidade de perseguições políticas locais."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** As aspas no jornalismo exercem a função jurídica e deontológica de isolar as palavras rigorosamente pronunciadas pela fonte humana.\n>\n"
            "> - **Etapa 2:** Ao demarcar a fala de dona Maria com aspas e verbo afetivo ('desabafou'), o texto confere legitimidade testimonial à dor da cidadã sem distorções."
        )
    ),
    # Q48 (D)
    (
        "Observe: 'A empresa foi autuada por despejar rejeitos químicos no rio; a companhia, contudo, recorreu da multa'. A coesão 'A companhia' funciona como:",
        [
            "Catáfora que promete revelar o nome dos sócios da fábrica no próximo parágrafo.",
            "Antônimo ambiental que elogia a qualidade dos efluentes industriais lançados na água.",
            "Elipse imprópria que elimina a identidade do poluidor em benefício do governo.",
            "Substituição anafórica por sinônimo/hiperônimo contextual, evitando a repetição monótona de 'A empresa'.",
            "Predicativo do sujeito paciente na voz passiva analítica de tempo presente."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O referente inicial introduzido na oração é o sintagma nominal 'A empresa'.\n>\n"
            "> - **Etapa 2:** Na oração coordenada adversativa, o repórter utiliza o termo correlato 'A companhia' para manter a cadeia coesiva sem redundância vocabular monótona."
        )
    ),
    # Q49 (A)
    (
        "Por que uma grande reportagem sobre vacinação deve ouvir epidemiologistas e não apenas influenciadores digitais sem formação médica?",
        [
            "Porque epidemiologistas fundamentam suas falas em estudos científicos consolidados, métodos empíricos e ensaios clínicos.",
            "Porque os influenciadores cobram valores altos para conceder entrevistas a jornais comunitários.",
            "Porque as leis de imprensa proíbem que pessoas com redes sociais participem de reportagens investigativas.",
            "Porque os cientistas escrevem em versos rimados que facilitam a diagramação das páginas impressas.",
            "Porque a opinião dos médicos substitui integralmente a necessidade de conferir as estatísticas de imunização."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O jornalismo investigativo pauta-se pelo rigor metodológico e pela hierarquia da credibilidade das fontes especializadas na matéria apurada.\n>\n"
            "> - **Etapa 2:** Em temas de saúde pública, a palavra de especialistas com respaldo em evidências científicas é indispensável para combater desinformações perigosas."
        )
    ),
    # Q50 (C)
    (
        "Analise: 'O relatório do instituto apontou que 45% dos jovens abandonam os estudos antes dos dezoito anos'. Essa passagem exemplifica:",
        [
            "Um lide poético centrado na infância bucólica de estudantes do meio rural.",
            "Uma oração sem sujeito que rejeita a inclusão de dados estatísticos na imprensa.",
            "O uso de jornalismo de dados em discurso indireto ancorado em fonte de pesquisa nomeada.",
            "Uma frase de efeito sensacionalista desprovida de qualquer vínculo com a realidade social.",
            "Uma crítica preconceituosa contra o sistema de ensino formal do país."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A menção expressa ao 'relatório do instituto' estabelece a fonte de credibilidade da informação estatística apresentada.\n>\n"
            "> - **Etapa 2:** A estrutura sintática adota o discurso indireto ('apontou que...'), incorporando o jornalismo de dados ao tecido do texto de forma fluente e técnica."
        )
    ),
    # Q51 (A)
    (
        "Em uma matéria investigativa sobre trabalho análogo à escravidão, o repórter oculta a identidade dos trabalhadores resgatados. Essa conduta ética visa:",
        [
            "Proteger a dignidade, a integridade física e a segurança das vítimas contra represálias de aliciadores.",
            "Impedir que as famílias dos trabalhadores recebam indenizações financeiras da justiça trabalhista.",
            "Diminuir o tempo de apuração do jornalista para que ele possa viajar de férias no fim do mês.",
            "Substituir os trabalhadores por personagens de ficção criadas por inteligência artificial.",
            "Evitar que o Ministério do Trabalho tenha acesso às provas coletadas no canteiro de obras."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O Código de Ética dos Jornalistas preconiza que a proteção da vida e da integridade dos vulneráveis sobrepõe-se à exibição pública de nomes.\n>\n"
            "> - **Etapa 2:** Em situações de grave risco pessoal ou ameaça de coação por grupos criminosos, a preservação do anonimato das fontes vulneráveis é dever ético inegociável."
        )
    ),
    # Q52 (B)
    (
        "Considere: 'O documento secreto vazou na internet. O arquivo revelava fraudes em licitações públicas'. A ligação coesiva opera-se por:",
        [
            "Catáfora de mistério que só será revelada na próxima edição de domingo do jornal.",
            "Hiperonímia anafórica, em que o termo 'arquivo' recupera e amplia 'documento secreto'.",
            "Antagonismo conceitual entre o meio virtual da internet e as licitações físicas.",
            "Elipse que apaga compulsoriamente os nomes dos órgãos governamentais fraudados.",
            "Erro de concordância nominal entre substantivos de classes morfológicas rivais."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** 'Documento secreto' introduz o objeto investigativo no primeiro período oracional.\n>\n"
            "> - **Etapa 2:** No segundo período, o substantivo 'arquivo' atua como hiperônimo referencial anafórico, mantendo a progressão do foco investigativo com precisão vocabular."
        )
    ),
    # Q53 (D)
    (
        "Observe o título: 'Crise hídrica: a sede que aprofunda as desigualdades no semiárido'. Como analisar seus recursos estilísticos?",
        [
            "Trata-se de um título puramente científico que utiliza fórmulas químicas complexas da água.",
            "É uma manchete cômica desenhada para fazer rir os moradores que não possuem torneiras.",
            "Trata-se de uma frase truncada que viola as normas de concordância da língua portuguesa.",
            "Combina objetividade temática ('Crise hídrica') com metáfora expressiva ('a sede que aprofunda as desigualdades').",
            "É um texto publicitário destinado a vender poços artesianos para proprietários de fazendas."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A primeira parte do título situa com clareza objetiva e jornalística o tema investigado ('Crise hídrica').\n>\n"
            "> - **Etapa 2:** A segunda parte desdobra o impacto social por meio de linguagem metafórica densa ('sede de justiça / aprofunda desigualdades'), conferindo força analítica à matéria."
        )
    ),
    # Q54 (C)
    (
        "Em um infográfico sobre energias renováveis, os parques eólicos foram representados por ícones de cataventos giratórios. Essa semiótica visa:",
        [
            "Fazer o leitor acreditar que se trata de uma brincadeira infantil de praça de brinquedos.",
            "Esconder dos investidores o verdadeiro custo de fabricação das turbinas eólicas gigantes.",
            "Facilitar o reconhecimento icônico imediato da tecnologia sustentável tratada na matéria.",
            "Substituir os textos dos engenheiros elétricos por desenhos manuais feitos com lápis de cor.",
            "Provar que as usinas solares produzem mais eletricidade do que os geradores de vento."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Ícones em comunicação visual atuam como representações simplificadas com alto índice de analogia com os objetos reais.\n>\n"
            "> - **Etapa 2:** O uso de ícones universalmente reconhecidos agiliza o processamento cognitivo do leitor, tornando a infografia acessível a diferentes públicos."
        )
    ),
    # Q55 (E)
    (
        "Analise: 'O laudo pericial atestou que a água continha metais pesados; os técnicos da usina, porém, refutaram a denúncia'. Como avaliar o texto?",
        [
            "A frase apoia integralmente a usina e descarta o laudo como documento falso.",
            "A frase comete erro gramatical grave ao utilizar a conjunção porém após ponto e vírgula.",
            "O repórter deveria ter omitido o laudo técnico para não assustar a população do município.",
            "Trata-se de uma matéria de opinião em que o jornalista não precisava ouvir nenhuma das partes.",
            "A construção respeita o equilíbrio investigativo, apresentando a evidência técnica e o posicionamento da defesa."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A primeira oração ancora a gravidade da denúncia em documento técnico oficial ('laudo pericial atestou').\n>\n"
            "> - **Etapa 2:** A oração adversativa garante espaço para que os acusados exponham sua resposta institucional ('refutaram'), assegurando a pluralidade polifônica."
        )
    ),
    # Q56 (E)
    (
        "Considere: 'A investigação durou seis meses e ouviu mais de quarenta pessoas'. Esse registro no texto da reportagem serve para:",
        [
            "Desculpar-se com os leitores pelo atraso na publicação da edição semanal do jornal.",
            "Justificar o aumento salarial de toda a equipe de redatores e fotógrafos da empresa.",
            "Exigir que os entrevistados paguem pelos cafés consumidos nas salas de reuniões.",
            "Transformar o jornalismo investigativo em uma novela de ficção policial sem provas.",
            "Evidenciar a seriedade metódica, a profundidade temporal e a robustez da apuração factual."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A credibilidade de uma grande reportagem ancora-se na transparência de seu processo de investigação perante o leitor.\n>\n"
            "> - **Etapa 2:** Ao explicitar o tempo decorrido e a amplitude da amostragem humana, o veículo demonstra rigor investigativo e autoridade profissional."
        )
    ),
    # Q57 (D)
    (
        "Observe o trecho: '— Eu perdi tudo o que construí em trinta anos de trabalho duro — lamentou o agricultor'. A pontuação por travessão indica:",
        [
            "A fala do narrador da história que descreve a paisagem da fazenda.",
            "Uma oração subordinada adjetiva restritiva intercalada sem conectivo.",
            "Um erro de pontuação que deveria ter sido substituído por parênteses.",
            "A reprodução de discurso direto com travessão de diálogo, típico de relatos testemunhais.",
            "Um pensamento íntimo que o agricultor não pronunciou em voz audível."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O travessão é um dos recursos normativos legítimos para introduzir falas diretas de personagens ou entrevistados no discurso escrito.\n>\n"
            "> - **Etapa 2:** O verbo de elocução posposto ('lamentou o agricultor') complementa a fala direta, conferindo carga de comoção humana ao relato jornalístico."
        )
    ),
    # Q58 (C)
    (
        "Em uma matéria investigativa sobre fraudes em vestibulares, o jornalista obteve documentos em sigilo. O sigilo de fonte é:",
        [
            "Um privilégio imoral que protege criminosos da atuação das forças policiais.",
            "Uma infração às normas gramaticais de redação de textos informativos formais.",
            "Um direito constitucional e ético que protege o cidadão que denuncia irregularidades de interesse público.",
            "Uma invenção recente criada por redes sociais para disseminar mensagens fraudulentas.",
            "Um procedimento exclusivo de novelas policiais que não possui aplicação na vida real."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O artigo 5º da Constituição Federal assegura expressamente o sigilo da fonte quando necessário ao exercício profissional do jornalismo.\n>\n"
            "> - **Etapa 2:** Essa garantia legal protege os denunciantes de retaliações violentas, permitindo que fatos graves cheguem ao conhecimento da sociedade."
        )
    ),
    # Q59 (B)
    (
        "Analise: 'A prefeitura prometeu asfalto, esgoto e iluminação. As promessas, no entanto, não saíram do papel'. Como a coesão opera?",
        [
            "Por catáfora que antecipa as obras que serão entregues nos próximos anos.",
            "Por anáfora com substantivo cognato derivado do verbo ('prometeu' -> 'As promessas'), seguido de quebra adversativa.",
            "Por hiperonímia botânica que compara as obras públicas ao crescimento de árvores.",
            "Por elipse confusa que não permite identificar quem é o responsável pela administração.",
            "Por concordância verbal incorreta que confunde o sujeito da oração subordinada."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O verbo de elocução da primeira oração é 'prometeu', listando os compromissos urbanos assumidos.\n>\n"
            "> - **Etapa 2:** Na oração seguinte, o substantivo derivado 'As promessas' retoma anaforicamente o conteúdo do verbo, permitindo a transição adversativa ('no entanto') com perfeita tessitura."
        )
    ),
    # Q60 (A)
    (
        "Ao finalizar uma grande reportagem, o repórter propõe caminhos de solução debatidos por especialistas. Essa etapa busca:",
        [
            "Não apenas denunciar o problema, mas apontar perspectivas cidadãs de superação e transformação social.",
            "Encerrar o texto rapidamente para que os leitores não façam perguntas incômodas aos governantes.",
            "Obrigar os jovens estudantes a prestarem serviços voluntários na sede do jornal da cidade.",
            "Transformar a reportagem investigativa em uma campanha de arrecadação financeira para o partido político.",
            "Substituir o trabalho do poder judiciário e dos tribunais eleitorais em decisões executivas."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O jornalismo investigativo de qualidade não se limita a expor fraturas sociais ou paralisar o público com relatos desesperançosos.\n>\n"
            "> - **Etapa 2:** Ao apresentar análises propositivas e alternativas debatidas pela sociedade civil e academia, a grande reportagem cumpre sua vocação pública emancipadora e cidadã."
        )
    )
]

print(f"Total de questões carregadas: {len(raw_questions)}")
assert len(raw_questions) == 60, f"Esperado 60, obtido {len(raw_questions)}"

# Check pairwise similarity of questions before generation
high_similarity = []
for i in range(len(raw_questions)):
    for j in range(i + 1, len(raw_questions)):
        q1_txt = raw_questions[i][0]
        q2_txt = raw_questions[j][0]
        ratio = difflib.SequenceMatcher(None, q1_txt, q2_txt).ratio()
        if ratio >= 0.55:
            high_similarity.append((ratio, i + 1, j + 1, q1_txt, q2_txt))

if high_similarity:
    print(f"AVISO: Encontrados {len(high_similarity)} pares com similaridade >= 55%:")
    for r, q1, q2, t1, t2 in high_similarity:
        print(f"  Ratio {r:.1%}: Q{q1} vs Q{q2}")
        print(f"    Q{q1}: {t1}")
        print(f"    Q{q2}: {t2}")
else:
    print("Diversidade temática excelente! Nenhum par com similaridade >= 55%.")

# Check prefix repetition
prefixos = {}
for idx, (enunc, _, _) in enumerate(raw_questions):
    words = enunc.split()
    if len(words) >= 3:
        pref = " ".join([re.sub(r'[^\w\s]', '', w).lower() for w in words[:3]])
        prefixos[pref] = prefixos.get(pref, 0) + 1

max_pref = max(prefixos.values())
print(f"Máximo de repetições de prefixo de 3 palavras: {max_pref} (limite: 6)")
for p, c in prefixos.items():
    if c > 4:
        print(f"  Prefixo frequente ({c}x): '{p}'")

# Check length of questions and alternatives
for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    if len(enunc) > 420:
        print(f"ALERTA: Q{q_num:02d} enunciado com {len(enunc)} caracteres (> 420)")
    for alt_idx, alt in enumerate(alts):
        if len(alt) > 210:
            print(f"ALERTA: Q{q_num:02d} alt {chr(97+alt_idx)}) com {len(alt)} caracteres (> 210)")

header = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Jornalístico-Midiático"
objeto_de_conhecimento: "A Grande Reportagem: Enquadramento Investigativo, Polifonia, Recursos Multissemióticos e Análise de Infográficos Digitais"
habilidades: "EF67LP08, EF07LP01, EF69LP06, EF69LP07"
ebook_fonte: "ef67lp08-ef07lp01-grande-reportagem.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: A Grande Reportagem e o Jornalismo Investigativo

"""

body = []

for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    gab = gabaritos[idx]
    
    if q_num == 1:
        body.append("## Nível Básico (Questões 01 a 20)\n\n")
    elif q_num == 21:
        body.append("## Nível Intermediário (Questões 21 a 40)\n\n")
    elif q_num == 41:
        body.append("## Nível Difícil (Questões 41 a 60)\n\n")
        
    dif = "basico" if q_num <= 20 else ("intermediario" if q_num <= 40 else "dificil")
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF07LP01 | dificuldade: {dif} | objeto: campo-jornalistico-grande-reportagem -->\n"
    body.append(tag)
    body.append(f"### Questão {q_num:02d}\n\n")
    body.append(f"{enunc}\n\n")
    
    for alt_letter, alt_text in zip("abcde", alts):
        body.append(f"{alt_letter}) {alt_text}\n")
    body.append("\n")
    
    body.append(f"> **Gabarito:** {gab}\n>\n")
    if q_num <= 40:
        body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
    else:
        body.append(f"> **Resolução:** {res}\n\n")

footer = """## Referências Bibliográficas

1. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
2. KIENTSCH, Walter; VAN DIJK, Teun A. **Estratégias do Discurso**. São Paulo: Contexto, 2015.
3. LAGE, Nilson. **A Reportagem: Teoria e Técnica de Entrevista e Pesquisa Jornalística**. 9. ed. Rio de Janeiro: Record, 2011.
4. MEDINA, Cremilda. **Notícia: Um Produto à Venda**. São Paulo: Summus, 2010.
5. SODRÉ, Muniz; FERRARI, Maria Helena. **Técnica de Reportagem: Notas sobre a Narrativa Factual**. São Paulo: Summus, 2014.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 09!")

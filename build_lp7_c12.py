# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 12
Objeto: Ética Editorial, Liberdade de Imprensa, Desinformação e Fake News: Algoritmos, Bolhas Sociais e Curadoria Crítica
Habilidades BNCC: EF67LP01, EF67LP02, EF67LP03, EF69LP01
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
        "Como a Constituição Brasileira de 1988 assegura o exercício da liberdade de imprensa?",
        [
            "Garantindo a livre manifestação do pensamento e vedando qualquer tipo de censura política ou ideológica.",
            "Obrigando que todos os jornais defendam exclusivamente as propostas do governo em exercício.",
            "Permitindo que repórteres inventem notícias falsas desde que rimem em forma de poesia.",
            "Proibindo a publicação de matérias críticas sobre os serviços públicos municipais.",
            "Determinando que apenas advogados credenciados possam escrever artigos de opinião."
        ],
        "A Carta Magna proíbe a censura prévia, assegurando que a imprensa atue livremente para informar a sociedade com responsabilidade."
    ),
    # Q02 (B)
    (
        "O que estabelece o princípio da 'ética editorial' no trabalho das redações jornalísticas?",
        [
            "O direito de cobrar dos leitores valores extras para corrigir erros ortográficos.",
            "O compromisso com a veracidade dos fatos, checagem cuidadosa e respeito aos direitos humanos.",
            "A obrigatoriedade de divulgar apenas fotografias em preto e branco nas edições digitais.",
            "A permissão para favorecer patrocinadores comerciais ocultando acidentes provocados por eles.",
            "A proibição de entrevistar cidadãos que morem em bairros periféricos da cidade."
        ],
        "A ética editorial pauta-se pela honestidade na apuração, pela recusa a subornos e pelo compromisso indeclinável com a verdade."
    ),
    # Q03 (C)
    (
        "Qual é a diferença entre a 'linha editorial' de um veículo e a 'desonestidade factual'?",
        [
            "Linha editorial é um crime grave; desonestidade factual é uma opinião poética permitida.",
            "Linha editorial é privativa do rádio; desonestidade factual só ocorre na televisão aberta.",
            "Linha editorial é a perspectiva de análise do jornal; desonestidade factual é falsificar dados reais.",
            "Ambos os conceitos são rigorosamente idênticos segundo os códigos de imprensa profissional.",
            "Linha editorial refere-se à cor do papel; desonestidade factual ao formato das letras impressas."
        ],
        "Ter uma linha editorial (conservadora, liberal ou progressista) é legítimo; forjar fatos ou mentir é desonestidade inaceitável."
    ),
    # Q04 (D)
    (
        "Como se conceitua o fenômeno da 'desinformação' (notícias falsas ou fake news)?",
        [
            "Um texto jornalístico muito longo que os leitores não conseguem terminar de ler.",
            "Uma mensagem governamental com regras tributárias complexas para empresas.",
            "Um poema satírico que brinca com lendas do folclore regional brasileiro.",
            "Conteúdo deliberadamente falso ou distorcido, criado para enganar, lucrar ou difamar.",
            "Um erro de pontuação corrigido imediatamente pela equipe de revisores da gráfica."
        ],
        "A desinformação caracteriza-se pela intenção fraudulenta de manipular a opinião pública por meio de mentiras montadas."
    ),
    # Q05 (E)
    (
        "Identifique uma característica típica e frequente na estrutura textual de um boato viral de internet:",
        [
            "Assinatura de cientistas conhecidos com links para seus currículos acadêmicos.",
            "Texto sóbrio, equilibrado e sem qualquer adjetivo de espanto ou revolta.",
            "Uso rigoroso da norma-padrão da língua portuguesa e dados oficiais checados.",
            "Citação de fontes primárias e inclusão do direito de resposta aos acusados.",
            "Títulos apelativos em letras maiúsculas com apelos urgentes de 'compartilhe antes que apaguem'."
        ],
        "Boatos usam tons alarmistas, letras garrafais e pressão psicológica para forçar o compartilhamento antes da checagem."
    ),
    # Q06 (B)
    (
        "O que fazem as agências profissionais de checagem de fatos (*fact-checking*)?",
        [
            "Vendem pacotes de publicidade direcionada para redes de lojas comerciais.",
            "Confrontam declarações públicas e mensagens virais com documentos oficiais e dados reais.",
            "Apagam contas de usuários comuns que cometem erros de digitação nas redes.",
            "Escrevem discursos eleitorais encomendados por partidos políticos em campanha.",
            "Proíbem a veiculação de reportagens investigativas sobre o meio ambiente."
        ],
        "O fact-checking é a prática jornalística de auditar afirmações que circulam no debate público com base em provas concretas."
    ),
    # Q07 (C)
    (
        "O que chamamos de 'bolha de filtro' (ou bolha social) nas redes digitais?",
        [
            "Um dispositivo de proteção que impede o superaquecimento de baterias de computadores.",
            "Um aplicativo de jogos infantis que ensina regras básicas de higiene pessoal.",
            "O isolamento informacional causado por algoritmos que mostram apenas conteúdos afins ao usuário.",
            "Um canal de comunicação privado exclusivo para diplomatas e governantes de estado.",
            "Uma tela transparente que protege os monitores contra respingos de água e poeira."
        ],
        "Algoritmos entregam o que confirma os gostos do usuário, criando uma ilusão de consenso e bloqueando o contraditório."
    ),
    # Q08 (D)
    (
        "O que é uma 'manchete caça-cliques' (*clickbait*) no ambiente digital?",
        [
            "Um título acadêmico que resume com fidelidade o método de um experimento científico.",
            "Um texto normativo publicado em diários oficiais para homologar novos concursos.",
            "Uma mensagem cifrada compartilhada exclusivamente entre pesquisadores de astronomia.",
            "Um título sensacionalista e enganoso feito para atrair acessos e gerar renda com cliques.",
            "Um comunicado fúnebre assinado por familiares para homenagear parentes falecidos."
        ],
        "O clickbait promete revelações bombásticas ('você não vai acreditar no que aconteceu!') para inflar métricas de tráfego."
    ),
    # Q09 (E)
    (
        "Por que as mensagens com desinformação costumam omitir a data exata dos acontecimentos?",
        [
            "Porque os calendários foram banidos da internet por leis internacionais de segurança.",
            "Porque a omissão de datas é uma exigência das regras de gramática da língua culta.",
            "Para economizar caracteres nos servidores de armazenamento de dados na nuvem.",
            "Para fazer com que os leitores comprem relógios de pulso em lojas parceiras.",
            "Para que notícias velhas ou descontextualizadas possam ser recicladas e recirculadas indefinidamente."
        ],
        "Sem data, um vídeo gravado há dez anos sobre uma enchente antiga pode ser repostado hoje como se fosse atual para espalhar pânico."
    ),
    # Q10 (A)
    (
        "Qual é o primeiro passo de higiene digital que o leitor deve praticar antes de compartilhar uma notícia alarmante?",
        [
            "Ler o texto completo, verificar quem publicou e checar se outros veículos sérios confirmam o fato.",
            "Enviar a mensagem imediatamente para todos os grupos de amigos e familiares no celular.",
            "Acreditar na manchete sem abrir o link para poupar tempo de navegação na internet.",
            "Comentar com indignação nas redes sociais antes de procurar saber se o fato ocorreu de verdade.",
            "Desligar o computador da tomada para evitar que o vírus digital ataque a rede doméstica."
        ],
        "A checagem prévia em fontes consolidadas evita que sejamos elos involuntários na corrente de mentiras virtuais."
    ),
    # Q11 (C)
    (
        "O que significa dizer que uma informação está 'fora de contexto'?",
        [
            "Que a notícia foi impressa em um jornal que não possui páginas coloridas.",
            "Que o texto foi escrito sem utilizar advérbios de modo ou de intensidade.",
            "Que uma imagem ou frase real foi retirada de sua situação original para gerar falso entendimento.",
            "Que o repórter entrevistou apenas pessoas com mais de oitenta anos de idade.",
            "Que a matéria foi traduzida para uma língua indígena falada no norte do país."
        ],
        "Tirar do contexto é usar uma foto verdadeira de um protesto antigo, por exemplo, e afirmar falsamente que ele ocorreu ontem."
    ),
    # Q12 (D)
    (
        "Qual é o papel da errata publicada com transparência por um veículo de comunicação?",
        [
            "Punir os leitores que criticaram a diagramação visual das páginas impressas.",
            "Obrigar os redatores a escreverem em versos rimados durante todo o próximo mês.",
            "Demonstrar que a equipe do jornal desconhece as regras de concordância verbal.",
            "Reconhecer um equívoco de apuração com honestidade, retificando o dado para a opinião pública.",
            "Aumentar o valor das assinaturas mensais cobradas dos leitores mais fiéis."
        ],
        "A errata reafirma o compromisso com a verdade factual; nenhum jornal é imune a erros, mas corrigi-los com clareza é sinal de ética."
    ),
    # Q13 (E)
    (
        "Por que as redes sociais tendem a viralizar notícias com conteúdo de ódio ou indignação?",
        [
            "Porque os moderadores humanos recebem ordens para promover discursos de violência.",
            "Porque mensagens pacificadoras são proibidas pelos termos de uso dos aplicativos digitais.",
            "Porque as conexões de internet só funcionam quando os usuários digitam com raiva.",
            "Porque os computadores das redes foram programados por hackers criminosos de guerra.",
            "Porque emoções intensas geram mais engajamento, comentários e permanência nas plataformas."
        ],
        "Os modelos de negócios das plataformas remuneram o tempo de tela; conteúdos polarizados e revoltantes retêm atenção por mais tempo."
    ),
    # Q14 (A)
    (
        "O que é 'infodemia', segundo a Organização Mundial da Saúde (OMS)?",
        [
            "A abundância excessiva de informações, misturando fatos e boatos que dificultam orientações seguras.",
            "Uma doença respiratória contagiosa provocada pelo contato físico com papéis de livros antigos.",
            "A escassez total de notícias em comunidades isoladas que não possuem energia elétrica.",
            "Um software antivírus instalado nos celulares para impedir ataques cibernéticos modernos.",
            "Uma técnica cirúrgica utilizada para curar infecções bacterianas graves em hospitais."
        ],
        "A infodemia gera ruído e confusão generalizada, impedindo a população de identificar recomendações de saúde comprovadas."
    ),
    # Q15 (B)
    (
        "Como a liberdade de expressão deve ser equilibrada com outros direitos constitucionais?",
        [
            "A liberdade de expressão é absoluta e autoriza caluniar, ameaçar e incitar crimes impunemente.",
            "A liberdade de expressão não é salvo-conduto para cometer crimes contra a honra, racismo ou golpe de Estado.",
            "Apenas pessoas com diploma de nível superior possuem direito à livre manifestação do pensamento.",
            "A liberdade de expressão deve ser suspensa em todos os períodos que antecedem eleições públicas.",
            "O cidadão não precisa responder civil ou penalmente pelos danos que suas mentiras causarem."
        ],
        "Nenhum direito fundamental é ilimitado; a liberdade de opinar convive com o dever de responder por calúnias, racismo e danos causados."
    ),
    # Q16 (D)
    (
        "O que caracteriza uma imagem ou vídeo manipulado por inteligência artificial (*deepfake*)?",
        [
            "Uma pintura a óleo clássica emoldurada em madeira maciça com verniz fosco.",
            "Uma fotografia analógica revelada em câmara escura com substâncias químicas.",
            "Um mapa desenhado à mão livre por estudantes durante a aula de geografia física.",
            "A falsificação hiper-realista que coloca rostos e vozes simulados em falas que a pessoa nunca disse.",
            "Um gráfico de colunas construído a partir de dados matemáticos do censo populacional."
        ],
        "O deepfake usa redes neurais para simular de modo impressionante falas e atitudes inexistentes, exigindo perícia para ser desmascarado."
    ),
    # Q17 (E)
    (
        "Qual é o dever ético do jornalista em relação a boatos que circulam nas redes sociais?",
        [
            "Republicar o boato imediatamente como se fosse uma notícia confirmada e definitiva.",
            "Inventar mais detalhes assustadores para tornar a matéria mais atrativa ao leitor jovem.",
            "Cobrar dinheiro dos criadores do boato para manter o segredo e não desmentir a mentira.",
            "Apagar todas as reportagens investigativas anteriores que falavam sobre o assunto.",
            "Investigar a origem, ouvir fontes qualificadas, desmentir com evidências e alertar o público."
        ],
        "O repórter profissional atua como fiscal da verdade, apurando a procedência do boato e iluminando a realidade com fatos sólidos."
    ),
    # Q18 (A)
    (
        "Em um site jornalístico confiável, onde o leitor encontra informações sobre a autoria das reportagens?",
        [
            "Na assinatura do repórter (byline), no expediente do veículo e na aba sobre a empresa.",
            "Em comentários anônimos postados no rodapé por perfis sem identificação fotográfica.",
            "Em anúncios promocionais que piscam no canto da tela oferecendo produtos milagrosos.",
            "Na fatura do cartão de crédito utilizada para pagar a conta de luz da residência.",
            "Nas mensagens encaminhadas por desconhecidos em aplicativos de troca de arquivos sonoros."
        ],
        "A transparência é selo de credibilidade: veículos sérios publicam o nome de quem escreveu, de quem editou e o endereço de sua sede."
    ),
    # Q19 (B)
    (
        "Por que as mensagens enganosas sobre saúde costumam oferecer 'curas milagrosas e imediatas'?",
        [
            "Porque os tratamentos médicos reais são proibidos de funcionar em hospitais públicos.",
            "Porque exploram a dor, o medo e o desespero de pessoas doentes para faturar dinheiro fácil.",
            "Porque todas as doenças graves podem ser curadas com receitas caseiras de três ingredientes.",
            "Porque as farmácias cobram preços tabelados por determinação das leis constitucionais.",
            "Porque a ciência contemporânea recomenda abandonar remédios controlados de farmácias."
        ],
        "Vendedores de ilusões apelam para a vulnerabilidade humana, lucrando com a venda de substâncias ineficazes e perigosas."
    ),
    # Q20 (C)
    (
        "Ao ler uma notícia que reforça exatamente o que você já pensava sobre seu rival político, a postura correta é:",
        [
            "Comemorar e repassar a notícia para todos os contatos sem sequer ler o texto completo.",
            "Acreditar que a intuição pessoal substitui a necessidade de checar documentos oficiais.",
            "Desconfiar do próprio viés de confirmação e redobrar os cuidados de verificação antes de aceitá-la.",
            "Exigir que as redes sociais excluam todos os usuários que discordam daquela afirmação.",
            "Transformar a manchete em um cartaz e colar nos muros das escolas da vizinhança."
        ],
        "O 'viés de confirmação' nos torna presas fáceis de mentiras que agradam nossas convicções; o olhar crítico deve ser rigoroso consigo mesmo."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Dois jornais noticiam a aprovação de uma nova lei. O Jornal A destaca 'Avanço histórico'; o Jornal B alerta 'Custo elevado aos cofres'. Essa divergência reflete:",
        [
            "Que um dos dois jornais cometeu crime de falsidade ideológica e deve ser fechado.",
            "Que a lei foi revogada pelo poder judiciário logo após a publicação das matérias.",
            "A proibição do uso de adjetivos qualificativos em títulos de matérias institucionais.",
            "Uma falha na apuração dos repórteres que não sabem ler textos legislativos oficiais.",
            "Diferentes enquadramentos editoriais legítimos ao iluminar aspectos distintos do mesmo fato legal."
        ],
        "A pluralidade de perspectivas sobre o mesmo fato é saudável na democracia; a divergência opinativa enriquece o debate público."
    ),
    # Q22 (A)
    (
        "Considere: Um vídeo mostra uma fila enorme em um banco e a legenda afirma 'Povo corre para sacar poupança após quebra financeira'. A apuração revela que a fila era de vacinação. O caso ilustra:",
        [
            "Desinformação por apropriação e descontextualização de imagem real para gerar pânico coletivo.",
            "Uso adequado de metáforas poéticas para ilustrar a rotina financeira dos aposentados.",
            "Um procedimento comum de marketing digital aceito pelos códigos de ética bancários.",
            "Uma notícia imparcial que apenas esqueceu de atualizar o ano de registro da filmagem.",
            "Um exercício de jornalismo de dados fundamentado em relatórios da receita federal."
        ],
        "Mudar a legenda de um vídeo verídico para atribuir-lhe um sentido aterrorizante é uma das formas mais perversas de desinformação."
    ),
    # Q23 (B)
    (
        "O que é uma 'etiqueta de checagem' aplicada por agências de fact-checking em publicações virais?",
        [
            "Um selo que aumenta o preço de mercado das ações das empresas proprietárias das redes.",
            "Uma classificação fundamentada (ex: 'Falso', 'Enganoso', 'Falta Contexto') baseada em evidências.",
            "Uma autorização judicial para prender o usuário que compartilhou o texto original.",
            "Um certificado que proíbe o leitor de comentar suas dúvidas no rodapé da postagem.",
            "Um carimbo estético colocado no canto do desenho para fins de decoração visual."
        ],
        "As etiquetas resumem a conclusão da checagem metódica, orientando o usuário sobre a confiabilidade do que está lendo."
    ),
    # Q24 (C)
    (
        "Por que as chamadas 'bolhas epistêmicas' (câmaras de eco) prejudicam o debate democrático na sociedade?",
        [
            "Porque impedem que os computadores façam downloads de arquivos pesados de música.",
            "Porque diminuem o consumo de energia elétrica nas residências que utilizam luz solar.",
            "Porque isolam os cidadãos em visões de mundo polarizadas, tornando-os intolerantes à discordância pacífica.",
            "Porque obrigam as escolas a ministrarem apenas aulas de história em anos de eleições.",
            "Porque proíbem o funcionamento de agências de notícias independentes no país."
        ],
        "Ao ouvir apenas quem pensa igual, o indivíduo passa a enxergar quem pensa diferente como inimigo a ser destruído, minando a democracia."
    ),
    # Q25 (D)
    (
        "Observe o título: 'URGENTE: Remédio caseiro de folha de goiaba elimina todos os tipos de câncer em vinte e quatro horas!'. O leitor crítico diagnostica:",
        [
            "Uma vitória extraordinária da medicina botânica que deve ser repassada a todos os vizinhos.",
            "Uma reportagem científica homologada pelas mais exigentes academias médicas da Europa.",
            "Um comunicado oficial assinado pelo ministro da saúde em cadeia nacional de rádio.",
            "Um boato clássico caracterizado por promessas de curas milagrosas imediatas e ausência de respaldo clínico.",
            "Uma obra literária em prosa poética premiada por fundações de incentivo à leitura."
        ],
        "Nenhuma doença complexa é erradicada em 24 horas por infusões caseiras; desconfiar de promessas mágicas é dever de sobrevivência digital."
    ),
    # Q26 (A)
    (
        "Qual é a responsabilidade civil das plataformas digitais e dos usuários em relação ao compartilhamento de crimes nas redes?",
        [
            "Quem compartilha acusações falsas sabendo de sua mentira pode responder por calúnia e difamação perante a lei.",
            "A internet é uma terra sem leis em que todos os crimes ficam impunes para sempre.",
            "Apenas os proprietários dos servidores de computadores no exterior podem ser multados.",
            "Ninguém tem nenhuma responsabilidade moral pelas postagens compartilhadas em aplicativos.",
            "As pessoas só podem ser responsabilizadas se utilizarem computadores de bibliotecas públicas."
        ],
        "A lei brasileira pune quem produz e quem compartilha ofensas e falsidades com o objetivo de ferir direitos alheios."
    ),
    # Q27 (C)
    (
        "Em uma matéria de checagem, por que a agência cita com links as fontes primárias e relatórios consultados?",
        [
            "Para fazer propaganda comercial dos sites que hospedam os relatórios na nuvem.",
            "Para aumentar o número de páginas impressas e justificar cobranças de tributos.",
            "Para que o leitor possa conferir a prova com seus próprios olhos, garantindo a reprodutibilidade da checagem.",
            "Para obrigar os alunos a memorizarem os endereços eletrônicos de ministérios.",
            "Para substituir os depoimentos orais por tabelas de números sem significado prático."
        ],
        "A checagem baseia-se na transparência de métodos: o leitor deve ter acesso ao caminho e às evidências que desmontaram a mentira."
    ),
    # Q28 (E)
    (
        "O que caracteriza a prática criminosa do 'astroturfing' no debate político virtual?",
        [
            "O plantio de grama artificial em campos de futebol comunitários de grandes cidades.",
            "A publicação de poemas de cordel com rimas dedicadas às festividades de São João.",
            "A compra de equipamentos eletrônicos usados para doar a escolas públicas da zona rural.",
            "O registro formal de associações de bairro nos cartórios de títulos e documentos da capital.",
            "A criação artificial de perfis falsos e robôs para simular um falso apoio popular a determinada causa."
        ],
        "Astroturfing é a simulação mecanizada de apoio espontâneo por meio de fazendas de perfis automatizados e bots pagos."
    ),
    # Q29 (B)
    (
        "Como a educação midiática nas escolas contribui para combater a desinformação?",
        [
            "Ensinando os alunos a nunca mais utilizarem celulares ou computadores na vida adulta.",
            "Capacitando os jovens a pesquisar, checar fontes, analisar intenções discursivas e produzir conteúdo ético.",
            "Obrigando os estudantes a acreditarem apenas nas mensagens enviadas por emissoras de TV aberta.",
            "Proibindo a leitura de jornais e revistas que contenham seções de opinião e editorial.",
            "Exigindo que todos os jovens decorem nomes de ministros do Supremo Tribunal Federal."
        ],
        "A educação midiática desenvolve a autonomia crítica, transformando o jovem em consumidor consciente e produtor responsável de informação."
    ),
    # Q30 (D)
    (
        "Observe: Uma postagem diz 'O governo vai confiscar o dinheiro dos bancos amanhã!'. Ao checar, o leitor descobre que a matéria é de 1990. Trata-se de:",
        [
            "Um fato de ontem que se repetirá amanhã com certeza absoluta na economia.",
            "Uma mensagem de felicitações enviada por funcionários aposentados do banco central.",
            "Um poema parnasiano que utiliza figuras de linguagem sobre moedas de prata antigas.",
            "Um conteúdo requentado tirado de sua época histórica para causar pânico desnecessário hoje.",
            "Um anúncio comemorativo do aniversário de fundação das instituições bancárias do país."
        ],
        "Reciclar pânicos financeiros do passado sem citar o ano original é tática suja para destabilizar a tranquilidade econômica dos cidadãos."
    ),
    # Q31 (B)
    (
        "Qual é a atitude de um cidadão responsável ao receber uma fake news em um grupo familiar no aplicativo de mensagens?",
        [
            "Repassar imediatamente para todos os vizinhos do condomínio para assustá-los.",
            "Alertar com educação e afeto no grupo, enviando o link de uma checagem confiável que desmente o boato.",
            "Começar a agredir e ofender com xingamentos a pessoa idosa que compartilhou o link.",
            "Fingir que não viu a mentira e esperar que ela se espalhe por toda a cidade.",
            "Sair da família para sempre e nunca mais comparecer aos encontros de fim de ano."
        ],
        "O diálogo empático e fundamentado em provas ('Tia, essa notícia é antiga e foi desmentida aqui...') interrompe a cadeia de desinformação com amor e respeito."
    ),
    # Q32 (D)
    (
        "Em um caso de denúncia jornalística infundada que arruinou a vida de uma pessoa inocente, a lei garante:",
        [
            "O direito de o jornalista continuar inventando mais acusações contra a mesma vítima.",
            "A proibição de a vítima contratar advogados para defender sua honra perante o tribunal.",
            "A transferência da residência da vítima para outro estado da federação com despesas próprias.",
            "O direito de resposta proporcional ao agravo e indenização material e moral contra os difamadores.",
            "A concessão de medalhas de honra ao mérito para os redatores que publicaram a mentira."
        ],
        "O artigo 5º da Constituição Federal assegura o direito de resposta e a justa reparação indenizatória contra abusos da imprensa."
    ),
    # Q33 (A)
    (
        "O que diferencia uma paródia humorística declarada de uma fake news maliciosa?",
        [
            "A paródia usa o absurdo cômico evidente e não busca enganar; a fake news simula seriedade factual para ludibriar.",
            "A paródia é sempre escrita em latim clássico e a fake news em língua portuguesa coloquial.",
            "A paródia é proibida em países democráticos e a fake news é autorizada em todos os fóruns.",
            "A paródia defende exclusivamente governos autoritários e a fake news defende partidos ecológicos.",
            "Não existe nenhuma distinção entre o riso da paródia e a calúnia da desinformação intencional."
        ],
        "A paródia escancara seu tom satírico e lúdico (ex: canais de humor); a desinformação veste a roupagem da verdade para enganar o leitor."
    ),
    # Q34 (C)
    (
        "Por que as chamadas 'fontes anônimas' devem ser tratadas com rigoroso cuidado redobrado na apuração?",
        [
            "Porque fontes anônimas são sempre pessoas fictícias criadas por computadores de empresas de games.",
            "Porque as leis brasileiras proíbem que cidadãos conversem em particular com repórteres investigativos.",
            "Porque quem não assume o que diz pode ter interesses escusos ou vinganças pessoais ao acusar terceiros.",
            "Porque o anonimato é obrigatório apenas para os editores de charges e tiras de entretenimento.",
            "Porque textos sem nomes de pessoas devem ser compulsoriamente eliminados das edições dominicais."
        ],
        "O repórter deve cruzar o que diz a fonte sem nome com documentos concretos e provas periciais antes de endossar a denúncia."
    ),
    # Q35 (E)
    (
        "Em uma matéria de divulgação sobre alimentação saudável, o site exibe botões gigantes piscando 'COMPRE O COMPOSTO AGORA'. Isso indica:",
        [
            "Um modelo exemplar de artigo científico chancelado por hospitais universitários de ponta.",
            "Um comunicado do ministério da saúde incentivando o consumo de grãos integrais no café da manhã.",
            "Uma pesquisa de opinião pública realizada pelo Instituto Brasileiro de Geografia e Estatística.",
            "Uma obra literária clássica em prosa de ficção dedicada à vida bucólica dos agricultores.",
            "Um informe publicitário comercial disfarçado de jornalismo para vender produtos sem comprovação médica."
        ],
        "A publicidade clandestina (branded content dissimulado) confunde o leitor, traindo a independência editorial em troca de vendas."
    ),
    # Q36 (C)
    (
        "O que o leitor deve verificar ao notar que uma imagem de acidente vem cortada de forma muito fechada?",
        [
            "Se a lente da câmera fotográfica foi polida antes da realização do disparo luminoso.",
            "Se o fotógrafo utilizava equipamentos modernos importados de feiras de tecnologia.",
            "Se o enquadramento fechado não está ocultando elementos ao redor que mudariam o sentido da cena.",
            "Se a imagem foi impressa em preto e branco para economizar tintas coloridas na redação.",
            "Se o jornal pagou os direitos autorais para as personagens que aparecem ao fundo da imagem."
        ],
        "Cortes maliciosos em fotos e vídeos são usados para suprimir elementos essenciais que desmentiriam a versão inventada pelo manipulador."
    ),
    # Q37 (E)
    (
        "Como a pressa pelo imediatismo da publicação ('dar o furo jornalístico') pode ameaçar a ética profissional?",
        [
            "A pressa melhora a qualidade da checagem ao obrigar o repórter a trabalhar com rapidez extrema.",
            "O imediatismo impede que as matérias contenham fotografias de personagens humanas da cidade.",
            "A rapidez na publicação diminui o consumo de energia elétrica nos servidores da empresa.",
            "O furo de reportagem é uma infração que resulta em prisão preventiva de todos os redatores.",
            "A ânsia de publicar antes dos concorrentes pode levar à veiculação de boatos falsos sem a devida checagem."
        ],
        "A velocidade cega é a maior inimiga da exatidão: a obrigação ética de confirmar a verdade é superior à vaidade de ser o primeiro a postar."
    ),
    # Q38 (B)
    (
        "Em um debate público, quando uma pessoa ataca o caráter de quem fala em vez de rebater seus argumentos (*ataque ad hominem*), temos:",
        [
            "Um procedimento argumentativo elegante e recomendado pelos manuais de retórica clássica.",
            "Uma falácia lógica que desvia da discussão dos fatos para tentar desqualificar a pessoa que fala.",
            "Uma prova científica definitiva que encerra qualquer controvérsia sobre o assunto debatido.",
            "Uma exigência das regras de debates parlamentares no plenário do congresso nacional.",
            "Uma oração subordinada substantiva apositiva com verbo no modo subjuntivo imperfeito."
        ],
        "O ataque pessoal é recurso desonesto de quem não possui argumentos e dados para sustentar suas teses com maturidade."
    ),
    # Q39 (D)
    (
        "Por que as chamadas 'teorias da conspiração' encontram facilidade para proliferar em tempos de crise e medo?",
        [
            "Porque teorias conspiratórias são fundamentadas em equações matemáticas comprovadas por satélites.",
            "Porque os governos de todo o planeta financiam canais virtuais para assustar os cidadãos comuns.",
            "Porque as escolas de Ensino Fundamental ensinam essas teorias nas aulas de ciências da natureza.",
            "Porque oferecem explicações simplistas, fantasiosas e bodes expiatórios para problemas complexos e dolorosos.",
            "Porque as empresas de telecomunicações diminuem o preço do tráfego de dados durante crises sanitárias."
        ],
        "Em momentos de angústia, narrativas conspiratórias criam vilões imaginários e dão a falsa sensação de que tudo é controlado por forças secretas."
    ),
    # Q40 (A)
    (
        "Qual é a atitude emancipatória de um cidadão digital crítico perante os conteúdos que consome diariamente?",
        [
            "Duvidar metodicamente, cruzar dados, buscar múltiplas fontes e agir com responsabilidade ética ao compartilhar.",
            "Acreditar em todas as postagens que tenham mais de dez mil curtidas em perfis verificados.",
            "Bloquear o acesso à internet e viver isolado em montanhas sem comunicação com outros seres humanos.",
            "Repassar mensagens alarmistas para que outras pessoas descubram se a notícia é verídica ou não.",
            "Substituir todos os livros escolares pelas opiniões de influenciadores digitais da moda."
        ],
        "A cidadania crítica emancipa o sujeito: ele não é massa de manobra manipulável, mas agente consciente que valoriza a verdade."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: Um site noticia 'Vacina causa alteração no DNA humano!' citando 'médicos anônimos da Europa'. Como avaliar a consistência da matéria?",
        [
            "A matéria é consistente porque a medicina europeia possui renome internacional secular.",
            "O texto apresenta rigor acadêmico exemplar por proteger o anonimato de cientistas corajosos.",
            "Trata-se de uma reportagem que deve ser compartilhada para salvar a vida de parentes idosos.",
            "A matéria é inconsistente e fraudulenta: cita fontes anônimas, faz afirmações biológicas falsas e explora o medo sem comprovação empírica.",
            "O texto cumpre as normas da Organização Mundial da Saúde sobre a imunização coletiva de populações."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A análise do texto evidencia os elementos clássicos da farsa conspiratória: ausência de identificação dos especialistas ('médicos anônimos'), tese biologicamente absurda sobre o DNA e tom alarmista.\n>\n"
            "> - **Etapa 2:** O jornalismo científico exige ensaios clínicos revisados por pares e fontes institucionais claras; a matéria é uma peça de desinformação danosa à saúde pública."
        )
    ),
    # Q42 (A)
    (
        "Considere: Em ano eleitoral, um candidato publica uma gravação com voz sintetizada por computador atribuindo um crime ao rival. O caso tipifica:",
        [
            "Uso criminoso de manipulação digital (deepfake de áudio) para violar a soberania do pleito e difamar a honra do adversário.",
            "Um exercício de liberdade poética satírica autorizado pelas leis que regem a campanha política nacional.",
            "Uma ferramenta moderna de publicidade eleitoral recomendada pelas regras do tribunal superior eleitoral.",
            "Um recurso didático para demonstrar os talentos teatrais e de imitação de vozes do candidato que concorre.",
            "Uma forma inovadora de debater propostas de governo para a infraestrutura de rodovias do estado."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A sintetização artificial de voz forja uma confissão ou declaração que a pessoa real jamais proferiu, configurando fraude fática absoluta.\n>\n"
            "> - **Etapa 2:** O uso deliberado dessa tecnologia no contexto eleitoral visa falsear a vontade do eleitor e aniquilar a honra da vítima, constituindo crime eleitoral e calúnia grave."
        )
    ),
    # Q43 (C)
    (
        "Observe: Um jornal descobre que uma reportagem exclusiva acusou injustamente uma empresa e publica uma correção de duas linhas em página secundária. A atitude:",
        [
            "Cumpre com louvor todas as exigências morais e legais de transparência estabelecidas no país.",
            "Mostra que jornais impressos não precisam pedir desculpas quando cometem erros contra o comércio.",
            "Viola a proporcionalidade ética do direito de resposta, que exige espaço, visibilidade e destaque equivalentes ao dano causado.",
            "Comprova que a empresa acusada mentiu para os auditores e deve pagar indenização ao jornalista.",
            "Representa uma aula magistral de relações públicas recomendada pelas federações de indústrias."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A reportagem acusatória original foi manchete de capa com destaque de grande impacto na opinião pública.\n>\n"
            "> - **Etapa 2:** Esconder a errata em duas linhas no pé de página viola o princípio constitucional da proporcionalidade do agravo (Art. 5º, V da CF), demonstrando má-fé editorial."
        )
    ),
    # Q44 (E)
    (
        "Em um aplicativo de mensagens, circula uma imagem recortada de um gráfico oficial onde o eixo vertical começa em 50% em vez de 0%. Essa distorção gráfica:",
        [
            "Facilita o cálculo das médias aritméticas pelos estudantes do Ensino Fundamental.",
            "Segue as convenções matemáticas universais de desenho de diagramas cartesianos.",
            "Economiza tinta e pixels nos computadores que recebem o arquivo em redes comunitárias.",
            "Demonstra que o autor do gráfico desconhece a existência dos números pares na matemática.",
            "Trunca a escala para criar a ilusão visual enganosa de uma variação colossal que, na realidade, é mínima."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Gráficos com eixo truncado sem o ponto zero alteram a proporção geométrica das barras ou linhas em relação aos dados reais apurados.\n>\n"
            "> - **Etapa 2:** Essa manipulação infográfica induz o leitor desatento a enxergar um abismo estatístico inexistente, operando como tática refinada de desinformação visual."
        )
    ),
    # Q45 (B)
    (
        "Analise: Um veículo jornalístico financiado por uma montadora de automóveis nunca publica matérias sobre a poluição dos carros. A omissão revela:",
        [
            "A imparcialidade absoluta de uma equipe editorial que foca exclusivamente em notícias de esportes.",
            "Conflito de interesses que compromete a independência editorial do jornal perante seus patrocinadores comerciais.",
            "Que os veículos automotores contemporâneos não emitem nenhum tipo de gás carbônico na atmosfera.",
            "Uma exigência legal das leis de patentes que proíbe críticas a marcas registradas em cartórios.",
            "Um modelo virtuoso de parceria público-privada que deve ser copiado por todas as revistas acadêmicas."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A liberdade e a credibilidade jornalística exigem independência plena frente a interesses corporativos e pressões financeiras de anunciantes.\n>\n"
            "> - **Etapa 2:** Subordinar a pauta investigativa aos interesses de um patrocinador configura conflito de interesses ético, transformando o jornalismo em assessoria de propaganda subserviente."
        )
    ),
    # Q46 (E)
    (
        "Considere: Uma página de notícias utiliza o título 'Famoso ator falece após grave acidente!' e, ao abrir a matéria, descobre-se que era uma cena de novela. O caso é:",
        [
            "Uma homenagem artística à genialidade dos autores de teledramaturgia brasileira.",
            "Uma prova de que o teatro contemporâneo se confunde perfeitamente com a vida real dos artistas.",
            "Uma obra-prima da literatura em prosa de suspense que deve ser estudada em faculdades.",
            "Um comunicado da polícia civil informando a interdição das vias de trânsito da cidade.",
            "Um exemplo desonesto de caça-cliques (*clickbait*) que apela para a mentira na manchete para atrair tráfego pago."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A manchete mente deliberadamente sobre o mundo fático (afirma a morte real de uma pessoa viva) para mobilizar a comoção e o susto do público.\n>\n"
            "> - **Etapa 2:** O desmentido dentro do texto ('era cena de ficção') não redime a desonestidade do engano inicial; trata-se de fraude comunicativa voltada à monetização predatória."
        )
    ),
    # Q47 (B)
    (
        "Observe: Um influenciador recomenda a ingestão de cloro diluído para imunizar contra infecções. Especialistas alertam que a substância é tóxica. O influenciador alega 'liberdade de opinião'. A alegação:",
        [
            "Está correta, pois na internet cada pessoa pode prescrever tratamentos médicos sem prestar contas a ninguém.",
            "É juridicamente nula e moralmente perversa, pois a liberdade de expressão não protege a incitação ao envenenamento e crimes contra a saúde pública.",
            "Deveria ser acolhida pelos tribunais de justiça para evitar a censura ideológica aos canais de vídeo.",
            "Comprova que o cloro possui propriedades antibacterianas superiores às vacinas biológicas aprovadas.",
            "Mostra que os médicos não querem que os cidadãos descubram curas caseiras de custo baixo."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O direito de opinar não abrange a prescrição leiga de venenos ou a indução da coletividade a condutas que geram morte e lesões corporais graves.\n>\n"
            "> - **Etapa 2:** Disseminar tratamentos letais fere o direito fundamental à vida e à integridade física (Art. 5º da CF); a conduta extrapola a liberdade de manifestação e constitui ilícito penal."
        )
    ),
    # Q48 (D)
    (
        "Em um período eleitoral, grupos organizados inundam as redes com memes ridicularizando a aparência física de uma candidata mulher. Esse ataque visa:",
        [
            "Promover o humor gráfico pacífico e reflexivo ensinado nas aulas de artes visuais das escolas.",
            "Estimular a participação das mulheres na vida pública democrática e nos debates comunitários.",
            "Substituir os programas eleitorais em cadeia de rádio por ilustrações com temas cômicos suaves.",
            "Desviar o debate de propostas políticas reais por meio de violência política de gênero e misoginia desqualificadora.",
            "Ajudar a candidata a ganhar votos demonstrando que ela sabe rir de suas próprias fotografias."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O ataque desvia deliberadamente da discussão programática de governo para focar no corpo e na sexualidade da mulher que disputa o poder.\n>\n"
            "> - **Etapa 2:** A agressão opera como violência política de gênero, recorrendo a estereótipos sexistas para constranger e afastar mulheres dos espaços de representação cívica."
        )
    ),
    # Q49 (A)
    (
        "Analise: 'O instituto de pesquisas declarou empate técnico entre os candidatos, pois a diferença estava dentro da margem de erro'. O jornal titula 'Candidato A massacra nas urnas!'. O título:",
        [
            "Contradiz os dados matemáticos informados pelo instituto para criar um enquadramento falso e tendencioso.",
            "Traduz com perfeição o cálculo de probabilidades estatísticas elaborado pelos analistas matemáticos.",
            "Foi escrito em tom de poesia épica para celebrar a festa cívica da democracia partidária.",
            "Segue com fidelidade o manual de jornalismo de dados adotado pelos grandes jornais de circulação.",
            "Comprova que as margens de erro devem ser multiplicadas por dez em todas as pesquisas eleitorais."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O instituto técnico atestou que a diferença entre os concorrentes é estatisticamente nula ('empate técnico na margem de erro').\n>\n"
            "> - **Etapa 2:** O verbo 'massacrar' no título do jornal subverte o dado objetivo da ciência estatística, criando uma mentira deliberada para favorecer um dos lados e enganar o leitor."
        )
    ),
    # Q50 (C)
    (
        "Considere: Um perfil de rede social sem foto real e com nome falso publica denúncias anônimas contra professores de uma escola. A comunidade deve:",
        [
            "Compartilhar as acusações imediatamente para proteger os estudantes antes de qualquer checagem.",
            "Acreditar no perfil anônimo porque pessoas sem nome nunca mentem na internet contemporânea.",
            "Desconfiar do anonimato covarde, repudiar o linchamento virtual e acionar a direção da escola e os órgãos competentes para apuração formal.",
            "Fazer pichações nos muros da cidade reproduzindo as denúncias anônimas daquele perfil.",
            "Fechar a instituição de ensino municipal para que nenhum jovem precise mais ter aulas presenciais."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O anonimato nas redes frequentemente é escudo para o cometimento de difamações covardes e perseguições injustas sem qualquer prova.\n>\n"
            "> - **Etapa 2:** A cidadania responsável exige o repúdio ao linchamento moral nas redes; denúncias sérias devem seguir os canais institucionais com direito de ampla defesa e provas."
        )
    ),
    # Q51 (A)
    (
        "Em uma matéria de checagem, a agência classifica um vídeo viral como 'FALSO' e anexa a gravação integral original que desmente a montagem. Essa postura:",
        [
            "Demonstra rigor metódico exemplar, fornecendo a contraprova documental definitiva para desarmar a desinformação.",
            "Comete violação de direitos autorais ao exibir o vídeo integral que pertencia ao criador do boato.",
            "Obriga a agência de checagem a pagar multas judiciais por desmentir conteúdos que viralizaram rápido.",
            "Mostra que os checadores de fatos estão em conluio com os partidos de oposição ao governo.",
            "Substitui o papel dos juízes e da polícia federal em julgamentos formais de crimes tributários."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A desinformação desmorona quando confrontada com a integridade do fato não adulterado.\n>\n"
            "> - **Etapa 2:** Ao apresentar a fonte primária original completa, a agência de fact-checking empodera o leitor, oferecendo a verdade fática incontestável contra a mentira fabricada."
        )
    ),
    # Q52 (B)
    (
        "Observe: Um estudante recebe uma mensagem que começa com 'CUIDADO: Não coma maçãs este mês, pois estão infectadas por um vírus fatal!'. O texto não tem data, autor ou fonte oficial. Esse texto é:",
        [
            "Um boletim informativo oficial emitido pelo ministério da agricultura e pecuária.",
            "Um boato clássico (*hoax*) desenhado com táticas de pânico para provocar alarme social e desinformação.",
            "Uma recomendação de nutricionistas esportivos para melhorar a alimentação dos atletas de vôlei.",
            "Uma obra literária moderna de poesia surrealista sobre a fragilidade dos alimentos agrícolas.",
            "Um comunicado da polícia militar para interditar as feiras livres de todos os municípios."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O texto exibe todos os sintomas de um boato digital (hoax): ausência de autoria identificada, sem data de ocorrência, apelo alarmista de perigo biológico e sem chancela de órgãos sanitários.\n>\n"
            "> - **Etapa 2:** O objetivo é mobilizar o medo irracional para fazer o texto circular viralmente; o dever do leitor crítico é não compartilhar e romper o ciclo do pânico."
        )
    ),
    # Q53 (D)
    (
        "Analise: 'A empresa de cosméticos declarou que não realiza testes em animais. Investigação do Ministério Público revelou cem coelhos em sofrimento em seus laboratórios'. A manchete ética é:",
        [
            "'Empresa de cosméticos é modelo mundial de respeito absoluto à vida de todos os animais'.",
            "'Animais de laboratório adoram participar de testes de xampus e cremes hidratantes de beleza'.",
            "'Ministério Público comete crime de perseguição contra empresários honestos da indústria nacional'.",
            "'Ministério Público flagra testes em animais em fábrica que alegava práticas sustentáveis'.",
            "'Coelhos de laboratório fogem para a floresta após quebrarem as portas da fábrica de cosméticos'."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A verdade factual apurada pelos fiscais da lei desmentiu categoricamente o discurso publicitário da empresa que alegava não testar em animais.\n>\n"
            "> - **Etapa 2:** A manchete jornalística ética deve refletir o fato comprovado com sobriedade e precisão ('Ministério Público flagra testes...'), sem atenuar a mentira corporativa nem sensacionalizar."
        )
    ),
    # Q54 (C)
    (
        "Considere: Um portal de notícias publica 'Pesquisa comprova que ler livros aumenta a inteligência em 40%'. Ao checar o estudo, lê-se que 'a leitura estimula conexões neurais'. O portal cometeu:",
        [
            "Uma paráfrase perfeita recomendada por todas as academias científicas de medicina humana.",
            "Um elogio sublime à importância dos professores de língua portuguesa na formação dos jovens.",
            "Uma distorção por exagero e invenção de números inexistentes para gerar um título sensacionalista.",
            "Um crime inafiançável de lesa-pátria contra o patrimônio histórico e artístico nacional.",
            "Uma obra poética que não tem qualquer compromisso com a ciência nem com a verdade fática."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O estudo original apresenta uma conclusão qualitativa ampla sobre estímulos de redes neurais, sem quantificar percentuais mágicos.\n>\n"
            "> - **Etapa 2:** O portal inventou uma porcentagem fictícia ('40% de inteligência') para produzir uma manchete hiperbólica atrativa, violando a integridade da divulgação científica."
        )
    ),
    # Q55 (E)
    (
        "Observe: Um jornal recusa a proposta de uma construtora que oferecia dez mil reais para que não fosse publicada uma reportagem sobre desabamento de prédios. A conduta:",
        [
            "Demonstra que os jornalistas não sabem negociar valores altos em transações financeiras de mercado.",
            "Deveria ter sido punida pelo sindicato das construtoras por quebra de acordos comerciais urbanos.",
            "Comprova que prédios desabam por causas naturais que não dependem da qualidade dos materiais.",
            "Prejudica a economia da cidade ao fechar as portas para investimentos imobiliários privados.",
            "Cumpre o código de ética deontológico, reafirmando que a segurança pública e a verdade não estão à venda."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A tentativa da construtora de comprar o silêncio da imprensa sobre mortes e desabamentos constitui tentativa imoral de suborno e corrupção.\n>\n"
            "> - **Etapa 2:** A recusa firme da redação reafirma a dignidade e a independência do jornalismo ético, cujo dever primeiro é proteger a vida dos cidadãos por meio da verdade."
        )
    ),
    # Q56 (E)
    (
        "Em um site sobre tecnologia, o autor afirma: 'Todos os celulares da marca X explodem sem motivo!'. A checagem mostra que houve dois casos isolados em milhões vendidos. O texto cometeu:",
        [
            "Uma generalização indutiva falsa e desonesta que transforma casos residuais em regra universal.",
            "Uma dedução matemática impecável baseada em leis fundamentais da física termodinâmica moderna.",
            "Um poema parnasiano sobre o calor das baterias de íon de lítio no verão sul-americano.",
            "Um comunicado da defesa civil municipal alertando todos os proprietários de aparelhos móveis.",
            "Uma aula magistral sobre o funcionamento de placas de circuito impresso de computadores de bordo."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A amostragem estatística real evidencia dois incidentes pontuais em um universo de dezenas de milhões de unidades funcionais.\n>\n"
            "> - **Etapa 2:** O uso da palavra totalizadora 'todos' extrapola de forma desonesta a realidade factual, criando pânico e difamação comercial contra o fabricante por meio de generalização falsa."
        )
    ),
    # Q57 (D)
    (
        "Considere: Em uma página de humor, um meme mostra a foto de um político com orelhas de burro. Essa manifestação enquadra-se como:",
        [
            "Um crime de lesa-majestade que exige a aplicação de penas de prisão perpétua em regime fechado.",
            "Uma pesquisa científica sobre a semelhança zoológica entre mamíferos equídeos e governantes de estado.",
            "Um manual técnico de desenho anatômico recomendado pelos livros didáticos de biologia evolutiva.",
            "Sátira e charge no campo do humor gráfico, protegidas pela liberdade de expressão desde que não cometam crime de ódio.",
            "Uma diretriz pedagógica formulada pelo ministério da educação para avaliação de candidatos a cargos públicos."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A caricatura e a sátira política que exageram traços ou usam animais para criticar a atuação de homens públicos são históricas na tradição democrática.\n>\n"
            "> - **Etapa 2:** Desde que não descambe para o racismo, a discriminação ou a incitação ao crime, o humor satírico e a charge fazem parte da livre crítica que o poder público deve tolerar."
        )
    ),
    # Q58 (C)
    (
        "Observe: Um jornal publica uma foto de uma vítima de atropelamento sangrando na calçada sem qualquer censura na capa. A crítica ética aponta:",
        [
            "Que o fotógrafo deveria ter utilizado filtros coloridos de redes sociais para deixar a cena mais animada.",
            "Que a calçada estava mal iluminada e o jornal deveria ter exigido a troca dos postes de iluminação da rua.",
            "Violação da dignidade humana por apelo ao sensacionalismo mórbido e desrespeito à dor da família da vítima.",
            "Uma aula exemplar de primeiros socorros que ensina a população a cuidar de ferimentos urbanos.",
            "Que a vítima deveria ter assinado um termo de exclusividade para que o jornal cobrasse pelas fotos na internet."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A cobertura de tragédias e acidentes urbanos exige compaixão e limites éticos no uso da imagem de pessoas vulneráveis em sofrimento.\n>\n"
            "> - **Etapa 2:** Exibir corpos ensanguentados em manchetes de grande circulação constitui exploração mórbida da tragédia (sensacionalismo barato), violando a dignidade da vítima e de seus entes queridos."
        )
    ),
    # Q59 (B)
    (
        "Analise: 'P: O senhor aceitou o suborno da mineradora? R: Eu amo esta cidade e todos os seus cidadãos'. Como classificar a resposta da autoridade?",
        [
            "Uma resposta transparente e objetiva que encerra todas as dúvidas sobre as finanças do acusado.",
            "Uma manobra de desvio retórico (fuga da pergunta) que apela para o patriotismo sentimental para fugir da acusação.",
            "Uma aula de oratória clássica que deve ser copiada por todos os professores de língua portuguesa do país.",
            "Uma declaração de amor recíproco que elimina a necessidade de os juízes analisarem as provas do processo.",
            "Uma oração sem sujeito que rejeita a presença de advérbios de negação na língua falada."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A pergunta é incisiva sobre corrupção e desvio de conduta ética ('aceitou o suborno?').\n>\n"
            "> - **Etapa 2:** O político recusa a resposta de sim ou não e refugia-se em um clichê emotivo ('amo esta cidade'), tentando desarmar o questionamento com sentimentalismo vazio para não se incriminar."
        )
    ),
    # Q60 (A)
    (
        "Ao dominar os princípios de Ética Editorial e Curadoria Crítica da Informação no 7º ano, o estudante torna-se apto a:",
        [
            "Navegar criticamente nas redes, identificar desinformações, defender a democracia e atuar com responsabilidade cívica.",
            "Repassar mensagens alarmistas imediatamente para seus amigos para ganhar mais seguidores em redes sociais.",
            "Acreditar que todas as notícias que circulam na internet possuem o mesmo valor de verdade comprovada.",
            "Desprezar a leitura de fontes primárias e documentos oficiais por considerá-los difíceis e cansativos.",
            "Fechar todos os jornais e revistas do país para evitar que a população tenha acesso a opiniões divergentes."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O eixo integrador da BNCC (EF67LP01, EF67LP02, EF67LP03, EF69LP01) visa formar leitores autônomos, cidadãos éticos e consumidores críticos de mídias digitais.\n>\n"
            "> - **Etapa 2:** Essa formação emancipa o jovem contra a manipulação algorítmica, capacitando-o a reconhecer mentiras, valorizar o jornalismo sério e fortalecer a convivência democrática plural."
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
unidade_temática: "Campo Jornalístico-Midiático e Cidadania Digital"
objeto_de_conhecimento: "Ética Editorial, Liberdade de Imprensa, Desinformação e Fake News: Algoritmos, Bolhas Sociais e Curadoria Crítica da Informação"
habilidades: "EF67LP01, EF67LP02, EF67LP03, EF69LP01"
ebook_fonte: "ef67lp01-ef67lp03-etica-editorial-fake-news.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Ética Editorial, Liberdade de Imprensa e Desinformação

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
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP01 | dificuldade: {dif} | objeto: etica-editorial-analise-midia -->\n"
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

1. BRASIL. [Constituição (1988)]. **Constituição da República Federativa do Brasil**. Brasília, DF: Senado Federal, 1988.
2. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
3. BUCCI, Eugênio. **Sobre Ética e Imprensa**. 2. ed. São Paulo: Companhia das Letras, 2000.
4. PARISER, Eli. **O Filtro Invisível: O que a Internet está Escondendo de Você**. Rio de Janeiro: Zahar, 2012.
5. SANTAELLA, Lucia. **A Pós-Verdade é Verdadeira ou Falsa?**. São Paulo: Estação das Letras e Cores, 2018.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 12!")

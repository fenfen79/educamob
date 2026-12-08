# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 16: Liberdade de Expressão, Cidadania Digital e o Marco Civil da Internet (7º Ano - Língua Portuguesa)
Habilidades: EF67LP18, EF69LP21, EF69LP23
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis com resoluções em duas etapas)
Gabarito equilibrado: 12 A, 12 B, 12 C, 12 D, 12 E
"""

import sys
import difflib

# Gabaritos equilibrados (12 A, 12 B, 12 C, 12 D, 12 E)
gabaritos = [
    # Q01 - Q20 (Básicas): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    # Q21 - Q40 (Intermediárias): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    # Q41 - Q60 (Difíceis): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E"
]

raw_questions = [
    # =============================================================
    # BÁSICO (Q01 - Q20)
    # =============================================================
    # Q01 (A)
    (
        "Como se denomina o princípio do Marco Civil que assegura o tráfego de dados na rede sem distinção de conteúdo?",
        [
            "Neutralidade da rede, impedindo que provedores discriminem pacotes de dados.",
            "Liberdade total de anonimato para usuários de computadores.",
            "Cobrança proporcional de mensagens enviadas por aplicativos.",
            "Censura comercial obrigatória de páginas de conteúdo científico.",
            "Exclusão sumária de sites mantidos por instituições governamentais."
        ],
        "A neutralidade da rede garante tratamento isonômico a todos os dados trafegados na internet."
    ),
    # Q02 (B)
    (
        "Qual é o diploma legal federal brasileiro conhecido popularmente como a 'Constituição da Internet'?",
        [
            "O Código Florestal Brasileiro de Preservação Ambiental.",
            "O Marco Civil da Internet, formalizado pela Lei nº 12.965/2014.",
            "O Estatuto do Torcedor para eventos em estádios esportivos.",
            "A Consolidação das Leis do Trabalho em regime de escritório.",
            "O Regulamento Nacional de Trânsito para condutores de veículos."
        ],
        "O Marco Civil da Internet (Lei nº 12.965/2014) fixou os direitos, deveres e princípios para uso da rede no país."
    ),
    # Q03 (C)
    (
        "O que a Constituição Federal de 1988 estabelece expressamente sobre o anonimato na manifestação de pensamentos?",
        [
            "Permite o anonimato total desde que o autor utilize apelidos criativos.",
            "Exige o anonimato obrigatório para qualquer mensagem publicada online.",
            "Veda terminantemente o anonimato, garantindo que o autor responda por abusos.",
            "Autoriza perfis anônimos exclusivamente para estudantes do ensino fundamental.",
            "Recomenda o anonimato em todas as disputas verbais travadas nas redes."
        ],
        "O artigo 5º, inciso IV da Carta Magna veda o anonimato na manifestação livre de ideias."
    ),
    # Q04 (D)
    (
        "Como se conceitua a prática sistemática de agressões e humilhações contra colegas por meio de telas e celulares?",
        [
            "Curadoria crítica de imagens em páginas colaborativas.",
            "Exercício sadio da liberdade de brincar em horários escolares.",
            "Estratégia de moderação neutra adotada em salas de estudo virtual.",
            "Cyberbullying, caracterizado por ataques repetitivos no ambiente digital.",
            "Prática de pesquisa escolar orientada por professores e tutores."
        ],
        "O cyberbullying envolve intimidação, humilhação e perseguição continuada através de canais virtuais."
    ),
    # Q05 (E)
    (
        "Qual é a condição essencial para que plataformas e empresas coletem legalmente dados pessoais de um usuário?",
        [
            "O envio de presentes impressos para o endereço residencial da família.",
            "A aprovação preliminar por voto secreto dos vizinhos do bairro.",
            "O pagamento de mensalidades em dinheiro para órgãos federais de trânsito.",
            "A assinatura de termos em língua estrangeira sem necessidade de tradução.",
            "O consentimento livre, expresso e informado fornecido pelo titular dos dados."
        ],
        "A coleta de dados pessoais exige anuência prévia, clara, livre e informada do internauta."
    ),
    # Q06 (A)
    (
        "Segundo a regra geral do artigo 19 do Marco Civil, quando uma rede social deve retirar uma publicação ofensiva?",
        [
            "Após receber ordem judicial específica determinando a exclusão do conteúdo.",
            "Assim que qualquer usuário fizer um protesto anônimo em comentários.",
            "Somente se o autor da postagem enviar carta registrada concordando com a remoção.",
            "Exclusivamente durante os finais de semana e feriados nacionais.",
            "Nunca, pois as redes sociais estão isentas de cumprir ordens de juízes."
        ],
        "Em regra, a responsabilização das plataformas depende do descumprimento de ordem judicial de remoção."
    ),
    # Q07 (B)
    (
        "Qual caso grave autoriza a exclusão imediata de conteúdo ilícito sem necessidade de aguardar decisão de um juiz?",
        [
            "Discussões esportivas acaloradas sobre placares de partidas de futebol.",
            "Vazamento não consentido de fotos íntimas ou cenas de nudez da vítima.",
            "Críticas sinceras sobre a pontualidade no atendimento de lanchonetes locais.",
            "Comentários discordantes sobre a qualidade de filmes de ficção científica.",
            "Debates teóricos entre estudantes sobre regras gramaticais da língua portuguesa."
        ],
        "O artigo 21 do Marco Civil impõe remoção imediata após simples aviso em casos de nudez não autorizada."
    ),
    # Q08 (C)
    (
        "Como se identifica tecnicamente o endereço numérico exclusivo que cada dispositivo recebe ao navegar na web?",
        [
            "Código de barra postal dos correios.",
            "Número de série da carteira de identidade física.",
            "Endereço de IP (Internet Protocol), que rastreia os pontos de acesso.",
            "Prefixo telefônico de chamadas internacionais a cobrar.",
            "Chave de segurança de cofres bancários comerciais."
        ],
        "O endereço de IP identifica o dispositivo na rede e viabiliza a localização técnica do emitente."
    ),
    # Q09 (D)
    (
        "Qual atitude é recomendada logo após identificar que alguém está sofrendo ameaças em um grupo de mensagens?",
        [
            "Apagar todas as mensagens imediatamente para esquecer o ocorrido.",
            "Reencaminhar as ofensas para outros grupos escolares para rir da situação.",
            "Criar perfis anônimos para revidar as ofensas com palavras piores.",
            "Preservar as provas por meio de capturas de tela com datas, links e horários.",
            "Abandonar o uso de aparelhos eletrônicos sem avisar os pais ou professores."
        ],
        "Preservar as mensagens e imagens comprobatórias é o passo inicial indispensável para a apuração dos fatos."
    ),
    # Q10 (E)
    (
        "O que diferencia uma manifestação crítica legítima de uma publicação criminosa de discurso de ódio na internet?",
        [
            "O tamanho do texto postado nas páginas das redes sociais.",
            "A quantidade de curtidas recebidas de amigos da mesma turma escolar.",
            "O uso de fotografias com filtros coloridos nas publicações públicas.",
            "O horário do dia em que a mensagem é transmitida nos aplicativos.",
            "A incitação à violência, ao preconceito ou à desumanização de pessoas ou grupos."
        ],
        "O discurso de ódio agride a dignidade e incita ódio ou violência contra grupos vulneráveis."
    ),
    # Q11 (A)
    (
        "Qual documento emitido por cartório de notas serve para comprovar formalmente a existência de ofensas na internet?",
        [
            "Ata notarial, que confere fé pública ao conteúdo visualizado em sites.",
            "Certidão de nascimento autenticada em arquivo municipal.",
            "Contrato particular de prestação de serviços educacionais.",
            "Recibo de pagamento de tarifas de energia residencial.",
            "Guia de recolhimento de impostos alfandegários estaduais."
        ],
        "A ata notarial atesta com fé pública que a página ou mensagem realmente existia e continha os fatos narrados."
    ),
    # Q12 (B)
    (
        "No Brasil, como a legislação recente tipifica as agressões sistemáticas praticadas no formato de cyberbullying?",
        [
            "Como simples travessuras infantis desprovidas de repercussão na vida comunitária.",
            "Como crime previsto no Código Penal, sujeitando autores e famílias a medidas legais.",
            "Como faltas administrativas punidas unicamente com a perda temporária do recreio.",
            "Como matéria a ser julgada exclusivamente por comissões de grêmios estudantis.",
            "Como conduta recomendada para testar a resistência emocional de colegas de sala."
        ],
        "A Lei nº 14.811/2024 inseriu o bullying e o cyberbullying no Código Penal brasileiro."
    ),
    # Q13 (C)
    (
        "Por qual motivo um provedor de conexão não pode diminuir a velocidade de acesso de um blog educacional sem fins lucrativos?",
        [
            "Porque os computadores escolares usam monitores antigos de tubo.",
            "Porque o conteúdo de história nacional não gasta bytes de memória física.",
            "Porque o princípio da neutralidade da rede proíbe discriminar velocidade por conteúdo.",
            "Porque as escolas públicas possuem isenção no pagamento de água e saneamento.",
            "Porque o texto dos blogs é redigido em língua portuguesa com vocabulário simples."
        ],
        "A neutralidade da rede veda a criação de vias lentas para favorecer portais que pagam taxas adicionais."
    ),
    # Q14 (D)
    (
        "Qual é a sigla da lei federal que disciplina o tratamento de dados pessoais de cidadãos no território nacional?",
        [
            "CLT, voltada às normas de contratação de operários da indústria.",
            "SUS, encarregado da distribuição de medicamentos em postos de saúde.",
            "BNCC, que estabelece os currículos da educação básica escolar.",
            "LGPD, Lei Geral de Proteção de Dados Pessoais de número 13.709/2018.",
            "ABNT, responsável pela padronização técnica de referências acadêmicas."
        ],
        "A LGPD (Lei nº 13.709/2018) regulamenta a custódia, o tratamento e a proteção de dados pessoais no Brasil."
    ),
    # Q15 (E)
    (
        "Ao navegar em redes sociais, como o estudante deve tratar suas informações confidenciais de endereço e rotina?",
        [
            "Publicar o endereço completo e os horários das aulas no perfil aberto a todos.",
            "Compartilhar a chave de casa com seguidores recém-adicionados que não conhece.",
            "Autorizar que aplicativos de jogos acessem suas conversas pessoais sem questionar.",
            "Enviar fotos do uniforme escolar com o nome do colégio bem visível a estranhos.",
            "Preservar a privacidade, compartilhando dados íntimos somente com pessoas de confiança."
        ],
        "Manter cautela e resguardar dados pessoais evita golpes, sequestros virtuais e exposições indevidas."
    ),
    # Q16 (A)
    (
        "O que ocorre quando um adolescente cria um perfil falso na internet com o objetivo de ofender e caluniar terceiros?",
        [
            "Comete ato infracional análogo a crime contra a honra, podendo responder na Justiça.",
            "Fica protegido pelo princípio constitucional da livre expressão de opiniões.",
            "Ganha imunidade legal caso utilize computadores disponibilizados em bibliotecas.",
            "Recebe elogios dos moderadores da rede por testar a segurança dos servidores.",
            "Fica livre de penalidades desde que apague as postagens antes de dormir."
        ],
        "O uso de fakes para atacar a honra alheia configura ato infracional com responsabilização na Vara da Infância."
    ),
    # Q17 (B)
    (
        "Qual órgão de proteção e canal independente auxilia no acolhimento de denúncias de crimes cibernéticos no Brasil?",
        [
            "Conselho Nacional de Trânsito para motoristas de carga rodoviária.",
            "SaferNet Brasil, em cooperação com o Ministério Público Federal.",
            "Associação Brasileira de Fabricantes de Brinquedos Educativos.",
            "Sindicato dos Trabalhadores no Comércio Atacadista de Alimentos.",
            "Comissão Municipal de Obras Públicas e Manutenção de Pontes."
        ],
        "A SaferNet opera linhas diretas de denúncia e apoio psicológico para vítimas de violência virtual no Brasil."
    ),
    # Q18 (C)
    (
        "Em termos jurídicos, o que significa dizer que nenhum direito fundamental na internet é absoluto?",
        [
            "Significa que os juízes podem cancelar todas as contas das redes sem justificativa.",
            "Significa que o governo pode proibir a compra de telefones portáteis pelas famílias.",
            "Significa que os direitos encontram limites no respeito aos direitos dos outros cidadãos.",
            "Significa que apenas cidadãos idosos possuem garantias reconhecidas pela Constituição.",
            "Significa que toda página digital deve ser autorizada por votação parlamentar anual."
        ],
        "A liberdade individual de expressão não pode ser utilizada como escudo para ferir a honra e a vida de outrem."
    ),
    # Q19 (D)
    (
        "Como a prática de linchamento virtual nas redes sociais atinge psicologicamente as vítimas dessas agressões em massa?",
        [
            "Fortalecendo o prestígio acadêmico da pessoa perante as universidades internacionais.",
            "Melhorando o rendimento nas disciplinas escolares em função da notoriedade obtida.",
            "Proporcionando novas amizades virtuais interessadas em debates filosóficos profundos.",
            "Provocando quadros graves de ansiedade, depressão, isolamento social e crises de pânico.",
            "Eliminando qualquer sentimento de timidez na hora de apresentar seminários orais."
        ],
        "O linchamento coletivo gera danos devastadores à integridade psíquica e emocional do estudante atingido."
    ),
    # Q20 (E)
    (
        "Qual é o papel ético de um estudante de 7º ano ao presenciar ofensas ou cyberbullying em grupos de mensagens?",
        [
            "Curtir as mensagens agressivas para encorajar os agressores a continuarem zombando.",
            "Repassar as montagens humilhantes para os grupos de amigos de outros bairros vizinhos.",
            "Fazer comentários irônicos adicionais para aumentar o número de visualizações do post.",
            "Fingir que não leu as ofensas e incentivar que a vítima abandone a escola de vez.",
            "Reprovar a agressão, acolher a vítima e notificar responsáveis e professores de confiança."
        ],
        "A solidariedade ativa e o rompimento da cadeia de agressão constituem conduta ética fundamental de cidadania."
    ),

    # =============================================================
    # INTERMEDIÁRIO (Q21 - Q40)
    # =============================================================
    # Q21 (A)
    (
        "Uma operadora móvel lança um plano oferecendo acesso gratuito a um portal de compras, mas cobrando pedágio de sites educativos. A prática é:",
        [
            "Ilegal, por ferir o artigo 9º do Marco Civil que estabelece a neutralidade da rede.",
            "Válida, pois o consumidor pode escolher livremente quais sites deseja abrir.",
            "Permitida, desde que a operadora comunique a novidade por meio de mensagens de texto.",
            "Legítima, porque empresas privadas têm autonomia plena para fixar preços e acessos.",
            "Adequada, caso o valor arrecadado seja doado para asfalto de vias municipais."
        ],
        "A neutralidade proíbe acordos comerciais que criem vias de dados privilegiadas em prejuízo de outros portais."
    ),
    # Q22 (B)
    (
        "Um estudante afirma: 'Na internet eu escrevo o que eu quiser, pois tenho liberdade total de expressão'. De acordo com a lei, essa visão é:",
        [
            "Correta, pois a Constituição não estabelece nenhuma barreira para falas nas redes.",
            "Equivocada, pois a liberdade de expressão encontra limites nos direitos alheios e veda crimes.",
            "Verdadeira, desde que as mensagens sejam digitadas após o encerramento do horário escolar.",
            "Adequada, desde que o usuário utilize computadores instalados em residências familiares.",
            "Perfeita, porque a legislação sobre crimes vigora apenas fora do ambiente digital."
        ],
        "A liberdade de manifestação não autoriza calúnias, injúrias, difamações nem incitação a preconceitos."
    ),
    # Q23 (C)
    (
        "Durante um trabalho em grupo, um aplicativo de fotos solicita acesso total aos contatos telefônicos e à localização. Pela LGPD, o aplicativo:",
        [
            "Pode recolher os dados sem aviso caso a empresa desenvolvedora esteja no exterior.",
            "Tem o direito de comercializar a lista de contatos para agências de publicidade.",
            "Só pode coletar dados estritamente necessários ao serviço e com anuência prévia e clara.",
            "Pode gravar as conversas dos estudantes para aprimorar assistentes de voz automaticamente.",
            "Está autorizado a publicar as fotografias em murais abertos de visualização global."
        ],
        "O princípio da necessidade e finalidade da LGPD restringe o acesso de dados ao mínimo essencial do serviço."
    ),
    # Q24 (D)
    (
        "Um usuário cria um perfil falso para caluniar um professor nas redes. A autoridade policial solicita a identificação. O provedor:",
        [
            "Pode apagar as informações para proteger a honra dos usuários cadastrados na rede.",
            "Deve cobrar uma compensação financeira do docente antes de prestar os esclarecimentos.",
            "Está proibido de cooperar com delegacias por força do princípio de privacidade absoluta.",
            "É obrigado a fornecer os registros de conexão e o endereço de IP mediante ordem judicial.",
            "Pode encaminhar dados fictícios de outros países para encerrar o inquérito policial."
        ],
        "Os provedores são legalmente obrigados a armazenar e fornecer registros técnicos para investigações autorizadas."
    ),
    # Q25 (E)
    (
        "Um estudante recebe em seu celular uma imagem íntima de uma aluna de outra turma. Ao compartilhar essa foto com terceiros, o estudante:",
        [
            "Pratica uma brincadeira inofensiva própria da convivência digital entre colegas.",
            "Exerce legitimamente seu direito de liberdade de expressão e difusão de notícias.",
            "Ajuda a alertar a família da vítima sobre a existência do material constrangedor.",
            "Comete apenas infração ao regimento da sala de aula sem nenhuma repercussão penal.",
            "Comete ato infracional gravíssimo e pode responder judicialmente por dano moral e crime."
        ],
        "A redistribuição de material íntimo não consentido é crime e ato infracional com severas punições legais."
    ),
    # Q26 (A)
    (
        "Analise: 'Art. 7º O acesso à internet é essencial ao exercício da cidadania'. O que esse mandamento legal reconhece?",
        [
            "A conectividade como direito básico fundamental para o estudo, trabalho e participação democrática.",
            "A obrigatoriedade de que todos os cidadãos comprem aparelhos de última geração.",
            "A proibição do uso de livros físicos e cadernos impressos em colégios públicos.",
            "A permissão para que os usuários descumpram normas de civilidade nos espaços virtuais.",
            "O dever estatal de fornecer jogos eletrônicos gratuitos a todas as famílias brasileiras."
        ],
        "O Marco Civil elevou o acesso à internet ao patamar de direito indispensável à cidadania e inclusão social."
    ),
    # Q27 (B)
    (
        "Em um grupo de estudos, um participante é retirado de forma humilhante e recebe dezenas de memes ofensivos. Essa conduta ilustra:",
        [
            "Uma técnica didática participativa aprovada pelas diretrizes curriculares nacionais.",
            "Um caso concreto de cyberbullying gerador de sofrimento moral e responsabilidade jurídica.",
            "Uma brincadeira tradicional que desenvolve a maturidade e a convivência fraterna.",
            "Uma modalidade contemporânea de debate regrado amparada pelos princípios retóricos.",
            "Um exercício de liderança estudantil voltado ao aprimoramento das normas de convivência."
        ],
        "Isolar intencionalmente e humilhar com memes no ambiente virtual constitui manifestação de cyberbullying."
    ),
    # Q28 (C)
    (
        "Por que tirar capturas de tela (prints) preservando a barra de endereços (URL) é essencial na produção de provas digitais?",
        [
            "Para economizar memória no cartão de armazenamento do aparelho celular.",
            "Para permitir que os peritos modifiquem as cores da interface das redes sociais.",
            "Para demonstrar a localização exata da página e atestar a veracidade da postagem investigada.",
            "Para impedir que as mensagens cheguem ao conhecimento dos diretores escolares.",
            "Para transformar o documento em uma peça artística destinada a concursos fotográficos."
        ],
        "A URL completa permite que os peritos localizem os servidores e a conta precisa onde o conteúdo foi veiculado."
    ),
    # Q29 (D)
    (
        "Qual é a diferença entre a regra geral de remoção de conteúdos do Artigo 19 e a regra excepcional do Artigo 21 do Marco Civil?",
        [
            "O Artigo 19 exige ata notarial e o Artigo 21 exige pronunciamento formal do parlamento.",
            "O Artigo 19 atende a crianças e o Artigo 21 aplica-se exclusivamente a cidadãos de maior idade.",
            "O Artigo 19 protege empresas e o Artigo 21 destina-se ao fechamento definitivo de sites.",
            "O Artigo 19 requer ordem judicial; o Artigo 21 impõe retirada rápida após simples notificação da vítima.",
            "O Artigo 19 autoriza o linchamento virtual e o Artigo 21 proíbe o envio de mensagens em grupo."
        ],
        "Para conteúdos comuns a ordem de um juiz é requerida; para imagens íntimas não consentidas o aviso basta."
    ),
    # Q30 (E)
    (
        "Se uma página na internet divulga mentiras sobre um estudante acusando-o falsamente de furtar celulares, ela comete:",
        [
            "Uso adequado de metáfora literária própria de contos policiais de mistério.",
            "Exercício sadio da liberdade de imprensa sem necessidade de comprovação fática.",
            "Crítica pedagógica autorizada pelas diretrizes do conselho tutelar municipal.",
            "Prática de pesquisa jornalística protegida pelo sigilo profissional de fontes.",
            "Crime de calúnia e difamação, gerando dever de indenização por prejuízos morais causados."
        ],
        "Imputar falsamente a prática de crime a uma pessoa constitui calúnia e ato ilícito com responsabilização civil."
    ),
    # Q31 (A)
    (
        "Como os algoritmos de recomendação em redes sociais podem intensificar o linchamento virtual de um usuário?",
        [
            "Privilegiando conteúdos que geram raiva e engajamento, ampliando o alcance do ataque em massa.",
            "Interrompendo as conexões de internet de todos os moradores do bairro envolvido.",
            "Substituindo os nomes dos agressores por termos técnicos de informática e robótica.",
            "Enviando avisos sonoros de paz para os computadores conectados à rede mundial.",
            "Bloqueando a publicação de fotografias que não possuam direitos autorais registrados."
        ],
        "Algoritmos focados em engajamento tendem a viralizar polêmicas e conflitos, fomentando ataques em manada."
    ),
    # Q32 (B)
    (
        "Um estudante posta mensagens defendendo a expulsão de pessoas de certa etnia de um bairro da cidade. A conduta do estudante:",
        [
            "Constitui manifestação protegida pela liberdade irrestrita de expressão e opinião.",
            "Configura discurso de ódio e racismo, atos ilícitos repudiados pela Constituição e pelas leis.",
            "Representa contribuição sociológica relevante para os estudos de geografia urbana.",
            "Trata-se de desabafo pessoal sem consequências jurídicas para a família do autor.",
            "Está autorizada caso o perfil possua menos de cinquenta seguidores registrados."
        ],
        "Incentivar segregação ou perseguição com base em etnia ou cor é crime inafiançável de racismo."
    ),
    # Q33 (C)
    (
        "Ao navegar em computadores compartilhados da escola, que providência assegura a privacidade do aluno após o uso?",
        [
            "Salvar todas as senhas pessoais no navegador para facilitar a entrada de novos colegas.",
            "Deixar a conta de correio eletrônico aberta para demonstrar espírito comunitário fraterno.",
            "Desconectar todas as contas (logout) e limpar o histórico de navegação e os cookies.",
            "Alterar o papel de parede da área de trabalho para chamar a atenção dos professores.",
            "Desligar os cabos de rede elétrica antes de salvar os arquivos produzidos em aula."
        ],
        "Fazer logout e limpar rastros evita que outros usuários acessem contas e dados pessoais indevidamente."
    ),
    # Q34 (D)
    (
        "O que a expressão 'pegada digital' (digital footprint) representa na formação da cidadania digital contemporânea?",
        [
            "O desenho da sola dos sapatos que os estudantes usam para entrar na sala de computação.",
            "A quantidade de horas que a bateria do computador permanece carregada durante o uso diário.",
            "A velocidade máxima que um provedor de internet atinge nos horários de maior fluxo urbano.",
            "O rastro de dados, postagens e interações que cada pessoa deixa gravado na rede ao longo da vida.",
            "O custo financeiro cobrado pelas empresas para instalar linhas de fibra óptica nas residências."
        ],
        "A pegada digital é o registro histórico permanente das ações, fotos e declarações do cidadão na internet."
    ),
    # Q35 (E)
    (
        "Uma vítima de difamação na internet procura uma delegacia de polícia civil. Qual informação ela deve apresentar prioritariamente?",
        [
            "O valor em dinheiro que pretende gastar na compra de um novo aparelho celular.",
            "As notas escolares obtidas nas disciplinas de ciências e língua portuguesa no bimestre.",
            "A relação dos jogos eletrônicos que costuma instalar nos momentos de recreio familiar.",
            "A marca e o modelo do roteador de internet instalado na sala de sua residência.",
            "Prints organizados com URLs, datas, horários, dados do perfil agressor e eventuais atas notariais."
        ],
        "Elementos de materialidade digital organizados e documentados viabilizam a ação ágil das equipes de investigação."
    ),
    # Q36 (A)
    (
        "Por que a cultura do cancelamento tóxico é considerada incompatível com a justiça democrática?",
        [
            "Porque condena sumariamente sem direito à defesa, promovendo humilhação e perseguição desmedida.",
            "Porque exige que todos os participantes leiam tratados clássicos de filosofia política.",
            "Porque reduz o lucro das grandes corporações internacionais detentoras das redes sociais.",
            "Porque impede que os estudantes usem aplicativos de mensagens durante as refeições diárias.",
            "Porque obriga as famílias a contratarem planos de internet com largura de banda superior."
        ],
        "O linchamento sumário priva o indivíduo do contraditório e da proporcionalidade, gerando violência psicológica."
    ),
    # Q37 (B)
    (
        "Em caso de cyberbullying grave com perseguição continuada, quais medidas de proteção o Judiciário pode determinar?",
        [
            "Obrigar a vítima a mudar de país e abandonar definitivamente a trajetória escolar.",
            "Ordem de busca e apreensão de aparelhos, remoção de contas e medidas protetivas de afastamento.",
            "Autorizar que a família da vítima revide os ataques criando páginas similares de deboche.",
            "Determinar que os professores atribuam notas máximas a todos os alunos envolvidos no conflito.",
            "Exigir que a escola suspenda o ensino de língua portuguesa até a pacificação do ambiente."
        ],
        "O juiz pode ordenar remoção de postagens, busca pericial de celulares e medidas que impeçam a aproximação dos agressores."
    ),
    # Q38 (C)
    (
        "Como a moderação preventiva de grupos escolares de mensagens em aplicativos ajuda a garantir a convivência ética?",
        [
            "Impedindo que os estudantes conversem sobre conteúdos das matérias escolares nos finais de semana.",
            "Obrigando que todas as mensagens enviadas sejam previamente impressas em papel timbrado.",
            "Estabelecendo regras claras de respeito, coibindo ofensas imediatas e responsabilizando abusos.",
            "Exigindo o pagamento de mensalidades em dinheiro para quem desejar enviar imagens de estudo.",
            "Permitindo que apenas os estudantes que tiram notas altas tenham acesso ao teclado do grupo."
        ],
        "Normas claras de conduta e moderação ativa previnem agressões, preservando o clima de fraternidade e aprendizado."
    ),
    # Q39 (D)
    (
        "Qual é o impacto de repassar piadas e vídeos que humilham colegas em redes sociais, mesmo sem ter sido o autor da gravação?",
        [
            "O repassador recebe imunidade legal por demonstrar apreço por produções de terceiros.",
            "O ato é neutro, pois a culpa pelas ofensas recai exclusivamente sobre quem realizou a filmagem.",
            "O estudante que compartilha torna-se cúmplice da violência e responde solidariamente pelo dano moral causado.",
            "O ato ajuda a pacificar os ânimos ao transformar uma tragédia pessoal em motivo de riso coletivo.",
            "O estudante ganha pontos curriculares adicionais na matéria de formação cívica e cidadã."
        ],
        "Quem propaga e multiplica a difamação amplia a lesão à vítima, tornando-se corresponsável pela agressão."
    ),
    # Q40 (E)
    (
        "Por qual motivo a cidadania digital deve ser ensinada e vivenciada nas salas de aula do Ensino Fundamental?",
        [
            "Para formar hackers especializados em derrubar servidores de instituições financeiras.",
            "Para proibir que as famílias utilizem aparelhos de telefonia celular em suas residências.",
            "Para transformar todos os estudantes em analistas de sistemas de bancos internacionais.",
            "Para eliminar o uso de computadores e retomar métodos medievais de registro manuscrito.",
            "Para capacitar o jovem a navegar com segurança, empatia, senso crítico e responsabilidade legal."
        ],
        "A educação para a cidadania digital constrói uma postura ética, segura e emancipada no uso das tecnologias."
    ),

    # =============================================================
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # =============================================================
    # Q41 (A)
    (
        "Um provedor de telecomunicações decide reduzir a velocidade de navegação de usuários que acessam plataformas de aulas abertas para incentivar a assinatura de um serviço pago parceiro. Avalie a conduta.",
        [
            "A conduta é frontalmente ilícita por violar a neutralidade da rede garantida pelo artigo 9º do Marco Civil.",
            "A prática é perfeitamente válida por expressar o princípio constitucional da livre concorrência comercial.",
            "A empresa tem respaldo legal caso avise os consumidores com trinta dias de antecedência no boleto.",
            "A medida é correta desde que a receita adicional seja investida na modernização de antenas de rádio.",
            "O procedimento é legítimo porque empresas privadas não se submetem às regras do Marco Civil da Internet."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O Art. 9º da Lei nº 12.965/2014 estabelece a neutralidade da rede, proibindo distinção de tráfego por interesses comerciais ou financeiros.\n>\n"
            "> - **Etapa 2:** Criar pistas lentas para sufocar serviços educativos e favorecer parceiros comerciais desvirtua a internet aberta e gera pesadas sanções regulatórias."
        )
    ),
    # Q42 (B)
    (
        "Um estudante cria um perfil anônimo e publica fotos manipuladas de uma colega com legendas humilhantes. Ao ser identificado pela polícia via endereço de IP, seus pais alegam imunidade por liberdade de expressão. Julgue a alegação.",
        [
            "A alegação dos pais é procedente, visto que sátiras na internet estão imunes a intervenções do Judiciário.",
            "A alegação é improcedente, pois a Constituição veda o anonimato e o Marco Civil autoriza a quebra de IP para punir ilícitos.",
            "Os pais têm razão caso comprovem que a aluna ofendida possui conta aberta em outra rede social concorrente.",
            "A quebra de IP é nula por violar o sigilo de telecomunicações consagrado nas convenções internacionais.",
            "A alegação é válida desde que o adolescente publique um pedido de desculpas informal no recreio da escola."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A liberdade de expressão não agasalha o anonimato (Art. 5º, IV da CF) nem autoriza agressões à honra e à intimidade de terceiros.\n>\n"
            "> - **Etapa 2:** O Marco Civil prevê o fornecimento judicial de registros de conexão e IPs, responsabilizando o agressor e gerando dever de indenização para os pais."
        )
    ),
    # Q43 (C)
    (
        "Uma rede social é notificada formalmente por uma estudante de 12 anos e seus pais sobre o vazamento de fotos íntimas da aluna em sua plataforma. A empresa recusa a remoção alegando que precisa de uma ordem judicial. Avalie a recusa.",
        [
            "A empresa agiu corretamente, pois a legislação proíbe retirar qualquer postagem sem autorização de um magistrado.",
            "A empresa tem razão caso as fotos tenham sido compartilhadas inicialmente pela própria vítima em grupos fechados.",
            "A recusa da empresa é ilícita, pois o Art. 21 do Marco Civil impõe remoção imediata em casos de nudez ou nudez não consentida.",
            "A empresa pode manter as imagens no ar desde que oculte o rosto da vítima com faixas pretas digitais.",
            "A conduta é aceitável caso a rede comprove que seu escritório de tecnologia está sediado em outro continente."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Em regra, a exclusão depende de ordem judicial (Art. 19), mas o Art. 21 traz expressa exceção para conteúdos que envolvam nudez ou atos íntimos.\n>\n"
            "> - **Etapa 2:** Havendo notificação dos representantes legais da vítima, a remoção deve ser imediata; a recusa atrai responsabilidade civil subsidiária da empresa."
        )
    ),
    # Q44 (D)
    (
        "Em um fórum escolar online, um usuário publica textos incitando o ódio e a violência física contra alunos estrangeiros recém-matriculados. O autor alega estar apenas expondo seu pensamento crítico. Como classificar a postagem?",
        [
            "Trata-se de manifestação de pensamento válida e tolerada nos debates de instituições educacionais democráticas.",
            "Trata-se de crítica sociológica construtiva que visa alertar a administração sobre políticas de controle de fronteiras.",
            "Trata-se de desabafo espontâneo de menor potencial ofensivo que não exige qualquer investigação policial formal.",
            "Trata-se de discurso de ódio criminoso e xenofobia, ilícito intolerável que extrapola os limites da liberdade de expressão.",
            "Trata-se de exercício regular de direito estudantil protegido pelo Estatuto da Criança e do Adolescente."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A liberdade de expressão termina onde se inicia a incitação ao preconceito, à violência ou à desumanização de pessoas.\n>\n"
            "> - **Etapa 2:** Promover ódio contra estrangeiros amolda-se ao crime de xenofobia e racismo, exigindo apuração infracional e remoção compulsória do material."
        )
    ),
    # Q45 (E)
    (
        "Um aplicativo de jogos infantis rastreia secretamente conversas e hábitos de compra das famílias para vender dados a bancos de marketing sem aviso. Sob a ótica da LGPD e do Marco Civil, essa prática é:",
        [
            "Legal, porque produtos voltados ao público infantojuvenil possuem isenção no cumprimento das diretrizes de sigilo.",
            "Válida, desde que o aplicativo seja baixado gratuitamente pelos usuários nas lojas virtuais oficiais.",
            "Permitida, caso os dados coletados sejam mantidos em servidores criptografados de última geração no país.",
            "Legítima, pois o consentimento é presumido quando o usuário clica no botão de início da partida eletrônica.",
            "Ilegal, por desrespeitar o dever de transparência, a proteção integral da criança e a exigência de consentimento livre e informado."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O tratamento de dados de crianças e adolescentes exige consentimento específico e em destaque dado por pelo menos um dos pais ou responsável.\n>\n"
            "> - **Etapa 2:** Rastrear conversas sem ciência e com fim comercial clandestino viola gravemente a LGPD e o Marco Civil, sujeitando o infrator a pesadas multas."
        )
    ),
    # Q46 (A)
    (
        "Considere: Três estudantes criam uma montagem humilhante com o rosto de um colega. Centenas de alunos de outras escolas passam a difamá-lo, exigindo que ele seja expulso. Qual fenômeno ocorreu?",
        [
            "Cyberbullying amplificado que degenerou em linchamento virtual com graves danos à integridade psíquica da vítima.",
            "Exercício sadio da liberdade de opinião comunitária voltado à promoção da ordem regimental na instituição.",
            "Metodologia inovadora de julgamento popular consagrada pela técnica legislativa contemporânea.",
            "Debate regrado interdisciplinar estruturado para avaliar a convivência social nos estabelecimentos de ensino.",
            "Prática pedagógica integradora que fortalece o espírito coletivo e a empatia nas redes de relacionamentos."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O ataque sistemático e intencional via ambiente virtual caracteriza o crime e ato infracional de cyberbullying.\n>\n"
            "> - **Etapa 2:** O engajamento massivo de terceiros estranhos ao conflito inicial configura a cultura do cancelamento e linchamento virtual tóxico."
        )
    ),
    # Q47 (B)
    (
        "Um estudante sofre difamação contínua em aplicativo de mensagens e decide reunir elementos probatórios. Ele apenas anota em um caderno os apelidos utilizados pelos agressores. Julgue a consistência probatória.",
        [
            "As anotações manuais são provas absolutas e suficientes para condenar os responsáveis em tribunais de justiça.",
            "O procedimento é insuficiente; é preciso capturar prints com URLs completas, datas, horários e lavrar ata notarial.",
            "O procedimento é exemplar, pois a palavra manuscrita da vítima possui fé pública perante as autoridades policiais.",
            "A anotação em caderno é a única via admitida pela legislação processual brasileira para apurar crimes cibernéticos.",
            "O estudante deve apenas memorizar os termos das mensagens ofensivas para repeti-los na ouvidoria do colégio."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A prova digital é volátil e precisa conter metadados (endereços de rede, links de perfis, data e hora precisos).\n>\n"
            "> - **Etapa 2:** Meras anotações à mão não comprovam a existência técnica das publicações; prints detalhados e atas notariais são indispensáveis."
        )
    ),
    # Q48 (C)
    (
        "Um juiz expede ordem específica mandando que uma rede social retire um vídeo ofensivo com ataques a um estudante no prazo de 48 horas. A empresa ignora o prazo e mantém a publicação por mais um mês. A consequência é:",
        [
            "A empresa não sofrerá penalidades caso afirme que a equipe de moderação estava de férias coletivas.",
            "O juiz é obrigado a pedir desculpas aos diretores da plataforma por emitir mandados em dias úteis.",
            "A empresa passa a responder subsidiariamente pelas perdas e danos causados à vítima a contar do término do prazo.",
            "A responsabilidade recai unicamente sobre a vítima que não contratou advogados para fiscalizar o cumprimento.",
            "O processo é arquivado automaticamente por decurso de prazo sem prejuízo para os administradores da rede."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Conforme o Art. 19 do Marco Civil, a imunidade de responsabilidade do provedor cessa após o descumprimento de ordem judicial de retirada.\n>\n"
            "> - **Etapa 2:** Ao ignorar o mandado, a rede social torna-se devedora solidária das indenizações civis por danos morais e materiais infligidos à pessoa ofendida."
        )
    ),
    # Q49 (D)
    (
        "Em debate escolar, um aluno defende que 'a internet deve ser uma terra sem leis para que a criatividade humana não seja amordaçada'. Qual argumento jurídico descontrói essa tese?",
        [
            "A legislação sobre internet encarece os custos de produção de peças teatrais e cinematográficas.",
            "O Marco Civil da Internet proíbe expressamente que artistas publiquem ilustrações digitais nas redes.",
            "A ausência de leis na internet favorece a realização de compras internacionais com isenção alfandegária.",
            "A internet é extensão da praça pública real; a ausência de normas consagra o arbítrio, a impunidade e a destruição de direitos.",
            "A criatividade depende exclusivamente de permissões concedidas pelas câmaras municipais de vereadores."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Espaços sem lei não geram liberdade, mas a barbárie do mais forte contra os mais vulneráveis.\n>\n"
            "> - **Etapa 2:** O Marco Civil estabelece garantias essenciais (privacidade, neutralidade e direitos) para que a criatividade floresça com respeito e segurança."
        )
    ),
    # Q50 (E)
    (
        "Um estudante de 7º ano recebe um link de página que hospeda imagens íntimas vazadas de colegas e decide reencaminhar o link em três grupos do bairro. Julgue a responsabilidade do estudante.",
        [
            "O estudante fica isento de culpa por não ter sido ele o criador original do arquivo visual compartilhado.",
            "O estudante agiu com urbanidade ao divulgar o link para que os colegas pudessem auditar a qualidade técnica da imagem.",
            "O ato é neutro e amparado pelo princípio da liberdade de navegação na grande rede mundial de computadores.",
            "O estudante comete mera falta de educação doméstica que não possui relevância perante a legislação da infância.",
            "O estudante cometeu ato infracional grave de difusão de material ilícito, respondendo civil e infracionalmente pelo dano."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Compartilhar o elo de acesso a conteúdos íntimos não autorizados amplifica a agressão e viola o Art. 21 do Marco Civil e o ECA.\n>\n"
            "> - **Etapa 2:** A conduta é equiparada a crime de divulgação de cena de estupro ou intimidade, sujeitando o jovem e seus pais a sanções socioeducativas e cíveis."
        )
    ),
    # Q51 (A)
    (
        "Uma escola implanta uma política de mediação digital onde estudantes aprendem a identificar fake news, respeitar a privacidade e repudiar discursos de ódio. O alinhamento dessa ação com a BNCC decorre:",
        [
            "Do desenvolvimento das competências gerais de cultura digital e de empatia, diálogo e cidadania responsável.",
            "Da obrigatoriedade de substituir aulas práticas de ciências por oficinas de programação de computadores.",
            "Da necessidade de formar fiscais voluntários para monitorar a correspondência privada das famílias da turma.",
            "De diretrizes que determinam a eliminação das provas escritas em todas as séries do Ensino Fundamental.",
            "De convênios comerciais assinados com conglomerados de telecomunicações para venda de pacotes de dados."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A BNCC (competência geral 5 e habilidades EF67LP18 e EF69LP21) preconiza o uso ético, crítico e significativo das tecnologias digitais.\n>\n"
            "> - **Etapa 2:** A formação para a cidadania digital capacita o jovem a atuar de forma reflexiva, respeitando os direitos humanos e repudiando a violência online."
        )
    ),
    # Q52 (B)
    (
        "Um perfil em rede social acusa falsamente uma estudante de ter roubado materiais pedagógicos do laboratório de ciências. A aluna decide exigir retratação. Qual instrumento legal ampara seu pedido?",
        [
            "O Código de Trânsito Brasileiro que disciplina o uso de vias terrestres nas zonas urbanas.",
            "O direito de resposta garantido pela Constituição e a reparação civil por calúnia e dano moral.",
            "O Código Florestal Brasileiro que cuida da preservação de reservas de matas ciliares.",
            "A Consolidação das Leis do Trabalho que disciplina as jornadas de trabalho dos operários.",
            "O Estatuto do Torcedor que rege a venda de bilhetes em eventos esportivos profissionais."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O Art. 5º, V da Constituição assegura o direito de resposta proporcional ao agravo, além de indenização por dano material e moral.\n>\n"
            "> - **Etapa 2:** A imputação falsa de crime tipifica calúnia no Código Penal, determinando a retirada da postagem e o ressarcimento dos prejuízos suportados."
        )
    ),
    # Q53 (C)
    (
        "Em um grupo de troca de materiais escolares, um aluno publica mensagens com xingamentos homofóbicos direcionados a outro colega. O moderador do grupo apaga os xingamentos e o agressor reclama de censura. Avalie.",
        [
            "O agressor tem razão, pois ninguém pode ter postagens apagadas em aplicativos de telefonia móvel.",
            "O moderador cometeu crime de abuso de poder ao intervir nas trocas linguísticas entre estudantes da turma.",
            "O moderador agiu legitimamente, pois discursos discriminatórios e ilícitos violam a lei e não gozam de proteção constitucional.",
            "O moderador deve ser punido pela coordenação da escola com perda do direito de assistir às aulas práticas.",
            "O agressor tem o direito de repetir as agressões em dobro para compensar a mensagem apagada."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A liberdade de expressão não protege discursos de ódio nem ofensas discriminatórias tipificadas como ilícitos na ordem constitucional.\n>\n"
            "> - **Etapa 2:** A moderação de comunidades e ambientes escolares tem o dever ético e legal de estancar agressões e preservar a integridade moral dos participantes."
        )
    ),
    # Q54 (D)
    (
        "Um estudante encontra em um site de vendas anúncios oferecendo a compra de bancos de dados com nomes e endereços de alunos de colégios públicos. Sob a ótica da LGPD, essa comercialização é:",
        [
            "Uma oportunidade legítima para as empresas aumentarem suas receitas comerciais em tempos de crise.",
            "Um procedimento comum respaldado pelo princípio da liberdade de comercialização de bens imateriais.",
            "Um modelo eficiente de cadastramento que facilita o acesso das famílias a cursos preparatórios.",
            "Crime e infração administrativa gravíssima de vazamento e venda não autorizada de dados de menores.",
            "Uma prática autorizada desde que a transação financeira seja efetuada por meio de transferências digitais."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A LGPD veda categoricamente o comércio clandestino de dados pessoais, fixando regime especial de proteção para crianças e jovens.\n>\n"
            "> - **Etapa 2:** O fato constitui ato ilícito que atrai investigação da Autoridade Nacional de Proteção de Dados (ANPD) e do Ministério Público com pesadas multas."
        )
    ),
    # Q55 (E)
    (
        "Um influenciador digital incita seus seguidores a perseguirem uma adolescente de 12 anos em suas redes, ordenando que enviem milhares de ameaças. O influenciador responde por:",
        [
            "Simples infração de trânsito em virtude do excesso de tráfego de dados gerado nos servidores.",
            "Exercício regular da liberdade artística de criação de conteúdos para entretenimento público.",
            "Prática pedagógica de esclarecimento cívico destinada a testar a popularidade da jovem.",
            "Atividade comercial legítima que visa gerar engajamento nas plataformas digitais internacionais.",
            "Induzimento criminoso ao cyberbullying, dano moral coletivo e crime de ameaça e perseguição (stalking)."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Instigar o público ao ataque em manada (linchamento virtual) transforma o influenciador em autor intelectual e partícipe de todos os atos ilícitos.\n>\n"
            "> - **Etapa 2:** A conduta tipifica os crimes de perseguição (Art. 147-A do CP), ameaça e cyberbullying, gerando severa responsabilização criminal e indenizatória."
        )
    ),
    # Q56 (A)
    (
        "Analise: 'Art. 8º A garantia do direito à privacidade e à liberdade de expressão nas comunicações é condição para o pleno exercício do direito de acesso à internet'. Esse artigo demonstra que:",
        [
            "A privacidade e a liberdade de expressão são pilares indissociáveis e complementares na convivência na rede.",
            "A liberdade de expressão só deve ser concedida a usuários que abrirem mão integralmente de sua privacidade.",
            "O acesso à internet pode ser cancelado pelo poder público caso os usuários utilizem aplicativos de mensagens.",
            "As comunicações privadas devem ser submetidas à fiscalização prévia de comissões parlamentares federais.",
            "A privacidade na rede é um privilégio transitório reservado às grandes corporações industriais do país."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O legislador do Marco Civil reconheceu que sem privacidade o cidadão teme manifestar suas ideias livres de vigilância indevida.\n>\n"
            "> - **Etapa 2:** Os dois princípios sustentam o ecossistema democrático da internet, devendo ser harmonizados e garantidos mutuamente pelo Estado."
        )
    ),
    # Q57 (B)
    (
        "Uma família descobre que vídeos de seu filho pequeno foram gravados no pátio da escola por um estranho e postados em página de monetização. À luz do ECA e do Marco Civil, a família deve:",
        [
            "Permitir a exibição caso a página envie à família uma porcentagem dos valores de monetização arrecadados.",
            "Exigir a imediata remoção do conteúdo por violação ao direito de imagem da criança e acionar a autoridade policial.",
            "Aguardar que o vídeo alcance um milhão de visualizações antes de tomar qualquer providência jurídica formal.",
            "Cobrar da prefeitura a construção de muros de aço no entorno de todas as escolas públicas da região.",
            "Aceitar a publicação por entender que o pátio da escola é praça pública sem proteção de imagem."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A imagem de crianças e adolescentes é protegida com prioridade absoluta pelo ECA, vedando exploração comercial não autorizada por responsáveis.\n>\n"
            "> - **Etapa 2:** O Marco Civil ampara a solicitação de remoção sumária do material ilícito, além de autorizar ação de reparação por danos morais e materiais."
        )
    ),
    # Q58 (C)
    (
        "Durante uma eleição para o grêmio estudantil, uma chapa cria memes zombando da aparência de uma candidata. A comissão eleitoral do grêmio deve:",
        [
            "Premiar os autores dos memes por demonstrarem talento na utilização de softwares gráficos de edição.",
            "Transferir a eleição para o ano seguinte para que todos os estudantes esqueçam o episódio ofensivo.",
            "Advertir formalmente os agressores, determinar a exclusão do material e exigir campanha baseada em propostas éticas.",
            "Permitir que a chapa ofendida revide os ataques criando montagens sobre a família dos concorrentes.",
            "Cancelar a participação de todos os alunos do 7º ano nas atividades cívicas do colégio."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A disputa cívica e democrática exige debate substantivo sobre planos de trabalho, repudiando ataques à honra e à aparência física.\n>\n"
            "> - **Etapa 2:** A atuação pedagógica da comissão zela pela ética, restabelecendo a igualdade entre as candidaturas e coibindo o cyberbullying eleitoral."
        )
    ),
    # Q59 (D)
    (
        "Um usuário alega que postou mensagens difamatórias em um grupo fechado de cinco amigos e que, por ser ambiente privado, a lei não se aplica. Julgue a alegação.",
        [
            "A alegação é correta, pois o Código Penal brasileiro atua somente em postagens realizadas em redes abertas a todos.",
            "A alegação é válida caso os cinco participantes assinem um compromisso verbal de silêncio absoluto no recinto.",
            "A alegação é aceitável desde que o autor do post declare arrependimento perante os membros daquele círculo íntimo.",
            "A alegação é falsa; ofensas proferidas em grupos restritos configuram crime contra a honra e autorizam processo judicial.",
            "A alegação é procedente porque a internet em ambientes fechados não utiliza dados de protocolo de IP."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A honra de uma pessoa pode ser atingida perante terceiros em qualquer ambiente, seja uma praça pública ou um grupo fechado de mensagens.\n>\n"
            "> - **Etapa 2:** A imputação ofensiva propagada a mais de uma pessoa tipifica os crimes de injúria, calúnia ou difamação, sujeitando o autor a processo criminal e cível."
        )
    ),
    # Q60 (E)
    (
        "Ao finalizar o estudo sobre o Marco Civil da Internet, qual síntese expressa com fidelidade a conduta esperada de um cidadão digital consciente?",
        [
            "Aproveitar o anonimato de perfis virtuais para propagar piadas agressivas sem assumir responsabilidades.",
            "Acreditar cegamente em qualquer notícia recebida em aplicativos desde que venha acompanhada de imagens fortes.",
            "Recusar o diálogo com colegas que apresentem posicionamentos políticos divergentes sobre temas públicos.",
            "Delegar exclusivamente às grandes empresas de tecnologia a tarefa de julgar o que é certo e o que é errado na rede.",
            "Exercer a liberdade com responsabilidade, respeitar a privacidade alheia, combater o ódio e valorizar a verdade."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A cidadania digital conjuga o pleno domínio das ferramentas técnicas à adesão reflexiva aos valores da empatia e dos direitos humanos.\n>\n"
            "> - **Etapa 2:** Um cidadão digital consciente compreende que a liberdade de expressão floresce com a verdade, a tolerância, o respeito mútuo e a solidariedade."
        )
    )
]

def validar_regras():
    print(f"Total de questões: {len(raw_questions)}")
    assert len(raw_questions) == 60, f"Esperava 60 questões, obteve {len(raw_questions)}"
    
    # 1. Contagem do gabarito
    cont = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    for g in gabaritos:
        cont[g] += 1
    print("Contagem do gabarito:", cont)
    for letra, qtd in cont.items():
        assert qtd == 12, f"Erro no gabarito: {letra} possui {qtd} ocorrências!"

    # 2. Comprimento e termos proibidos
    termos_proibidos = [
        "consubstancia", "prerrogativa", "prescinde", "inexorável", "efêmera",
        "estamental", "macroeconômico", "deixis", "dêitico", "oração reduzida",
        "mesóclise", "dicotomia", "assertiva", "elucubração", "R$"
    ]
    for idx, (enunc, alts, res) in enumerate(raw_questions):
        q_num = idx + 1
        assert len(enunc) <= 420, f"Q{q_num}: Enunciado com {len(enunc)} chars (> 420)"
        for a_idx, alt in enumerate(alts):
            assert len(alt) <= 210, f"Q{q_num} alt {chr(97+a_idx)}: {len(alt)} chars (> 210)"
        
        texto_completo = enunc + " " + " ".join(alts) + " " + (res if isinstance(res, str) else "")
        for t in termos_proibidos:
            assert t.lower() not in texto_completo.lower(), f"Q{q_num}: termo proibido '{t}' detectado!"

    # 3. Similaridade cruzada (< 55%)
    enunciados = [q[0] for q in raw_questions]
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            r = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            assert r < 0.55, f"Q{i+1} e Q{j+1} similares ({r*100:.1f}%): '{enunciados[i][:40]}' vs '{enunciados[j][:40]}'"

    # 4. Prefixo de 3 palavras (<= 6)
    prefixos = {}
    for enunc in enunciados:
        palavras = enunc.strip().split()
        if len(palavras) >= 3:
            pfx = " ".join(palavras[:3]).lower()
            prefixos[pfx] = prefixos.get(pfx, 0) + 1
    max_pfx = max(prefixos.values())
    print(f"Máximo de repetição de prefixo de 3 palavras: {max_pfx}")
    assert max_pfx <= 6, f"Prefixo excedeu limite de 6 repetições: {prefixos}"

def gerar_markdown():
    header = """---
série: "7º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo de Atuação na Vida Pública e Cidadania Digital"
objeto_de_conhecimento: "Liberdade de Expressão, Cidadania Digital e o Marco Civil da Internet: Privacidade, Neutralidade da Rede e Responsabilidade nas Redes Sociais"
habilidades: "EF67LP18, EF69LP21, EF69LP23"
ebook_fonte: "ef67lp18-ef69lp21-marco-civil-internet.md"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
distribuicao_gabarito: "12 A, 12 B, 12 C, 12 D, 12 E"
tempo_estimado_resolucao: "120-150 minutos"
status_de_revisao: "Homologado"
fonte_bibliografica: "BRASIL. [Marco Civil da Internet (2014)]. Lei nº 12.965, de 23 de abril de 2014. Estabelece princípios, garantias, direitos e deveres para o uso da Internet no Brasil. Brasília, DF: Presidência da República, 2014; BRASIL. [Lei Geral de Proteção de Dados Pessoais (2018)]. Lei nº 13.709, de 14 de agosto de 2018. Brasília, DF: Presidência da República, 2018; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; LEMOS, Ronaldo; SOUZA, Carlos Affonso. Marco Civil da Internet: Construção e Aplicação. São Paulo: Revista dos Tribunais, 2016; ZUBOFF, Shoshana. A Era do Capitalismo de Vigilância: A Luta por um Futuro Humano na Nova Fronteira do Poder. Rio de Janeiro: Intrínseca, 2020."
---

# Banco de Exercícios: Liberdade de Expressão, Cidadania Digital e o Marco Civil da Internet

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
        tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP18, EF69LP21, EF69LP23 | dificuldade: {dif} | objeto: liberdade-expressao-marco-civil-internet -->\n"
        body.append(tag)
        body.append(f"### Questão {q_num:02d}\n\n")
        body.append(f"{enunc}\n\n")
        
        for alt_letter, alt_text in zip("abcde", alts):
            body.append(f"{alt_letter}) {alt_text}\n")
        body.append("\n")
        
        body.append(f"> **Gabarito:** ({gab})\n>\n")
        if q_num <= 40:
            body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
        else:
            body.append(f"> **Resolução:** {res}\n\n")

    footer = """## Referências Bibliográficas

1. BRASIL. [Marco Civil da Internet (2014)]. **Lei nº 12.965, de 23 de abril de 2014**. Estabelece princípios, garantias, direitos e deveres para o uso da Internet no Brasil. Brasília, DF: Presidência da República, 2014.
2. BRASIL. [Lei Geral de Proteção de Dados Pessoais (2018)]. **Lei nº 13.709, de 14 de agosto de 2018**. Brasília, DF: Presidência da República, 2018.
3. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
4. LEMOS, Ronaldo; SOUZA, Carlos Affonso. **Marco Civil da Internet: Construção e Aplicação**. São Paulo: Revista dos Tribunais, 2016.
5. ZUBOFF, Shoshana. **A Era do Capitalismo de Vigilância: A Luta por um Futuro Humano na Nova Fronteira do Poder**. Rio de Janeiro: Intrínseca, 2020.
"""

    return header + "".join(body) + footer

if __name__ == "__main__":
    validar_regras()
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 16!")

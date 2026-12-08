# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 14 de Língua Portuguesa - 6º Ano:
Objeto: Cultura Digital e Hipertexto: A Navegação Não Linear por Hiperlinks, Multimodalidade e Curadoria Crítica de Fontes na Web
Habilidades: EF67LP01, EF67LP03, EF67LP08
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-14-hipertexto-hiperlinks-curadoria-digital/ebooks/ef67lp01-ef67lp03-hipertexto-curadoria-exercicios.md"
TEMP_DRAFT = "temp_draft.md"

GABARITO = [
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A"
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Jornalístico-Midiático e Cultura Digital"
objeto_de_conhecimento: "Cultura Digital e Hipertexto: A Navegação Não Linear por Hiperlinks, Multimodalidade e Curadoria Crítica de Fontes na Web"
habilidades: "EF67LP01, EF67LP03, EF67LP08"
ebook_fonte: "ef67lp01-ef67lp03-hipertexto-curadoria.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Cultura Digital, Hipertexto e Curadoria

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Como se define a estrutura do hipertexto na navegação da web?",
            [
                "Uma estrutura de texto em rede conectada por links clicáveis, permitindo múltiplos caminhos de leitura.",
                "Um livro impresso muito comprido que possui mais de mil páginas numeradas em sequência.",
                "Um poema barroco escrito exclusivamente com letras desenhadas à mão com tinta nanquim.",
                "Uma frase nominal sem verbos que só pode ser lida da direita para a esquerda.",
                "Um bilhete escolar enviado por mensagem de papel dobrado durante o intervalo."
            ],
            "O hipertexto organiza blocos de informação interligados por nós e elos (links), rompendo a linearidade rígida."
        ),
        # Q02 (B)
        (
            "Como se define a leitura linear tradicional em livros impressos?",
            [
                "Uma leitura em que o leitor clica em palavras azuis para assistir a vídeos.",
                "Uma leitura contínua e sequencial, do início ao fim, seguindo a ordem pré-fixada pelo autor.",
                "Uma navegação em que o leitor sorteia as páginas com um dado de seis faces.",
                "Um modo de ler em que as imagens substituem totalmente as palavras escritas.",
                "Uma prática de pular capítulos inteiros para adivinhar o final da narrativa."
            ],
            "A leitura linear convencional segue a ordenação unívoca de parágrafos e capítulos disposta nas páginas físicas."
        ),
        # Q03 (C)
        (
            "O que é um hiperlink (ou link) na página da internet?",
            [
                "O botão que desliga a energia elétrica do computador de mesa.",
                "Um programa que apaga arquivos de texto sem aviso prévio.",
                "Uma conexão eletrônica ativa que remete o usuário a outro ponto do texto ou a outra página da rede.",
                "A marca da empresa que fabricou o teclado do aparelho celular.",
                "O sinal de pontuação obrigatório colocado no final de cada parágrafo de notícia."
            ],
            "O hiperlink é a ponte digital clicável que transporta o navegador a documentos, dados ou mídias correlacionadas."
        ),
        # Q04 (D)
        (
            "O que caracteriza um texto multimodal na cultura contemporânea?",
            [
                "Aquele que foi traduzido para cinco idiomas antigos da Europa.",
                "Aquele composto apenas por números romanos e tabelas de juros bancários.",
                "Aquele que só pode ser lido durante o dia em dias de sol pleno.",
                "Aquele que combina simultaneamente dois ou mais sistemas semióticos, como palavras, imagens, sons e vídeos.",
                "Aquele escrito apenas por inteligência artificial sem nenhuma revisão humana."
            ],
            "Multimodalidade é a integração orquestrada de diferentes modos de significar (verbal, visual, auditivo, cinético)."
        ),
        # Q05 (E)
        (
            "Qual das seguintes opções exemplifica um recurso visual em uma matéria digital?",
            [
                "O som da voz do locutor explicando as regras da gincana.",
                "O parágrafo de abertura que responde à pergunta do lide.",
                "O clique do mouse sobre um botão interativo da tela.",
                "A fala em discurso direto colocada entre aspas pelo repórter.",
                "Um infográfico colorido com gráficos e mapas explicativos sobre o tema."
            ],
            "Infográficos, ilustrações, diagramas e mapas são recursos do sistema semiótico visual."
        ),
        # Q06 (B)
        (
            "O que significa realizar a curadoria crítica de conteúdos na internet?",
            [
                "Copiar o primeiro texto que surge nos resultados de busca e colar no trabalho.",
                "Pesquisar, filtrar, auditar a confiabilidade e organizar informações relevantes e verídicas.",
                "Apagar todas as fotos do computador para economizar espaço de memória.",
                "Acreditar em qualquer mensagem compartilhada por colegas em grupos de jogos online.",
                "Comprar livros escolares usados em feiras livres de rua aos sábados."
            ],
            "Curadoria digital é a seleção judiciosa, a checagem de veracidade e a organização ética do conhecimento na web."
        ),
        # Q07 (C)
        (
            "Em pesquisas escolares, qual tipo de endereço web (domínio) oferece maior confiabilidade documental oficial?",
            [
                "Sites de blogs livres criados por autores anônimos sem data.",
                "Páginas de vendas de suplementos alimentares milagrosos.",
                "Domínios institucionais com a terminação '.gov.br' (governamentais) ou '.edu.br' (universitários).",
                "Redes sociais em que qualquer usuário pode postar sem identificação.",
                "Fóruns virtuais de humor e memes sem moderação editorial."
            ],
            "Domínios '.gov.br' (órgãos públicos) e '.edu.br' (universidades) possuem chancela institucional e dados auditados."
        ),
        # Q08 (D)
        (
            "Por que o leitor de um hipertexto é considerado um coautor de seu percurso de leitura?",
            [
                "Porque ele precisa reescrever o texto no teclado antes de começar a ler.",
                "Porque ele tem autorização para apagar os parágrafos que considerar desinteressantes.",
                "Porque ele recebe um pagamento financeiro do autor original da matéria.",
                "Porque ele escolhe ativamente em quais links clicar, construindo sua própria trilha de navegação.",
                "Porque ele deve assinar seu nome completo no rodapé de todas as páginas acessadas."
            ],
            "Ao decidir quais hiperlinks acionar, o leitor determina a ordem, a profundidade e a rota de sua experiência de aprendizagem."
        ),
        # Q09 (E)
        (
            "Qual é a função básica de um hiperlink de expansão conceitual em uma reportagem?",
            [
                "Desligar a conexão wi-fi para economizar bateria do smartphone.",
                "Obrigar o leitor a comprar um produto eletrônico anunciado na tela.",
                "Mudar as cores da página do navegador para preto e branco.",
                "Encerrar a leitura com um aviso sonoro de alarme.",
                "Permitir ao leitor aprofundar um termo técnico ou científico sem sobrecarregar o texto principal."
            ],
            "O link de expansão oferece acesso imediato a definições ou dados detalhados para quem deseja aprofundar."
        ),
        # Q10 (A)
        (
            "Identifique o elemento sonoro presente em produções textuais multimodais na internet:",
            [
                "O áudio de um podcast ou a locução explicativa embutida na página.",
                "A fonte tipográfica utilizada nas letras do título da matéria.",
                "A moldura preta colocada ao redor da fotografia da matéria.",
                "A legenda explicativa escrita logo abaixo da imagem do gráfico.",
                "O botão azul que direciona o usuário para o topo da página."
            ],
            "Podcasts, narrações orais, efeitos sonoros e trilhas musicais compõem o sistema semiótico sonoro/auditivo."
        ),
        # Q11 (C)
        (
            "O que é a 'infoxicação' no contexto da sociedade da informação digital?",
            [
                "Uma doença biológica transmitida por vírus que afetam computadores antigos.",
                "O conserto imediato de aparelhos celulares danificados por água da chuva.",
                "A sobrecarga cognitiva gerada pelo excesso desordenado de dados sem filtro na rede.",
                "A alegria de receber mensagens de aniversário em redes sociais no mesmo dia.",
                "A instalação de novos aplicativos de jogos com gráficos tridimensionais."
            ],
            "Infoxicação é o esgotamento mental e a desorientação provocados pelo volume excessivo de estímulos informacionais."
        ),
        # Q12 (D)
        (
            "Ao realizar uma pesquisa acadêmica na web, por que a data de publicação é um critério essencial?",
            [
                "Porque computadores só conseguem abrir páginas criadas no ano corrente.",
                "Porque todas as pesquisas escolares devem ser entregues no dia seguinte.",
                "Porque a data serve para calcular quantos dias faltam para as férias escolares.",
                "Porque permite verificar se os dados e estatísticas estão atualizados e condizem com o cenário recente.",
                "Porque páginas antigas são automaticamente apagadas pela polícia federal."
            ],
            "A datação assegura a contemporaneidade e a validade científica das informações analisadas pelo pesquisador."
        ),
        # Q13 (E)
        (
            "Qual das seguintes práticas demonstra ética digital no uso de materiais da internet?",
            [
                "Copiar parágrafos inteiros de outros sites fingindo que foram escritos por você.",
                "Remover o nome do fotógrafo original e assinar a imagem como própria.",
                "Trocar algumas palavras difíceis por sinônimos para enganar o professor na correção.",
                "Utilizar dados falsos para tornar a redação mais emocionante e assustadora.",
                "Citar a autoria das fontes pesquisadas e indicar os links originais no trabalho escolar."
            ],
            "O respeito aos direitos autorais e a citação formal das fontes consultadas são pilares da integridade acadêmica."
        ),
        # Q14 (A)
        (
            "O que são os 'nós' (ou nós de informação) na arquitetura de um hipertexto?",
            [
                "Os blocos de conteúdo (textos, imagens, tabelas) interconectados pela rede de links.",
                "Os fios de metal que conectam o computador à tomada da parede.",
                "Os erros gramaticais cometidos pelos programadores de páginas digitais.",
                "As senhas de segurança utilizadas para acessar contas de correio eletrônico.",
                "Os vírus virtuais que bloqueiam o funcionamento de placas de vídeo."
            ],
            "Em teoria do hipertexto, os nós são as unidades autônomas de conteúdo que se articulam por elos (links)."
        ),
        # Q15 (B)
        (
            "Em relação ao autor de um texto na internet, qual é a atitude mais prudente do estudante?",
            [
                "Confiar plenamente em matérias assinadas com apelidos misteriosos de jogos.",
                "Verificar se o autor possui formação acadêmica ou experiência comprovada na área do tema tratado.",
                "Acreditar que qualquer pessoa que publica vídeos online é um cientista consagrado.",
                "Ignorar quem escreveu e focar apenas na quantidade de curtidas recebidas na postagem.",
                "Assumir que autores estrangeiros nunca cometem enganos em seus relatos."
            ],
            "Checar as credenciais e a autoridade da autoria é um dos passos fundamentais da curadoria crítica de fontes."
        ),
        # Q16 (D)
        (
            "Qual é o principal risco da navegação hipertextual desatenta e sem objetivo definido?",
            [
                "O computador descarregar a bateria em menos de cinco minutos.",
                "O teclado parar de digitar consoantes durante a escrita escolar.",
                "O leitor esquecer como se pronunciam as palavras em língua portuguesa.",
                "A dispersão e a perda do foco principal da pesquisa ao saltar indefinidamente entre links aleatórios.",
                "A exclusão definitiva da conta de usuário nos provedores de internet."
            ],
            "A hipernavegação sem método pode levar à dispersão atencional, onde o estudante esquece o propósito inicial da busca."
        ),
        # Q17 (E)
        (
            "Em um infográfico sobre o ciclo da água, o que o sistema semiótico cinético (movimento) acrescenta?",
            [
                "O som de tempestades reais gravadas por microfones em florestas úmidas.",
                "A tradução de todas as palavras para o alfabeto cirílico e grego.",
                "A possibilidade de imprimir o infográfico em folhas coloridas de cartolina.",
                "O aumento da temperatura física da tela do celular durante o uso.",
                "A representação animada do fluxo de evaporação e precipitação, facilitando a compreensão visual do processo."
            ],
            "Animações e vídeos mostram a dinâmica contínua dos processos em movimento, enriquecendo o aprendizado."
        ),
        # Q18 (A)
        (
            "Por que os sites confiáveis de divulgação científica incluem links para artigos acadêmicos originais?",
            [
                "Para garantir a transparência da pesquisa e permitir a checagem das fontes primárias pelos leitores.",
                "Para obrigar os leitores a pagarem mensalidades adicionais aos provedores de rede.",
                "Para preencher as margens da página com palavras destacadas em cor azul.",
                "Para demonstrar que os autores não sabem resumir os dados em poucas linhas.",
                "Para evitar que as pessoas leiam notícias em aparelhos móveis conectados à internet."
            ],
            "Hiperlinks de atribuição permitem comprovar que as afirmações derivam de estudos científicos reais e auditados."
        ),
        # Q19 (B)
        (
            "Qual das seguintes alternativas descreve uma fonte digital de ALTA autoridade para dados demográficos brasileiros?",
            [
                "Uma postagem informal em rede social feita por um influenciador esportivo sem dados.",
                "O portal oficial do Instituto Brasileiro de Geografia e Estatística (IBGE).",
                "Um comentário anônimo deixado na seção de dúvidas de um blog de receitas culinárias.",
                "Uma mensagem de voz encaminhada com urgência em grupos de troca de mensagens.",
                "Um anúncio publicitário sobre venda de ingressos para shows musicais de verão."
            ],
            "O IBGE é a autoridade governamental oficial encarregada das estatísticas e censos demográficos do Brasil."
        ),
        # Q20 (C)
        (
            "Em relação à ética na internet, como se define a prática do plágio?",
            [
                "Criar um hiperlink que direciona o usuário para o site da biblioteca nacional.",
                "Gravar um podcast autoral com a própria voz lendo um conto escrito por si mesmo.",
                "Apropriar-se de ideias, imagens ou textos de terceiros apresentando-os como se fossem de própria autoria sem créditos.",
                "Participar de um fórum escolar tirando dúvidas sobre regras de concordância verbal.",
                "Formatar um documento digital seguindo rigorosamente as margens da norma culta."
            ],
            "Plágio é a apropriação indevida e desonesta da criação intelectual alheia sem o devido reconhecimento autoral."
        )
    ]

    q_data_int = [
        # Q21 (E)
        (
            "Analise a comparação entre o livro tradicional em papel e o hipertexto digital:\nI. O livro impresso guia o leitor em percurso linear pré-estabelecido pelo autor.\nII. O hipertexto descentraliza a ordem de leitura, permitindo bifurcações autônomas por meio de elos eletrônicos.\nPodemos afirmar que:",
            [
                "Apenas a afirmação I está correta, pois a internet não alterou o modo de ler.",
                "Apenas a afirmação II está correta, já que livros impressos não possuem início ou fim.",
                "Ambas as afirmações são falsas e contradizem os estudos contemporâneos da linguagem.",
                "A afirmação I é uma opinião individual e a afirmação II é uma fábula moderna.",
                "Ambas as afirmações estão corretas e expressam a transição entre modelos de leitura."
            ],
            "O contraste expressa a passagem da linearidade sequencial impressa para a arquitetura em teia reticular da web."
        ),
        # Q22 (A)
        (
            "Em uma reportagem digital sobre a Amazônia, a expressão 'desmatamento na bacia do Xingu' aparece sublinhada em azul. Ao clicar, o leitor é conduzido a uma série histórica de fotos de satélite. Qual é a função desse hiperlink?",
            [
                "Hiperlink documental e contextualizador, que oferece comprovação empírica e aprofundamento factual ao leitor.",
                "Hiperlink comercial, que obriga o usuário a comprar um telescópio para ver o espaço.",
                "Hiperlink de erro de digitação, que deveria ter sido apagado pelo editor da matéria.",
                "Hiperlink de entretenimento cômico, destinado a descontrair o público leitor com piadas.",
                "Hiperlink punitivo, que bloqueia o acesso à internet por excesso de curiosidade."
            ],
            "O link enriquece a reportagem com evidências visuais de satélite, aprofundando o contexto histórico do desmatamento."
        ),
        # Q23 (B)
        (
            "Considere a afirmação: 'Na web, a imagem não é um acessório decorativo, mas um modo semiótico com peso informacional autônomo'. Como essa tese se manifesta na prática?",
            [
                "Significa que os textos escritos devem ser abolidos e substituídos apenas por emojis.",
                "Significa que fotos, gráficos e infográficos comunicam sentidos próprios que complementam, detalham ou tensionam o texto verbal.",
                "Significa que qualquer fotografia encontrada na internet tem valor científico comprovado.",
                "Significa que imagens precisam ser acompanhadas de música clássica para serem compreendidas.",
                "Significa que a linguagem visual é exclusiva de pessoas que não aprenderam a ler palavras."
            ],
            "Na semiótica social, os modos visuais possuem gramática visual própria, dialogando em pé de igualdade com o verbal."
        ),
        # Q24 (C)
        (
            "Um estudante do 6º ano pesquisa sobre a camada de ozônio e encontra dois sites:\nSite A: Domínio '.gov.br', assinado pelo Ministério do Meio Ambiente, com dados atualizados e referências bibliográficas.\nSite B: Blog comercial livre '.com', sem nome de autor, sem data e cheio de anúncios de remédios naturais.\nQual site deve ser priorizado na pesquisa?",
            [
                "O Site B, porque tem visual mais colorido e não traz termos científicos difíceis.",
                "Ambos têm rigorosamente o mesmo valor probatório e devem ser copiados igualmente.",
                "O Site A, pois possui autoridade institucional governamental, transparência de dados e fundamentação verificável.",
                "Nenhum dos dois, pois a camada de ozônio só pode ser estudada em livros do século dezenove.",
                "O Site B, porque sites sem data nunca ficam velhos no ambiente da internet."
            ],
            "O Site A atende a todos os critérios de confiabilidade: domínio oficial, autoria qualificada e fundamentação científica."
        ),
        # Q25 (D)
        (
            "Por que os mecanismos de busca (como o Google) colocam anúncios pagos e links patrocinados no topo dos resultados de pesquisa?",
            [
                "Porque os links patrocinados trazem sempre a verdade científica mais pura e exata do planeta.",
                "Porque o governo federal exige que os melhores conteúdos educacionais sejam cobrados dos leitores.",
                "Porque os computadores não sabem organizar resultados por relevância temática sem cobrar taxas.",
                "Porque empresas pagam aos motores de busca para destacar comercialmente seus sites na tela dos usuários.",
                "Porque os links gratuitos não têm autorização legal para serem acessados por estudantes menores de idade."
            ],
            "Links patrocinados decorrem de modelos comerciais de publicidade; o pesquisador deve discernir anúncios de resultados orgânicos."
        ),
        # Q26 (A)
        (
            "Considere o conceito de 'bolha informacional' ou 'câmara de eco' nas redes sociais digitais. O que significa esse fenômeno?",
            [
                "Os algoritmos das plataformas recomendam conteúdos semelhantes aos que o usuário já consome, limitando o contato com pontos de vista divergentes.",
                "Uma falha na placa de áudio do computador que faz todas as vozes ecoarem com ruído metálico.",
                "A criação de grupos de estudos virtuais onde todos os estudantes tiram nota máxima nas avaliações.",
                "O envio automático de mensagens de alerta meteorológico em dias de temporais severos.",
                "A instalação de filtros de proteção infantil que impedem o acesso a jogos eletrônicos após o jantar."
            ],
            "As câmaras de eco algorítmicas aprisionam o usuário em narrativas homogêneas, dificultando o desenvolvimento do pensamento crítico."
        ),
        # Q27 (B)
        (
            "Ao encontrar uma notícia bombástica que desperta raiva ou indignação instantânea nas redes sociais, qual deve ser a primeira atitude reflexiva do leitor?",
            [
                "Repassar imediatamente a mensagem para todos os contatos com letras maiúsculas.",
                "Respirar com calma, desconfiar do apelo emocional apelativo e checar a autenticidade do fato em fontes profissionais antes de compartilhar.",
                "Publicar uma mensagem de protesto ofensiva contra os envolvidos na história.",
                "Apagar a conta da rede social e nunca mais utilizar computadores na escola.",
                "Acreditar que tudo o que provoca choque emocional é obrigatoriamente verdadeiro."
            ],
            "Gatilhos emocionais intensos (raiva, medo, pânico) são comumente explorados pela desinformação para impulsionar viralizações cegas."
        ),
        # Q28 (C)
        (
            "Em uma postagem sobre saúde na internet, qual elemento confere sólida credibilidade ao texto?",
            [
                "O uso de emojis engraçados e letras de cores chamativas em cada parágrafo.",
                "A promessa de que o leitor ficará livre de qualquer gripe com um remédio caseiro.",
                "A identificação de médicos e cientistas diplomados com links para pesquisas científicas registradas.",
                "A ausência total de datas para dar a sensação de que o conteúdo é eterno.",
                "O pedido urgente para que todos compartilhem a publicação em menos de dez minutos."
            ],
            "Credenciais profissionais verificáveis e vinculação a pesquisas científicas são as bases da informação idônea em saúde."
        ),
        # Q29 (D)
        (
            "O que caracteriza a leitura em 'F' frequentemente realizada por usuários de páginas web?",
            [
                "O leitor lê apenas as palavras que começam com a letra F ao longo da página.",
                "O leitor segura o telefone celular na posição horizontal e gira o aparelho três vezes.",
                "O leitor desenha letras cursivas com o dedo sobre a tela touch screen do dispositivo.",
                "O leitor escaneia visualmente as primeiras linhas superiores e desce pela lateral esquerda buscando palavras-chave.",
                "O leitor decora o primeiro parágrafo e fecha o navegador imediatamente."
            ],
            "Estudos de rastreamento ocular comprovam o padrão visual em 'F': leitura atenta no topo e escaneamento rápido pela margem esquerda."
        ),
        # Q30 (E)
        (
            "Em relação ao uso de imagens retiradas da internet em apresentações escolares, o que a legislação e a ética exigem?",
            [
                "Que as imagens sejam redimensionadas para parecerem menores do que o original.",
                "Que o aluno pague uma quantia em dinheiro para todos os fotógrafos da cidade.",
                "Que as fotos sejam utilizadas apenas em computadores de marcas nacionais.",
                "Que o estudante coloque uma borda decorativa colorida ao redor da fotografia.",
                "Que o estudante cite a fonte original da imagem, indicando os créditos do fotógrafo ou do acervo consultado."
            ],
            "O respeito à autoria visual exige a atribuição expressa de créditos e a identificação do repositório de origem da imagem."
        ),
        # Q31 (B)
        (
            "Considere o hipertexto como uma rede. O que aconteceria se todos os hiperlinks de uma matéria jornalística fossem desativados?",
            [
                "A página da internet seria permanentemente apagada do servidor central de dados.",
                "A matéria perderia suas pontes de expansão interativa, voltando a funcionar como um texto linear fechado em si mesmo.",
                "O texto se transformaria automaticamente em um programa executável de computador.",
                "Os leitores seriam impedidos de utilizar o teclado para rolar a barra lateral da tela.",
                "Todos os computadores da escola precisariam ser formatados no mesmo instante."
            ],
            "Sem os hiperlinks, o texto perde a natureza multidirecional hipertextual, confinando-se à linearidade estática tradicional."
        ),
        # Q32 (C)
        (
            "Em um portal de notícias de divulgação científica, encontramos um infográfico com o título: 'Como as vacinas agem no organismo humano'. Qual é o principal papel desse infográfico?",
            [
                "Substituir o trabalho dos médicos em hospitais e clínicas da comunidade.",
                "Servir apenas como passatempo divertido para crianças que não gostam de ler.",
                "Integrar ilustrações esquemáticas e textos breves para tornar compreensível um processo biológico microscópico e complexo.",
                "Ocultar as explicações reais para evitar que os estudantes aprendam biologia celular.",
                "Aumentar o tempo de carregamento da página web para exibir mais publicidade aos usuários."
            ],
            "O infográfico orquestra a linguagem verbal e o design gráfico esquemático para traduzir processos complexos com clareza imediata."
        ),
        # Q33 (D)
        (
            "Qual das opções a seguir exemplifica uma atitude de triangulação de fontes na pesquisa escolar?",
            [
                "Consultar apenas o primeiro parágrafo de um resumo escolar copiado da internet.",
                "Acreditar que a versão postada por um influenciador digital famoso é suficiente para o trabalho.",
                "Copiar o mesmo parágrafo três vezes seguidas com cores de caneta diferentes.",
                "Confrontar as informações de um site com dados divulgados por outras duas instituições independentes para confirmar a exatidão.",
                "Ler a mesma notícia em três horários diferentes do mesmo dia no mesmo portal."
            ],
            "A triangulação consiste em cruzar dados entre múltiplas fontes independentes e idôneas para confirmar a consistência do fato."
        ),
        # Q34 (E)
        (
            "Considere a função das caixas de busca interna em portais enciclopédicos digitais (como a Wikipédia). O que essa ferramenta permite ao leitor?",
            [
                "Comprar passagens aéreas com desconto promocional para outros estados do país.",
                "Desligar a tela do computador com um comando de voz simplificado.",
                "Enviar mensagens de áudio anônimas para os editores dos verbetes históricos.",
                "Mudar a cor de fundo do teclado do computador para torná-lo fosforescente à noite.",
                "Navegar de forma seletiva e direta para o termo desejado, personalizando seu percurso de aprendizagem sem ler o acervo em ordem alfabética."
            ],
            "A busca interna emancipa o leitor da ordem alfabética sequencial dos dicionários físicos, promovendo busca temática personalizada."
        ),
        # Q35 (A)
        (
            "Por que os sites educacionais recomendam que os alunos verifiquem a aba 'Quem Somos' em portais desconhecidos?",
            [
                "Para conhecer a missão institucional, a identidade dos responsáveis editoriais e os critérios de apuração do veículo.",
                "Para saber quantas páginas de papel foram gastas para imprimir a versão física do site.",
                "Para verificar a lista de aniversariantes do mês entre os programadores da página.",
                "Para descobrir qual é a cor preferida do diretor financeiro da empresa de informática.",
                "Para jogar partidas de jogos educativos de perguntas e respostas com outros usuários."
            ],
            "A seção institucional revela o expediente, a transparência e as diretrizes éticas que sustentam o veículo informacional."
        ),
        # Q36 (C)
        (
            "Em relação ao uso de vídeos curtos em redes sociais para fins educativos, qual é o principal cuidado que o estudante deve tomar?",
            [
                "Evitar assistir aos vídeos em aparelhos que tenham conexão com a internet.",
                "Exigir que todos os vídeos tenham legendas escritas em letras amarelas com fundo azul.",
                "Verificar se as explicações simplificadas não omitiram dados vitais ou distorceram conceitos científicos complexos.",
                "Acreditar que vídeos curtos substituem a leitura atenta de livros e artigos aprofundados.",
                "Impedir que outros alunos acessem plataformas de streaming durante os fins de semana."
            ],
            "Vídeos ultracurtos tendem à simplificação excessiva; é essencial complementar a introdução com fontes textuais densas e documentadas."
        ),
        # Q37 (D)
        (
            "O que diferencia fundamentalmente uma enciclopédia colaborativa aberta de uma base de dados revisada por pares científicos?",
            [
                "A enciclopédia colaborativa cobra mensalidade em dinheiro e a base científica é sempre gratuita.",
                "A base de dados científicos só aceita textos escritos por crianças de até dez anos de idade.",
                "A enciclopédia aberta só pode ser consultada por meio de aparelhos de telefone fixo.",
                "A enciclopédia colaborativa pode ser editada por qualquer usuário na rede; a base revisada por pares exige validação rigorosa de especialistas.",
                "Nenhuma das duas tem utilidade real para pesquisas acadêmicas contemporâneas."
            ],
            "Enciclopédias abertas são pontos de partida úteis, mas a literatura revisada por pares (peer-reviewed) possui rigor metodológico superior."
        ),
        # Q38 (E)
        (
            "Ao elaborar um relatório de pesquisa digital, qual procedimento garante a organização adequada das fontes consultadas?",
            [
                "Omitir o nome de todos os sites para que os colegas não possam conferir os dados.",
                "Colocar apenas o link da página inicial do Google sem indicar os artigos específicos.",
                "Escrever os links em folhas de papel soltas e esquecê-las na gaveta da mesa de estudos.",
                "Trocar as datas originais das matérias pelo dia em que a redação final foi impressa.",
                "Montar uma seção de 'Referências' ao final do trabalho, listando títulos, autores, datas de acesso e endereços eletrônicos completos."
            ],
            "A estruturação formal das referências documenta o itinerário investigativo e assegura a rastreabilidade das evidências apresentadas."
        ),
        # Q39 (A)
        (
            "Considere a afirmação: 'A internet democratizou a publicação, mas transferiu para o leitor o filtro que antes cabia às editoras'. Que reflexão decorre dessa constatação?",
            [
                "Na era digital, cada cidadão precisa desenvolver competências críticas de curadoria para discernir o que é autêntico do que é falso.",
                "Os estudantes devem parar de ler textos na tela e voltar a usar enciclopédias de papel do século passado.",
                "As editoras deixaram de existir e todos os livros físicos foram permanentemente reciclados.",
                "O leitor não precisa se preocupar com filtros porque os algoritmos da rede são infalíveis.",
                "Apenas professores têm permissão jurídica para verificar a veracidade de notícias na rede."
            ],
            "Com a facilidade de publicação aberta na web, o leitor assume a responsabilidade de auditar criticamente o que lê e consome."
        ),
        # Q40 (B)
        (
            "Em relação aos hiperlinks de navegação interna (como sumários interativos no topo de páginas longas), qual é a sua utilidade primária?",
            [
                "Transportar o leitor para páginas comerciais que vendem cadernos escolares.",
                "Permitir saltar diretamente para a seção específica do texto que interessa ao usuário sem rolagem exaustiva da tela.",
                "Substituir o uso de imagens e cores na diagramação do portal da internet.",
                "Apagar o histórico de navegação do dispositivo eletrônico por motivos de privacidade.",
                "Bloquear o acesso de outros usuários ao mesmo conteúdo digital simultaneamente."
            ],
            "Sumários interativos com links internos otimizam a usabilidade, permitindo acesso direto aos tópicos desejados pelo leitor."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise os dois procedimentos de pesquisa escolar sobre energia solar:\nAluno 1: Digitou 'energia solar' no buscador, clicou no primeiro link patrocinado, copiou o anúncio comercial e colou no trabalho.\nAluno 2: Buscou em sites universitários ('.edu.br') e governamentais ('.gov.br'), confrontou dados de geração de energia e citou as fontes.\nQual avaliação pedagógica é correta?",
            [
                "O Aluno 1 agiu de forma mais veloz e eficiente, demonstrando pleno domínio dos recursos digitais da contemporaneidade.",
                "Ambos os procedimentos são equivalentes e merecem a mesma avaliação acadêmica do professor da matéria.",
                "O Aluno 2 cometeu excesso de preciosismo inútil ao checar dados que já são óbvios para qualquer pessoa do bairro.",
                "O Aluno 1 agiu de modo passivo e acrítico, caindo na armadilha comercial; o Aluno 2 exerceu a curadoria crítica de fontes com rigor investigativo.",
                "O Aluno 2 errou ao pesquisar em órgãos do governo, pois estatísticas oficiais nunca devem ser citadas em trabalhos escolares."
            ],
            "Alternativa (D).",
            "Contrastar a postura passiva de captura de anúncios comerciais com o método investigativo ativo de seleção de evidências.",
            "Reconhecer que o Aluno 2 aplicou os parâmetros fundamentais do letramento digital crítico e da curadoria ética de informações."
        ),
        # Q42 (E)
        (
            "Considere uma reportagem interativa sobre as mudanças climáticas que integra:\n1. Texto explicativo sobre o efeito estufa;\n2. Gráfico interativo com a temperatura global desde 1880;\n3. Áudio com depoimento de climatologista da ONU;\n4. Hiperlink para o relatório oficial do IPCC.\nO que essa orquestração multimodal comprova?",
            [
                "Comprova que o repórter teve preguiça de escrever um texto longo e colocou muitas mídias soltas.",
                "Comprova que a reportagem foi feita apenas para usuários que não sabem ler palavras escritas em português.",
                "Comprova que o excesso de tecnologias digitais impede o aprendizado dos conceitos da física atmosférica.",
                "Comprova que o IPCC é uma instituição ficcional inventada por produtores de televisão internacionais.",
                "Comprova a potência da multimodalidade e do hipertexto: diferentes linguagens complementam-se harmonicamente para aprofundar o conhecimento do leitor."
            ],
            "Alternativa (E).",
            "Analisar a articulação sinérgica entre os modos verbal (texto), visual (gráfico), auditivo (depoimento) e hipertextual (link documental).",
            "Concluir que essa orquestração multimodal enriquece a cognição, conferindo densidade científica e clareza didática ao tema."
        ),
        # Q43 (A)
        (
            "Em uma postagem de rede social sobre alimentação saudável, lê-se: 'Cientistas renomados comprovam que este suco elimina dez quilos em dois dias sem exercícios!'. Ao analisar o texto criticamente, quais indícios acendem o alerta de fraude?",
            [
                "A promessa de resultado milagroso irreal ('dez quilos em dois dias'), a falta de identificação dos supostos cientistas e a ausência de links para pesquisas reais.",
                "O fato de a postagem ter sido escrita em língua portuguesa com acentuação gráfica adequada.",
                "A presença de uma imagem colorida de frutas tropicais colhidas na horta comunitária.",
                "O uso de verbos no modo indicativo expressando certeza científica sobre a nutrição humana.",
                "A menção à palavra cientistas em um parágrafo que trata de saúde corporal dos jovens."
            ],
            "Alternativa (A).",
            "Avaliar as características típicas do engodo digital em saúde: milagre imediato, generalização anônima ('cientistas dizem') e ausência de respaldo documental.",
            "Reconhecer que a falta de comprovação institucional desqualifica a postagem como fonte científica confiável."
        ),
        # Q44 (B)
        (
            "Observe as duas situações de leitura na web:\nSituação A: O leitor abre uma matéria, lê com atenção o texto central, acessa dois links para checar as fontes primárias e retorna ao texto principal.\nSituação B: O leitor clica sucessivamente em dezenas de links aleatórios por curiosidade e, após uma hora, esqueceu qual era o tema inicial.\nQual fenômeno cognitivo a Situação B ilustra?",
            [
                "Uma excelente prática de memorização que fortalece a concentração nos estudos de gramática.",
                "A dispersão atencional e a sobrecarga cognitiva geradas pela navegação hipertextual desorientada e sem método.",
                "A comprovação de que textos digitais não devem conter nenhum tipo de imagem ou fotografia colorida.",
                "Um procedimento recomendado por todas as universidades internacionais para a elaboração de teses.",
                "O funcionamento harmonioso dos sistemas semióticos em ambientes escolares compartilhados."
            ],
            "Alternativa (B).",
            "Diferenciar a hipernavegação orientada com foco temático da dispersão labiríntica sem propósito investigativo.",
            "Identificar que a perda de rumo na teia de conexões constitui um dos principais desafios atencionais do ecossistema digital."
        ),
        # Q45 (C)
        (
            "Considere a afirmação de Pierre Lévy: 'O hipertexto é uma tecnologia intelectual que exterioriza o funcionamento associativo do cérebro humano'. Como essa ideia se manifesta na prática da leitura digital?",
            [
                "Significa que o computador substitui o cérebro e dispensa os estudantes de pensarem por si mesmos.",
                "Significa que cérebros humanos só funcionam quando conectados a cabos submarinos de fibra óptica.",
                "Significa que o hipertexto opera por redes associativas de ideias e nós conceituais, de modo análogo à rede de conexões do pensamento humano.",
                "Significa que livros de papel são prejudiciais à saúde da mente e devem ser incinerados pelas escolas.",
                "Significa que o cérebro humano só consegue memorizar informações apresentadas na cor azul."
            ],
            "Alternativa (C).",
            "Compreender a metáfora e reflexão de Pierre Lévy sobre a inteligência coletiva e o hipertexto.",
            "Reconhecer que a estrutura não linear em rede mimetiza a teia de associações conceituais que o cérebro realiza ao conectar ideias."
        ),
        # Q46 (D)
        (
            "Em relação à verificação de imagens em notícias, um estudante desconfia de uma foto de um urso polar nadando em uma praia brasileira. Qual procedimento técnico ele deve adotar para checar a verdade?",
            [
                "Fazer uma postagem perguntando aos amigos da escola se alguém viu o urso no mar.",
                "Mudar o plano de fundo do computador para uma foto de floresta amazônica.",
                "Aumentar o brilho da tela do celular para verificar se a água da praia parece limpa.",
                "Submeter a imagem a uma ferramenta de busca reversa de fotos para localizar a publicação original e identificar a montagem ou o contexto real.",
                "Concluir que a foto é autêntica porque animais polares gostam de viajar nas férias de inverno."
            ],
            "Alternativa (D).",
            "Aplicar as ferramentas fundamentais do fact-checking de mídias visuais no ambiente contemporâneo.",
            "Constatar que a busca reversa de imagens permite rastrear a matriz original da foto, desmascarando descontextualizações e fotomontagens digitais."
        ),
        # Q47 (E)
        (
            "Analise o trecho de um verbete digital com hiperlinks:\n'A fotossíntese ocorre nos cloroplastos, organelas celulares vegetais que contêm clorofila, pigmento responsável pela absorção da luz solar.'\nPor que as palavras 'cloroplastos' e 'clorofila' costumam vir em formato de hiperlinks?",
            [
                "Porque o autor da página achou que as palavras eram muito feias e quis destacá-las em azul.",
                "Porque palavras iniciadas com a letra C são gramaticalmente obrigadas a ter conexões ativas.",
                "Porque os cloroplastos são animais perigosos que exigem alertas de segurança na tela.",
                "Para obrigar os alunos a fecharem o navegador e comprarem microscópios ópticos caros.",
                "Para permitir ao estudante que necessita de aprofundamento acessar a definição biológica de cada termo sem interromper a fluidez do verbete principal."
            ],
            "Alternativa (E).",
            "Examinar a função discursiva e didática dos links enciclopédicos no aprendizado de vocabulário técnico.",
            "Reconhecer que o hiperlink atua como recurso de acessibilidade e desdobramento modular do conhecimento científico."
        ),
        # Q48 (A)
        (
            "Considere a política editorial de um site de notícias que exibe com destaque o botão: 'Erramos / Correções'. O que esse recurso revela sobre o veículo de comunicação?",
            [
                "Demonstra maturidade institucional, ética profissional e compromisso com a transparência da informação corrigida.",
                "Indica que os jornalistas do portal cometem tantos erros que ninguém deveria confiar no que eles escrevem.",
                "Demonstra que o site foi invadido por criminosos virtuais que alteraram os textos originais.",
                "Revela que o portal está prestes a fechar as portas por falência econômica imediata.",
                "Indica que os leitores são obrigados a pagar uma taxa sempre que clicarem no botão de correção."
            ],
            "Alternativa (A).",
            "Compreender a transparência da autocorreção como indicador supremo de confiabilidade e probidade jornalística.",
            "Constatar que veículos idôneos assumem publicamente suas falhas e retificam conteúdos com presteza perante os leitores."
        ),
        # Q49 (B)
        (
            "Em relação ao algoritmo de recomendação de plataformas de vídeo na internet, qual é o seu objetivo de funcionamento primordial?",
            [
                "Fazer os estudantes dormirem oito horas completas por noite durante a semana escolar.",
                "Manter o usuário conectado na plataforma pelo maior tempo possível, oferecendo conteúdos que reforcem suas preferências de engajamento.",
                "Garantir que todos os vídeos transmitam aulas de matemática e língua portuguesa gratuitas.",
                "Bloquear qualquer anúncio publicitário para tornar a internet totalmente gratuita no país.",
                "Desligar os aparelhos celulares sempre que a bateria atingir cinquenta por cento."
            ],
            "Alternativa (B).",
            "Analisar a lógica de negócios da economia da atenção presente por trás dos algoritmos das redes sociais.",
            "Compreender que o algoritmo prioriza a retenção do usuário na tela, e não necessariamente a veracidade científica ou o valor pedagógico do conteúdo."
        ),
        # Q50 (C)
        (
            "Considere dois artigos sobre a preservação dos oceanos:\nArtigo I: Publicado em revista científica revisada por pares com dados quantitativos e assinado por oceanógrafos renomados.\nArtigo II: Postagem em fórum de jogos eletrônicos sem fontes, afirmando que a poluição dos mares é uma invenção de governos estrangeiros.\nQual critério de curadoria descarta sumariamente o Artigo II?",
            [
                "A quantidade de parágrafos, pois o Artigo II tem mais palavras que o Artigo I.",
                "A cor das letras do cabeçalho da página de informática utilizada pelos jogadores.",
                "A ausência total de autoridade científica dos relatores, a carência de fundamentação empírica e o canal inidôneo de publicação.",
                "O fato de oceanógrafos utilizarem equipamentos de mergulho muito caros para estudar os mares.",
                "A presença de links que transportam o usuário para a página de regras dos jogos virtuais."
            ],
            "Alternativa (C).",
            "Aplicar os critérios essenciais de auditoria de fontes: autoridade autoral, fundamentação documental e idoneidade do meio de veiculação.",
            "Constatar que alegações infundadas postadas em canais não científicos carecem de qualquer sustentação probatória."
        ),
        # Q51 (D)
        (
            "Ao planejar uma apresentação digital em slides para a turma, um aluno do 6º ano decide intercalar tópicos curtos, fotografias documentais e pequenos trechos em vídeo. Qual é a vantagem comunicativa dessa escolha?",
            [
                "Fazer a aula terminar mais cedo porque o professor não precisará fazer perguntas à turma.",
                "Evitar que o estudante precise estudar o conteúdo antes da apresentação em sala de aula.",
                "Garantir que os colegas passem o tempo da aula jogando no telefone celular sem interrupção.",
                "Mobilizar múltiplos canais sensoriais e modos semióticos, tornando a explicação mais dinâmica, compreensível e memorável para o público.",
                "Eliminar o uso de linguagem verbal oral durante toda a apresentação escolar."
            ],
            "Alternativa (D).",
            "Compreender a aplicação prática dos multiletramentos na produção autoral discente.",
            "Reconhecer que orquestrar a palavra, a imagem estática e o audiovisual amplia o engajamento e a apreensão de conceitos complexos."
        ),
        # Q52 (E)
        (
            "Considere a navegação em hipertexto comparada à arquitetura de uma enciclopédia física em papel. Qual é a principal transformação promovida pela ferramenta de busca digital?",
            [
                "A enciclopédia de papel permitia clicar com o dedo nas letras para assistir a documentários sonoros.",
                "A enciclopédia digital exige que o leitor folheie o volume A antes de ter permissão para abrir o volume B.",
                "A busca digital substitui todos os professores de biologia por softwares de informática antiga.",
                "Não houve transformação nenhuma e ler na internet é rigorosamente idêntico a ler livros impressos.",
                "A ferramenta de busca viabiliza acesso temático instantâneo e não linear, rompendo a dependência da ordenação alfabética rígida dos tomos físicos."
            ],
            "Alternativa (E).",
            "Analisar o impacto estrutural da busca indexada sobre a taxonomia do conhecimento.",
            "Constatar a emancipação da ordem alfabética física em direção à recuperação semântica imediata e contextualizada de dados."
        ),
        # Q53 (A)
        (
            "Em relação ao combate à infoxicação no cotidiano dos estudos, qual hábito de higiene mental é altamente recomendado pelos pedagogos?",
            [
                "Definir com clareza o objetivo da pesquisa antes de abrir a internet, selecionar poucas fontes idôneas e evitar saltar aleatoriamente por links infinitos.",
                "Abrir cinquenta abas simultâneas no navegador e ler três palavras de cada página rapidamente.",
                "Estudar com fones de ouvido no volume máximo assistindo a vídeos de jogos enquanto lê textos de ciências.",
                "Acreditar que quanto mais abas abertas na tela, mais inteligente o estudante se torna perante os colegas.",
                "Nunca anotar nada no caderno e confiar que a internet guardará todas as memórias humanas."
            ],
            "Alternativa (A).",
            "Compreender as estratégias metacognitivas de autorregulação atencional no ambiente web.",
            "Reconhecer que o planejamento prévio e a delimitação do escopo da busca previnem a dispersão e otimizam a produtividade intelectual."
        ),
        # Q54 (B)
        (
            "Analise a manchete acompanhada de link em uma rede social: 'Estudo chocante revela que comer terra faz bem para os dentes! [Clique aqui para ver o vídeo]'. Que elementos identificam o perfil de caça-cliques desinformativo?",
            [
                "O fato de a manchete falar sobre cuidados com a saúde bucal e alimentação saudável.",
                "O adjetivo sensacionalista 'chocante', a alegação absurda sem respaldo de odontologia e o apelo explícito ao clique por curiosidade.",
                "A presença de um ponto de exclamação no encerramento da frase em língua portuguesa.",
                "O uso de verbos no presente do indicativo com transitividade direta no predicado verbal.",
                "A ausência de letras maiúsculas no meio dos nomes das palavras do título."
            ],
            "Alternativa (B).",
            "Identificar as fórmulas linguísticas e pragmáticas do sensacionalismo caça-cliques (clickbait apelativo).",
            "Constatar que a promessa esdrúxula associada ao comando imperativo de clique ('Clique aqui') caracteriza iscas publicitárias inidôneas."
        ),
        # Q55 (C)
        (
            "Em uma pesquisa sobre a história da astronomia, o estudante consulta o site da Sociedade Astronômica Brasileira e depara-se com um glossário de termos com hiperlinks. Qual é a vantagem dessa organização hipertextual para o aprendizado?",
            [
                "Obriga o estudante a comprar telescópios de fabricação nacional para concluir a pesquisa.",
                "Permite que o leitor acesse definições de termos complexos (como 'galáxia', 'nebulosa', 'ano-luz') sob demanda, adaptando a leitura ao seu nível de conhecimento prévio.",
                "Faz com que a história da astronomia seja totalmente apagada da memória dos estudantes.",
                "Garante que o aluno termine de ler a matéria em menos de dez segundos sem precisar pensar.",
                "Substitui a necessidade de estudar os movimentos de rotação e translação da Terra na escola."
            ],
            "Alternativa (C).",
            "Analisar a personalização da rota de aprendizagem viabilizada pela modularidade do hipertexto.",
            "Reconhecer que links sob demanda atendem às necessidades específicas do leitor iniciante sem truncar a fluidez do leitor avançado."
        ),
        # Q56 (D)
        (
            "Considere o valor da autoria na era digital. Quando um site não informa quem escreveu o artigo, nem tem seção institucional com contatos da redação, o estudante crítico deve concluir que:",
            [
                "O site é uma obra-prima da literatura anônima que deve ser valorizada acima de tudo.",
                "Os autores são tão famosos que não precisam colocar seus nomes nos textos publicados.",
                "A matéria foi redigida por cientistas do espaço sideral que vivem na estação espacial internacional.",
                "O conteúdo possui baixa confiabilidade e não atende aos requisitos éticos mínimos de transparência para servir de base para trabalhos escolares sérios.",
                "O portal é mantido secretamente pela presidência da república para divulgar leis sigilosas."
            ],
            "Alternativa (D).",
            "Examinar a ausência de transparência autoral como sinal clássico de invalidação probatória.",
            "Concluir que conteúdos apócrifos carecem de responsabilidade editorial e não oferecem garantia de autenticidade fática."
        ),
        # Q57 (E)
        (
            "Analise a relação entre o texto verbal e o mapa interativo em uma reportagem sobre os biomas brasileiros. O que o mapa interativo possibilita ao usuário?",
            [
                "Comprar passagens de ônibus para viajar por todos os estados do território nacional.",
                "Ouvir cantigas populares de roda cantadas por personagens folclóricos do passado.",
                "Apagar os nomes das cidades da região sudeste para economizar memória do navegador.",
                "Calcular quanto custa construir uma rodovia interestadual de pista dupla na Amazônia.",
                "Explorar visualmente e espacialmente os limites de cada bioma com dados em camadas clicáveis, enriquecendo a explicação verbal com geografia aplicada."
            ],
            "Alternativa (E).",
            "Avaliar a sinergia entre o texto informativo e a cartografia digital interativa.",
            "Constatar que a visualização espacializada por camadas capacita o leitor a compreender fronteiras biológicas de forma imersiva e precisa."
        ),
        # Q58 (A)
        (
            "Em relação ao plágio digital, por que a prática de 'copiar e colar' sem citação compromete a formação do estudante?",
            [
                "Porque anula o exercício da reflexão autoral, da escrita própria e da ética acadêmica, privando o jovem do desenvolvimento de suas capacidades críticas.",
                "Porque os computadores estragam as teclas de atalho de cópia quando usadas mais de dez vezes no mesmo dia.",
                "Porque a polícia penaliza os estudantes com prisão imediata em celas isoladas de segurança máxima.",
                "Porque os professores preferem que os trabalhos sejam escritos apenas com lápis de cor vermelha.",
                "Porque a internet desliga automaticamente a conexão das casas onde ocorrem trabalhos colados."
            ],
            "Alternativa (A).",
            "Compreender a dimensão ética e pedagógica da autoria no ambiente escolar.",
            "Reconhecer que o ato mecânico de copiar substitui a síntese compreensiva, impedindo a apropriação genuína do saber e violando a ética."
        ),
        # Q59 (B)
        (
            "Observe as duas afirmações sobre a leitura de hipertextos:\n1. 'O hipertexto exige maior autonomia e capacidade de autorregulação do leitor do que o texto linear impresso.'\n2. 'O leitor desatento pode facilmente se perder em caminhos periféricos sem atingir seu objetivo inicial.'\nQual é a relação entre 1 e 2?",
            [
                "A afirmação 1 é falsa e a afirmação 2 foi inventada por fabricantes de livros antigos.",
                "A afirmação 2 confirma e justifica a afirmação 1: como o risco de dispersão é real (2), a autonomia e a disciplina do leitor tornam-se vitais (1).",
                "Ambas as afirmações são erradas e navegar na internet nunca exige esforço mental de ninguém.",
                "A afirmação 1 é uma opinião sobre computadores e a 2 é uma oração sem sujeito meteorológica.",
                "A afirmação 2 é a causa que faz todos os computadores escolares pararem de funcionar."
            ],
            "Alternativa (B).",
            "Analisar o encadeamento causal entre a vulnerabilidade à distração digital e a necessidade de desenvolvimento de competências metacognitivas.",
            "Constatar que o risco de dispersão exige do leitor maturidade para gerenciar seu percurso cognitivo com foco e lucidez."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão a relevância da curadoria digital e do hipertexto para a formação do aluno de 6º ano?",
            [
                "Serve apenas para aprender a digitar mais rápido em teclados de celulares e tablets de última geração.",
                "Consiste em decorar atalhos de computador para jogar partidas de games online sem ser derrotado.",
                "Capacita o estudante a navegar na rede com criticidade e foco, selecionando fontes confiáveis, orquestrando linguagens multimodais e produzindo conhecimento com ética e autonomia.",
                "Substitui a necessidade de ler romances literários e poemas clássicos no currículo de língua portuguesa.",
                "Garante que todos os estudantes devam seguir obrigatoriamente a profissão de programadores de sites de internet."
            ],
            "Alternativa (C).",
            "Sintetizar as competências gerais da BNCC relacionadas à cultura digital, multiletramentos e letramento informacional.",
            "Reconhecer que o domínio crítico do hipertexto e da curadoria prepara o jovem para ser um cidadão autônomo, ético e esclarecido no século XXI."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_int, 1):
        idx = idx_offset + 20
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "intermediario"))
    # 41-60
    for idx_offset, (enunc, alts, res, et1, et2) in enumerate(q_data_dif, 1):
        idx = idx_offset + 40
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, (res, et1, et2), "dificil"))

    body = frontmatter
    current_sec = "basico"
    for q in all_q:
        idx, enunc, alts, gab, res_data, dif = q
        if dif == "intermediario" and current_sec == "basico":
            body += "\n## Nível Intermediário (Questões 21 a 40)\n\n"
            current_sec = "intermediario"
        elif dif == "dificil" and current_sec == "intermediario":
            body += "\n## Nível Difícil (Questões 41 a 60)\n\n"
            current_sec = "dificil"

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF67LP01 | dificuldade: {dif} | objeto: hipertexto-hiperlinks-curadoria-digital -->\n"
        body += tag
        body += f"### Questão {idx:02d}\n\n"
        body += f"{enunc}\n\n"
        body += f"a) {alts[0]}\n"
        body += f"b) {alts[1]}\n"
        body += f"c) {alts[2]}\n"
        body += f"d) {alts[3]}\n"
        body += f"e) {alts[4]}\n\n"
        body += f"> **Gabarito:** {gab}\n>\n"

        if dif in ("basico", "intermediario"):
            body += f"> **Resolução:** Alternativa ({gab}). {res_data}\n\n"
        else:
            res_txt, et1, et2 = res_data
            body += f"> **Resolução:** {res_txt}\n>\n"
            body += f"> - **Etapa 1:** {et1}\n>\n"
            body += f"> - **Etapa 2:** {et2}\n\n"

    body += """---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- KRESS, Gunther; VAN LEEUWEN, Theo. **Multimodal Discourse: The Modes and Media of Contemporary Communication**. London: Arnold, 2001.
- LÉVY, Pierre. **As Tecnologias da Inteligência: O Futuro do Pensamento na Era da Informática**. 2. ed. São Paulo: Editora 34, 2010.
- MARCUSCHI, Luiz Antônio. **Gêneros Textuais: Definição e Funcionalidade**. Rio de Janeiro: Lucerna, 2002.
- ROJO, Roxane; MOURA, Eduardo (orgs.). **Multiletramentos na Escola**. São Paulo: Parábola Editorial, 2012.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

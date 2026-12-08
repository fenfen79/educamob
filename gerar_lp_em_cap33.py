# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 33: Plataformas Digitais, Mecanismos Algorítmicos, Bolhas Sociais e Curadoria Crítica da Informação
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
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Nas plataformas digitais e redes sociais, um 'algoritmo de recomendação' pode ser definido conceitualmente como:",
        "alternativas": {
            "a": "Um conjunto de instruções matemáticas e regras lógicas que processa dados de navegação e engajamento dos usuários para selecionar e hierarquizar conteúdos exibidos nos feeds.",
            "b": "Um dispositivo físico de hardware acoplado à placa-mãe de computadores pessoais que impede o acesso a páginas fraudulentas.",
            "c": "Uma comissão de jornalistas e revisores humanos que lê e aprova individualmente cada mensagem postada na internet.",
            "d": "Um protocolo governamental internacional que proíbe empresas privadas de veicular anúncios publicitários em vídeos.",
            "e": "Um programa de computador criado para desligar automaticamente os celulares de estudantes durante o horário escolar."
        },
        "gabarito": "a",
        "resolucao": "Os algoritmos de recomendação são conjuntos de instruções e cálculos estatísticos que processam o comportamento dos usuários (cliques, tempo de visualização, curtidas) para determinar a ordem de exibição das postagens, maximizando a retenção na plataforma."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "O pesquisador Eli Pariser cunhou a expressão 'bolha de filtro' (filter bubble) para descrever o fenômeno no qual:",
        "alternativas": {
            "a": "Os algoritmos isolam os indivíduos em um ecossistema informativo personalizado, exibindo apenas dados que reforçam preferências prévias e ocultando perspectivas divergentes.",
            "b": "A água utilizada no resfriamento de data centers forma pequenas bolhas gasosas que reduzem a velocidade da internet mundial.",
            "c": "Os usuários de computadores são obrigados por lei a instalar filtros anti-reflexo sobre as telas de vidro de seus monitores.",
            "d": "As operadoras de telecomunicação cancelam contas de usuários que se recusam a compartilhar vídeos educativos.",
            "e": "Os softwares de edição de fotos eliminam automaticamente ruídos visuais de imagens captadas em baixa resolução."
        },
        "gabarito": "a",
        "resolucao": "A bolha de filtro decorre da personalização extrema dos feeds por algoritmos preditivos, os quais fornecem ao usuário apenas conteúdos alinhados ao seu histórico, isolando-o de pontos de vista plurais e contraditórios."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "No ecossistema digital, o conceito de 'câmara de eco' (echo chamber) refere-se a uma situação em que:",
        "alternativas": {
            "a": "Ideias, crenças e narrativas semelhantes são repetidas e amplificadas continuamente por um grupo fechado, enquanto questionamentos e vozes divergentes são silenciados ou rejeitados.",
            "b": "Aparelhos de microfone profissional geram reverberações acústicas defeituosas durante a gravação de programas esportivos.",
            "c": "Todos os cidadãos têm pleno acesso a debates plurais e construtivos entre correntes de pensamento totalmente opostas.",
            "d": "As salas de aula são revestidas com painéis de espuma acústica para impedir a propagação do som de palestras acadêmicas.",
            "e": "Os provedores de e-mail bloqueiam o recebimento de mensagens eletrônicas com anexos em formato de áudio comprimido."
        },
        "gabarito": "a",
        "resolucao": "A câmara de eco é o ambiente social e discursivo onde opiniões homogêneas se retroalimentam e são validadas sem o contraponto do contraditório, reforçando certezas grupais e hostilidade contra visões externas."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Embora correlatos, os conceitos de 'bolha de filtro' e 'câmara de eco' possuem uma distinção analítica essencial: na bolha de filtro, o isolamento é gerado fundamentalmente por:",
        "alternativas": {
            "a": "Mecanismos algorítmicos automatizados que operam de modo invisível ao usuário, ao passo que a câmara de eco envolve escolhas sociais e conformidade comunitária ativa.",
            "b": "Decisões voluntárias e conscientes do usuário de apenas conversar com parentes próximos em datas comemorativas.",
            "c": "Tratados diplomáticos assinados entre nações soberanas para limitar a venda de eletrônicos.",
            "d": "Pane elétrica nos servidores de satélite que transmitem programações infantis de televisão a cabo.",
            "e": "Proibições judiciais estritas que impedem a comercialização de planos de dados móveis 5G."
        },
        "gabarito": "a",
        "resolucao": "A bolha de filtro é primariamente algorítmica e passiva (o código seleciona sem que o usuário perceba a triagem), enquanto a câmara de eco tem dimensão sociológica e discursiva (o indivíduo busca ativamente pares que compartilhem sua visão e rechaça vozes contrárias)."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Na formulação da socióloga Shoshana Zuboff, o 'capitalismo de vigilância' é uma ordem econômica contemporânea caracterizada por:",
        "alternativas": {
            "a": "Reivindicar a experiência humana pessoal como matéria-prima gratuita para traduzi-la em fluxos de dados comportamentais processados para predição e venda no mercado de futuros de comportamento.",
            "b": "Contratar seguranças patrimoniais armados para vigiar portões de fábricas metalúrgicas e têxteis.",
            "c": "Distribuir gratuitamente aparelhos de televisão e rádio para populações de baixa renda de zonas rurais.",
            "d": "Instalar câmeras de vigilância exclusivamente no trânsito para multar motoristas que excedem o limite de velocidade.",
            "e": "Substituir todas as moedas fiduciárias de circulação nacional por barras de ouro guardadas em cofres bancários."
        },
        "gabarito": "a",
        "resolucao": "O capitalismo de vigilância baseia-se na extração maciça de dados das experiências cotidianas dos usuários na rede para transformá-los em produtos preditivos negociados com anunciantes e corporações interessadas em direcionar comportamentos humanos."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "O célebre aforismo digital 'se você não está pagando pelo produto, você é o produto' sintetiza a lógica de rentabilidade das plataformas ao indicar que:",
        "alternativas": {
            "a": "O tempo de atenção, a audiência e os perfis comportamentais dos usuários são monetizados por meio da venda de publicidade personalizada a anunciantes.",
            "b": "Os aparelhos celulares são distribuídos pelas operadoras de telefonia móvel mediante contrato de aluguel por hora de uso.",
            "c": "As redes sociais doam lucros aos seus inscritos na forma de ações negociadas em bolsa de valores.",
            "d": "As compras efetuadas em lojas virtuais de comércio eletrônico são totalmente isentas de taxas e tributos fiscais.",
            "e": "O governo federal custeia integralmente a infraestrutura de fibra óptica de todas as plataformas comerciais globais."
        },
        "gabarito": "a",
        "resolucao": "Em redes digitais aparentemente gratuitas, o modelo econômico repousa na captura contínua da atenção e na coleta sistemática de dados de hábitos dos usuários, transformando-os no ativo valioso comercializado aos anunciantes."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "As 'métricas de vaidade e engajamento' (curtidas, compartilhamentos, comentários e tempo de retenção na tela) influenciam a arquitetura algorítmica ao atuarem como:",
        "alternativas": {
            "a": "Sinais quantitativos que determinam quais postagens provocam maior reação emocional e, portanto, devem ser priorizadas na distribuição para outros usuários.",
            "b": "Fórmulas de medição sonora do volume de fones de ouvido para preservar a saúde auditiva de adolescentes.",
            "c": "Critérios de aprovação e reprovação de estudantes em exames vestibulares nacionais como o ENEM.",
            "d": "Contadores automáticos que cobram tarifas bancárias proporcionais à quantidade de textos digitados no teclado.",
            "e": "Dispositivos que limitam o brilho das telas de telefones móveis durante a noite para reduzir insônia."
        },
        "gabarito": "a",
        "resolucao": "Os algoritmos utilizam índices de engajamento para identificar postagens capazes de prender a atenção do público por mais tempo, recompensando tais publicações com maior visibilidade e alcance de rede."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "No âmbito da cultura letrada digital, a 'curadoria crítica da informação' consiste essencialmente em:",
        "alternativas": {
            "a": "Selecionar, confrontar fontes, contextualizar dados e avaliar a confiabilidade de conteúdos na rede de maneira intencional, reflexiva e autônoma.",
            "b": "Acreditar de imediato em qualquer manchete de portal de notícias que tenha sido curtida por amigos e familiares.",
            "c": "Copiar integralmente trechos de enciclopédias virtuais colaborativas sem fazer a citação dos respectivos autores.",
            "d": "Desativar permanentemente todas as conexões de internet e consultar somente dicionários impressos antigos.",
            "e": "Compartilhar imagens sensacionalistas em grupos de bate-papo antes de averiguar se a informação procede."
        },
        "gabarito": "a",
        "resolucao": "A curadoria crítica da informação é a postura ativa e consciente do estudante em triar, analisar a procedência, verificar a autoridade das fontes e cruzar dados antes de assimilar ou disseminar qualquer conteúdo na internet."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP13",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Nas redes sociais, o procedimento de 'moderação de conteúdo' visa primordialmente:",
        "alternativas": {
            "a": "Identificar e tratar publicações que violem os termos de uso das plataformas e as legislações vigentes, tais como incitação à violência, crimes de ódio e golpes digitais.",
            "b": "Impedir que usuários adultos façam postagens opinativas sobre filmes e obras teatrais de comédia.",
            "c": "Obrigar todos os inscritos a escreverem exclusivamente em versos rimados de métrica decassílaba.",
            "d": "Excluir postagens cujo vocabulário contenha palavras com mais de quatro sílabas.",
            "e": "Padronizar as cores de todas as fotos publicadas para tons monocromáticos de sépia."
        },
        "gabarito": "a",
        "resolucao": "A moderação de conteúdo é uma ferramenta institucional indispensável para zelar pela segurança dos usuários e pelo cumprimento da lei, removendo ameaças, fraudes e violações de direitos fundamentais no ecossistema digital."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP13",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Muitas discussões na internet confundem equivocadamente 'moderação de conteúdo' com 'censura arbitrária'. A diferença central reside no fato de que a moderação legítima:",
        "alternativas": {
            "a": "Baseia-se em regras públicas de termos de serviço e normas legais estabelecidas contra condutas danosas, enquanto a censura arbitrária cala vozes discordantes por arbítrio político ou ideológico.",
            "b": "Ocorre unicamente por meio de decisões verbais secretas tomadas por presidentes de empresas de tecnologia durante reuniões informais.",
            "c": "É realizada exclusivamente em países autoritários, não existindo em democracias constitucionais consolidadas.",
            "d": "Permite que qualquer pessoa publique ameaças de morte sem sofrer qualquer penalidade civil ou penal.",
            "e": "Proíbe a publicação de dados meteorológicos diários e previsões de chuvas pelas emissoras de rádio."
        },
        "gabarito": "a",
        "resolucao": "A moderação técnica de conteúdo aplica parâmetros objetivos conhecidos previamente para proteger a integridade pública e respeitar a lei, ao passo que a censura autoritária pune a manifestação legítima do pensamento sem previsão legal nem contraditório."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Os 'cookies' de navegação e os rastreadores de dados instalados nos navegadores de internet têm como finalidade técnica comum:",
        "alternativas": {
            "a": "Armazenar preferências, histórico de páginas visitadas e dados de interação do usuário para permitir o perfilamento e a personalização de buscas e anúncios.",
            "b": "Aumentar a memória física dos computadores por meio de impulsos magnéticos silenciosos.",
            "c": "Substituir cabos de energia elétrica por transmissões de ondas ópticas invisíveis a olho nu.",
            "d": "Limpar automaticamente poeira e impurezas acumuladas sobre os teclados de computadores portáteis.",
            "e": "Converter arquivos de áudio gravados em estúdio em textos manuscritos com pena e tinta nanquim."
        },
        "gabarito": "a",
        "resolucao": "Cookies e rastreadores registram a atividade de navegação individual para construir perfis detalhados de comportamento e interesse, viabilizando buscas personalizadas e publicidade direcionada."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "O termo 'clickbait' (caça-cliques) designa uma estratégia discursiva e editorial que se caracteriza por:",
        "alternativas": {
            "a": "Elaborar títulos exagerados, sensacionalistas ou com lacunas propositais de informação com o intuito de instigar a curiosidade e gerar cliques rápidos em links da web.",
            "b": "Publicar dissertações acadêmicas rigorosas acompanhadas de notas de rodapé extensas e fundamentadas.",
            "c": "Transmitir boletins meteorológicos em tempo real com apoio de mapas topográficos precisos.",
            "d": "Redigir manuais de instrução de equipamentos cirúrgicos com linguagem estritamente descritiva.",
            "e": "Criar poemas líricos inspirados na natureza campestre sem veiculação em redes digitais."
        },
        "gabarito": "a",
        "resolucao": "O clickbait explora a lacuna de curiosidade do leitor mediante manchetes alarmistas ou enigmáticas para capturar cliques imediatos, alimentando o faturamento publicitário baseado em volume de tráfego."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Estudos empíricos sobre plataformas de compartilhamento de vídeos revelam o fenômeno da 'espiral de radicalização algorítmica', que ocorre quando o sistema:",
        "alternativas": {
            "a": "Sugere vídeos gradativamente mais inflamados, conspiratórios ou extremistas para elevar o tempo de visualização e retenção contínua do usuário na tela.",
            "b": "Rebaixa automaticamente vídeos que tratem de culinária e ensaios de música clássica europeia.",
            "c": "Obriga o usuário a assistir a videoaulas de matemática pura antes de liberar o acesso a entretenimento.",
            "d": "Bloqueia qualquer tipo de canal que conte com mais de mil inscritos em sua base de dados.",
            "e": "Interrompe as transmissões de vídeo sempre que o ambiente estiver com iluminação solar excessiva."
        },
        "gabarito": "a",
        "resolucao": "A espiral de radicalização resulta de algoritmos otimizados para maximizar o tempo de retenção: como conteúdos sensacionalistas geram reações viscerais fortes, a fila de recomendações automáticas tende a puxar o usuário para versões mais extremas do assunto."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Uma tática simples e eficaz de checagem preliminar recomendada para estudantes que desejam evitar o viés do histórico pessoal nas buscas da internet consiste em:",
        "alternativas": {
            "a": "Realizar buscas em janelas anônimas de navegação ou limpar periodicamente o cache e os cookies do navegador.",
            "b": "Desconectar o computador da tomada enquanto os resultados de pesquisa estão sendo carregados na tela.",
            "c": "Digitar as palavras-chave exclusivamente com a tecla de letras maiúsculas ativada no teclado físico.",
            "d": "Consultar apenas páginas que contenham ilustrações feitas à mão e assinadas por pintores renomados.",
            "e": "Trocar o teclado e o mouse do computador a cada nova pesquisa de tema de ciências sociais."
        },
        "gabarito": "a",
        "resolucao": "O modo anônimo de navegação e a limpeza de cookies reduzem a influência do perfil prévio construído pelos rastreadores, permitindo visualizar resultados de busca mais próximos da neutralidade orgânica."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A técnica de 'leitura lateral' (lateral reading), utilizada por checadores de dados profissionais, consiste fundamentalmente em:",
        "alternativas": {
            "a": "Abrir novas abas no navegador para verificar a reputação, o histórico e os interesses da entidade que mantém o site antes de ler o texto principal com confiança.",
            "b": "Ler um texto impresso inclinando a cabeça para a esquerda e para a direita alternadamente a cada linha.",
            "c": "Memorizar os nomes de todos os autores citados no rodapé de um livro didático de história geral.",
            "d": "Imprimir todas as páginas da internet para ler com marca-texto amarelo sobre folhas de papel encadernadas.",
            "e": "Ler apenas a primeira e a última palavra de cada linha de uma matéria jornalística em busca de anagramas."
        },
        "gabarito": "a",
        "resolucao": "A leitura lateral orienta o leitor a sair da página sob exame e pesquisar em outras abas de fontes confiáveis quem é o autor, quem patrocina o portal e qual a sua autoridade, em vez de confiar cegamente na autoapresentação da página."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A 'ilusão de consenso' é uma distorção cognitiva comum em redes sociais que decorre do fato de o usuário:",
        "alternativas": {
            "a": "Julgar erroneamente que as postagens e opiniões exibidas em seu feed personalizado representam o pensamento da sociedade como um todo.",
            "b": "Ter certeza matemática de que todos os cidadãos de seu país concordam unanimemente com todas as suas ideias pessoais.",
            "c": "Acreditar que os computadores são capazes de pensar com emoção humana e consciência moral plena.",
            "d": "Presumir que todas as enquetes esportivas realizadas na televisão aberta são auditadas por tribunais eleitorais.",
            "e": "Supor que a totalidade dos livros do mundo já foi lida por todos os professores do ensino médio."
        },
        "gabarito": "a",
        "resolucao": "Como a timeline é customizada pelos algoritmos para exibir opiniões afins, o usuário sofre a ilusão de consenso, acreditando que a maioria esmagadora das pessoas pensa como seu círculo de contatos virtuais."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "No capitalismo de vigilância, o conceito de 'excedente comportamental' (behavioral surplus) diz respeito a:",
        "alternativas": {
            "a": "Dados e rastros digitais que ultrapassam o necessário para a melhoria direta do serviço e são reaproveitados para prever condutas futuras dos usuários.",
            "b": "Sobras de matéria-prima de plástico descartadas durante o processo de fabricação de gabinetes de computador.",
            "c": "Quantidades excessivas de energia elétrica consumidas por carregadores de bateria ligados sem celular.",
            "d": "Horas extras de trabalho cumpridas por funcionários de suporte técnico em finais de semana festivos.",
            "e": "Arquivos de rascunho de texto que foram apagados da lixeira de um sistema operacional antigo."
        },
        "gabarito": "a",
        "resolucao": "O excedente comportamental é o volume colossal de dados colaterais (localização, microinterações, velocidade de rolagem) que as corporações coletam além do essencial para operar o serviço, convertendo-o em matéria-prima preditiva altamente lucrativa."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Pesquisas de psicologia da comunicação digital indicam que postagens portadoras de forte carga emocional de indignação tendem a circular mais rapidamente porque:",
        "alternativas": {
            "a": "Provocam reações impulsivas de compartilhamento e debate acalorado, alimentando os indicadores de engajamento que os algoritmos recompensam com alcance.",
            "b": "Contêm necessariamente comprovações científicas auditadas por comissões de pesquisadores universitários.",
            "c": "São redigidas com vocabulário formal e sem pontos de exclamação em seus enunciados.",
            "d": "Recebem subsídios financeiros de embaixadas estrangeiras para circular em território nacional.",
            "e": "São as únicas publicações autorizadas a circular por determinação da legislação civil de trânsito."
        },
        "gabarito": "a",
        "resolucao": "A indignação estimula reações imediatas, gerando comentários e replicação rápida, fatores que os algoritmos de engajamento interpretam como relevância prioritária, impulsionando a mensagem."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Ao gerenciar as 'permissões de aplicativos' em um smartphone (como acesso à câmera, microfone, contatos e localização em segundo plano), o usuário pratica uma ação de:",
        "alternativas": {
            "a": "Higiene digital e defesa da privacidade, limitando a extração indevida de dados pessoais por empresas proprietárias de softwares.",
            "b": "Bloqueio intencional de sinais de rádio para impedir ligações de emergência para o corpo de bombeiros.",
            "c": "Violação dos direitos autorais de desenvolvedores de jogos digitais em ambiente virtual.",
            "d": "Destruição definitiva do processador central e das memórias do dispositivo móvel pessoal.",
            "e": "Desobediência civil contra o padrão internacional de medidas e pesos estabelecido pela metrologia."
        },
        "gabarito": "a",
        "resolucao": "Revisar e restringir as permissões concedidas aos aplicativos é uma atitude de soberania sobre os próprios dados, impedindo o rastreamento excessivo de rotinas e informações particulares."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A 'educação midiática' (media literacy) é fundamental na formação integral dos jovens do Ensino Médio porque lhes confere a capacidade de:",
        "alternativas": {
            "a": "Acessar, analisar criticamente, criar e participar de ambientes de mídia de modo ético, responsável e consciente dos impactos sociais.",
            "b": "Memorizar o número de série e o ano de lançamento de todos os modelos de televisores de tubo já comercializados.",
            "c": "Montar estúdios de televisão comercial com equipamentos de iluminação pesada em salas de aula escolares.",
            "d": "Substituir a leitura de livros clássicos pela exibição compulsiva de transmissões ao vivo de influenciadores.",
            "e": "Recusar o uso de qualquer tecnologia digital, voltando a utilizar correspondência postal em papel de carta."
        },
        "gabarito": "a",
        "resolucao": "A educação midiática desenvolve o pensamento crítico indispensável para decodificar intenções, avaliar a veracidade de mensagens multimodais e atuar como cidadão consciente na esfera pública digital."
    },
    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Aplicação Prática e Análise Contextual
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Um estudante pesquisa na internet sobre chuteiras de futebol e, minutos depois, passa a visualizar anúncios de materiais esportivos em todas as suas redes sociais e aplicativos de mensagens. Esse fenômeno é explicado tecnicamente por:",
        "alternativas": {
            "a": "Rastreamento entre plataformas (cross-site tracking) por meio de cookies e identificadores de publicidade compartilhados com redes de anunciantes.",
            "b": "Telepatia artificial transmitida diretamente do cérebro do estudante para os chips de memória do celular.",
            "c": "Mera coincidência estatística desprovida de qualquer relação causal com os dados de navegação.",
            "d": "Ação de fiscais do ministério dos esportes monitorando o interesse de jovens em atividades físicas.",
            "e": "Defeito irreversível na antena de sinal de celular que exige a troca imediata do aparelho."
        },
        "gabarito": "a",
        "resolucao": "O rastreamento entre diferentes plataformas e sites coleta dados de busca e cliques por identificadores digitais compartilhados, permitindo que a rede de anunciantes direcione anúncios personalizados em tempo quase real."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Dois estudantes sentados lado a lado realizam exatamente a mesma pesquisa no Google com a expressão 'reforma tributária', mas a ordem e os portais exibidos na primeira página de resultados são significativamente distintos. A causa fundamental dessa divergência é:",
        "alternativas": {
            "a": "A personalização dos resultados com base no histórico de cliques, localização geográfica e preferências prévias associadas a cada perfil de usuário.",
            "b": "A oscilação da velocidade de conexão gerada pela proximidade física entre os dois teclados de computador.",
            "c": "Um sorteio totalmente aleatório feito a cada milissegundo pelos servidores para evitar repetição de telas.",
            "d": "O uso de computadores com cores diferentes na carcaça externa de plástico dos monitores.",
            "e": "A aplicação de leis estaduais distintas sobre cada um dos dois navegadores de internet."
        },
        "gabarito": "a",
        "resolucao": "O algoritmo de busca personaliza os resultados considerando os dados preexistentes do usuário (localização, pesquisas anteriores e cliques), configurando a bolha de filtro descrita por Eli Pariser."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Considere duas publicações hipotéticas sobre um mesmo debate público: a Postagem 1 traz números oficiais e linguagem equilibrada; a Postagem 2 utiliza adjetivos agressivos, acusações bombásticas e teor conspiratório. Sob a ótica da economia da atenção, a Postagem 2 tende a alcançar maior distribuição porque:",
        "alternativas": {
            "a": "Provoca reações emocionais intensas que geram conflitos na seção de comentários e compartilhamentos rápidos, inflando as taxas de engajamento valorizadas pela plataforma.",
            "b": "Foi redigida de acordo com os cânones clássicos da literatura barroca brasileira.",
            "c": "Apresenta fundamentação estatística comprovada por institutos de pesquisa demográfica.",
            "d": "Recebeu autorização formal prévia de conselhos tutelares e sindicatos patronais.",
            "e": "Possui tamanho de parágrafos menor do que cem caracteres exatos em sua totalidade."
        },
        "gabarito": "a",
        "resolucao": "As postagens que provocam indignação e conflito retêm os usuários por mais tempo interagindo nos comentários, o que eleva a métrica de engajamento e faz o algoritmo recomendá-las amplamente."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Para elaborar um trabalho de redação sobre energias renováveis, a aluna Luísa não se contentou com o primeiro resultado patrocinado de busca: navegou até a terceira página, consultou artigos acadêmicos indexados, conferiu relatórios governamentais e comparou notícias de três grandes jornais. A conduta de Luísa exemplifica:",
        "alternativas": {
            "a": "Uma prática autônoma e consistente de curadoria crítica da informação, que supera a passividade diante da triagem algorítmica inicial.",
            "b": "Perda inútil de tempo escolar gerada por desconfiança infundada nos motores de busca.",
            "c": "Desobediência às regras de pesquisa simplificada estipuladas pelos desenvolvedores de navegadores.",
            "d": "Comportamento antiquado de quem não compreende a perfeição absoluta dos dados na internet.",
            "e": "Infração disciplinar grave punível com cancelamento de matrícula no Ensino Médio."
        },
        "gabarito": "a",
        "resolucao": "Ao diversificar as fontes, buscar dados primários e não depender do primeiro link entregue pelo algoritmo, Luísa pratica a curadoria crítica, essencial para o letramento informacional contemporâneo."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A expressão 'algoritmos como caixas-pretas' (black boxes) é frequentemente empregada por pesquisadores da cibercultura para denunciar:",
        "alternativas": {
            "a": "A opacidade e a ausência de transparência dos critérios matemáticos usados pelas grandes corporações para distribuir, impulsionar ou censurar conteúdos.",
            "b": "O formato cúbico e a cor escura dos servidores físicos instalados nos centros de dados subterrâneos.",
            "c": "A obrigatoriedade de pintar de preto todas as torres de transmissão de telefonia celular.",
            "d": "O modo de segurança ativado em computadores de bordo de aviões comerciais de passageiros.",
            "e": "A proibição do uso de telas coloridas em laboratórios de informática de instituições públicas."
        },
        "gabarito": "a",
        "resolucao": "A metáfora da caixa-preta destaca o segredo comercial e a falta de auditabilidade pública sobre as decisões dos algoritmos, que impactam a opinião pública sem prestar contas à sociedade."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "O 'microdirecionamento comportamental' (microtargeting) combina dados psicográficos, hábitos de consumo e traços de personalidade para:",
        "alternativas": {
            "a": "Disparar mensagens persuasivas altamente segmentadas para pequenos grupos ou indivíduos específicos, influenciando decisões de consumo ou escolhas eleitorais.",
            "b": "Reduzir o tamanho dos caracteres tipográficos para que caibam mais palavras na tela do celular.",
            "c": "Ampliar o volume sonoro de chamadas de voz para pessoas idosas com perda auditiva leve.",
            "d": "Acelerar a velocidade de carregamento de páginas pesadas em conexões móveis lentas.",
            "e": "Eliminar vírus de computador por meio de escaneamento automatizado de diretórios raiz."
        },
        "gabarito": "a",
        "resolucao": "O microtargeting utiliza o mapeamento psicológico e dados comportamentais detalhados para criar narrativas sob medida capazes de mobilizar emoções e orientar escolhas de parcelas específicas da população."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Os sistemas de recomendação operam primordialmente por meio de duas abordagens: 'filtragem baseada em conteúdo' e 'filtragem colaborativa'. A filtragem colaborativa distingue-se por:",
        "alternativas": {
            "a": "Sugerir novos itens com base no histórico de escolhas de outros usuários que apresentaram padrões de navegação e gostos similares aos seus.",
            "b": "Analisar apenas palavras-chave textuais contidas no título do livro ou do filme em exibição.",
            "c": "Exigir que dois amigos estejam conectados simultaneamente na mesma chamada de vídeo.",
            "d": "Descartar totalmente o perfil do usuário e exibir apenas itens sorteados por sorteador eletrônico.",
            "e": "Obrigar o internauta a escrever avaliações de mil palavras antes de desbloquear o próximo conteúdo."
        },
        "gabarito": "a",
        "resolucao": "A filtragem colaborativa infere preferências cruzando os gostos de perfis semelhantes: se os usuários X e Y têm históricos parecidos e X gostou do item Z, o algoritmo sugere Z para Y."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Ao rolar a página inicial de uma rede social, um leitor atento observa pequenos rótulos discretos como 'Patrocinado', 'Parceria Paga' ou 'Promovido'. A identificação desses marcadores textuais é crucial para:",
        "alternativas": {
            "a": "Distinguir conteúdos editoriais e orgânicos de anúncios comerciais e peças de propaganda que foram pagas para obter alcance direcionado.",
            "b": "Comprovar que a postagem foi redigida pessoalmente por um correspondente de guerra premiado.",
            "c": "Verificar se a publicação foi impressa em papel certificado de reflorestamento sustentável.",
            "d": "Garantir que a postagem não contém erros de pontuação e concordância verbal gramatical.",
            "e": "Atestar que o perfil responsável pela publicação é mantido por uma fundação beneficente sem fins lucrativos."
        },
        "gabarito": "a",
        "resolucao": "Saber identificar rótulos de publicidade paga permite ao leitor contextualizar o propósito persuasivo e comercial do conteúdo, diferenciando-o da produção espontânea de amigos ou veículos jornalísticos."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "As plataformas de internet realizam continuamente 'testes A/B' com seus usuários, apresentando variantes sutis de cores de botões, formatos de fontes ou títulos de vídeos. O objetivo central dessa prática é:",
        "alternativas": {
            "a": "Medir empiricamente qual variante retém a atenção do usuário por mais tempo e gera taxas de cliques mais elevadas.",
            "b": "Ensinar o alfabeto para crianças que estão no início do ciclo de alfabetização escolar.",
            "c": "Avaliar o nível de conhecimento dos internautas em língua estrangeira moderna.",
            "d": "Reduzir o consumo de bateria dos aparelhos telefônicos inteligentes durante a noite.",
            "e": "Cumprir exigências de normas contábeis internacionais sobre faturamento bruto anual."
        },
        "gabarito": "a",
        "resolucao": "O teste A/B é um experimento estatístico de design persuasivo que avalia qual solução de interface maximiza o engajamento e a permanência do usuário na plataforma."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Em um grupo fechado de mensagens instantâneas voltado a dietas milagrosas, membros que postam artigos científicos com alertas médicos são sumariamente removidos e chamados de 'espiões da indústria'. Esse caso retrata com precisão o funcionamento de:",
        "alternativas": {
            "a": "Uma câmara de eco patológica, onde a exclusão de vozes divergentes preserva o consenso dogmático do grupo e anula a racionalidade crítica.",
            "b": "Uma comunidade de pesquisa científica avançada pautada pelo método cartesiano rigoroso.",
            "c": "Um comitê de bioética hospitalar que avalia novos procedimentos farmacêuticos em ensaios clínicos.",
            "d": "Uma assembleia de cidadãos deliberando democraticamente sobre investimentos em saneamento básico.",
            "e": "Um concurso de redação dissertativo-argumentativa voltado para o exame do ENEM."
        },
        "gabarito": "a",
        "resolucao": "Ao isolar-se e banir qualquer questionamento fundamentado, o grupo opera como câmara de eco fechada, alimentando certezas compartilhadas e hostilizando fatos contrários."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A Lei Geral de Proteção de Dados (LGPD - Lei nº 13.709/2018) estabelece no Brasil parâmetros fundamentais para o tratamento de dados pessoais. No contexto das plataformas digitais, a lei impõe que a coleta de dados:",
        "alternativas": {
            "a": "Exige consentimento explícito, finalidade informada com clareza e respeito ao direito do titular de acessar e retificar seus registros.",
            "b": "Ocorre de forma irrestrita e secreta por qualquer corporação comercial instalada no país.",
            "c": "Só pode ser realizada mediante pagamento de taxas em dinheiro vivo aos correios estatais.",
            "d": "Fica proibida de forma absoluta para qualquer aplicativo de telefone celular ou site de compras.",
            "e": "Depende exclusivamente da autorização expressa de companhias aéreas internacionais de carga."
        },
        "gabarito": "a",
        "resolucao": "A LGPD assegura a autodeterminação informativa dos cidadãos, exigindo que as empresas declarem a finalidade do tratamento de dados e obtenham consentimento legítimo e transparente."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Recursos de interface como 'rolagem infinita' (infinite scroll), reprodução automática de vídeos (autoplay) e notificações intermitentes são conhecidos como técnicas de 'design persuasivo' porque visam:",
        "alternativas": {
            "a": "Eliminar os pontos naturais de parada na navegação, explorando circuitos de recompensa psicológica para prolongar o tempo de tela do usuário.",
            "b": "Ensinar boas práticas de trânsito e segurança para jovens condutores de motocicletas.",
            "c": "Facilitar o desligamento voluntário dos aparelhos móveis antes do horário de dormir.",
            "d": "Diminuir a temperatura dos chips processadores durante a reprodução de arquivos pesados.",
            "e": "Garantir que todas as mensagens sejam lidas com entonação dramática de atores teatrais."
        },
        "gabarito": "a",
        "resolucao": "Ao suprimir as barreiras de interrupção e criar a expectativa contínua da próxima recompensa visual, o design persuasivo busca capturar e reter a atenção humana pelo maior período possível."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Um influenciador digital com milhões de seguidores nota que suas postagens estão sendo exibidas para apenas 2% de sua base e reclama que 'o algoritmo está boicotando o perfil'. Essa queda no alcance orgânico ocorre fundamentalmente porque:",
        "alternativas": {
            "a": "As plataformas ajustam as regras de distribuição para estimular criadores a pagar pelo impulsionamento patrocinado de seus conteúdos.",
            "b": "Os cabos submarinos de conexão internacional foram cortados por animais marinhos gigantes.",
            "c": "O influenciador esqueceu de recarregar a bateria do seu telefone celular pessoal na tomada.",
            "d": "A língua portuguesa deixou de ser reconhecida pelos sistemas operacionais de computadores.",
            "e": "Os satélites espaciais bloqueiam perfis que publicam fotos em dias nublados ou chuvosos."
        },
        "gabarito": "a",
        "resolucao": "A redução do alcance orgânico faz parte do modelo de monetização das plataformas: para que o conteúdo alcance a totalidade dos seguidores, o produtor é pressionado a investir em anúncios pagos."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Uma atitude estratégica recomendada para estudantes que pretendem romper ativamente os limites de sua bolha de filtro nas redes sociais consiste em:",
        "alternativas": {
            "a": "Seguir intencionalmente veículos jornalísticos com linhas editoriais diversas, pesquisadores de diferentes escolas e temas fora de seus interesses rotineiros.",
            "b": "Excluir todos os perfis que não pensem exatamente de acordo com seus valores pessoais.",
            "c": "Bloquear o feed de notícias e consumir exclusivamente vídeos cômicos de curta duração.",
            "d": "Trocar de nome de usuário semanalmente para confundir os computadores da escola.",
            "e": "Acessar a internet apenas em computadores públicos de rodoviárias interestaduais."
        },
        "gabarito": "a",
        "resolucao": "A diversificação intencional das conexões alimenta o algoritmo com sinais plurais de interesse e expõe o estudante ao contraditório sadio, desmontando a homogeneidade da bolha informativa."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Em plataformas de streaming de música e literatura, as listas de reprodução recomendadas pelo algoritmo tendem a padronizar o consumo cultural quando:",
        "alternativas": {
            "a": "Priorizam faixas de curta duração e fórmulas melódicas repetitivas que se ajustam com facilidade às métricas de retenção rápida dos ouvintes.",
            "b": "Obrigam os usuários a ouvir sinfonias inteiras de orquestras barrocas antes de tocar canções populares.",
            "c": "Excluem qualquer música que tenha sido composta após o início do século vinte e um.",
            "d": "Distribuem instrumentos musicais reais na casa de cada ouvinte cadastrado no plano familiar.",
            "e": "Cobram valores em dinheiro vivo por cada compasso musical escutado em fones de ouvido."
        },
        "gabarito": "a",
        "resolucao": "A lógica algorítmica incentiva produções enxutas e refrões imediatos para evitar que o ouvinte pule a faixa (skip), moldando a própria produção cultural segundo os parâmetros de retenção da plataforma."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP13",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Quando um escândalo de vazamento de dados ou proliferação de ódio ocorre, executivos costumam afirmar que 'a culpa é do algoritmo, não da empresa'. Essa justificativa é falaciosa porque:",
        "alternativas": {
            "a": "Os algoritmos não possuem autonomia moral nem surgem do nada; são códigos programados por engenheiros seguindo metas de lucro traçadas pela direção corporativa.",
            "b": "Os computadores têm personalidade jurídica própria e devem responder pessoalmente em tribunais penais.",
            "c": "As linguagens de programação foram inventadas por comissões de filósofos e poetas da antiguidade grega.",
            "d": "Os equipamentos eletrônicos não dependem de energia elétrica para efetuar suas operações de rede.",
            "e": "Nenhuma empresa de tecnologia mantém funcionários humanos em seus quadros operacionais."
        },
        "gabarito": "a",
        "resolucao": "Transferir a responsabilidade para a máquina é uma tática de desresponsabilização: os algoritmos refletem os objetivos corporativos de negócio desenhados por seres humanos."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Analise a seguinte manchete: 'O que essa celebridade fez ao acordar deixou todos em choque (você não vai acreditar no número 3!)'. A estrutura discursiva dessa chamada apoia-se em:",
        "alternativas": {
            "a": "Técnicas clássicas de clickbait baseadas na omissão deliberada do fato principal para explorar a curiosidade e forçar o clique imediato.",
            "b": "Jornalismo investigativo com base em documentos probatórios obtidos via lei de acesso à informação.",
            "c": "Texto lírico confessional típico da poesia romântica da segunda geração ultrarromântica.",
            "d": "Parecer jurídico elaborado por procuradores de justiça para instruir ação civil pública.",
            "e": "Resenha acadêmica de livro de teoria literária voltada a estudantes de pós-graduação."
        },
        "gabarito": "a",
        "resolucao": "O recurso da 'lacuna de curiosidade' retém o núcleo factual para induzir o clique, servindo como isca típica do modelo de negócios caça-cliques da web comercial."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "O dilema sociopolítico provocado pela hiperpersonalização algorítmica reside no fato de que, ao entregar a cada indivíduo somente aquilo que ele deseja ver, a rede:",
        "alternativas": {
            "a": "Fragmenta o espaço público compartilhado, minando os consensos mínimos sobre a realidade necessários para a deliberação democrática.",
            "b": "Garante que todas as leis aprovadas pelo parlamento sejam compreendidas por cem por cento dos eleitores.",
            "c": "Extingue todas as desigualdades econômicas e sociais históricas entre as diferentes regiões do país.",
            "d": "Substitui as eleições diretas por enquetes instantâneas em redes sociais corporativas.",
            "e": "Faz com que todos os estudantes aprendam cálculo diferencial avançado de maneira autodidata."
        },
        "gabarito": "a",
        "resolucao": "A perda de uma base compartilhada de fatos e acontecimentos inviabiliza o diálogo coletivo, pois cada grupo passa a viver em uma versão particular e incomunicável do mundo real."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Ao avaliar a credibilidade de um portal de notícias até então desconhecido, o estudante aplicou o critério de verificação de expediente institucional. Isso significa que ele buscou no site:",
        "alternativas": {
            "a": "A seção 'Sobre nós', a lista de jornalistas e editores responsáveis, informações de contato corporativo e o CNPJ da mantenedora.",
            "b": "O total de comentários anônimos deixados em postagens antigas comemorando vitórias futebolísticas.",
            "c": "A quantidade de anúncios coloridos em formato de banner que piscam na barra lateral da página.",
            "d": "A velocidade em que a página carrega quando o computador está no modo de economia de energia.",
            "e": "O número de vogais acentuadas presentes no primeiro parágrafo do artigo em destaque."
        },
        "gabarito": "a",
        "resolucao": "O expediente institucional atesta quem é a pessoa jurídica ou física responsável pelo veículo jornalístico, permitindo rastrear a idoneidade, sede física e autoria das publicações."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "O emprego de contas automatizadas ('robôs' ou 'bots') e fazendas de cliques para publicar milhares de mensagens coordenadas sobre determinado assunto tem como objetivo principal:",
        "alternativas": {
            "a": "Enganar os algoritmos de recomendação para alçar uma pauta artificial aos assuntos mais comentados ('trending topics'), forjando a percepção de comoção popular.",
            "b": "Melhorar a segurança dos sistemas bancários contra ataques de hackers internacionais.",
            "c": "Distribuir materiais didáticos gratuitos para escolas municipais de tempo integral.",
            "d": "Calibrar os termômetros das estações meteorológicas regionais instaladas em aeroportos.",
            "e": "Limpar linhas telefônicas fixas com o objetivo de evitar ruídos em ligações comerciais."
        },
        "gabarito": "a",
        "resolucao": "A ação coordenada de bots simula volume expressivo de atividade em curtíssimo tempo, forçando os algoritmos de tendência a interpretar a pauta como urgente e relevante para o grande público."
    },
    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Análise Crítica e Situações-Problema
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP13",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A moderação automatizada de conteúdos nas redes sociais baseada em modelos de inteligência artificial enfrenta frequentes desafios éticos e operacionais, como o banimento injusto de denúncias legítimas e a sobrevivência de ofensas veladas. Essa limitação estrutural decorre principalmente de:",
        "alternativas": {
            "a": "Dificuldades das máquinas em decodificar nuances pragmáticas da linguagem humana, como ironia, duplo sentido, contexto histórico e regionalismos expressivos.",
            "b": "Falta de memória física suficiente nos discos rígidos das empresas provedoras de internet.",
            "c": "Proibição da Organização das Nações Unidas de utilizar dicionários gramaticais em softwares.",
            "d": "Regras trabalhistas que impedem os servidores computacionais de processar textos após as dezoito horas.",
            "e": "Necessidade de imprimir cada mensagem em papel antes de autorizar a veiculação online."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o funcionamento dos sistemas automatizados de triagem: eles operam com base em reconhecimento de padrões léxicos e sintáticos probabilísticos, carecendo de compreensão do contexto sociocultural da enunciação.\n- **Etapa 2:** Identificar a causa dos erros: a linguagem humana mobiliza ironias, metáforas e expressões regionais que uma análise superficial de palavras-chave classifica equivocadamente, gerando falsos positivos ou tolerando agressões sutis."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Em 'Algoritmos de Destruição em Massa', a matemática Cathy O'Neil demonstra que muitos modelos matemáticos aplicados à concessão de crédito, contratação de pessoal e policiamento preventivo ampliam injustiças sociais porque:",
        "alternativas": {
            "a": "Operam com base em dados históricos impregnados de desigualdades preexistentes, mantendo seus critérios em segredo comercial sob o manto de uma falsa neutralidade matemática.",
            "b": "Foram programados em linguagens de programação obsoletas criadas no século dezenove.",
            "c": "São construídos exclusivamente por estagiários de ensino fundamental sem supervisão pedagógica.",
            "d": "Dependem de sorteios manuais de rifas de papel realizados em praças públicas de cidades do interior.",
            "e": "Recusam-se a realizar cálculos de soma e subtração com números decimais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a tese de Cathy O'Neil: modelos algorítmicos utilizam bases de dados do passado para prever o futuro; se o passado continha discriminações raciais e socioeconômicas, o modelo aprenderá a reproduzi-las.\n- **Etapa 2:** Concluir pela crítica à opacidade: quando tais sistemas são mantidos em segredo corporativo sem prestação de contas, a desigualdade é institucionalizada sob a alegação falaciosa de precisão objetiva dos cálculos."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "No debate sobre a governança democrática da internet, teóricos apontam uma contradição insuperável no cerne das plataformas comerciais de redes sociais: o conflito estrutural entre:",
        "alternativas": {
            "a": "A preservação da integridade do debate público qualificado e um modelo de negócios financeiro cuja receita depende de elevar o engajamento a qualquer custo, inclusive com ódio e sensacionalismo.",
            "b": "O fornecimento de internet gratuita para zonas rurais e a construção de usinas hidrelétricas estatais.",
            "c": "O desenvolvimento de jogos digitais infantis e as exportações agrícolas de grãos de soja.",
            "d": "A fabricação de fones de ouvido sem fio e as tabelas de preços de passagens aéreas internacionais.",
            "e": "O ensino de matemática em colégios militares e os regulamentos de competições olímpicas de natação."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a lógica corporativa: o faturamento com publicidade exige tempo de retenção na tela, e conteúdos conflitivos e polarizados retêm mais atenção imediata do que debates serenos.\n- **Etapa 2:** Identificar a contradição com o bem comum: proteger a esfera pública contra desinformação e discurso tóxico implica frear o alcance de conteúdos que geram lucros astronômicos para as próprias plataformas."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "O escândalo internacional envolvendo a consultoria Cambridge Analytica colocou em evidência os riscos do microdirecionamento comportamental nas disputas eleitorais. O perigo central dessa prática para a democracia reside no fato de que:",
        "alternativas": {
            "a": "Cria campanhas invisíveis e sob medida para cada eleitor vulnerável, inviabilizando o escrutínio público coletivo e o debate aberto das promessas políticas.",
            "b": "Obriga os candidatos a gravarem discursos em estúdios de cinema estrangeiros com atores profissionais.",
            "c": "Imprime panfletos de campanha em papéis venenosos que prejudicam a saúde dos fiscais eleitorais.",
            "d": "Substitui as urnas eletrônicas por sorteios manuais de cédulas de tecido de algodão.",
            "e": "Proíbe os partidos políticos de apresentarem seus planos de governo em debates de televisão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a mecânica da propaganda invisível: anúncios direcionados a perfis psicológicos isolados não são vistos pela sociedade em geral, nem pelos opositores ou pela Justiça Eleitoral.\n- **Etapa 2:** Identificar a lesão à deliberação democrática: sem visibilidade ampla das mensagens veiculadas, desaparece o contraditório, permitindo a propagação impune de boatos dirigidos a medos e preconceitos específicos."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "No contexto da economia da atenção, o psicólogo e cientista social Shoshana Zuboff e outros críticos advertem que a atenção humana tornou-se o recurso mais disputado do planeta porque:",
        "alternativas": {
            "a": "A capacidade cognitiva consciente humana é estritamente finita e insubstituível, sendo alvo de estímulos intermitentes projetados para sequestrá-la continuamente em benefício do mercado de anúncios.",
            "b": "O cérebro humano produz ouro biológico sempre que permanece olhando fixamente para telas luminosas.",
            "c": "Os satélites de telecomunicação precisam da energia do olhar das pessoas para orbitar em torno da Terra.",
            "d": "As leis trabalhistas internacionais exigem que todo trabalhador cumpra doze horas ininterruptas de jogos digitais.",
            "e": "Os órgãos governamentais de estatística cobram impostos diretos proporcionais aos batimentos cardíacos dos jovens."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a limitação biológica: o tempo diário de consciência e foco mental do ser humano é limitado, tornando o tempo de tela um recurso escasso de valor inestimável.\n- **Etapa 2:** Analisar os mecanismos de captura: interfaces de plataformas usam notificações aleatórias e rolagem infinita inspiradas em caça-níqueis para manter o cérebro em vigília contínua, extraindo lucros da atenção monetizada."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Na contemporaneidade, cientistas políticos distinguem a censura tradicional (baseada em tesouras estatais que proíbem publicações) da moderna 'censura por saturação de ruído' (censorship through noise). Esta última atua de modo perverso ao:",
        "alternativas": {
            "a": "Inundar o ecossistema de comunicação com um volume torrencial de mentiras, teorias e versões contraditórias, tornando inviável para o cidadão comum discernir os fatos reais.",
            "b": "Desligar todas as estações de rádio comunitárias por meio de cortes no fornecimento de energia elétrica.",
            "c": "Impedir os estudantes de comprarem cadernos escolares em papelarias locais.",
            "d": "Obrigar jornais impressos a circularem sem títulos na primeira página.",
            "e": "Exigir que todos os canais de televisão exibam apenas programações de música clássica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar as táticas de controle: em vez de esconder informações por decreto (censura clássica), a estratégia autoritária contemporânea fabrica excesso de ruído informativo.\n- **Etapa 2:** Reconhecer o efeito desmobilizador: afogado em um maremoto de dados discrepantes e narrativas falsas, o cidadão perde a capacidade de julgar e desiste de buscar a verdade, caindo na apatia política."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Quando um usuário digita em ferramentas de busca ou inteligência artificial geradora de imagens os termos 'juiz' ou 'médico bem-sucedido', os primeiros resultados com frequência exibem majoritariamente homens brancos de meia-idade. A análise sociotécnica desse resultado comprova que:",
        "alternativas": {
            "a": "Os sistemas algorítmicos não são espelhos neutros da realidade, mas modelos treinados em bancos de dados históricos que refletem e reproduzem preconceitos e assimetrias sociais estruturais.",
            "b": "As câmeras digitais modernas são incapazes de capturar imagens de pessoas jovens em ambientes profissionais.",
            "c": "Existe uma proibição explícita no código penal contra a exibição de fotos de mulheres em tribunais de justiça.",
            "d": "A inteligência artificial possui vontade consciente própria e deliberadamente rejeita a diversidade.",
            "e": "Os programadores de computadores são obrigados por sindicatos a desenhar apenas pessoas com cabelos grisalhos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o aprendizado de máquina: sistemas de IA aprendem padrões a partir de corpora textuais e visuais extraídos da internet ao longo de décadas.\n- **Etapa 2:** Identificar o viés algorítmico: ao processar dados históricos marcados por exclusão social e machismo estrutural, o algoritmo assume tais distorções como padrão 'normal', perpetuando preconceitos de gênero e raça."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP13",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "No debate legislativo contemporâneo sobre a responsabilidade das redes sociais, a fixação de um 'dever de cuidado' imposto às plataformas busca equilibrar:",
        "alternativas": {
            "a": "A garantia irrestrita da liberdade de expressão dos usuários e a obrigação das empresas de prevenir ativamente danos graves previsíveis, como ataques a escolas e golpes organizados.",
            "b": "O fornecimento de refeições gratuitas em escolas públicas e os horários de pouso em pistas de aeroportos.",
            "c": "A quantidade de antenas parabólicas instaladas em fazendas de gado e o cultivo de trigo no sul do país.",
            "d": "A padronização das tomadas residenciais de dois e três pinos em todo o território nacional.",
            "e": "O número de partidas de xadrez disputadas em clubes de lazer aos domingos pela manhã."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o dever de cuidado: consiste na obrigação legal de as empresas analisarem os riscos sistêmicos de seus próprios algoritmos e adotarem medidas preventivas e de contenção de danos contra crimes graves.\n- **Etapa 2:** Analisar a proteção dos direitos fundamentais: essa exigência não confunde liberdade legítima com imunidade absoluta para lucrar com a circulação de ilícitos e violências nas redes."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A desconstrução crítica do 'mito da neutralidade da tecnologia' constitui um dos pilares dos estudos de mídia no Ensino Médio. Esse mito é refutado com base no argumento sociotécnico de que:",
        "alternativas": {
            "a": "Nenhuma tecnologia é isenta de valores, pois toda arquitetura de software incorpora as escolhas, os interesses econômicos e a visão de mundo dos atores que a projetam e financiam.",
            "b": "Os cabos elétricos transmitem ideologias políticas por meio de descargas de corrente alternada.",
            "c": "Os equipamentos eletrônicos funcionam de maneira idêntica a seres vivos biológicos dotados de alma.",
            "d": "As leis da gravidade e da termodinâmica foram criadas com o propósito de favorecer nações industrializadas.",
            "e": "Todo desenvolvedor de jogos é obrigado por juramento solene a incluir mensagens subliminares em códigos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a concepção ingênua de tecnologia: a visão instrumental supõe que a ferramenta é pura e neutra, dependendo apenas do 'bom ou mau uso' que o usuário faz dela.\n- **Etapa 2:** Aplicar a crítica sociotécnica: na realidade, o design do sistema já induz certos comportamentos (a rolagem infinita induz compulsão; a priorização por cliques privilegia a polarização), embutindo decisões éticas e mercadológicas prévias."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Ao auditar um Relatório de Transparência publicado periodicamente por uma grande rede social, um grupo de estudantes comparou os números de postagens removidas por discurso de ódio nos idiomas inglês e português. Notaram que a remoção no Brasil era proporcionalmente cinco vezes menor. Essa disparidade indica:",
        "alternativas": {
            "a": "Uma assimetria de investimentos de segurança, com alocação desproporcional de revisores e treinamento de modelos no centro geopolítico das empresas em detrimento de países do Sul Global.",
            "b": "Que a língua portuguesa não possui termos agressivos capazes de ofender a honra de terceiros.",
            "c": "Que todos os internautas brasileiros têm conduta impecável e jamais desrespeitam termos de uso.",
            "d": "Que as leis brasileiras proíbem qualquer tipo de moderação de publicações na internet.",
            "e": "Que os teclados fabricados no Brasil impedem a digitação de comentários hostis em fóruns digitais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a economia política das plataformas: as Big Techs concentram seus investimentos em moderação nos mercados de língua inglesa e nos países de suas sedes corporativas.\n- **Etapa 2:** Reconhecer a vulnerabilidade dos países emergentes: a escassez de moderadores humanos e de ferramentas adaptadas ao português do Brasil deixa os usuários locais mais desprotegidos contra abusos e desinformação."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Os 'Termos de Serviço' (Terms of Service) das plataformas digitais são comumente redigidos em linguagem jurídica densa, ocupando dezenas de páginas. Sob a ótica da análise discursiva crítica, essa formatação textual funciona na prática como:",
        "alternativas": {
            "a": "Uma barreira deliberada de linguagem que induz a aceitação cega dos termos pelo usuário, estabelecendo uma assimetria jurídica favorável à empresa em caso de litígio.",
            "b": "Uma homenagem solene à literatura clássica do período do quinhentismo luso-brasileiro.",
            "c": "Um método de ensinar jurisprudência constitucional avançada aos novos usuários cadastrados.",
            "d": "Uma exigência de tratados marítimos que regulamentam a navegação no oceano Atlântico.",
            "e": "Uma estratégia para economizar espaço de armazenamento nos servidores centrais de banco de dados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar o perfil sociolinguístico dos contratos de adesão digital: textos herméticos de mais de quarenta páginas não são lidos por mais de noventa e nove por cento dos usuários comuns.\n- **Etapa 2:** Analisar a finalidade discursiva: ao forçar o clique rápido em 'Li e concordo', a plataforma transfere formalmente toda a responsabilidade de consentimento para o usuário, resguardando-se juridicamente."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Na teoria do Capitalismo de Vigilância, a chamada 'modificação do comportamento' ultrapassa a mera exibição de produtos em tela e alcança o objetivo de:",
        "alternativas": {
            "a": "Intervir ativamente nos fluxos de ação do indivíduo por meio de estímulos sutis (nudges), ajustando suas decisões cotidianas para maximizar lucros previstos em contratos futuros.",
            "b": "Transformar os cidadãos em programadores experientes de computadores em linguagem binária pura.",
            "c": "Garantir que todos os estudantes do ensino médio passem a dormir exatamente oito horas por noite.",
            "d": "Distribuir refeições nutricionalmente balanceadas na casa de pessoas que usam redes de fotos.",
            "e": "Obrigar os pedestres a utilizarem faixas de segurança pintadas com tinta fosforescente."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a evolução do modelo: não se trata apenas de prever o que o usuário fará espontaneamente, mas de induzir deliberadamente certos caminhos de escolha.\n- **Etapa 2:** Reconhecer os efeitos de condicionamento: pequenos toques de interface, horários de notificação calculados e feeds desenhados conduzem o indivíduo a comprar ou opinar segundo interesses comerciais negociados."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A sociologia política inspirada em Jürgen Habermas sustenta que a democracia pressupõe uma 'esfera pública' comunicativa com base em acordos factuais compartilhados. A hiperpolarização estimulada pelas bolhas algorítmicas fragmenta essa esfera porque:",
        "alternativas": {
            "a": "Substitui os fatos comuns verificáveis por versões tribalizadas da realidade, impossibilitando que grupos antagônicos dialoguem a partir de uma mesma base racional mínima.",
            "b": "Obriga todos os jornais da imprensa livre a utilizarem o mesmo tamanho de fonte tipográfica em seus artigos.",
            "c": "Substitui o voto secreto em cédula por debates radiofônicos transmitidos em estações de frequência modulada.",
            "d": "Extingue os museus de arte contemporânea e as galerias de pintura a óleo de capitais estaduais.",
            "e": "Impede os jovens de participarem de competições esportivas intercolegiais de voleibol."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Recuperar o conceito de esfera pública: a deliberação racional entre cidadãos diferentes só é viável se todos concordam minimamente sobre os fatos ocorridos (o que aconteceu, quando e onde).\n- **Etapa 2:** Identificar a ruptura das bolhas: ao fechar cada indivíduo em um universo paralelo com suas próprias versões dos fatos, o debate se converte em confronto de certezas inegociáveis, inviabilizando o consenso democrático."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Um grupo de estudantes do Ensino Médio decidiu realizar um experimento prático de desintoxicação e descondicionamento algorítmico durante um mês: criaram novas contas sem conceder permissão de localização, desativaram recomendações automáticas e passaram a buscar propositalmente temas artísticos e científicos fora de seus históricos usuais. Os alunos relataram como resultado mais significativo:",
        "alternativas": {
            "a": "A ampliação do repertório cultural e a retomada da autonomia decisória sobre o que consumir, quebrando a passividade da recepção algorítmica padronizada.",
            "b": "O encerramento imediato do funcionamento da rede elétrica em todo o bairro onde residem.",
            "c": "A perda permanente da capacidade de leitura e interpretação de textos da língua materna.",
            "d": "A cobrança de multas pecuniárias pelas operadoras de telefonia móvel internacional.",
            "e": "O cancelamento do certificado de conclusão do ensino fundamental dos estudantes participantes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o experimento empírico: ao recusar os trilhos prévios do algoritmo e buscar ativamente novos temas, o usuário reconfigura os sinais que alimentam o modelo preditivo.\n- **Etapa 2:** Avaliar a emancipação leitora: o experimento evidencia que a postura crítica ativa resgata o protagonismo humano na relação com a tecnologia, abrindo horizontes informativos plurais."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "No debate antitruste sobre a regulação dos monopólios digitais, a exigência de 'interoperabilidade' entre plataformas (permitir que usuários de uma rede conversem diretamente com usuários de outra rede concorrente) tem como finalidade primordial:",
        "alternativas": {
            "a": "Quebrar o 'efeito de rede' aprisionador (lock-in) das Big Techs, reduzindo a dependência forçada dos usuários e estimulando a concorrência e a inovação tecnológica.",
            "b": "Impedir que novos aplicativos de telefone celular sejam desenvolvidos por pequenas empresas nacionais.",
            "c": "Obrigar todas as redes sociais a utilizarem o mesmo logotipo comercial em azul e branco.",
            "d": "Substituir a escrita digital por gravações sonoras enviadas em fitas magnéticas antigas.",
            "e": "Cobrar tarifas alfandegárias sobre cada caractere de mensagem enviado por cabo de fibra óptica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o efeito aprisionador: hoje, o usuário permanece em uma rede não porque ela é ética, mas porque 'todos os seus amigos estão lá' (custo de mudança altíssimo).\n- **Etapa 2:** Analisar a interoperabilidade: assim como o e-mail permite trocar mensagens entre provedores diferentes, a interoperabilidade em redes sociais desconcentra o poder das gigantes e devolve o controle aos cidadãos."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP13",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "O conceito de 'produssumidor' (prosumer) sintetiza a condição do internauta contemporâneo, que consome e produz simultaneamente textos e conteúdos na web. Essa dupla condição acarreta uma responsabilidade ética evidente no ato cotidiano de:",
        "alternativas": {
            "a": "Avaliar o impacto público de cada compartilhamento, curtida ou comentário, sabendo que essas interações alimentam algoritmos e expandem o alcance de discursos no ambiente comum.",
            "b": "Comprar aparelhos de gravação de vídeo profissional com microfones estéreo de alta sensibilidade.",
            "c": "Proibir expressamente que amigos postem fotos de animais de estimação em passeios aos domingos.",
            "d": "Encaminhar cartas manuscritas em papel vegetal para todos os funcionários das prefeituras municipais.",
            "e": "Digitar relatórios financeiros de empresas multinacionais em computadores sem conexão com a rede."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o papel de agente do usuário: no ecossistema digital, ninguém é mero espectador passivo; cada interação serve de combustível estatístico para a distribuição algorítmica.\n- **Etapa 2:** Afirmar a ética comunicativa: o compartilhamento irresponsável de boatos e ataques multiplica o dano social, exigindo do produssumidor postura ética e responsabilidade reflexiva."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Defensores dos direitos digitais reivindicam que governos e universidades realizem 'auditorias algorítmicas independentes' nas grandes plataformas de internet. Essa medida é necessária para:",
        "alternativas": {
            "a": "Verificar se os sistemas automatizados de recomendação e moderação desrespeitam direitos fundamentais, promovem discriminações veladas ou manipulam deliberadamente o debate público.",
            "b": "Destruir a infraestrutura física de servidores de fibra óptica instalados em solo nacional.",
            "c": "Copiar os códigos-fonte para vendê-los no comércio popular de eletrônicos piratas.",
            "d": "Impedir os cidadãos comuns de utilizarem serviços de mensagens instantâneas gratuitas.",
            "e": "Exigir que todos os estudantes decorem tabelas de derivadas e integrais matemáticas no ensino médio."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a necessidade de escrutínio público: sistemas com impacto bilionário na vida cidadã não podem operar sob sigilo absoluto sem supervisão da sociedade.\n- **Etapa 2:** Analisar o papel da auditoria externa: especialistas independentes e pesquisadores universitários avaliam o código e os dados para constatar desvios e garantir que os sistemas respeitem a legislação e a ética."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A prática de desinformação conhecida como 'astroturfing' (termo derivado de grama sintética artificial) consiste em:",
        "alternativas": {
            "a": "Criar campanhas coordenadas usando perfis falsos e robôs para simular um movimento popular espontâneo de apoio ou protesto, enganando algoritmos e cidadãos.",
            "b": "Plantar grama artificial em campos de futebol society para reduzir custos de manutenção esportiva.",
            "c": "Pintar paredes de escolas públicas com tintas ecológicas solúveis em água de chuva.",
            "d": "Substituir canudos plásticos por versões biodegradáveis fabricadas a partir de amido de milho.",
            "e": "Organizar feiras comunitárias de produtos orgânicos cultivados por agricultores familiares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a metáfora da 'grama sintética': opõe-se ao movimento genuíno de raiz popular (grassroots), tratando-se de uma encenação deliberada patrocinada por interesses ocultos.\n- **Etapa 2:** Identificar a mecânica discursiva: o astroturfing faz parecer que multidões espontâneas apoiam uma tese, manipulando métricas de popularidade das redes para induzir o usuário real a aderir ao coro forjado."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "Na condução de uma pesquisa científica escolar no Ensino Médio, a curadoria crítica orienta os estudantes a priorizarem bases acadêmicas indexadas (como SciELO, Portal de Periódicos CAPES e Google Acadêmico) em detrimento do motor de busca comercial comum. O critério metodológico que sustenta essa escolha é:",
        "alternativas": {
            "a": "A avaliação por pares (peer review) e o rigor metodológico das pesquisas indexadas, que filtram especulações amadoras e interesses publicitários diretos.",
            "b": "O fato de os artigos acadêmicos utilizarem sempre ilustrações em quadrinhos de humor infantil.",
            "c": "A proibição judicial expressa de pesquisar ciências da natureza em navegadores comerciais.",
            "d": "O design visual das páginas acadêmicas ser preenchido com anúncios em vídeo de refrigerantes.",
            "e": "A exigência de que todo texto acadêmico seja escrito à mão e digitalizado por scanner de mesa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o processo editorial científico: publicações em periódicos indexados passam pelo escrutínio anônimo de outros cientistas da mesma área (revisão por pares), assegurando método e consistência empírica.\n- **Etapa 2:** Contrastar com motores comerciais: o Google genérico elenca links por critérios mercadológicos de SEO, autoridade comercial e patrocínio, não garantindo a validade científica das afirmações."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "algoritmos-bolhas-epistemicas-curadoria-digital",
        "enunciado": "A formação cidadã preconizada pela BNCC no Ensino Médio concebe a 'cidadania digital plena' como a articulação integrada de três dimensões complementares. Essa tríade emancipatória é composta por:",
        "alternativas": {
            "a": "Letramento informacional crítico para decodificar mensagens, ética no compartilhamento e convivência na rede, e compreensão dos interesses econômicos e das engrenagens técnicas dos sistemas algorítmicos.",
            "b": "Velocidade rápida de digitação em teclado, assinatura de canais de streaming de entretenimento e posse do aparelho celular mais caro do mercado.",
            "c": "Memorização de manuais de instalação de roteadores de internet, proibição de debates em sala de aula e recusa absoluta ao uso de computadores.",
            "d": "Abertura de contas em todas as redes sociais existentes, busca de patrocínios comerciais e publicação diária de cinquenta fotos de viagens de férias.",
            "e": "Participação em jogos eletrônicos competitivos, exclusão de amigos com opiniões contrárias e consumo ininterrupto de vídeos de curta duração."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Articular as três dimensões: a cidadania digital não se resume a saber operar botões de celulares (dimensão puramente operacional); requer competência de leitura analítica, ética comunitária e consciência sociotécnica.\n- **Etapa 2:** Concluir pela autonomia cidadã: quem compreende como a informação é produzida, por que os algoritmos entregam certos conteúdos e como seus próprios dados são explorados torna-se sujeito ativo, livre e emancipado na sociedade conectada."
    }
]


def rebalancear_gabarito(questoes):
    """
    Rebalanceia deterministicamente o gabarito para exatamente:
    12 A, 12 B, 12 C, 12 D, 12 E (4 de cada por bloco de 20).
    """
    PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
    GABARITO_ALVO = PADRAO_20 * 3
    
    assert len(GABARITO_ALVO) == 60
    
    from collections import Counter
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 33: {dict(contagem)}")
    
    questoes_balanceadas = []
    
    for i, q in enumerate(questoes):
        nova_q = dict(q)
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"]
        
        if alvo != orig:
            novas_alt = dict(q["alternativas"])
            texto_correto = q["alternativas"][orig]
            texto_alvo = q["alternativas"][alvo]
            
            novas_alt[alvo] = texto_correto
            novas_alt[orig] = texto_alvo
            
            nova_q["alternativas"] = novas_alt
            nova_q["gabarito"] = alvo
        else:
            nova_q["alternativas"] = dict(q["alternativas"])
            nova_q["gabarito"] = orig
            
        questoes_balanceadas.append(nova_q)
        
    return questoes_balanceadas


def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "Plataformas Digitais, Mecanismos Algorítmicos, Bolhas Sociais e Curadoria Crítica da Informação"')
    md.append('ebook_fonte: "em-lp-c33-obj1-algoritmos-bolhas-epistemicas-curadoria-digital.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP03, EM13LP05, EM13LP12, EM13LP13"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: Plataformas Digitais, Mecanismos Algorítmicos, Bolhas Sociais e Curadoria Crítica da Informação")
    md.append("")
    
    for i, q in enumerate(questoes, 1):
        if i == 1:
            md.append("## Nível Básico (Questões 1-20)")
            md.append("")
        elif i == 21:
            md.append("## Nível Intermediário (Questões 21-40)")
            md.append("")
        elif i == 41:
            md.append("## Nível Difícil (Questões 41-60)")
            md.append("")
            
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"### Questão {i}")
        md.append("")
        md.append(q["enunciado"])
        md.append("")
        for opt in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt}) {q['alternativas'][opt]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            md.append(f"**Resolução Detalhada:**")
            md.append(q["resolucao"])
        else:
            md.append(f"**Resolução:** {q['resolucao']}")
        md.append("")
        
    md.append("## Referências")
    md.append("")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- O’NEIL, Cathy. *Algoritmos de Destruição em Massa: Como o Big Data Aumenta a Desigualdade e Ameaça a Democracia*. Tradução de Rafael Abraham. Santo André: Editora Rua do Sabão, 2020.")
    md.append("- PARISER, Eli. *O Filtro Invisível: O Que a Internet Está Escondendo de Você*. Tradução de Diego Alfaro. Rio de Janeiro: Zahar, 2012.")
    md.append("- SANTAELLA, Lúcia. *Culturas e Artes do Pós-Humano: Da Cultura das Mídias à Cibercultura*. 4. ed. São Paulo: Paulus, 2010.")
    md.append("- ZUBOFF, Shoshana. *A Era do Capitalismo de Vigilância: A Luta por um Futuro Humano na Nova Fronteira do Poder*. Tradução de George Schlesinger. Rio de Janeiro: Intrínseca, 2021.")
    md.append("")
    
    return "\n".join(md)


def validar_e_gerar():
    questoes = rebalancear_gabarito(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # Validação rigorosa de Blacklist no corpo das questões (antes das Referências)
    corpo_questoes = conteudo_md.split("## Referências")[0]
    
    blacklist = [
        r'\bdicotomi\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bhegem[oó]nic\w*\b',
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
        ocorrencias = re.findall(padrao, corpo_questoes, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada no corpo das questões: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c33.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-33-plataformas-digitais-algoritmos-curadoria/ebooks/em-lp-c33-obj1-algoritmos-bolhas-epistemicas-curadoria-digital-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 33 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

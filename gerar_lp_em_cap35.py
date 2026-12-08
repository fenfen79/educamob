# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 35: Culturas Juvenis e Produções Multimodais: Vlogs, Podcasts, Booktubers, Fanfics e Narrativas Transmídia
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
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O gênero digital denominado 'Vlog' (abreviação de videoblog) caracteriza-se discursiva e estruturalmente por:",
        "alternativas": {
            "a": "Registros audiovisuais em primeira pessoa nos quais o criador compartilha reflexões, opiniões, viagens e acontecimentos de seu cotidiano com linguagem direta e intimista.",
            "b": "Transmissões de rádio em ondas curtas que divulgam exclusivamente boletins marítimos de navegação pesqueira.",
            "c": "Textos teatrais clássicos encenados sem plateia e sem gravação de imagens em palcos italianos.",
            "d": "Enciclopédias impressas em papel bíblia com verbetes organizados em estrita ordem alfabética.",
            "e": "Manuais técnicos de instruções de conserto de motores a diesel de tratores agrícolas."
        },
        "gabarito": "a",
        "resolucao": "O vlog é um gênero discursivo audiovisual centrado no relato pessoal em primeira pessoa, combinando oralidade informal, interlocução direta com a câmera e exposição de vivências diárias."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Na linguagem de edição de vídeos para vlogs e produções do YouTube, o recurso denominado 'jump cut' consiste em:",
        "alternativas": {
            "a": "Cortes secos e rápidos na fala que eliminam pausas de respiração e hesitações, imprimindo um ritmo ágil e acelerado à mensagem.",
            "b": "Saltos acrobáticos executados por dublês profissionais em cenas de perseguição policial no cinema.",
            "c": "Transições lentas e graduais que deixam a tela em escuridão total por mais de dois minutos seguidos.",
            "d": "Pintura manual de quadros de animação em películas de acetato transparente do início do século vinte.",
            "e": "Interrupções forçadas do sinal de transmissão de vídeo provocadas por tempestades solares na atmosfera."
        },
        "gabarito": "a",
        "resolucao": "O jump cut remove pausas e momentos de silêncio na enunciação, dinamizando a narrativa e mantendo a atenção do internauta na cadência enérgica típica das redes sociais."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O 'Podcast' firmou-se como um dos gêneros em áudio mais populares da cultura digital contemporânea porque:",
        "alternativas": {
            "a": "Disponibiliza conteúdos sonoros sob demanda via internet, permitindo que os ouvintes escutem programas de seu interesse no momento e local em que preferirem.",
            "b": "Obriga todas as emissoras de rádio comunitárias a transmitirem a mesma programação oficial ao meio-dia.",
            "c": "Depende de aparelhos receptores de rádio de galena que não utilizam baterias nem tomadas elétricas.",
            "d": "Exige que os ouvintes comprovem presença física em salas de aula para liberar o acesso sonoro.",
            "e": "Reproduz apenas canções folclóricas medievais executadas com instrumentos de corda antigos."
        },
        "gabarito": "a",
        "resolucao": "A distribuição sob demanda e a mobilidade de escuta conferem ao podcast grande flexibilidade, adequando-se à rotina dos jovens em deslocamentos ou tarefas cotidianas."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Apesar do tom descontraído e próximo de muitos podcasts, a produção de um episódio de qualidade pressupõe uma etapa indispensável de:",
        "alternativas": {
            "a": "Roteirização prévia, com pesquisa temática, definição de pauta, ordem de tópicos e planejamento das vinhetas sonoras.",
            "b": "Improvisação total sem qualquer leitura ou conhecimento prévio sobre o tema em debate.",
            "c": "Contratação de uma orquestra sinfônica completa para tocar ao vivo no fundo de todas as falas.",
            "d": "Envio do texto integral para aprovação prévia em cartório de títulos e documentos da comarca.",
            "e": "Proibição da participação de pessoas convidadas que não possuam diplomas acadêmicos de doutorado."
        },
        "gabarito": "a",
        "resolucao": "A oralidade no podcast é planejada e roteirizada: a sensação de naturalidade e fluidez decorre de organização estruturada de tópicos e planejamento sonoro anterior à gravação."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O fenômeno dos 'Booktubers' e dos criadores do 'BookTok' no ecossistema digital destaca-se na formação de novos públicos leitores ao:",
        "alternativas": {
            "a": "Compartilhar resenhas afetivas, desafios de leitura e impressões sinceras sobre obras literárias, democratizando e incentivando o gosto pela leitura entre os jovens.",
            "b": "Exigir que todos os estudantes decorem dicionários inteiros de língua portuguesa para passar no ano letivo.",
            "c": "Proibir que editoras comerciais publiquem livros de ficção científica e literatura fantástica.",
            "d": "Queimar exemplares de livros clássicos em praças públicas de cidades históricas.",
            "e": "Substituir a leitura de textos integrais por testes eletrônicos de memorização de datas biográficas."
        },
        "gabarito": "a",
        "resolucao": "Ao aproximar a literatura do cotidiano juvenil por meio de linguagem calorosa e participativa, criadores literários em vídeo constroem comunidades vibrantes de leitura e incentivam o hábito leitor."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O termo 'Fanfiction' (abreviado habitualmente como 'Fanfic') designa no campo da produção literária digital:",
        "alternativas": {
            "a": "Narrativas ficcionais escritas por fãs a partir de universos, personagens, filmes, livros ou séries preexistentes, sem fins lucrativos diretos.",
            "b": "Balanços contábeis e fiscais publicados anualmente por empresas estatais de telefonia móvel.",
            "c": "Sentenças jurídicas emitidas por tribunais constitucionais em julgamentos de extradição internacional.",
            "d": "Tratados diplomáticos de não proliferação de armas químicas assinados por potências mundiais.",
            "e": "Artigos acadêmicos de física teórica que formulam equações matemáticas de buracos negros."
        },
        "gabarito": "a",
        "resolucao": "Fanfics são histórias criadas por admiradores de uma obra cultural, apropriando-se de personagens e cenários estabelecidos para explorar novos enredos, desfechos alternativos ou romances."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Nas comunidades de escritores e leitores de fanfics, estabelece-se uma distinção conceitual indispensável entre 'Canon' e 'Fanon'. O 'Canon' é definido como:",
        "alternativas": {
            "a": "O conjunto oficial de fatos, regras, enredos e perfis de personagens estipulado pelo criador original da obra no texto oficial de partida.",
            "b": "O conjunto de teorias e histórias inventadas exclusivamente pelos fãs em fóruns informais na internet.",
            "c": "Um tipo de impressora a laser utilizada para imprimir livretos de contos infantis.",
            "d": "A legislação penal que regulamenta a propriedade intelectual e as patentes industriais no país.",
            "e": "Uma máquina fotográfica antiga que utilizava rolos de filme de trinta e cinco milímetros."
        },
        "gabarito": "a",
        "resolucao": "O cânone (canon) compreende o corpo de fatos e diretrizes consagrado na obra original de referência, servindo de matéria-prima e ponto de partida para as criações derivadas dos fãs."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP14",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Historicamente vinculado a manifestações contraculturais de música punk, poesia e ficção científica, o 'Fanzine' (ou simplesmente 'Zine') é conceituado como:",
        "alternativas": {
            "a": "Uma publicação artesanal, independente e de pequena tiragem, produzida e distribuída sem amarras editoriais comerciais com base na ética do faça você mesmo (DIY).",
            "b": "Um jornal diário de grande circulação nacional financiado por grandes conglomerados bancários.",
            "c": "Um livro didático aprovado pelo Ministério da Educação e distribuído gratuitamente na rede pública.",
            "d": "Uma revista semanal de fofocas de celebridades comercializada em bancas de jornal de aeroportos.",
            "e": "Um documento oficial expedido por cartórios de registro civil atestando contratos de união estável."
        },
        "gabarito": "a",
        "resolucao": "O fanzine é o símbolo da publicação independente e artesanal, caracterizado pela liberdade temática, autonomia editorial e produção autoral desvinculada de padrões da grande indústria."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Na obra seminal 'Cultura da Convergência', o pesquisador Henry Jenkins define a convergência cultural como um processo no qual:",
        "alternativas": {
            "a": "Os fluxos de conteúdos circulam por múltiplas plataformas de mídia, as indústrias colaboram de maneiras inéditas e os públicos migram em busca de experiências comunicativas participativas.",
            "b": "Todas as televisões e computadores do mundo são substituídos por um único modelo padronizado de aparelho.",
            "c": "A língua portuguesa deixa de ter variantes regionais e passa a adotar uma única pronúncia obrigatória.",
            "d": "O papel impresso é totalmente proibido por leis ambientais de combate ao desmatamento das florestas.",
            "e": "Os cinemas deixam de existir porque as pessoas passam a ler exclusivamente mensagens de texto de celulares."
        },
        "gabarito": "a",
        "resolucao": "A convergência para Jenkins não é apenas tecnológica, mas cultural: representa a interconexão de mídias, a colaboração industrial e a nova postura ativa dos indivíduos consumindo e recriando histórias."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Um dos três pilares da cultura da convergência é a 'cultura participativa', que se opõe à noção tradicional de espectador passivo ao estabelecer que os consumidores:",
        "alternativas": {
            "a": "Interagem ativamente com as narrativas, produzindo respostas, críticas, fanfics, memes e novos conteúdos que dialogam diretamente com a cultura compartilhada.",
            "b": "Permanecem sentados em silêncio diante de aparelhos de televisão sem poder expressar qualquer opinião pessoal.",
            "c": "Compram ingressos de cinema exclusivamente para os filmes indicados pelos diretores de escolas públicas.",
            "d": "Assinam compromisso legal de não conversar com amigos sobre as histórias que leem em livros de ficção.",
            "e": "Devem assistir obrigatoriamente a todos os comerciais exibidos durante as transmissões esportivas."
        },
        "gabarito": "a",
        "resolucao": "A cultura participativa quebra o modelo unidirecional emissor-receptor: o público apropria-se das mensagens da cultura de massa, remixando-as e transformando-se em produtor de sentido."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O conceito de 'Inteligência Coletiva', concebido por Pierre Lévy e integrado aos estudos de mídia por Henry Jenkins, refere-se à:",
        "alternativas": {
            "a": "Capacidade de comunidades interconectadas em rede somarem conhecimentos e habilidades individuais para resolver enigmas e construir saberes coletivos que ninguém detém isoladamente.",
            "b": "Instalação de centrais de inteligência artificial em gabinetes ministeriais de defesa militar.",
            "c": "Média matemática simples das notas escolares obtidas por alunos de uma mesma turma em provas de matemática.",
            "d": "Criação de robôs industriais capazes de montar automóveis com rapidez nas linhas de montagem fabris.",
            "e": "Memória fotográfica desenvolvida por mestres de xadrez durante partidas simultâneas de exibição."
        },
        "gabarito": "a",
        "resolucao": "Na inteligência coletiva, o saber é compartilhado e distribuído: ao cooperarem em rede, os fãs e internautas articulam pistas dispersas para decifrar tramas e criar soluções complexas coletivamente."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "A distinção entre 'Narrativa Transmídia' e 'Estratégia Crossmídia' reside no fato de que, na Narrativa Transmídia:",
        "alternativas": {
            "a": "Cada plataforma de mídia oferece uma contribuição narrativa nova, original e autônoma, expandindo o universo ficcional sem mera repetição idêntica de conteúdos.",
            "b": "A mesma história de um filme é adaptada exatamente com os mesmos diálogos e cenas em formato de história em quadrinhos.",
            "c": "O conteúdo é transmitido exclusivamente por cabos submarinos ópticos de alta velocidade internacional.",
            "d": "Os roteiristas são proibidos de escrever diálogos falados para os personagens principais da trama.",
            "e": "O público é obrigado a comprar todos os produtos da franquia no mesmo dia de lançamento oficial."
        },
        "gabarito": "a",
        "resolucao": "Enquanto o crossmídia apenas reproduz o mesmo enredo em suportes diferentes, a narrativa transmídia desdobra a história em mídias distintas, onde cada canal aprofunda aspectos inéditos da trama."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "No jargão de fanfics, a sigla 'AU' (Alternative Universe, ou Universo Alternativo) categoriza histórias em que:",
        "alternativas": {
            "a": "Personagens de uma obra conhecida são retirados de seu contexto de origem e ambientados em cenários, épocas ou realidades totalmente diferentes (como bruxos estudando em uma faculdade comum).",
            "b": "Os autores escrevem todas as palavras do texto utilizando apenas vogais tônicas acentuadas.",
            "c": "O enredo segue rigorosamente todas as falas do livro original sem alterar sequer uma vírgula.",
            "d": "Os personagens sofrem transformações anatômicas e passam a respirar apenas debaixo d'água no fundo do mar.",
            "e": "A história é redigida em latim medieval com caligrafia gótica sobre pergaminho de couro animal."
        },
        "gabarito": "a",
        "resolucao": "O Universo Alternativo descoloca personagens consagrados para realidades paralelas, testando como personalidades conhecidas agiriam em contextos sociais e históricos completamente diversos."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Nas culturas de fãs digitais, a prática de 'shippar' (e o termo decorrente 'OTP' - One True Pairing) expressa:",
        "alternativas": {
            "a": "A torcida afetiva e o desejo entusiástico do público pela formação de um casal romântico entre duas personagens de uma narrativa fictícia.",
            "b": "A entrega rápida de encomendas postais transportadas por embarcações de carga em alto-mar.",
            "c": "O cancelamento de assinaturas de canais de streaming de música em virtude do aumento de tarifas.",
            "d": "A montagem de equipamentos eletrônicos com uso de chips semicondutores de silício puro.",
            "e": "A recusa em aceitar novos membros em grupos de bate-papo de jogos eletrônicos de estratégia militar."
        },
        "gabarito": "a",
        "resolucao": "'Shippar' é projetar relações afetivas entre personagens, gerando produções de fanfics, desenhos e vídeos de fãs focados no desenvolvimento desses relacionamentos amorosos."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP04",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Plataformas digitais contemporâneas como Wattpad, Spirit Fanfics e Archive of Our Own (AO3) transformaram a experiência de escrita e leitura de narrativas ao:",
        "alternativas": {
            "a": "Permitir a interação contínua entre leitores e escritores por meio de comentários parágrafo a parágrafo, curtidas e avaliações que acompanham a publicação seriada dos capítulos.",
            "b": "Cobrar tarifas em barras de ouro para cada página lida por usuários cadastrados nos portais.",
            "c": "Impedir os autores amadores de publicarem histórias antes de completarem sessenta anos de idade.",
            "d": "Substituir todos os textos escritos por narrações automáticas de robôs sem opção de texto visual.",
            "e": "Exigir aprovação prévia de comissões de censura governamental antes da liberação de cada conto."
        },
        "gabarito": "a",
        "resolucao": "Essas plataformas criam um ambiente comunitário e interativo de escrita colaborativa, onde o feedback imediato dos leitores incentiva e orienta a continuidade das narrativas."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O conceito pedagógico e linguístico de 'Multiletramentos' (proposto pelo Grupo de Nova Londres e pesquisado no Brasil por Roxane Rojo) abrange duas dimensões centrais da contemporaneidade:",
        "alternativas": {
            "a": "A multiplicidade cultural das populações leitoras e a multiplicidade semiótica dos textos que integram escrita, imagem, áudio e gestualidade.",
            "b": "O estudo obrigatório de línguas mortas da antiguidade clássica e a caligrafia com bico de pena metálico.",
            "c": "A proibição de recursos visuais em salas de aula para forçar a memorização pura de regras de ortografia.",
            "d": "A contabilidade de despesas financeiras domésticas e a redação exclusiva de memorandos comerciais burocráticos.",
            "e": "A leitura de clássicos do renascimento italiano sem qualquer debate sobre temas da realidade social atual."
        },
        "gabarito": "a",
        "resolucao": "Os multiletramentos enfatizam a diversidade das identidades culturais e a circulação de textos multimodais nas mídias digitais, exigindo competências leitoras plurais e críticas."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Diante das abreviações, neologismos e termos próprios empregados por jovens em aplicativos de mensagens ('internetês'), a linguística contemporânea ensina que essa variedade linguística deve ser compreendida como:",
        "alternativas": {
            "a": "Um registro informal funcional e criativo ajustado à agilidade do meio digital, não configurando destruição gramatical da língua, mas variação adequada a seu contexto de uso.",
            "b": "Uma prova definitiva de decadência cognitiva e incapacidade de raciocínio da juventude atual.",
            "c": "Uma infração contra as normas jurídicas do código civil sujeita a penas de detenção domiciliar.",
            "d": "Um conjunto aleatório de erros ortográficos involuntários provocados por falhas nos teclados de telefones.",
            "e": "Uma conspiração internacional planejada para eliminar a língua portuguesa do continente sul-americano."
        },
        "gabarito": "a",
        "resolucao": "A sociolinguística refuta o preconceito linguístico: a linguagem da internet é uma modalidade informal de escrita que atende às exigências de rapidez comunicativa, convivendo pacificamente com a norma culta formal."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Em produções de podcasts narrativos, a criação de uma 'paisagem sonora' (soundscape) com ruídos de chuva, passos no cascalho e trilhas incidentais atua pedagogicamente para:",
        "alternativas": {
            "a": "Construir uma atmosfera de imersão sensorial na mente do ouvinte, ancorando a narrativa dramática por meio da riqueza de estímulos auditivos.",
            "b": "Ocultar a voz do narrador para que o ouvinte não compreenda as palavras pronunciadas ao microfone.",
            "c": "Aumentar a temperatura física dos fones de ouvido durante a reprodução de arquivos comprimidos.",
            "d": "Cumprir obrigações fiscais e tributárias decorrentes de leis municipais de controle de poluição sonora.",
            "e": "Impedir que pessoas idosas escutem a programação por meio de frequências sonoras inaudíveis."
        },
        "gabarito": "a",
        "resolucao": "O sound design nos podcasts potencializa o poder de evocação visual da imaginação humana, transportando o ouvinte para o interior do cenário narrado por meio dos efeitos sonoros."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP16",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O conceito de 'Cultura do Remix', teorizado pelo jurista e ativista digital Lawrence Lessig, descreve a prática contemporânea na qual criadores:",
        "alternativas": {
            "a": "Combinam, recortam, colam e ressignificam fragmentos de materiais culturais preexistentes (como imagens, áudios e textos) para conceber novas expressões artísticas e críticas.",
            "b": "Compram direitos autorais exclusivos de sinfonias clássicas para proibir que sejam tocadas em teatros públicos.",
            "c": "Apagam arquivos digitais antigos da internet para liberar espaço nos discos rígidos de computadores pessoais.",
            "d": "Exigem que todas as músicas gravadas em estúdio utilizem exclusivamente violões de madeira de jacarandá.",
            "e": "Proíbem que estudantes do ensino médio compartilhem desenhos e charges em feiras escolares."
        },
        "gabarito": "a",
        "resolucao": "A cultura do remix baseia-se na criatividade dialógica: nenhuma criação parte do zero; criadores recortam, misturam e reinterpretam obras da cultura compartilhada para gerar novos sentidos."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP14",
        "dificuldade": "basico",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "A valorização das produções autorais dos estudantes no Ensino Médio (elaboração de podcasts, zines, vlogs e fanfics) alinha-se ao princípio da BNCC que promove:",
        "alternativas": {
            "a": "O protagonismo juvenil, incentivando os jovens a atuarem como sujeitos críticos, criadores de cultura e produtores conscientes de discursos em sua comunidade.",
            "b": "A obediência mecânica a ordens pedagógicas sem qualquer espaço para manifestação de ideias pessoais.",
            "c": "A substituição total de todas as disciplinas científicas por momentos livres de entretenimento digital.",
            "d": "A obrigatoriedade de trabalhar comercialmente em agências de marketing desde o primeiro ano do ensino médio.",
            "e": "A exclusão de obras literárias consagradas do patrimônio cultural da humanidade."
        },
        "gabarito": "a",
        "resolucao": "Ao produzir seus próprios gêneros multimodais, o estudante exercita a autonomia comunicativa e a autoria cidadã, cumprindo as metas de protagonismo preconizadas pela BNCC."
    },
    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Aplicação Prática e Análise Contextual
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Considere o seguinte trecho de roteiro técnico de um podcast estudantil de divulgação científica:\n'[VINHETA DE ABERTURA - SOBE SOM POR 5s E VAI PARA BG (FUNDO)]\nLOCUTORA 1: Fala, galera ligada no Ciência Viva! Você já parou pra pensar por que o céu é azul?\n[EFEITO SONORO: SOM DE VENTO SUAVE]\nLOCUTOR 2: Pois é, parece simples, mas envolve um fenômeno chamado Espalhamento de Rayleigh... Calma, a gente explica sem complicação!'\nA análise desse fragmento evidencia que a linguagem do podcast:",
        "alternativas": {
            "a": "Articula rubricas técnicas sonoras com marcas de oralidade planejada e vocabulário acessível, aproximando o ouvinte sem abrir mão do rigor informativo.",
            "b": "Consiste em leitura fria e impessoal de artigos acadêmicos que desconsidera as necessidades de recepção do público.",
            "c": "Comete erros gramaticais inaceitáveis que inviabilizam a compreensão do conceito científico abordado.",
            "d": "Foi gerada por falha técnica de microfonia em estúdio de rádio analógico dos anos cinquenta.",
            "e": "Ignora o uso de efeitos sonoros por julgá-los desnecessários na comunicação sonora contemporânea."
        },
        "gabarito": "a",
        "resolucao": "O roteiro combina instruções de sound design (vinheta, BG, efeitos) com diálogo coloquial intencional, criando um tom acolhedor e didático característico do podcast formativo."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Ao comparar a resenha acadêmica tradicional de um romance clássico com um vídeo de Booktuber no YouTube sobre o mesmo livro, observa-se que o Booktuber diferencia-se fundamentalmente por:",
        "alternativas": {
            "a": "Mobilizar recursos multimodais (expressões faciais, mostra física do exemplar, cortes dinâmicos) e partilhar respostas emotivas pessoais para dialogar com a audiência.",
            "b": "Omitir totalmente a opinião sobre a história para garantir a neutralidade matemática do vídeo.",
            "c": "Exigir que todos os inscritos no canal comprem exemplares em encadernação de luxo importada.",
            "d": "Ler pausadamente todos os capítulos do romance sem emitir qualquer comentário interpretativo.",
            "e": "Utilizar exclusivamente tabelas numéricas de contabilidade em vez de palavras verbais faladas."
        },
        "gabarito": "a",
        "resolucao": "O Booktuber humaniza o ato da crítica literária: em vez do distanciamento teórico da resenha acadêmica, aposta no entusiasmo pessoal, na expressividade visual e na conexão afetiva com o leitor comum."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Uma franquia de ficção científica lança um filme nos cinemas narrando uma batalha intergaláctica. Concomitantemente, disponibiliza um jogo digital em que o jogador assume o papel do general rival, lança um podcast dramatizado com os diários dos soldados e publica um livro revelando a origem ancestral dos planetas envolvidos. Esse projeto constitui um exemplo paradigmático de:",
        "alternativas": {
            "a": "Narrativa Transmídia bem-sucedida, na qual cada suporte midiático cumpre um papel único e autônomo, enriquecendo a experiência global do universo ficcional.",
            "b": "Estratégia de cópia repetitiva em que todos os meios contam exatamente as mesmas cenas com os mesmos diálogos.",
            "c": "Violação dos direitos autorais dos roteiristas cinematográficos pelo estúdio produtor do filme.",
            "d": "Tentativa fracassada de comercializar ingressos para sessões de cinema em dias úteis.",
            "e": "Campanha eleitoral partidária disfarçada de entretenimento para o público adolescente."
        },
        "gabarito": "a",
        "resolucao": "O desdobramento da trama em mídias distintas, com cada uma trazendo uma peça inédita do quebra-cabeça narrativo, é a definição exata de narrativa transmídia teorizada por Henry Jenkins."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Em uma comunidade de escrita no Wattpad, um jovem publica uma história classificada como 'Fix-It Fic', cujo objetivo expresso é reescrever o capítulo final de uma famosa saga literária na qual uma personagem querida morre injustamente. Essa prática de fã demonstra:",
        "alternativas": {
            "a": "O empoderamento do leitor emancipado, que não aceita passivamente as decisões do cânone oficial e intervém na narrativa para fazer justiça poética aos seus anseios.",
            "b": "A incapacidade de compreender as regras elementares de coesão e coerência sintática da língua portuguesa.",
            "c": "Um crime de plágio comercial punível com apreensão de bens materiais e banimento de redes sociais.",
            "d": "A obrigatoriedade de seguir à risca todas as diretrizes dos manuais de teoria literária clássica.",
            "e": "O desinteresse completo dos jovens pela leitura e pela escrita na sociedade conectada."
        },
        "gabarito": "a",
        "resolucao": "A 'fix-it fic' (fanfic de conserto) é a prova da postura ativa do leitor contemporâneo, que ressignifica a obra de partida e assume a condição de autor simbólico para dar o desfecho desejado à trama."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP14",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Apesar da supremacia dos suportes digitais, o movimento contemporâneo dos 'fanzines impressos artesanais' e feiras de publicações independentes mantém-se vibrante nas grandes cidades. Esse vigor cultural explica-se pelo fato de os zines:",
        "alternativas": {
            "a": "Preservarem a estética tátil, a liberdade criativa radical do 'faça você mesmo' e a resistência contra a homogeneização algorítmica do mercado editorial corporativo.",
            "b": "Serem as únicas publicações autorizadas pelas secretarias de cultura a circularem em feiras públicas.",
            "c": "Utilizarem papéis encadernados com fios de seda importados que custam valores astronômicos.",
            "d": "Proibirem a publicação de poesias, charges e contos que tratem de problemas cotidianos da sociedade.",
            "e": "Substituírem o uso de computadores por prensas tipográficas de ferro fundido do século quinze."
        },
        "gabarito": "a",
        "resolucao": "O fanzine analógico resiste como espaço de experimentação artística pura e circulação afetiva corpo a corpo, oferecendo refúgio contra a pasteurização das grandes plataformas comerciais."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Ao produzir um vídeo de rotina escolar para o YouTube, um estudante utiliza planos médios, iluminação com anel de luz (ring light), olhar constante para a lente da câmera e cortes a cada frase dita. Esses recursos técnicos articulados produzem no espectador o efeito de sentido de:",
        "alternativas": {
            "a": "Proximidade conversacional, dinamismo audiovisual e cumplicidade emocional, como se o criador estivesse conversando face a face com um amigo.",
            "b": "Distanciamento frio e burocrático semelhante ao de uma conferência diplomática entre chefes de Estado.",
            "c": "Medo e apreensão provocados por técnicas cinematográficas típicas de filmes de suspense gótico.",
            "d": "Confusão mental causada pela incapacidade técnica do estudante de operar equipamentos básicos.",
            "e": "Monotonia extrema gerada pela total ausência de dinamismo nas imagens apresentadas."
        },
        "gabarito": "a",
        "resolucao": "O enquadramento intimista, o contato visual direto com a lente e a montagem rápida simulam um bate-papo espontâneo e caloroso, base do sucesso da comunicação entre criadores juvenis e seu público."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Antes da estreia da nova temporada de uma série de ficção, milhares de fãs reuniram-se em fóruns na internet para analisar frames de segundos do trailer, decifrar códigos em idiomas inventados e cruzar datas históricas, descobrindo o mistério central da trama. Esse fenômeno exemplifica:",
        "alternativas": {
            "a": "A potência da 'Inteligência Coletiva' em ação, na qual a colaboração voluntária e distribuída de múltiplos indivíduos desvenda enigmas que superam a capacidade de análise isolada.",
            "b": "Uma violação de sigilo bancário executada por criminosos cibernéticos profissionais.",
            "c": "A falta de criatividade dos roteiristas da série que não souberam esconder o enredo do público.",
            "d": "Um ataque coordenado de vírus eletrônicos aos servidores da empresa provedora de streaming.",
            "e": "Um procedimento policial de investigação pericial conduzido por legistas criminais do Estado."
        },
        "gabarito": "a",
        "resolucao": "O trabalho colaborativo de fãs em rede demonstra o poder da inteligência coletiva: ao unirem conhecimentos especializados de diferentes áreas, os membros resolvem quebra-cabeças complexos com agilidade espantosa."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Uma turma de Ensino Médio foi desafiada a escrever uma fanfic ambientada no século vinte e um a partir dos personagens de 'Dom Casmurro', de Machado de Assis. Um dos grupos concebeu Capitu como uma influenciadora digital de moda e Bentinho como um jovem ciumento que monitora as curtidas da namorada. Do ponto de vista pedagógico e literário, essa atividade promove:",
        "alternativas": {
            "a": "A apropriação crítica e criativa do cânone literário nacional, permitindo aos alunos reinterpretar temas universais (ciúme, suspeita, aparências) à luz de suas vivências cotidianas.",
            "b": "Um desrespeito irreparável à memória do maior escritor brasileiro, devendo ser punido com anulação da nota.",
            "c": "A destruição definitiva da literatura realista brasileira do século dezenove.",
            "d": "A comprovação de que os clássicos da literatura não têm qualquer valor para os leitores de hoje.",
            "e": "Um crime de plágio literário passível de processo judicial movido pela Academia Brasileira de Letras."
        },
        "gabarito": "a",
        "resolucao": "Recriar o clássico sob a forma de fanfic exige leitura atenta e compreensão psicológica das personagens originais, atualizando as tensões dramáticas machadianas para o contexto das redes sociais."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Em plataformas de leitura seriada como o Wattpad, a ferramenta que permite aos leitores inserirem comentários à margem de cada parágrafo do texto cria uma experiência estética de:",
        "alternativas": {
            "a": "Leitura social e coconstrução de sentido, onde as reações, risos, teorias e espantos dos leitores tornam-se parte inseparável da própria fruição da história.",
            "b": "Poluição visual indesejável que impede os internautas de enxergarem as letras do alfabeto.",
            "c": "Atraso no processamento dos gráficos das placas de vídeo de computadores de mesa.",
            "d": "Censura prévia automática exercida por robôs de moderação de termos jurídicos.",
            "e": "Substituição da história ficcional por propaganda de produtos farmacêuticos em promoção."
        },
        "gabarito": "a",
        "resolucao": "A leitura anotada coletiva transforma o ato solitário de ler em uma conversa comunitária ao vivo, na qual os comentários dos pares enriquecem a experiência estética da obra."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Os 'memes' de internet consagraram-se como um microgênero discursivo multimodal essencial das culturas juvenis. A eficácia comunicativa e o humor de um meme dependem essencialmente de:",
        "alternativas": {
            "a": "Reconhecimento intertextual de uma imagem canônica compartilhada pela cultura da rede em contraste criativo com uma legenda verbal que ressignifica a cena para uma situação cotidiana.",
            "b": "Uso de vocabulário arcaico em desuso extraído de tratados de navegação do século dezesseis.",
            "c": "Desenho feito exclusivamente com tintas a óleo sobre telas de linho em ateliês profissionais.",
            "d": "Publicação em diários oficiais do governo federal mediante pagamento de taxas cartorárias.",
            "e": "Tradução de todas as palavras para o alfabeto cirílico sem erros ortográficos."
        },
        "gabarito": "a",
        "resolucao": "O meme opera por intertextualidade e remix: a força expressiva decorre do diálogo entre o modelo visual consagrado e a legenda circunstancial, gerando humor pelo choque de sentidos compartilhados."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O ensaio clássico 'A Morte do Autor', de Roland Barthes, sustenta que o nascimento do leitor deve se dar à custa da morte do autor, isto é, a autoridade tirânica da intenção original cede lugar à pluralidade de leituras. No universo das fanfics, essa concepção teórica materializa-se quando:",
        "alternativas": {
            "a": "Os fãs recriam destinos, desafiam a vontade do escritor original e assumem a soberania sobre o significado e os rumos das personagens.",
            "b": "Os escritores de livros impressos são impedidos por lei de publicarem novas histórias de ficção.",
            "c": "As editoras comerciais fecham suas sedes em decorrência de crises financeiras globais.",
            "d": "Os leitores são obrigados a telefonar para os autores antes de lerem o desfecho de cada livro.",
            "e": "A leitura de contos infantis é substituída por exercícios de cálculo de velocidade média no trânsito."
        },
        "gabarito": "a",
        "resolucao": "Nas fanfics, o leitor concretiza a tese de Barthes na prática: liberta-se da tutela do autor original, toma posse da narrativa e constrói suas próprias verdades poéticas no texto derivado."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O impacto mercadológico do 'BookTok' no mercado editorial contemporâneo provocou um fenômeno inédito: obras literárias lançadas há anos, e até autores independentes desconhecidos, subiram subitamente para os primeiros lugares das listas de mais vendidos. Esse fenômeno demonstra que:",
        "alternativas": {
            "a": "A recomendação afetiva e horizontalizada entre pares nas redes tem poder de mobilização e influência de consumo superior ao dos cadernos tradicionais de crítica literária da imprensa.",
            "b": "As editoras comerciais deixaram de fabricar livros em papel e passaram a vender apenas camisetas com frases curtas.",
            "c": "Os jovens brasileiros leem apenas livros cujas capas sejam impressas em tons monocromáticos de cinza.",
            "d": "O Ministério da Educação proibiu a circulação de romances clássicos em território nacional.",
            "e": "Os computadores de lojas virtuais de livros sofreram ataques cibernéticos que alteraram os preços dos produtos."
        },
        "gabarito": "a",
        "resolucao": "O poder do BookTok reside na identificação comunitária: vídeos curtos e apaixonados de jovens recomendando livros mobilizam emoções e criam fenômenos de vendas que desbancam os canais tradicionais da crítica institucional."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "É frequente a queixa nostálgica de que 'os jovens contemporâneos não leem nem escrevem mais'. À luz das pesquisas sobre multiletramentos e cultura digital, essa afirmação constitui um equívoco analítico porque:",
        "alternativas": {
            "a": "Os jovens leem e escrevem continuamente volumes monumentais de textos, embora em suportes multimodais, plataformas interativas e linguagens híbridas que a escola tradicional costuma ignorar.",
            "b": "Todos os adolescentes brasileiros passam dez horas diárias lendo romances encadernados do século dezenove.",
            "c": "As mensagens de texto de aplicativos são escritas exclusivamente em latim arcaico por imposição legal.",
            "d": "A juventude atual recusa o uso de celulares e dedica-se à escrita de cartas em papel manteiga.",
            "e": "A leitura de postagens em redes sociais exige aprovação em exames vestibulares nacionais."
        },
        "gabarito": "a",
        "resolucao": "A juventude conectada produz e consome mais texto do que qualquer geração anterior; a diferença reside na migração do suporte impresso linear para a escrita digital fragmentada, multimodal e participativa."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O debate jurídico entre estúdios proprietários de grandes franquias de cinema e a comunidade de autores de fanfics gira em torno do conceito de 'Uso Justo' (Fair Use). Para não configurar violação ilícita de direitos autorais, as fanfics devem cumprir o requisito de:",
        "alternativas": {
            "a": "Ter caráter não comercial (gratuidade total), finalidade transformativa e não causar prejuízo financeiro ao mercado da obra original de referência.",
            "b": "Cobrar ingressos em dinheiro vivo para cada página lida por usuários de outros estados.",
            "c": "Ser publicadas exclusivamente em cartórios civis de notas de capitais estrangeiras.",
            "d": "Omitir o nome de todos os personagens da história para que ninguém reconheça o enredo de partida.",
            "e": "Ser impressas em folhas de cartolina amarela e distribuídas nas portas de consulados internacionais."
        },
        "gabarito": "a",
        "resolucao": "A legitimidade cultural da fanfic apoia-se no fair use: sem finalidade de lucro, a obra derivada presta homenagem, expande o público da obra original e traz nova dimensão criativa sem canibalizar o produto oficial."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Ao planejar um vlog de divulgação cultural para apresentar uma exposição de arte de sua cidade, um estudante de Ensino Médio realizou um levantamento prévio de informações históricas, organizou um roteiro com cinco tópicos e gravou imagens de apoio das obras. Essa conduta comprova que:",
        "alternativas": {
            "a": "A qualidade discursiva do vlog decorre da articulação consciente entre planejamento reflexivo prévio e estilo expressivo espontâneo durante a gravação.",
            "b": "O vlog é um gênero burocrático e acadêmico que não admite qualquer manifestação de informalidade.",
            "c": "O estudante perdeu tempo desnecessário, visto que vídeos de internet exigem improviso total sem pesquisa.",
            "d": "As obras de arte de museus públicos não podem ser filmadas sob pena de processo judicial indenizatório.",
            "e": "A gravação de vídeos culturais deve ser executada exclusivamente por funcionários concursados de embaixadas."
        },
        "gabarito": "a",
        "resolucao": "O segredo do bom vlog é a aliança entre solidez informativa (pesquisa e roteiro) e frescor comunicativo diante da câmera, permitindo que a informalidade aparente seja sustentada por conteúdo consistente."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP14",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Na confecção de um fanzine poético independente, uma aluna combinou poemas autorais curtos, colagens de manchetes de jornais rasgadas, texturas de lixa e gravuras manuais. Sob a perspectiva da multimodalidade, esses materiais operam como:",
        "alternativas": {
            "a": "Recursos semióticos táteis e visuais que dialogam intimamente com o sentido verbal dos versos, ampliando a densidade expressiva e estética da obra.",
            "b": "Erros grosseiros de encadernação que devem ser descartados antes da comercialização do livreto.",
            "c": "Substitutos baratos de tintas gráficas industriais que estragam a visão dos leitores que folheiam o livreto.",
            "d": "Obrigações contratuais estipuladas por comissões estaduais de avaliação de patrimônio artístico.",
            "e": "Elementos decorativos inúteis que nada acrescentam à interpretação poética do texto escrito."
        },
        "gabarito": "a",
        "resolucao": "No fanzine, a materialidade física (rasgos, colagens, asperezas) é signo expressivo ativo: a poesia não está apenas nas palavras, mas na textura, na tipografia e no choque visual dos materiais colados."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O formato de 'mesacast' (podcast transmitido em estúdio com vídeo ao vivo e cortes curtos para redes sociais) transformou o mercado sonoro ao mesclar:",
        "alternativas": {
            "a": "A fluidez espontânea de uma conversa descontraída com recursos técnicos de transmissão televisiva multicanal e estratégia de fragmentação em cortes para consumo rápido.",
            "b": "A rigidez formal de interrogatórios judiciais com palestras acadêmicas de física quântica em auditórios vazios.",
            "c": "O silêncio absoluto dos participantes com a leitura de balanços comerciais de bancos estrangeiros.",
            "d": "A exibição exclusiva de gráficos financeiros sem qualquer diálogo sonoro entre os debatedores presentes.",
            "e": "A transmissão de aulas teóricas de pilotagem de aeronaves comerciais de longo alcance transatlântico."
        },
        "gabarito": "a",
        "resolucao": "O mesacast reúne o melhor de dois mundos: o clima de bate-papo informal e a lógica audiovisual moderna com cortes virais para TikTok e reels, ampliando exponencialmente a circulação dos debates."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Pesquisas sociológicas sobre comunidades de fanfics destacam a presença massiva de protagonistas pertencentes a grupos historicamente marginalizados na cultura de massa (personagens LGBTQIA+, pessoas com deficiência, minorias étnicas). Essa tendência revela que as fanfics atuam como:",
        "alternativas": {
            "a": "Um território democrático de representatividade e acolhimento identitário, permitindo que os jovens construam narrativas plurais que a grande grande indústria cultural tradicional e comercial muitas vezes negligencia.",
            "b": "Uma tentativa intencional de destruir todas as livrarias de literatura infantil instaladas no país.",
            "c": "Ação coordenada de governos estrangeiros com o objetivo de proibir o ensino de história do Brasil.",
            "d": "Uma imposição autoritária de normas gramaticais estritas que impedem a criatividade literária dos jovens.",
            "e": "Um conjunto de textos redigidos exclusivamente por computadores de inteligência artificial de grandes bancos."
        },
        "gabarito": "a",
        "resolucao": "A fanfiction oferece espaço fértil para a diversidade: ao preencherem as lacunas da grande mídia comercial, os jovens criadores projetam suas próprias identidades e dores no universo da ficção compartilhada."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP16",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Na cultura dos jogos eletrônicos contemporâneos, comunidades de jogadores desenvolvem os chamados 'mods' (modificações de jogos), criando novos mapas, missões, roupas e tramas inteiras que alteram o jogo original. Essa prática comprova que o jogador atual atua como:",
        "alternativas": {
            "a": "Um 'prosumidor' (produtor-consumidor), que não apenas consome a experiência lúdica vendida pela desenvolvedora, mas expande colaborativamente o próprio universo narrativo do jogo.",
            "b": "Um infrator da legislação ambiental de preservação de recursos hídricos e florestais nativos.",
            "c": "Um usuário passivo incapaz de interferir na dinâmica visual dos jogos eletrônicos modernos.",
            "d": "Um técnico de manutenção de redes elétricas residenciais credenciado por concessionárias estaduais.",
            "e": "Um auditor contábil responsável pela fiscalização de impostos municipais sobre serviços bancários."
        },
        "gabarito": "a",
        "resolucao": "A criação de mods é expressão máxima do prosumidor na cibercultura: o usuário apodera-se das ferramentas digitais para recriar o produto, estendendo a vida útil e a riqueza narrativa da obra lúdica."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP04",
        "dificuldade": "intermediario",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Fenômenos editoriais globais como as sagas 'Cinquenta Tons de Cinza' e 'After' nasceram originalmente como fanfics publicadas gratuitamente na internet. Para serem comercializadas em livros impressos por grandes editoras, seus autores precisaram realizar o procedimento de 'descanonização' (ou arquivamento do canon), que consiste em:",
        "alternativas": {
            "a": "Modificar os nomes das personagens originais, cenários específicos e traços identificadores da obra de partida para evitar processos judiciais de infração de direitos autorais.",
            "b": "Traduzir todas as frases da narrativa para o grego antigo antes de encaminhar os originais à gráfica.",
            "c": "Eliminar todas as passagens de diálogo falado e transformar a história em uma dissertação acadêmica formal.",
            "d": "Exigir que todos os compradores assinem declarações de renúncia de direitos civis em cartórios de notas.",
            "e": "Substituir o final feliz da história por um relatório financeiro de faturamento anual de empresas farmacêuticas."
        },
        "gabarito": "a",
        "resolucao": "Ao migrar do espaço amador sem fins lucrativos para a publicação comercial tradicional, a fanfic precisa desvincular-se das marcas registradas da obra de origem, transformando personagens derivados em criações autorais autônomas."
    },
    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Análise Crítica e Situações-Problema
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "A emergência das plataformas digitais de escrita colaborativa e das comunidades de fãs impõe uma revisão profunda na teoria tradicional da autoria literária. Essa transformação teórica caracteriza-se pela:",
        "alternativas": {
            "a": "Superação do mito do autor como gênio isolado e proprietário exclusivo do sentido, abrindo espaço para a concepção de autoria em rede, dialógica e co-construída com os leitores.",
            "b": "Obrigatoriedade de que todos os livros sejam assinados por pseudônimos em língua inglesa para garantir prestígio comercial.",
            "c": "Proibição da publicação de contos e poesias em formato impresso em qualquer território soberano.",
            "d": "Extinção da figura do leitor na sociedade da informação em decorrência da automação algorítmica total.",
            "e": "Exigência de que todo escritor comprove vínculo com universidades públicas de letras antes de publicar seus textos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o conceito moderno de autor: consolidado no século dezoito, concebia o escritor como indivíduo genial que imprime uma verdade única e fechada em sua obra.\n- **Etapa 2:** Reconhecer a dinâmica da cultura digital: nas fanfics e narrativas em rede, o texto torna-se um espaço aberto de cocriação contínua, onde o feedback e a apropriação dos leitores participam ativamente da tessitura narrativa."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Na cultura da convergência teorizada por Henry Jenkins, observa-se uma tensão permanente entre a 'criatividade de base popular' (grassroots) e a 'lógica corporativa dos grandes conglomerados de mídia'. Essa tensão manifesta-se quando os estúdios:",
        "alternativas": {
            "a": "Monitoram fóruns e comunidades de fãs para capturar ideias espontâneas e incorporá-las a novos produtos comerciais, ao mesmo tempo em que ameaçam processar criadores amadores por uso não autorizado de marcas.",
            "b": "Distribuem gratuitamente todas as suas produções cinematográficas e renunciam formalmente a qualquer tipo de faturamento de bilheteria.",
            "c": "Impedem que diretores de cinema utilizem computadores durante o processo de edição de imagens em películas de 35mm.",
            "d": "Obrigam os fãs a comparecerem diariamente a convenções internacionais de quadrinhos sob pena de multas fiscais.",
            "e": "Exigem que as narrativas de ficção científica sigam rigorosamente as regras da métrica camoniana dos Lusíadas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a ambivalência da indústria cultural: os conglomerados adoram o engajamento dos fãs porque ele mantém a franquia viva e rentável, absorvendo tendências nascidas na base.\n- **Etapa 2:** Identificar o conflito de poder: quando a produção dos fãs questiona a propriedade intelectual ou cria versões que contrariam os interesses comerciais do estúdio, a corporação recorre a processos judiciais e notificações de copyright."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "A linguagem crítica desenvolvida pelos 'Booktubers' no YouTube e criadores do 'BookTok' tem sido objeto de estudo em faculdades de comunicação e letras. Sob a perspectiva semiótica e discursiva, a originalidade desse gênero reside em:",
        "alternativas": {
            "a": "Subverter o distanciamento formal e hermético da crítica literária acadêmica tradicional, articulando afeto sincero, performance visual e reflexão temática densa acessível ao grande público.",
            "b": "Limitar-se a ler o código de barras e o número de série da ficha catalográfica dos livros sem expressar qualquer opinião pessoal.",
            "c": "Exigir que todos os romances analisados tenham sido escritos há pelo menos cinco séculos na Europa continental.",
            "d": "Traduzir todas as obras comentadas para sistemas de códigos binários compostos apenas por zeros e uns.",
            "e": "Proibir que autores nacionais contemporâneos sejam entrevistados ou tenham suas obras divulgadas nas redes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar os limites da crítica institucional: muitas vezes restrita a círculos universitários e cadernos especializados, a crítica tradicional afasta os jovens com jargões inacessíveis.\n- **Etapa 2:** Reconhecer o valor do letramento afetivo: o Booktuber alia a paixão sincera pela história à análise dos personagens e conflitos, legitimando a experiência do leitor comum e formando uma nova comunidade interpretativa."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Um subgênero expressivo nas comunidades de fanfics é a escrita de histórias com foco em representatividade LGBTQIA+ e discussões de gênero ausentes ou apagadas nas produções do cinema de massa comercial. Do ponto de vista sociopolítico, essa produção representa:",
        "alternativas": {
            "a": "Uma prática discursiva emancipatória e de ativismo cultural na qual jovens utilizam a ficção compartilhada para disputar narrativas, reivindicar visibilidade e construir pertencimento e acolhimento identitário.",
            "b": "Uma violação grave das normas ortográficas do português formal que impede o avanço acadêmico dos estudantes.",
            "c": "Uma obrigação burocrática exigida por órgãos de fiscalização sanitária para conceder acesso a servidores de internet.",
            "d": "Uma tentativa comercial de monopolizar o mercado de livros impressos em detrimento das pequenas livrarias de rua.",
            "e": "Um exercício de memorização de dados estatísticos sem qualquer valor estético ou relevância para a formação cidadã."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar as omissões do cânone comercial: produções cinematográficas de grande orçamento frequentemente silenciam a diversidade para preservar mercados conservadores internacionais.\n- **Etapa 2:** Desvelar a resposta criativa dos fãs: ao escreverem seus próprios enredos com romances plurais e identidades diversas, os jovens transformam o fandom em arena de acolhimento e resistência cultural legítima."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "No campo do jornalismo narrativo contemporâneo em áudio, produções de grande fôlego investigativo (como os podcasts 'O Caso Evandro' e 'Praia dos Ossos') alcançaram aclamação de público e crítica. O elemento metodológico central que assegura a densidade dessas obras sonoras é:",
        "alternativas": {
            "a": "A articulação rigorosa entre apuração jornalística documental profunda e dramaturgia de sound design cuidadosa, guiando o ouvinte por meandros fáticos sem distorcer as provas reais dos acontecimentos.",
            "b": "A gravação de conversas telefônicas clandestinas sem qualquer respaldo ético ou autorização judicial de sigilo.",
            "c": "A substituição total de depoimentos reais por imitações bem-humoradas feitas por dubladores de programas de auditório.",
            "d": "A transmissão ininterrupta de trilhas sonoras de suspense sem qualquer palavra ou narração compreensível.",
            "e": "O uso exclusivo de inteligência artificial para inventar confissões e laudos periciais inexistentes nos autos do processo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o método de apuração jornalística: baseia-se na checagem meticulosa de autos processuais, entrevistas com testemunhas e confronto sistemático de teses acusatórias e defensivas.\n- **Etapa 2:** Integrar a dimensão estética sonora: a montagem utiliza silêncios, áudios de época restaurados e cadência reflexiva para permitir que o público compreenda a complexidade humana e jurídica dos fatos históricos relatados."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Com a rápida descontinuação de antigas plataformas digitais (como Orkut, Fotolog, Geocities e versões anteriores do Wattpad), milhões de produções textuais juvenis, fanzines virtuais e fanfics foram permanentemente apagados. Esse cenário coloca em evidência o desafio contemporâneo de:",
        "alternativas": {
            "a": "Preservação e arquivamento da memória cultural digital, exigindo iniciativas abertas e independentes de preservação de acervos contra a obsolescência e a volatilidade corporativa da rede.",
            "b": "Obrigar todos os cidadãos a comprarem impressoras térmicas para manterem cópias físicas de mensagens de bate-papo.",
            "c": "Proibir que novas redes sociais sejam criadas para não sobrecarregar os centros de dados subterrâneos de armazenamento.",
            "d": "Substituir os suportes digitais pelo retorno exclusivo ao entalhe de inscrições hieroglíficas em pedras de granito.",
            "e": "Cobrar impostos municipais sobre cada página de texto deletada da lixeira de computadores escolares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a vulnerabilidade da produção digital: textos e artes criados na web pertencem fisicamente a empresas privadas que podem apagar servidores ou mudar modelos de negócio da noite para o dia.\n- **Etapa 2:** Afirmar a importância de acervos de memória: projetos como o Archive of Our Own (mantido por fãs sem fins lucrativos) e bibliotecas digitais atuam na preservação do patrimônio cultural produzido pela criatividade juvenil."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Estudiosos da literatura comparada têm apontado semelhanças estruturais instigantes entre a cultura poética dos trovadores medievais (séculos doze a catorze) e a cultura contemporânea de remixes e fanfics na internet. Essa aproximação fundamenta-se no fato de que, em ambos os períodos:",
        "alternativas": {
            "a": "A criação artística opera de modo comunitário, dialógico e oral/remixado, no qual motivos temáticos, personagens e versos compartilhados são continuamente reinterpretados por múltiplos autores sem o fetiche da originalidade estrita.",
            "b": "Os poemas eram escritos exclusivamente em computadores quânticos portáteis por soldados da cavalaria real.",
            "c": "A totalidade das obras de arte era fiscalizada por comitês de inteligência artificial de companhias aéreas internacionais.",
            "d": "Os artistas eram proibidos de utilizar a língua materna e deviam expressar-se apenas por meio de gestos de mímica.",
            "e": "A leitura de histórias ficcionais dependia de autorização formal por escrito de guildas comerciais de tecelões de lã."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a autoria medieval: antes da invenção da imprensa e dos direitos autorais burgueses, cantigas e romances de cavalaria pertenciam ao domínio coletivo, sendo alterados por cada menestrel ou trovador que os recitava.\n- **Etapa 2:** Comparar com a cibercultura: o universo das fanfics e memes retoma essa lógica comunal de fluxo contínuo de temas e personagens, em que a beleza da criação reside na variação poética e não na posse proprietária do texto."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "A transformação precoce de adolescentes anônimos em influenciadores digitais com milhões de seguidores no TikTok e no YouTube frequentemente acarreta processos de 'desgaste da subjetividade e exaustão criativa'. Esse processo psicológico e social decorre de:",
        "alternativas": {
            "a": "Pressão impiedosa para monetizar a intimidade pessoal em tempo integral, dependência da validação algorítmica contínua e conflito entre os anseios juvenis genuínos e as exigências do mercado publicitário.",
            "b": "Falta de alimentação saudável nas cantinas escolares durante os intervalos entre as aulas teóricas de física.",
            "c": "Proibição expressa do uso de fones de ouvido sem fio em praças públicas de cidades do interior.",
            "d": "Obrigação legal de prestar concurso público militar para todos os jovens cadastrados em plataformas de vídeo.",
            "e": "Defeito irreversível nos cabos de fibra óptica que ligam os países da América do Sul ao continente europeu."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar o modelo de negócios das redes: a remuneração e o alcance dependem de postagens ininterruptas e exposição permanente da vida privada, convertendo a espontaneidade juvenil em trabalho produtivo exaustivo.\n- **Etapa 2:** Identificar a lesão formativa: o jovem passa a orientar sua autoimagem pelo retorno de curtidas e métricas, enfrentando crises de identidade e ansiedade quando a novidade passa e a entrega do algoritmo diminui."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Em um projeto de ensino de língua portuguesa no Ensino Médio, os estudantes planejaram uma 'narrativa transmídia escolar' para conscientizar a comunidade sobre a preservação de uma nascente de rio local: criaram um podcast com relatos de moradores idosos, uma conta no Instagram com fotos da fauna ribeirinha, um jogo de tabuleiro com as etapas de reflorestamento e uma fanfic ambiental no Wattpad. A pertinência pedagógica desse arranjo transmídia reside em:",
        "alternativas": {
            "a": "Mobilizar multiletramentos e competências de diferentes áreas, permitindo que cada estudante contribua com suas habilidades para construir uma intervenção social integrada, profunda e transformadora.",
            "b": "Garantir que os alunos abandonem os estudos teóricos de ciências da natureza para dedicarem-se unicamente ao lazer fotográfico.",
            "c": "Obrigar os jovens a trabalhar como operários braçais de limpeza urbana sem remuneração e sem acompanhamento escolar.",
            "d": "Comprovar que projetos em equipe são ineficazes e que o aprendizado só ocorre por meio de cópia individual de apostilas.",
            "e": "Substituir a nota do ENEM pelo número de seguidores alcançados no perfil de rede social do projeto escolar."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a proposta didática: projetos transmídia articulam linguagens verbais, visuais, sonoras e interativas, convocando o estudante a planejar arquiteturas complexas de informação.\n- **Etapa 2:** Confirmar o protagonismo cidadão: ao unir pesquisa histórica (relato de idosos), biológica (fauna) e literária (fanfic) em torno de um problema real do território, os estudantes praticam a cidadania crítica ativa preconizada pela BNCC."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O avanço das tecnologias de inteligência artificial generativa aplicada a imagens e textos tem acirrado as disputas em torno da propriedade intelectual e da cultura do remix. O cerne da tensão jurídica contemporânea consiste em responder se:",
        "alternativas": {
            "a": "O treinamento de modelos computacionais em milhões de obras protegidas por direitos autorais sem remuneração aos artistas configura apropriação indevida ou uso justo transformativo dos dados culturais.",
            "b": "Os computadores devem passar a pagar impostos de renda de pessoa física diretamente às prefeituras municipais.",
            "c": "Os pintores e ilustradores tradicionais devem ser proibidos de expor seus quadros em galerias de arte contemporânea.",
            "d": "A língua portuguesa deixará de ser reconhecida pelos sistemas jurídicos internacionais em julgamentos de marcas.",
            "e": "As fotografias antigas impressas em papel de prata devem ser queimadas para liberar espaço em bibliotecas nacionais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a mecânica do aprendizado de máquina: sistemas de IA necessitam de acervos colossais de textos e artes humanas para aprender a gerar novos conteúdos com qualidade plausível.\n- **Etapa 2:** Identificar o dilema ético-jurídico: enquanto empresas de tecnologia alegam que 'aprender com dados públicos' é fair use, autores e ilustradores denunciam que sua propriedade intelectual foi explorada sem autorização para alimentar sistemas comerciais que competem com seu próprio trabalho."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Em podcasts de entrevistas aprofundadas ou relatos confessionais, analistas da linguagem destacam o papel expressivo da 'gestão dos silêncios e das hesitações'. Essa modulação discursiva tem valor estético crucial porque:",
        "alternativas": {
            "a": "A pausa dramática e o ritmo ponderado da fala conferem autenticidade emocional, estimulam a reflexão crítica do ouvinte e constroem um clima de intimidade que a fala acelerada e mecânica destrói.",
            "b": "O silêncio prolongado serve unicamente para economizar espaço de armazenamento nos servidores da plataforma de streaming.",
            "c": "Indica falha permanente no cabo do microfone que exige a substituição imediata de todo o equipamento de áudio do estúdio.",
            "d": "Comprova a incapacidade do entrevistado de lembrar os nomes de seus próprios familiares e amigos de infância.",
            "e": "É uma exigência do código de trânsito para evitar que motoristas se distraiam enquanto dirigem em rodovias."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a semiótica do som: na linguagem radiofônica e no podcast, o silêncio não é ausência de mensagem, mas pausa carregada de significado dramático e tensão reflexiva.\n- **Etapa 2:** Contrastar com a cadência ansiosa das redes: enquanto vídeos de TikTok eliminam todo silêncio com jump cuts incessantes, o podcast intimista resgata o tempo da escuta humana, acolhendo a respiração e a dúvida genuína."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Em grandes comunidades virtuais de fãs de sagas clássicas de fantasia e ficção científica, nota-se frequentemente o fenômeno da 'toxicidade do fandom' e do 'gatekeeping' (tentativa de policiar quem é fã legítimo). Esse comportamento manifesta-se tipicamente quando parcelas conservadoras do público:",
        "alternativas": {
            "a": "Atacam violentamente atores, roteiristas e novos fãs diante da introdução de protagonistas femininas, negras ou LGBTQIA+ em obras antes dominadas por perfis masculinos tradicionais.",
            "b": "Recusam-se a comprar pipoca e refrigerante durante as sessões de pré-estreia em cinemas de shopping center.",
            "c": "Organizam doações coletivas de agasalhos e cobertores para instituições de acolhimento de pessoas em situação de rua.",
            "d": "Exigem que as histórias em quadrinhos sejam desenhadas exclusivamente com giz de cera escolar em cartolinas brancas.",
            "e": "Proíbem que crianças menores de doze anos aprendam a ler histórias de fábulas de animais falantes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o apego nostálgico e a apropriação identitária: certos grupos encaram a saga canônica como posse particular inalterável, desenvolvendo sentimento de superioridade sobre novatos.\n- **Etapa 2:** Desvelar o viés discriminatório: ao reagirem com ódio e campanhas de assédio virtual contra a diversidade no elenco ou no roteiro, tais setores revelam preconceitos arraigados e resistência autoritária à democratização da cultura pop."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O teoricismo elitista tradicionalmente sustentou uma fronteira rígida entre 'alta cultura' (literatura canônica, ópera, belas artes) e 'baixa cultura de massas' (quadrinhos, séries, fanfics). As práticas culturais contemporâneas dos jovens desconstroem essa fronteira porque:",
        "alternativas": {
            "a": "Promovem a contaminação dialógica e a hibridação contínua de linguagens, demonstrando que formas populares e digitais possuem complexidade estética, densidade narrativa e relevância social incontestáveis.",
            "b": "Queimam todas as partituras de música clássica para que apenas ritmos de música eletrônica possam ser tocados no mundo.",
            "c": "Exigem que os jovens leiam apenas embalagens de caixas de cereal matinal durante o horário de aulas de redação.",
            "d": "Comprovam que a arte do passado não possui nenhum valor histórico para a formação humanística da sociedade.",
            "e": "Obrigam as universidades federais a fecharem seus departamentos de história e filosofia antiga."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a hierarquia cultural tradicional: a divisão elitista partia do pressuposto ideológico de que a cultura erudita é superior e imutável, relegando o popular ao descartável.\n- **Etapa 2:** Analisar a hibridação contemporânea: autores premiados inspiram-se em quadrinhos, fanfics reelaboram clássicos machadianos e podcasts recriam obras históricas com requinte estético, demonstrando a potência criativa da circulação cultural híbrida."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP14",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Ao analisar um fanzine poético de contracultura produzido por coletivos juvenis periféricos, um pesquisador de literatura nota o uso de tipografias manuais ilegíveis, páginas xerocadas tortas, costuras com arame farpado e ausência de sumário. A escolha dessa materialidade expressiva tem a função discursiva de:",
        "alternativas": {
            "a": "Protestar visual e corporalmente contra a padronização asséptica do design editorial comercial, corporificando a urgência política e as cicatrizes da periferia na própria pele do papel.",
            "b": "Reduzir os custos com energia elétrica em gráficas industriais que prestam serviços para ministérios federais.",
            "c": "Impedir que qualquer pessoa consiga ler o livro para preservar segredos de estado confidenciais de segurança nacional.",
            "d": "Comprovar que os jovens de bairros populares não conhecem o alfabeto latino nem as regras básicas da gramática.",
            "e": "Cumprir determinações de manuais de contabilidade de empresas multinacionais de comércio de grãos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a relação entre forma e conteúdo: a estética 'suja', rasgada e artesanal do fanzine não é imperfeição involuntária, mas manifesto político e poético consciente.\n- **Etapa 2:** Identificar a mensagem de contestação: ao romper com o acabamento plastificado do mercado comercial, o zine expressa a aspereza da vida urbana e afirma o direito à beleza autêntica e rebelde da criação independente."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "A ensaísta Paula Sibilia, na obra 'O Show do Eu', conceitua a passagem da 'intimidade clássica' (o diário secreto guardado a sete chaves sob a gaveta) para o regime da 'extimidade' (a intimidade exposta voluntariamente em telas). Nos vlogs juvenis, esse conceito explica como:",
        "alternativas": {
            "a": "O eu constrói sua subjetividade e confirma sua existência social pela visibilidade constante perante o olhar do público, convertendo o cotidiano privado em espetáculo compartilhado.",
            "b": "Os jovens trancam-se em quartos escuros e recusam qualquer forma de comunicação com parentes e amigos.",
            "c": "Todas as pessoas do mundo são obrigadas a assinar termos de sigilo bancário em cartórios de notas civis.",
            "d": "A escrita de diários confessionais em cadernos de capa dura foi definitivamente proibida por leis estaduais.",
            "e": "Os aparelhos de celular deixaram de ter câmeras fotográficas por determinação de acordos internacionais de paz."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o conceito de extimidade: cunhado originalmente por Jacques Lacan e retomado por Sibilia, indica que o mais íntimo só ganha sentido pleno quando é exposto ao olhar de outrem.\n- **Etapa 2:** Analisar a prática do vlog: ao filmar suas refeições, angústias e quartos desarrumados, o adolescente não busca privacidade resguardada, mas confirmação de sua identidade pela validação do olhar da comunidade digital."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Pesquisadores em ciências cognitivas e educação destacam que o hábito juvenil de acompanhar universos ficcionais em 'narrativas transmídia' estimula o desenvolvimento de competências cognitivas avançadas porque:",
        "alternativas": {
            "a": "Exige dos estudantes o exercício do pensamento sistêmico, capacidade de inferência relacional entre pistas dispersas em diferentes suportes e construção ativa de sínteses compreensivas globais.",
            "b": "Obriga os jovens a memorizarem sequências de números primos de mais de cinquenta algarismos sem calculadora.",
            "c": "Elimina a necessidade de aprender a ler e escrever na escola básica em virtude do consumo passivo de vídeos.",
            "d": "Impede o desenvolvimento de habilidades sociais de convivência presencial e amizade entre colegas de classe.",
            "e": "Reduz o vocabulário dos estudantes a um conjunto de cinquenta palavras básicas de língua estrangeira moderna."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a estrutura da transmídia: como as informações não estão prontas e lineares em um único livro, o leitor precisa atuar como um investigador, reunindo dados do jogo, da série e do conto.\n- **Etapa 2:** Reconhecer os ganhos cognitivos: essa navegação entre mídias exercita a síntese conceitual, a associação não linear de fatos e a agilidade analítica, habilidades essenciais para a resolução de problemas complexos no século XXI."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "O letramento digital emancipatório preconizado pelas diretrizes curriculares do Ensino Médio distingue-se radicalmente do mero domínio instrumental de aplicativos móveis. O traço distintivo do estudante criticamente letrado é a capacidade de:",
        "alternativas": {
            "a": "Analisar as condições de produção e circulação das mensagens na internet, desvelando interesses ideológicos e econômicos implícitos e intervindo como criador ético e autônomo na esfera pública.",
            "b": "Digitar mensagens de texto em teclado virtual sem olhar para os dedos em velocidade de recorde olímpico.",
            "c": "Comprar o modelo mais recente de celular importado lançado no mercado a cada início de semestre letivo.",
            "d": "Passar oito horas seguidas jogando jogos eletrônicos sem fazer pausas para alimentação ou ingestão de água potável.",
            "e": "Memorizar o número de registro de patentes de todos os microprocessadores fabricados no leste asiático."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar saber técnico de pensamento crítico: saber clicar em botões e navegar em redes é mera habilidade operacional acessível até a crianças em fase pré-escolar.\n- **Etapa 2:** Afirmar o letramento crítico: o leitor emancipado interroga quem financia a plataforma, por que certas narrativas viralizam, quais vozes estão sendo excluídas e como ele próprio pode produzir conteúdo transformador em sua comunidade."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP04",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "Estudos empíricos sobre jovens que escrevem fanfics regularmente revelam ganhos notáveis em competências leitoras e escritoras formais: ampliação de repertório vocabular, domínio de tempos verbais e estruturação coesa de parágrafos. Esse aprimoramento linguístico decorre principalmente de:",
        "alternativas": {
            "a": "Prática contínua e apaixonada de escrita com público leitor real e atuante, revisão entre pares (beta readers) e motivação pessoal e genuína ligada aos afetos e interesses dos próprios estudantes.",
            "b": "Cópia mecânica de listas de palavras difíceis de dicionários de sinônimos sem qualquer contextualização.",
            "c": "Ameaças constantes de punições pedagógicas com notas baixas e advertências em livros de ocorrência.",
            "d": "Uso obrigatório de programas automáticos que substituem as palavras dos estudantes por termos jurídicos arcaicos.",
            "e": "Proibição expressa de debater temas contemporâneos de diversidade e direitos humanos em ambientes escolares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o ecossistema de aprendizagem de fãs: nas plataformas de fanfics, os jovens escrevem para uma plateia viva que comenta, exige coerência psicológica das personagens e aponta deslizes sintáticos.\n- **Etapa 2:** Destacar a mediação dos 'beta readers': a revisão colaborativa entre colegas (betas) oferece um espaço seguro e acolhedor de correção mútua, transformando a escrita em um laboratório coletivo de desenvolvimento linguístico de alto nível."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP16",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "A inserção de ferramentas de inteligência artificial generativa na produção de textos de fanfics tem provocado intensos debates entre comunidades de fãs na internet. A crítica central formulada por leitores e autores contra o uso indiscriminado da IA apoia-se no argumento de que:",
        "alternativas": {
            "a": "A escrita de fãs é valorizada essencialmente pelo laço afetivo, pela vulnerabilidade humana e pelo diálogo comunitário, dimensões que a automação algorítmica esvazia ao produzir textos padronizados sem alma vivenciada.",
            "b": "Os computadores consomem tanta água potável durante a geração de textos que secam os rios de todas as cidades.",
            "c": "As leis internacionais de trânsito proíbem a leitura de textos gerados por sistemas digitais em veículos de transporte coletivo.",
            "d": "A inteligência artificial só consegue escrever frases compostas exclusivamente por palavras com três letras.",
            "e": "Os textos gerados por computador causam defeitos físicos irreparáveis nas telas dos aparelhos de telefones celulares."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a ética do fandom: a fanfiction nunca foi apenas um produto para consumo rápido; é um ato de partilha afetiva entre seres humanos que compartilham a mesma paixão por uma obra.\n- **Etapa 2:** Desvelar a frieza da máquina: quando o texto é gerado por algoritmos estatísticos desprovidos de vivência emocional e dor humana, rompe-se o pacto de empatia e solidariedade que une escritores e leitores amadores na comunidade."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP14",
        "dificuldade": "dificil",
        "objeto": "culturas-juvenis-vlogs-podcasts-fanfics-transmidia",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio, a articulação entre as culturas juvenis, os multiletramentos e a produção de narrativas multimodais (como zines, podcasts, vlogs e fanfics) consolida-se como compromisso pedagógico com:",
        "alternativas": {
            "a": "A emancipação integral dos estudantes, capacitando-os a interpretar a complexidade do mundo, a expressar suas vozes plurais com ética e criatividade e a atuar como cidadãos protagonistas e participativos da sociedade conectada.",
            "b": "A preparação exclusiva para funções técnicas mecânicas e subalternas sem qualquer reflexão crítica sobre a cidadania.",
            "c": "A destruição da herança cultural clássica em favor do entretenimento comercial descartável e compulsivo.",
            "d": "A padronização das opiniões de todos os concluintes do ensino secundário em conformidade com ordens governamentais.",
            "e": "A exclusão do debate sobre cultura digital e redes sociais do ambiente das salas de aula públicas brasileiras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Integrar os eixos da BNCC: a formação no Ensino Médio não separa a análise crítica dos discursos contemporâneos da fruição artística e da produção autoral dos jovens.\n- **Etapa 2:** Confirmar a finalidade emancipadora: ao dominar as linguagens multimodais de seu tempo, o estudante deixa de ser mero consumidor de narrativas alheias e torna-se produtor soberano de sua própria história e sujeito ativo na transformação ética e democrática do mundo."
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
    print(f"Distribuição de Gabarito Cap 35: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "Culturas Juvenis e Produções Multimodais: Vlogs, Podcasts, Booktubers, Fanfics e Narrativas Transmídia"')
    md.append('ebook_fonte: "em-lp-c35-obj1-culturas-juvenis-vlogs-podcasts-fanfics-transmidia.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP03, EM13LP04, EM13LP14, EM13LP16"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: Culturas Juvenis e Produções Multimodais: Vlogs, Podcasts, Booktubers, Fanfics e Narrativas Transmídia")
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
    md.append("- CANCLINI, Néstor García. *Leitores, Espectadores e Internautas*. Tradução de Ana Goldberger. São Paulo: Iluminuras, 2008.")
    md.append("- JENKINS, Henry. *Cultura da Convergência: Onde as Velhas e as Novas Mídias Colidem*. 2. ed. São Paulo: Aleph, 2009.")
    md.append("- ROJO, Roxane; MOURA, Eduardo (Org.). *Multiletramentos na Escola*. São Paulo: Parábola Editorial, 2012.")
    md.append("- SANTAELLA, Lúcia. *Navegar no Ciberespaço: O Perfil Cognitivo do Leitor Imersivo*. São Paulo: Paulus, 2004.")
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
    draft_path = "temp_draft_lp_em_c35.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-35-culturas-juvenis-producoes-transmidia/ebooks/em-lp-c35-obj1-culturas-juvenis-vlogs-podcasts-fanfics-transmidia-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 35 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

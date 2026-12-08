# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Língua Portuguesa Ensino Médio
Capítulo 34: Publicidade Contemporânea: Marketing de Conteúdo, Advergames, Unboxing e a Retórica dos Influenciadores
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
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A publicidade contemporânea veiculada em ambientes digitais diferencia-se substancialmente dos formatos tradicionais de rádio, jornal impresso e televisão aberta primordialmente por:",
        "alternativas": {
            "a": "Permitir a interatividade direta, a segmentação personalizada por dados comportamentais e a mensuração contínua do engajamento dos usuários em tempo real.",
            "b": "Eliminar completamente o uso de fotografias coloridas e vídeos em todas as plataformas virtuais.",
            "c": "Proibir que empresas comerciais divulguem os preços exatos e as qualidades práticas de seus produtos.",
            "d": "Restringir suas mensagens exclusivamente a folhetos impressos entregues nas caixas de correio residenciais.",
            "e": "Exigir que todos os anúncios publicitários sejam recitados por corais de música barroca."
        },
        "gabarito": "a",
        "resolucao": "A publicidade digital apoia-se na coleta de dados, na possibilidade de diálogo interativo imediato entre consumidor e marca e na capacidade de segmentar anúncios sob medida para cada nicho de público."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A estratégia mercadológica e discursiva conhecida como 'Marketing de Conteúdo' (Inbound Marketing) caracteriza-se fundamentalmente por:",
        "alternativas": {
            "a": "Atrair e educar o público-alvo mediante a publicação de informações úteis, artigos formativos e tutoriais relevantes, em vez de recorrer apenas a apelos de venda invasivos.",
            "b": "Obrigar os internautas a comprarem pelo menos um produto a cada três páginas visitadas na rede mundial de computadores.",
            "c": "Interromper transmissões de rádio comercial a cada cinco minutos com sirenes estridentes e avisos de perigo.",
            "d": "Distribuir enciclopédias impressas de capa dura nas portas de agências bancárias.",
            "e": "Excluir os links de contato comercial dos portais de compras na internet."
        },
        "gabarito": "a",
        "resolucao": "O marketing de conteúdo busca gerar valor prévio ao consumidor, oferecendo conteúdos educativos ou de entretenimento que resolvem dúvidas reais, construindo autoridade para a marca de forma atrativa e não intrusiva."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "O conceito de 'Advergame' (aglutinação dos termos em inglês 'advertising' e 'videogame') designa:",
        "alternativas": {
            "a": "Jogos eletrônicos desenvolvidos sob medida para promover uma marca, produto ou serviço, integrando a dinâmica lúdica à mensagem publicitária.",
            "b": "Contratos judiciais de compra e venda de consoles de videogame usados firmados em cartórios civis.",
            "c": "Partidas amistosas de futebol amador disputadas entre funcionários de fábricas automotivas.",
            "d": "Regulamentos de competições escolares de atletismo e salto em distância em pista aberta.",
            "e": "Tabelas de pontuação de palavras cruzadas impressas na última página de revistas de passatempos."
        },
        "gabarito": "a",
        "resolucao": "Advergames são jogos digitais criados com a finalidade primária de expor o jogador à narrativa e aos símbolos de uma marca, unindo entretenimento interativo e persuasão comercial."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "O gênero de vídeo digital conhecido como 'Unboxing' conquistou enorme audiência nas plataformas de compartilhamento ao estruturar-se em torno de:",
        "alternativas": {
            "a": "Registrar em detalhes a abertura de embalagens de produtos recém-adquiridos, explorando sensações de curiosidade, acabamento tátil e validação prévia de compra.",
            "b": "Treinamentos intensivos de pugilismo profissional realizados dentro de ringues cobertos com lona.",
            "c": "Descarte ambiental de embalagens de papelão em cooperativas municipais de reciclagem seletiva.",
            "d": "Aulas de marcenaria ensinando a confecção de armários embutidos de madeira de reflorestamento.",
            "e": "Montagem de caixas acústicas de som para apresentações de bandas de fanfarra escolar."
        },
        "gabarito": "a",
        "resolucao": "O unboxing explora o apelo sensorial da novidade e o suspense do desembalar passo a passo, funcionando como poderoso mecanismo de estímulo ao desejo de consumo e teste de qualidade percebida."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A 'Publicidade Nativa' (Native Advertising) destaca-se na comunicação contemporânea por adotar o seguinte recurso estilístico e estrutural:",
        "alternativas": {
            "a": "Mimetizar o design, a diagramação e a linguagem editorial do veículo hospedeiro, integrando-se suavemente ao fluxo habitual de leitura do usuário.",
            "b": "Exibir letreiros de neon piscantes em vermelho e amarelo ocupando toda a parte central da tela.",
            "c": "Traduzir todas as palavras dos textos publicitários para dialetos indígenas extintos da Amazônia.",
            "d": "Disparar alertas sonoros automáticos que impedem o leitor de fechar a janela do navegador.",
            "e": "Obrigar o internauta a responder a um questionário de dez perguntas de biologia celular antes de acessar a página."
        },
        "gabarito": "a",
        "resolucao": "A publicidade nativa harmoniza-se visual e textualmente com o conteúdo editorial da página, evitando o formato de anúncio tradicional em banner e reduzindo a rejeição imediata do público."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A retórica empregada pelos influenciadores digitais na promoção de marcas apoia-se fundamentalmente na 'monetização da intimidade', que se manifesta quando o criador:",
        "alternativas": {
            "a": "Compartilha momentos cotidianos, confissões pessoais e rotinas domésticas para construir um laço de confiança com os seguidores e convertê-lo em credibilidade comercial.",
            "b": "Tranca o quarto de sua residência com cadeados e nunca grava vídeos em ambientes familiares.",
            "c": "Lê em voz alta apenas relatórios anuais de balanços financeiros de bancos de investimento.",
            "d": "Recusa qualquer tipo de remuneração financeira em dinheiro para divulgar marcas internacionais.",
            "e": "Veste exclusivamente roupas e máscaras teatrais medievais para ocultar sua identidade física na internet."
        },
        "gabarito": "a",
        "resolucao": "Ao transformar a vida íntima em narrativa pública, o influenciador gera afeto e identificação com a audiência, capitalizando essa proximidade emocional para recomendar produtos como se fosse um amigo confiável."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Em psicologia social e comunicação, o conceito de 'relação parassocial' descreve o vínculo no qual:",
        "alternativas": {
            "a": "O seguidor desenvolve sentimentos de amizade íntima, cumplicidade e lealdade unidirecional em relação a uma celebridade ou criador de conteúdo digital que não o conhece pessoalmente.",
            "b": "Dois estudantes de uma mesma classe escolar realizam trabalhos científicos de química em parceria diária.",
            "c": "O consumidor assina um contrato formal de prestação de serviços com seu médico de família.",
            "d": "Os vizinhos de um condomínio residencial realizam reuniões mensais de assembleia orçamentária.",
            "e": "Atletas de um mesmo clube esportivo treinam juntos para competições mundiais de corrida de revezamento."
        },
        "gabarito": "a",
        "resolucao": "A relação parassocial é a percepção subjetiva de intimidade e proximidade construída pela convivência midiática contínua, embora a relação seja unidirecional (o criador fala para multidões e não conhece cada indivíduo)."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP11",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "De acordo com o Guia de Publicidade por Influenciadores Digitais do CONAR (Conselho Nacional de Autorregulamentação Publicitária), toda postagem que decorra de parceria comercial remunerada deve obrigatoriamente:",
        "alternativas": {
            "a": "Conter identificação publicitária clara, legível e ostensiva (como '#publicidade' ou '#publi'), visível sem que o usuário precise clicar em botões como 'ver mais'.",
            "b": "Ocultar o nome da empresa patrocinadora para preservar o sigilo das operações mercantis no país.",
            "c": "Ser escrita exclusivamente em língua inglesa ou francesa para seguir diretrizes diplomáticas.",
            "d": "Incluir na descrição o histórico completo de fundação da fábrica desde o século dezenove.",
            "e": "Ser deletada pelo criador de conteúdo após quinze minutos de veiculação na rede."
        },
        "gabarito": "a",
        "resolucao": "O CONAR determina que a natureza comercial do anúncio deve ser transparente e de fácil identificação imediata pelo leitor, sendo vedada a camuflagem da publicidade sob a aparência de relato espontâneo."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP11",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "O Artigo 36 do Código de Defesa do Consumidor (Lei Federal nº 8.078/1990) consagra o princípio da transparência publicitária ao estipular que a publicidade:",
        "alternativas": {
            "a": "Deve ser veiculada de tal forma que o consumidor, fácil e imediatamente, a identifique como tal.",
            "b": "Pode ser apresentada como reportagem científica independente mesmo quando financiada por laboratórios farmacêuticos.",
            "c": "Fica isenta de cumprir regras de veracidade quando veiculada em contas particulares de redes sociais.",
            "d": "Deve omitir os riscos à saúde de produtos perigosos para não diminuir o volume total de vendas.",
            "e": "Só pode ser veiculada após prévia autorização escrita da associação de moradores do bairro do anunciante."
        },
        "gabarito": "a",
        "resolucao": "O Código de Defesa do Consumidor veda a publicidade clandestina ou simulada, assegurando ao cidadão o direito básico de reconhecer instantaneamente que está diante de uma peça de persuasão comercial."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A comunicação corporativa distingue com clareza 'publicidade mercadológica' de 'publicidade institucional'. A publicidade institucional tem como propósito nuclear:",
        "alternativas": {
            "a": "Construir e valorizar a imagem pública, a reputação social e os compromissos éticos de uma organização, em vez de promover vendas imediatas de mercadorias.",
            "b": "Liquidar estoques de roupas e calçados acumulados em depósitos fabris mediante queima de preços.",
            "c": "Anunciar cupons de desconto temporários para compras feitas em aplicativos de entrega de comida.",
            "d": "Estimular os clientes a trocarem de modelo de telefone celular a cada seis meses corridos.",
            "e": "Vender pacotes turísticos de viagens internacionais durante o período de férias de verão."
        },
        "gabarito": "a",
        "resolucao": "Enquanto a publicidade mercadológica visa à conversão direta de vendas de produtos e serviços, a publicidade institucional foca na construção de reputação, responsabilidade socioambiental e valores de longo prazo da instituição."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Na teoria social de Jean Baudrillard, o conceito de 'valor de signo' demonstra que as pessoas contemporâneas consomem determinados bens não apenas por sua função prática, mas porque os objetos:",
        "alternativas": {
            "a": "Funcionam como símbolos sociais de prestígio, estilo de vida, pertencimento a grupos e identidade social diante dos demais.",
            "b": "Possuem valor de troca tabelado obrigatoriamente por portarias do ministério da fazenda.",
            "c": "São fabricados exclusivamente com metais preciosos e diamantes lapidados à mão.",
            "d": "Servem apenas para saciar necessidades biológicas essenciais de sobrevivência e nutrição básica.",
            "e": "Permanecem intactos durante séculos sem sofrer qualquer tipo de desgaste físico natural."
        },
        "gabarito": "a",
        "resolucao": "O valor de signo expressa a dimensão simbólica do objeto: comprar um tênis de marca ou celular topo de linha comunica distinção social, juventude e sucesso na sociedade do consumo, superando a mera função física do produto."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP05",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Em oposição ao valor de signo, o 'valor de uso' de uma mercadoria refere-se estritamente à sua:",
        "alternativas": {
            "a": "Utilidade física e funcional para atender a uma necessidade prática cotidiana (como proteger do frio ou transportar de um local a outro).",
            "b": "Capacidade de atrair curtidas e elogios de estranhos em postagens virtuais de redes sociais.",
            "c": "Cotação diária em bolsas de valores internacionais de mercadorias e futuros.",
            "d": "Quantidade de estrelas douradas estampadas na etiqueta de papel colada à embalagem externa.",
            "e": "Presença em comerciais de televisão protagonizados por atores e atrizes mundialmente famosos."
        },
        "gabarito": "a",
        "resolucao": "O valor de uso é a utilidade concreta e operacional do objeto, isto é, sua capacidade real de satisfazer uma carência prática (um agasalho aquece o corpo, um relógio mede o tempo)."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "O texto publicitário contemporâneo é essencialmente multimodal, o que significa que seus efeitos de sentido resultam de:",
        "alternativas": {
            "a": "Articulação planejada e sinérgica entre diferentes modos semióticos, como palavras escritas, imagens, cores, iluminação, enquadramento e trilhas sonoras.",
            "b": "Uso exclusivo de texto alfabético impresso em preto e branco sem ilustrações ou recursos sonoros.",
            "c": "Traduções simultâneas feitas por intérpretes juramentados em todos os momentos de veiculação da propaganda.",
            "d": "Leitura em voz alta feita por três locutores diferentes em estações de rádio distintas.",
            "e": "Digitação do texto publicitário utilizando apenas símbolos matemáticos de geometria espacial."
        },
        "gabarito": "a",
        "resolucao": "A multimodalidade é a integração combinada de múltiplos sistemas de signos (verbal, visual, sonoro e cinestésico) para construir uma mensagem coesa e de forte apelo persuasivo."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Na gramática das funções da linguagem de Roman Jakobson, a publicidade recorre predominantemente à função conativa (ou apelativa), cuja marca linguística típica é o emprego de:",
        "alternativas": {
            "a": "Verbos no modo imperativo e vocativos diretos que buscam incitar, convencer ou orientar a conduta do interlocutor ('Compre já', 'Experimente', 'Você').",
            "b": "Descrições minuciosas de rochas geológicas e fenômenos vulcânicos em estilo puramente referencial.",
            "c": "Pronomes de primeira pessoa do singular focados na expressão isolada das dores líricas do locutor.",
            "d": "Termos técnicos de anatomia humana sem qualquer relação com a vida prática do público leitor.",
            "e": "Interjeições que apenas testam o canal de comunicação sonora sem emitir mensagem compreensível."
        },
        "gabarito": "a",
        "resolucao": "A função conativa centra-se no destinatário, utilizando imperativos e interpelações diretas para mobilizar sua adesão e impulsionar uma ação desejada pelo anunciante."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A técnica de 'Storytelling' no marketing contemporâneo consiste no recurso de:",
        "alternativas": {
            "a": "Construir narrativas estruturadas com personagens, conflitos e desfechos emotivos para gerar conexão profunda entre a marca e a experiência do público.",
            "b": "Listar mecanicamente o preço numérico e as especificações de voltagem de aparelhos eletrônicos em panfletos.",
            "c": "Impedir os clientes de contarem relatos e avaliações pessoais sobre as compras realizadas em lojas físicas.",
            "d": "Copiar capítulos inteiros de manuais de instalação de condicionadores de ar residenciais.",
            "e": "Contratar contadores públicos para auditar notas fiscais de serviços de transporte escolar."
        },
        "gabarito": "a",
        "resolucao": "O storytelling humaniza as marcas por meio da contação de histórias envolventes, mobilizando a empatia e as memórias afetivas do consumidor para fixar a proposta de valor do produto."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP11",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A Resolução nº 163 do CONANDA (Conselho Nacional dos Direitos da Criança e do Adolescente) considera abusiva a publicidade direcionada ao público infantil porque:",
        "alternativas": {
            "a": "Aproveita-se da deficiência de julgamento, da inexperiência e da hipervulnerabilidade da criança para impor hábitos de consumo e pressionar os pais.",
            "b": "Obriga os fabricantes de brinquedos a embalarem produtos exclusivamente em sacos de tecido escuro.",
            "c": "Determina que todas as crianças em idade escolar devem trabalhar como revisoras de livros didáticos.",
            "d": "Proíbe a fabricação de jogos esportivos de bola em todo o território nacional.",
            "e": "Exige que os preços dos brinquedos infantis sejam fixados em moedas de ouro maciço."
        },
        "gabarito": "a",
        "resolucao": "Crianças não possuem maturidade cognitiva plena para discernir a persuasão comercial das narrativas lúdicas, o que torna a publicidade a elas dirigida abusiva segundo a legislação protetiva brasileira."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "No jargão de marketing e publicidade, a métrica de reconhecimento de marca denominada 'Top of Mind' indica:",
        "alternativas": {
            "a": "A primeira marca que vem espontaneamente à lembrança do consumidor quando uma categoria de produto é mencionada em pesquisas de opinião.",
            "b": "O chapéu ou capacete mais vendido durante desfiles de moda urbana no hemisfério norte.",
            "c": "O software de computador que realiza as operações matemáticas mais complexas da física de partículas.",
            "d": "O prédio mais alto construído no centro financeiro de uma metrópole global.",
            "e": "A música clássica mais antiga gravada em cilindros de cera fonográfica."
        },
        "gabarito": "a",
        "resolucao": "Top of mind é a marca mais presente na memória imediata do consumidor, resultado de campanhas contínuas de fixação de imagem institucional e mercadológica."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP03",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A prática publicitária denominada 'Product Placement' (inserção de produto) consiste em:",
        "alternativas": {
            "a": "Exibir marcas e produtos de forma integrada e contextualizada na trama de filmes, séries, novelas ou vídeos de criadores, sem interromper a narrativa como um anúncio comum.",
            "b": "Colocar mercadorias vencidas nas prateleiras mais altas de supermercados para evitar reclamações de clientes.",
            "c": "Armazenar caixas de sapatos em depósitos subterrâneos durante enchentes e temporais de inverno.",
            "d": "Exigir que compradores assinem notas promissórias para retirar encomendas em agências postais.",
            "e": "Pintar os logotipos das marcas nas solas de sapatos para que não sejam vistos por ninguém."
        },
        "gabarito": "a",
        "resolucao": "O product placement insere o produto de modo fluido no cenário ou nas ações das personagens, contornando a resistência que o espectador desenvolve contra os blocos comerciais tradicionais."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Os criadores de conteúdo na internet frequentemente disponibilizam 'cupons de desconto personalizados' com seu próprio nome (exemplo: 'NOME10'). Para as empresas anunciantes, esse recurso tem a função estratégica de:",
        "alternativas": {
            "a": "Mapear a taxa exata de conversão em vendas gerada pelo influenciador, calculando o retorno financeiro real do investimento na parceria comercial.",
            "b": "Permitir que os consumidores comprem produtos sem pagar qualquer valor em dinheiro nas lojas virtuais.",
            "c": "Substituir a emissão de nota fiscal eletrônica exigida pelas leis tributárias do país.",
            "d": "Sortear automóveis zero quilômetro entre todos os internautas que curtirem a página inicial da marca.",
            "e": "Impedir que outros influenciadores gravem vídeos sobre assuntos relacionados a culinária e moda."
        },
        "gabarito": "a",
        "resolucao": "Os cupons com nomes individuais funcionam como código de rastreamento de telemetria comercial, permitindo à marca saber quantas vendas cada influenciador efetivamente gerou."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP12",
        "dificuldade": "basico",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A análise crítica das estratégias publicitárias no Ensino Médio é essencial para o desenvolvimento do estudante porque:",
        "alternativas": {
            "a": "Estimula a consciência leitora sobre mecanismos persuasivos, prevenindo o consumo impulsivo e capacitando o jovem a exercer escolhas mais lúcidas e responsáveis.",
            "b": "Ensina técnicas de falsificação de etiquetas de preços de roupas em lojas de shopping center.",
            "c": "Obriga os alunos a se recusarem a comprar quaisquer produtos alimentícios em comércios de bairro.",
            "d": "Substitui todas as avaliações de literatura pela montagem de anúncios em cartolinas coloridas.",
            "e": "Proíbe os estudantes de utilizarem redes sociais e aplicativos em seus momentos de lazer pessoal."
        },
        "gabarito": "a",
        "resolucao": "Compreender os expedientes discursivos da publicidade liberta o estudante das amarras do apelo consumista automático, formando um cidadão crítico e consumidor consciente."
    },
    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40) - Aplicação Prática e Análise Contextual
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP11",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Uma criadora de conteúdo grava um vídeo em seu banheiro elogiando um creme hidratante facial e afirma: 'Gente, achei esse produtinho incrível por acaso na farmácia e comprei com meu dinheiro!'. No entanto, ao final de trinta hashtags irrelevantes, esconde a menção '#publi' em letras diminutas. Essa conduta caracteriza:",
        "alternativas": {
            "a": "Publicidade disfarçada e enganosa por omissão, violando as normas éticas do CONAR e o direito à transparência garantido pelo Código de Defesa do Consumidor.",
            "b": "Prática modelar de comunicação transparente que merece premiação em festivais de publicidade.",
            "c": "Crime de desobediência militar tipificado no código penal de segurança das fronteiras terrestres.",
            "d": "Exemplo de jornalismo investigativo independente de cobertura de saúde e bem-estar corporal.",
            "e": "Procedimento médico-hospitalar regulamentado pelo conselho regional de medicina preventiva."
        },
        "gabarito": "a",
        "resolucao": "Simular compra espontânea quando há contrato publicitário e camuflar a identificação comercial no final do texto desrespeita a regra da transparência ostensiva, caracterizando publicidade velada e enganosa."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Em um jogo digital de corrida para smartphones, os carros passam obrigatoriamente por postos de abastecimento com as cores de uma famosa rede de combustíveis, e a velocidade do veículo só atinge a potência máxima se o jogador abastecer com o etanol aditivado daquela marca. A estratégia persuasiva adotada pelo advergame consiste em:",
        "alternativas": {
            "a": "Associar o sucesso, a agilidade e a recompensa na jogabilidade à utilização dos produtos da marca, gerando atitude positiva inconsciente no consumidor.",
            "b": "Ensinar física mecânica pura e leis de termodinâmica com exercícios de cálculo de aceleração escalar.",
            "c": "Impedir os jogadores de usarem o aparelho de telefone em locais sem conexão de internet via cabo.",
            "d": "Reduzir o consumo de combustível fóssil de veículos automotores reais nas rodovias estaduais.",
            "e": "Cobrar pedágios rodoviários dos jogadores para repassar as quantias aos cofres públicos municipais."
        },
        "gabarito": "a",
        "resolucao": "Ao vincular a vitória e a alta performance no jogo ao produto da marca, o advergame constrói uma relação afetiva e positiva na mente do usuário sem a aparência de um comercial clássico."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Ao comparar um anúncio impresso de perfume em uma revista de moda com um vídeo de 'unboxing e primeiras impressões' do mesmo perfume no TikTok, nota-se que o vídeo atinge maior engajamento entre o público jovem porque:",
        "alternativas": {
            "a": "Oferece dinamismo multimodal, reações faciais espontâneas do criador, sonoridade do borrifador e interação instantânea na caixa de comentários.",
            "b": "Distribui frascos de perfume em vidro maciço gratuitamente para cada internauta que visualiza o vídeo.",
            "c": "Utiliza papel couché brilhante que exala aroma do produto mesmo através da tela de vidro do celular.",
            "d": "Possui autorização prévia por escrito do sindicato dos impressores gráficos da capital paulista.",
            "e": "É o único meio de divulgação aceito pelo regulamento do comércio eletrônico em âmbito federal."
        },
        "gabarito": "a",
        "resolucao": "O unboxing no TikTok alia linguagem audiovisual ágil, som tátil do produto e sensação de espontaneidade humana, gerando um grau de identificação muito superior ao anúncio estático impresso."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP03",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Um anúncio em vídeo de uma marca de café especial utiliza iluminação de luz dourada da manhã, mesas de madeira rústica, panos de linho cru e música suave ao fundo. Sob a perspectiva da semiótica publicitária, esses recursos visuais e sonoros têm a função de:",
        "alternativas": {
            "a": "Construir uma atmosfera de calma, autenticidade, pureza artesanal e aconchego afetivo, transferindo tais qualidades para o produto anunciado.",
            "b": "Avisar os telespectadores de que o produto contém excesso de açúcares adicionados e conservantes químicos.",
            "c": "Exibir o cálculo matemático da produtividade por hectare de terras agrícolas no interior do estado.",
            "d": "Comprovar que todos os trabalhadores da fazenda possuem diplomas de pós-graduação em agronomia.",
            "e": "Impedir que pessoas que não apreciam café assistam ao comercial veiculado na televisão."
        },
        "gabarito": "a",
        "resolucao": "Elementos não verbais como paleta de cores quentes, materiais naturais e música lenta constroem conotações de afeto, tradição e qualidade orgânica, agregando valor simbólico ao café."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Ao produzir conteúdos promocionais, influenciadores frequentemente gravam vídeos sem maquiagem pesada, com roupas caseiras e em ângulos informais. Esse recurso discursivo de construção de 'ethos' visa primordialmente:",
        "alternativas": {
            "a": "Projetar uma imagem de autenticidade e simplicidade ('gente como a gente'), desarmando as defesas críticas do seguidor que não desconfia de um amigo próximo.",
            "b": "Demonstrar incapacidade financeira para adquirir cosméticos e vestuários de qualidade superior.",
            "c": "Atender a determinações expressas de resoluções de órgãos de defesa sanitária e ambiental.",
            "d": "Comprovar que o criador de conteúdo reside em um país de clima predominantemente polar.",
            "e": "Economizar energia elétrica durante o processo de renderização e edição dos arquivos de vídeo."
        },
        "gabarito": "a",
        "resolucao": "O ethos de proximidade e imperfeição cotidiana simula espontaneidade e autenticidade, fazendo com que a indicação comercial soe como um conselho sincero de alguém em quem se pode confiar."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "O surgimento de vídeos de 'unboxing reverso' ou 'desinfluência' (deinfluencing), nos quais criadores mostram produtos caros que não valem a pena e criticam embalagens enganosas, representa:",
        "alternativas": {
            "a": "Uma resposta crítica da própria cultura digital que desafia a retórica do consumismo desenfreado e valoriza a avaliação empírica fundamentada.",
            "b": "Uma tentativa ilegal de destruir o comércio varejista tradicional para fechar empresas no país.",
            "c": "Ação coordenada de agências estatais para proibir a circulação de cosméticos importados.",
            "d": "Ataques de hackers estrangeiros com o objetivo de apagar canais de entretenimento da rede.",
            "e": "Uma campanha de propaganda política partidária voltada às eleições presidenciais."
        },
        "gabarito": "a",
        "resolucao": "O movimento de desinfluência contesta o ciclo de compras compulsivas impulsionado pela publicidade de influenciadores, restabelecendo a função crítica e informativa do relato de consumo."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A distinção entre 'marketing de influência remunerado' e o 'advocacy espontâneo de marca' (brand advocacy) reside no fato de que o advocacy espontâneo decorre de:",
        "alternativas": {
            "a": "Clientes e fãs genuínos que elogiam e defendem a marca por satisfação real com a experiência de uso, sem receber pagamento ou cumprir roteiros corporativos.",
            "b": "Contratos bilionários firmados com astros de cinema internacional para campanhas anuais mundiais.",
            "c": "Leis estaduais que obrigam todos os compradores a elogiarem os produtos que adquiriram.",
            "d": "Mensagens automáticas criadas por robôs digitais instalados em centros de dados governamentais.",
            "e": "Sorteios feitos em programas de auditório de canais de televisão aberta nas tardes de domingo."
        },
        "gabarito": "a",
        "resolucao": "Enquanto a campanha de influenciadores segue instruções contratuais e remuneração, o defensor espontâneo da marca (advocate) recomenda o produto motivado unicamente por sua experiência positiva real."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Segundo pensadores da Escola de Frankfurt, como Theodor Adorno e Max Horkheimer, a indústria cultural e a publicidade atuam de forma articulada ao fabricar 'falsas necessidades'. Esse conceito explica como:",
        "alternativas": {
            "a": "Desejos artificiais de bens supérfluos são incutidos na mente dos indivíduos como se fossem carências vitais urgentes, mantendo a engrenagem econômica do consumo em constante giro.",
            "b": "As pessoas compram apenas água e alimentos básicos e recusam qualquer outro tipo de produto manufaturado.",
            "c": "Os governos democraticamente eleitos obrigam as fábricas a produzirem mercadorias indestrutíveis.",
            "d": "A população se revolta contra os comerciais de televisão e passa a morar exclusivamente no campo.",
            "e": "Os cientistas inventam remédios que eliminam por completo a necessidade de sono da espécie humana."
        },
        "gabarito": "a",
        "resolucao": "Falsas necessidades são carências psicológicas e sociais forjadas pela publicidade para criar a sensação de incompletude no indivíduo, fazendo com que ele busque a felicidade na compra contínua de bens descartáveis."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Analise a estrutura de um post de blog corporativo de uma marca de colchões intitulado 'Por que você acorda cansado mesmo após oito horas na cama? 5 dicas para restaurar sua energia'. Essa publicação constitui típico exemplo de Inbound Marketing porque:",
        "alternativas": {
            "a": "Aborda uma dor cotidiana real do leitor, oferece orientações práticas de saúde do sono e, no final, apresenta suavemente o produto da empresa como solução tecnológica recomendada.",
            "b": "Ameaça os leitores com penalidades bancárias caso não adquiram um colchão novo em vinte e quatro horas.",
            "c": "Publica somente tabelas de preços e condições de pagamento parcelado em letras maiúsculas.",
            "d": "Exige que o leitor comprove matrícula ativa em faculdade de medicina antes de liberar o texto.",
            "e": "Trata-se de uma peça de poesia lírica do romantismo sem qualquer vínculo com atividades econômicas."
        },
        "gabarito": "a",
        "resolucao": "Ao educar o público sobre o sono saudável antes de falar do produto, o post constrói valor prévio e confiança, atraindo o cliente por meio do interesse no assunto e não pelo anúncio ostensivo."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Grandes marcas de calçados e eletrônicos investem fortunas no chamado 'unboxing experience' (embalagens com fecho magnético, papéis de seda com mensagens afetivas e fragrâncias personalizadas). O objetivo mercadológico desse investimento é:",
        "alternativas": {
            "a": "Transformar o ato físico de abrir a caixa em um acontecimento estético memorável que encante o cliente e o motive a filmar e compartilhar o momento espontaneamente nas redes.",
            "b": "Garantir que a embalagem suporte quedas de mais de cem metros de altura sem quebrar o objeto.",
            "c": "Facilitar o trabalho dos carteiros e entregadores de furgões durante o transporte das caixas.",
            "d": "Cumprir ordens judiciais de processos de recuperação judicial e falência corporativa de lojas físicas.",
            "e": "Substituir a nota fiscal impressa por cartões perfurados de papelão rígido reciclado."
        },
        "gabarito": "a",
        "resolucao": "O investimento na experiência sensorial do unboxing converte o comprador em divulgador voluntário da marca, gerando propaganda espontânea nas redes sociais pelo encanto com a embalagem."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP11",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "O Artigo 37 do Código de Defesa do Consumidor define as categorias de publicidade proibida no Brasil. Segundo o texto legal, a 'publicidade enganosa' diferencia-se da 'publicidade abusiva' porque a primeira:",
        "alternativas": {
            "a": "Contém informações inteira ou parcialmente falsas, ou omite dados essenciais, induzindo o consumidor a erro sobre as propriedades ou preços do bem.",
            "b": "Incita diretamente o público à prática de atos violentos e discriminações contra minorias sociais.",
            "c": "Desrespeita valores ecológicos e ambientais ao promover queimadas e desmatamentos ilegais.",
            "d": "Aproveita-se da fragilidade de crianças pequenas para forçá-las a quebrar aparelhos domésticos.",
            "e": "É veiculada exclusivamente em emissoras de rádio comunitárias durante a madrugada."
        },
        "gabarito": "a",
        "resolucao": "A publicidade enganosa envolve falsidade ou omissão de características do produto (induz a erro), ao passo que a abusiva atenta contra a ordem moral, segurança, infância ou meio ambiente (incita danos ou preconceitos)."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Muitas marcas têm preferido contratar 'microinfluenciadores' (perfis de dez mil a cem mil seguidores em nichos específicos) em vez de grandes celebridades com dezenas de milhões de inscritos. Essa escolha estratégica apoia-se no fato de que os microinfluenciadores:",
        "alternativas": {
            "a": "Apresentam taxas de engajamento proporcionalmente superiores, relação de confiança mais próxima e maior poder de persuasão junto a comunidades altamente segmentadas.",
            "b": "Cobram valores em moedas digitais não autorizadas pelos sistemas bancários oficiais do país.",
            "c": "Não precisam prestar contas aos órgãos de fiscalização do trabalho e da previdência social.",
            "d": "Garantem a entrega física de brindes na porta da casa de todos os seus inscritos no canal.",
            "e": "Têm permissão legal para divulgar remédios controlados sem receita médica em transmissões ao vivo."
        },
        "gabarito": "a",
        "resolucao": "Audiências menores e especializadas sentem-se mais conectadas ao criador, gerando maior taxa de conversão proporcional e diálogo autêntico do que seguidores dispersos de mega celebridades."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP11",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "No Brasil, influenciadores que utilizam apenas a abreviação em inglês '#ad' (de 'advertisement') para sinalizar postagens patrocinadas têm sido notificados pelo CONAR e por órgãos do PROCON porque:",
        "alternativas": {
            "a": "O termo em língua estrangeira não é de compreensão imediata e inequívoca para a totalidade dos consumidores brasileiros, descumprindo a clareza exigida pela lei nacional.",
            "b": "O vocábulo infringe regras de ortografia estabelecidas pelo acordo ortográfico da língua portuguesa.",
            "c": "A sigla é idêntica ao código internacional de aeroportos militares de defesa aeroespacial.",
            "d": "A legislação brasileira proíbe expressamente o aprendizado de idiomas estrangeiros em escolas.",
            "e": "O uso de duas letras no teclado causa superaquecimento nas placas de memória dos computadores."
        },
        "gabarito": "a",
        "resolucao": "Para cumprir o dever de informação, a sinalização comercial deve ser clara ao público local em sua língua materna (`#publicidade` ou `#publi`), não bastando termos estrangeiros que possam passar despercebidos."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A transformação de datas comemorativas afetivas (Dia das Mães, Dia dos Pais, Dia dos Namorados) em calendários de liquidação publicitária nas redes sociais ilustra o processo sociocultural de:",
        "alternativas": {
            "a": "Mercantilização das relações afetivas, no qual a demonstração de afeto, gratidão ou amor passa a ser condicionada socialmente à compra e oferta de bens materiais.",
            "b": "Fortalecimento exclusivo das celebrações religiosas medievais sem qualquer relação com compras de presentes.",
            "c": "Substituição completa do dinheiro em espécie por poemas líricos manuscritos pelos filhos.",
            "d": "Extinção dos laços familiares motivada pelo uso de aparelhos de telefone celular inteligente.",
            "e": "Obrigatoriedade de realizar exames de DNA antes de presentear parentes próximos em aniversários."
        },
        "gabarito": "a",
        "resolucao": "A mercantilização do afeto converte sentimentos e laços humanos em imperativos de consumo: quem ama deve presentear, transformando o carinho em métrica de valor monetário do presente."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "As transmissões de 'Live Commerce' (ou 'lives de compras') combinam recursos audiovisuais de programas de auditório, demonstração prática ao vivo e gatilhos de escassez (como contadores regressivos na tela: 'últimas 10 unidades por apenas 3 minutos!'). O efeito persuasivo dessa estratégia baseia-se em:",
        "alternativas": {
            "a": "Induzir o consumidor à urgência psicológica e à decisão por impulso, diminuindo o tempo de reflexão crítica antes da efetivação do pagamento.",
            "b": "Permitir que o cliente compare calmamente os preços de todas as lojas concorrentes durante meses.",
            "c": "Obrigar o comprador a ler integralmente as quatrocentas páginas do código tributário nacional.",
            "d": "Ensinar técnicas de costura industrial e corte de tecidos sintéticos em alta velocidade.",
            "e": "Garantir que nenhum internauta realize compras no comércio eletrônico após as vinte e duas horas."
        },
        "gabarito": "a",
        "resolucao": "Ao aliar a interação calorosa do apresentador ao gatilho de escassez temporal e limite de estoque, o live commerce gera ansiedade de perda (urgência), forçando a compra precipitada."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP05",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Marcas de vestuário urbano frequentemente divulgam lançamentos denominados 'drops', caracterizados por tiragens pequenas anunciadas de surpresa com contagem regressiva nas redes. Essa técnica discursiva ancora-se no valor de signo da:",
        "alternativas": {
            "a": "Exclusividade e distinção social, fazendo com que o consumidor pague mais caro pela sensação de pertencimento a um seleto grupo que conseguiu adquirir a peça.",
            "b": "Durabilidade infinita do tecido que jamais rasgará ou perderá a cor ao longo de gerações.",
            "c": "Economia de escala fabril voltada a produzir agasalhos populares de baixo custo para o inverno.",
            "d": "Isenção tributária assegurada por acordos bilaterais de livre comércio entre países vizinhos.",
            "e": "Facilidade de doação das roupas para instituições de caridade e abrigos municipais."
        },
        "gabarito": "a",
        "resolucao": "A lógica do 'drop' explora a escassez artificial para conferir prestígio social imediato: vestir uma peça cobiçada e esgotada comunica status e diferenciação perante os pares."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP11",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Segundo o Código Brasileiro de Autorregulamentação Publicitária do CONAR, a 'publicidade comparativa' (na qual uma marca confronta seu produto com o do concorrente) é lícita e permitida desde que:",
        "alternativas": {
            "a": "Seja baseada em comprovações objetivas e verificáveis, adote respeito ético e não promova a depreciação ou o ridículo desleal da marca rival.",
            "b": "Utilize xingamentos pessoais e ofensas verbais contra os donos da empresa concorrente.",
            "c": "Proíba os consumidores de comprarem os produtos concorrentes por meio de ameaças físicas.",
            "d": "Seja divulgada apenas em folhetos anônimos deixados debaixo de portas residenciais à noite.",
            "e": "Oculte totalmente o nome e a marca da empresa anunciante durante todo o comercial."
        },
        "gabarito": "a",
        "resolucao": "A comparação entre produtos é legítima se fundamentada em dados técnicos demonstráveis (como autonomia de bateria ou concentração de ativos), sem descambar para o desrespeito ou a difamação desleal."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Comerciais de cosméticos e produtos capilares utilizam com frequência expressões pseudo-científicas como 'complexo biotécnico celular reconstrutor' ou 'moléculas vetorizadas de queratina pura'. No plano da retórica persuasiva aristotélica, esse recurso atua como:",
        "alternativas": {
            "a": "Um apelo à autoridade da ciência (logos) para revestir o anúncio de um efeito de verdade e credibilidade técnica, deslumbrando o consumidor leigo.",
            "b": "Uma tentativa intencional de ensinar farmacologia para alunos de cursos técnicos de química.",
            "c": "Uma confissão pública de que o produto não possui qualquer efeito benéfico aos cabelos.",
            "d": "Uma exigência de conselhos de fiscalização sanitária para impedir a venda em drogarias.",
            "e": "Um recurso poético de rima consoante característico de canções populares sertanejas."
        },
        "gabarito": "a",
        "resolucao": "O vocabulário técnico-científico atua como argumento de autoridade na retórica comercial, transmitindo a ilusão de eficácia laboratorial comprovada para legitimar o valor cobrado pelo cosmético."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP12",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A prática denominada 'Greenwashing' (maquiagem verde) na comunicação publicitária contemporânea ocorre quando uma empresa:",
        "alternativas": {
            "a": "Divulga amplamente selos ecológicos vagos ou pequenas ações ambientais superficiais para ocultar impactos poluentes graves de sua cadeia de produção real.",
            "b": "Planta milhões de árvores nativas em áreas degradadas sem jamais divulgar o fato na imprensa.",
            "c": "Pinta os veículos de sua frota de transporte com tinta verde para homenagear times de futebol.",
            "d": "Reduz comprovadamente a zero as emissões de carbono de todas as suas fábricas industriais.",
            "e": "Substitui computadores por folhas de bananeira em seus escritórios corporativos centrais."
        },
        "gabarito": "a",
        "resolucao": "O greenwashing consiste na apropriação oportunista de discursos sustentáveis para forjar uma reputação ecológica positiva que não corresponde às práticas produtivas predatórias reais da corporação."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP11",
        "dificuldade": "intermediario",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Diante da recente proliferação de influenciadores digitais que promovem jogos de azar clandestinos e esquemas de apostas fraudulentas em suas redes, a jurisprudência e o Ministério Público brasileiro têm firmado o entendimento de que os influenciadores:",
        "alternativas": {
            "a": "Podem responder solidariamente civil e criminalmente pelos prejuízos causados aos seguidores, uma vez que obtêm ganho financeiro direto ao induzir o público ao erro.",
            "b": "São considerados judicialmente incapazes e não possuem responsabilidade sobre seus atos públicos.",
            "c": "Estão totalmente protegidos pela imunidade diplomática conferida aos embaixadores estrangeiros.",
            "d": "Não recebem qualquer tipo de notificação judicial caso possuam mais de um milhão de seguidores.",
            "e": "Ficam isentos de responsabilidade se alegarem que não sabiam ler os contratos que assinaram."
        },
        "gabarito": "a",
        "resolucao": "Ao lucrar com a indicação de fraudes e emprestar sua imagem pública de credibilidade para induzir pessoas à perda financeira, o influenciador integra a cadeia de consumo e responde pelos danos provocados."
    },
    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Análise Crítica e Situações-Problema
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A cibercultura acelerou o borramento das fronteiras discursivas entre informação jornalística, entretenimento e publicidade mercadológica. Essa hibridização de gêneros textuais gera para o leitor contemporâneo o desafio crítico de:",
        "alternativas": {
            "a": "Decodificar as intenções persuasivas ocultas sob formatos aparentemente neutros ou recreativos, evitando tomar relatos patrocinados como verdades objetivas.",
            "b": "Memorizar o nome de todos os apresentadores de telejornais matutinos e vespertinos.",
            "c": "Proibir que emissoras de televisão aberta exibam telenovelas e filmes de ficção científica.",
            "d": "Acreditar piamente que toda mensagem com belas imagens fotográficas visa ao bem-estar do cidadão.",
            "e": "Substituir o aprendizado de gramática pelo treinamento de redação de bulas de medicamentos genéricos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o fenômeno da hibridização discursiva: publieditoriais, publicidade nativa e publiposts adotam a estética do jornalismo ou do relato íntimo para contornar a desconfiança natural do público.\n- **Etapa 2:** Reconhecer a exigência cognitiva: cabe ao leitor letrado examinar a enunciação, identificar marcas de patrocínio e avaliar criticamente os interesses comerciais em jogo antes de validar o discurso."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Na teoria social de Jean Baudrillard em 'A Sociedade de Consumo', a posse de mercadorias de grife exibidas em redes sociais atua como um 'código de diferenciação social'. Esse processo expressa que o consumo contemporâneo:",
        "alternativas": {
            "a": "Opera como um sistema de signos no qual os objetos são adquiridos primordialmente para demarcar posições de prestígio, poder e hierarquia entre as classes sociais.",
            "b": "Busca unicamente saciar necessidades metabólicas fundamentais de nutrição, hidratação e repouso físico.",
            "c": "Elimina todas as desigualdades econômicas entre os cidadãos por meio da distribuição gratuita de vestuário.",
            "d": "É determinado exclusivamente por ordens de comitês governamentais de planejamento central.",
            "e": "Ocorre de maneira idêntica e sem qualquer variação simbólica em todas as tribos humanas da história."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a abordagem semiótica de Baudrillard: na sociedade moderna, o valor de uso funcional é subsumido pelo valor de signo; consome-se a significação social do bem.\n- **Etapa 2:** Analisar a estratificação simbólica: ostentar produtos em fotos e vídeos de redes sociais funciona como exibição de status, reforçando fronteiras visíveis de exclusividade e distinção de classe."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP11",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Canais infantis de compartilhamento de vídeos que realizam encenações lúdicas para abrir dezenas de brinquedos de uma mesma marca têm sido alvo de ações judiciais de proteção à infância. O dilema ético e legal envolvido reside no fato de que:",
        "alternativas": {
            "a": "A simulação de brincadeira espontânea desarmada atinge crianças em fase de formação psicológica, que não compreendem a intenção comercial e passam a exigir as compras dos responsáveis.",
            "b": "Os brinquedos exibidos nos vídeos são feitos com ligas de ferro fundido pesadas e perigosas.",
            "c": "As filmagens exigem a interrupção obrigatória das aulas regulares de todas as escolas da região.",
            "d": "A internet proíbe formalmente que pessoas com menos de dezoito anos assistam a desenhos animados.",
            "e": "Os fabricantes de brinquedos não pagam os salários de seus funcionários em moeda corrente nacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar o estágio de desenvolvimento infantil: crianças pequenas não diferenciam ficção lúdica de persuasão publicitária, absorvendo a mensagem como uma recomendação amigável irresistível.\n- **Etapa 2:** Identificar a abusividade jurídica: o ordenamento jurídico brasileiro (ECA e Código de Defesa do Consumidor) proíbe explorar essa vulnerabilidade para transformar a criança em promotora de vendas dentro de seu próprio lar."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP11",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Ao analisar a responsabilidade jurídica dos influenciadores digitais na divulgação de produtos de saúde sem registro sanitário ou investimentos financeiros fraudulentos, os tribunais brasileiros têm aplicado o princípio da 'boa-fé objetiva e dever de checagem prévia', estabelecendo que:",
        "alternativas": {
            "a": "O influenciador tem a obrigação de verificar a legalidade e a idoneidade da empresa patrocinadora antes de recomendá-la, respondendo por perdas e danos se agir com leviandade.",
            "b": "O criador de conteúdo digital jamais pode ser punido por qualquer declaração feita em seus vídeos pessoais.",
            "c": "A responsabilidade civil recai exclusivamente sobre as empresas fabricantes dos microchips de celulares.",
            "d": "Os seguidores lesados devem ser presos por terem confiado em publicações veiculadas na internet.",
            "e": "Basta que o influenciador publique uma retratação cômica para anular automaticamente todas as perdas financeiras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a figura do influenciador no mercado: ele atua como parceiro comercial profissional e aufere lucros relevantes ao transferir sua credibilidade para a marca anunciada.\n- **Etapa 2:** Aplicar a responsabilidade solidária: o dever de boa-fé exige cautela mínima de verificação; recomendar golpes ou substâncias ilegais de modo negligente gera o dever de indenizar as vítimas lesadas."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A retórica publicitária contemporânea apropriou-se intensamente de termos originários de movimentos sociais e emancipatórios, tais como 'autocuidado', 'empoderamento' e 'amor-próprio'. Do ponto de vista da crítica discursiva, essa apropriação caracteriza-se por:",
        "alternativas": {
            "a": "Esvaziar o sentido coletivo e político original das lutas sociais, reduzindo bandeiras de emancipação à compra individualizada de produtos cosméticos e terapias pagas.",
            "b": "Fortalecer a atuação sindical de trabalhadores rurais sem-terra em disputas por reforma agrária.",
            "c": "Transformar todas as lojas de departamento em cooperativas autogeridas por consumidores populares.",
            "d": "Proibir que empresas capitalistas obtenham lucros na venda de sabonetes e perfumes.",
            "e": "Garantir o acesso público universal a consultas médicas hospitalares em todos os municípios."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a cooptação mercadológica: conceitos criados no âmbito da saúde mental coletiva e das lutas feministas são capturados pelas agências de publicidade.\n- **Etapa 2:** Desvelar a redução consumista: ao associar 'empoderamento' à compra de um batom ou tratamento estético caro, a publicidade despolitiza a causa, transformando direitos coletivos em atos de consumo privado."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A expansão de 'Advergames' imersivos em plataformas virtuais de jogos e no metaverso coloca em relevo uma transformação na cognição dos jogadores: o fenômeno da 'absorção lúdica da mensagem de marca'. Esse efeito manifesta-se quando:",
        "alternativas": {
            "a": "A experiência de jogo é tão envolvente que o usuário internaliza os valores e produtos da marca sem ativar seus filtros de defesa crítica contra a persuasão publicitária.",
            "b": "O computador trava repetidamente devido ao peso gráfico excessivo do motor de renderização tridimensional.",
            "c": "O jogador desiste completamente de jogar e passa a ler dicionários impressos em bibliotecas públicas.",
            "d": "Os regulamentos de competições profissionais de e-sports proíbem o uso de monitores de vídeo coloridos.",
            "e": "As empresas de jogos devolvem todo o dinheiro gasto pelos usuários durante as partidas online."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Avaliar a imersão nos jogos digitais: ao vivenciar o estado de fluxo (flow), a atenção do jogador foca exclusivamente nas metas da partida, baixando a guarda reflexiva.\n- **Etapa 2:** Identificar a penetração da marca: como a logomarca e o produto são instrumentos de sobrevivência ou vitória no próprio jogo, o consumidor assimila uma resposta afetiva favorável à marca de modo quase imperceptível."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP11",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "O debate contemporâneo em torno do 'sharenting comercial' (exposição contínua da vida de bebês e crianças pelos próprios pais nas redes para fins publicitários) aponta uma grave colisão entre:",
        "alternativas": {
            "a": "O direito da criança à privacidade, à imagem e ao desenvolvimento livre e a mercantilização precoce de sua intimidade para a geração de renda familiar.",
            "b": "A necessidade de vacinação infantil gratuita e as exportações industriais de brinquedos plásticos.",
            "c": "Os horários de funcionamento das creches municipais e as regras de trânsito em rodovias federais.",
            "d": "O ensino de língua portuguesa em creches e os contratos de transporte aéreo internacional de carga.",
            "e": "A compra de mamadeiras em farmácias e as diretrizes curriculares do ensino superior em direito."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a hipervulnerabilidade infantil: a criança pequena não tem como consentir com a exposição permanente de sua vida privada na internet perante milhões de estranhos.\n- **Etapa 2:** Apontar o abuso mercantil: transformar momentos espontâneos de crescimento (banho, choro, desfralde) em peças publicitárias para patrocinadores viola os princípios basilares do Estatuto da Criança e do Adolescente."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A retórica do influenciador digital apoia-se no paradoxo da 'autenticidade encenada' (staged authenticity). Esse paradoxo discursivo define-se pela tensão entre:",
        "alternativas": {
            "a": "A necessidade de parecer espontâneo, íntimo e genuíno para manter o engajamento dos fãs e a obrigação de cumprir roteiros comerciais rígidos exigidos pelos patrocinadores.",
            "b": "O uso de microfones profissionais de estúdio e a gravação de vídeos em praças públicas de cidades históricas.",
            "c": "A leitura de notícias reais em jornais de grande circulação e o estudo de línguas clássicas orientais.",
            "d": "A prática de exercícios físicos em academias de ginástica e o respeito às normas de proteção ao consumidor.",
            "e": "A velocidade de digitação em teclados mecânicos e a conservação de edifícios tombados pelo patrimônio histórico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a base de autoridade do influenciador: o público o segue porque busca algo 'real' e não roteirizado, diferente das atrizes de comerciais clássicos.\n- **Etapa 2:** Desvelar a contradição estrutural: para monetizar, ele precisa assinar contratos com diretrizes fechadas de texto e ângulos; sua habilidade profissional consiste justamente em fingir que o roteiro pago é uma ideia nascida na hora."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP11",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A veiculação ostensiva de publicidade de plataformas de apostas online ('bets') e jogos eletrônicos predatórios por celebridades e influenciadores digitais tem gerado forte preocupação em educadores e economistas devido ao:",
        "alternativas": {
            "a": "Risco de endividamento precoce de jovens, ilusão de ganhos financeiros fáceis e desenvolvimento de transtorno do jogo patológico (ludopatia) estimulados pela normalização do vício nas redes.",
            "b": "Fato de que as plataformas de apostas utilizam gráficos em preto e branco que estragam as telas de televisores.",
            "c": "Aumento repentino do preço dos bilhetes de loteria impressos vendidos em agências lotéricas da Caixa.",
            "d": "Fim definitivo das competições de futebol profissional no continente sul-americano.",
            "e": "Obrigação legal de todos os apostadores realizarem doações de sangue antes de cada aposta realizada."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a estratégia persuasiva: influenciadores exibem telas com lucros vultosos simulados para induzir os jovens a crerem que apostar é uma rota viável de renda rápida.\n- **Etapa 2:** Identificar as consequências psicossociais: a promoção irresponsável gera superendividamento de famílias vulneráveis e dependência psicológica, violando princípios éticos da publicidade responsável."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Ao comparar o modelo clássico de publicidade invasiva com o Inbound Marketing (Marketing de Atração), teóricos da comunicação ressaltam uma mudança profunda na postura do consumidor: no Inbound Marketing, o consumidor:",
        "alternativas": {
            "a": "Procura voluntariamente a marca e entrega seus dados de contato (como nome e e-mail) em troca de conteúdos informativos, tornando-se participante ativo no próprio processo de nutrição comercial.",
            "b": "Bloqueia totalmente o acesso à internet e passa a comunicar-se apenas por telégrafos elétricos manuais.",
            "c": "Fica impedido por decisão da Justiça Federal de visitar páginas de compras de livros e periódicos.",
            "d": "Exige que as empresas enviem correspondências manuscritas para sua residência a cada três dias.",
            "e": "Recusa qualquer tipo de leitura em telas digitais, priorizando unicamente gravações em fita cassete."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a ruptura com o modelo intrusivo: na propaganda tradicional, o comercial interrompe o filme que a pessoa queria ver; no Inbound, a pessoa quer ver o conteúdo educativo produzido pela empresa.\n- **Etapa 2:** Reconhecer a troca consentida: ao baixar um e-book ou assistir a um tutorial relevante, o usuário autoriza o diálogo com a marca, estabelecendo um relacionamento comercial baseado em valor percebido."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A chamada 'Economia dos Criadores' (Creator Economy) apresenta aos jovens que ingressam no mercado de trabalho digital um cenário de precarização laboral marcado por:",
        "alternativas": {
            "a": "Pressão psicológica contínua por produção ininterrupta de conteúdos, dependência opaca dos algoritmos para obter alcance e ausência de direitos trabalhistas tradicionais.",
            "b": "Garantia estatal de aposentadoria integral após cinco anos de publicação regular de vídeos no YouTube.",
            "c": "Jornadas de trabalho fixas de quatro horas semanais fiscalizadas rigorosamente pelo Ministério do Trabalho.",
            "d": "Fornecimento gratuito de computadores quânticos de última geração para todos os criadores inscritos.",
            "e": "Estabilidade absoluta de remuneração financeira independentemente da quantidade de visualizações obtidas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o modelo de trabalho nas plataformas: os criadores arcam com todos os custos de produção, estresse e risco de imagem, submetendo-se à instabilidade das métricas algorítmicas.\n- **Etapa 2:** Desmistificar a narrativa de facilidade: embora vendido como ocupação glamorosa e autônoma, o ofício de influenciador é desprovido de rede de proteção social e submetido à exploração contínua da atenção e da energia pessoal."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A apropriação de pautas de diversidade étnico-racial, de gênero e corporal em campanhas publicitárias de grandes marcas globais gera debates intensos na sociedade civil. O termo 'Social Washing' (maquiagem social) é empregado para criticar as marcas quando:",
        "alternativas": {
            "a": "Utilizam corpos e causas plurais apenas como recurso estético para valorizar sua imagem de mercado, sem promover equidade salarial ou cargos de liderança para esses grupos em sua estrutura interna real.",
            "b": "Contratam exclusivamente diretores de cinema premiados em festivais internacionais para gravar comerciais.",
            "c": "Doam cem por cento de seus lucros anuais líquidos para programas de reflorestamento da Mata Atlântica.",
            "d": "Proíbem que pessoas brancas trabalhem em seus departamentos de contabilidade e finanças corporativas.",
            "e": "Aumentam os preços de todos os seus produtos em dez vezes para afastar consumidores de baixa renda."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a tática de marketing social: marcas exibem propagandas progressistas e inclusivas para atrair o público jovem e construir capital reputacional de vanguarda.\n- **Etapa 2:** Desvelar a incoerência corporativa: se as práticas de governança interna da empresa não refletem inclusão real (ausência de negros e mulheres na diretoria, discrepâncias salariais), a campanha configura mera fachada oportunista."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Agências de publicidade têm aplicado técnicas de 'Neuromarketing' e rastreamento ocular (eye-tracking) na montagem de vídeos de unboxing e anúncios digitais. A finalidade científica dessa aplicação é:",
        "alternativas": {
            "a": "Mapear as reações cerebrais inconscientes e os pontos exatos de fixação visual do espectador para desenhar embalagens e posicionar logotipos que maximizem o impulso de compra.",
            "b": "Curar doenças neurológicas congênitas por meio de estimulação visual com feixes de luz estroboscópica.",
            "c": "Avaliar o nível de memória de curto prazo de estudantes que se preparam para olimpíadas de astronomia.",
            "d": "Substituir óculos de grau por filtros digitais instalados nas câmeras de aparelhos móveis.",
            "e": "Descobrir as senhas bancárias dos clientes medindo a dilatação da pupila em compras virtuais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Entender o neuromarketing: une neurociência e comunicação para mensurar respostas biométricas (frequência cardíaca, dilatação pupilar, trajeto dos olhos na tela) diante de estímulos visuais.\n- **Etapa 2:** Analisar a finalidade de otimização persuasiva: ao descobrir o que atrai a atenção involuntária, os criadores desenham cenas milimetricamente planejadas para despertar desejo antes de qualquer reflexão consciente do leitor."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP05",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Muitas páginas de comércio eletrônico utilizam contadores regressivos fictícios ('Esta oferta expira em 04 minutos!') e notificações simuladas ('12 pessoas de sua cidade acabaram de comprar este produto!'). Essas táticas discursivas exploram a síndrome do FOMO (Fear of Missing Out), cujo efeito cognitivo consiste em:",
        "alternativas": {
            "a": "Ativar a ansiedade social do indivíduo pelo receio de ser excluído de uma oportunidade única, forçando uma decisão rápida e impensada de pagamento.",
            "b": "Incentivar o consumidor a economizar dinheiro para realizar investimentos em poupança de longo prazo.",
            "c": "Garantir que todas as transações financeiras sejam auditadas por tribunais de contas governamentais.",
            "d": "Avisar os internautas de que os servidores da internet serão desligados para manutenção periódica.",
            "e": "Ensinar conceitos de contabilidade financeira para os compradores cadastrados no portal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o gatilho da aversão à perda: o cérebro humano teme mais a perda de uma chance percebida como imperdível do que o custo do dinheiro gasto.\n- **Etapa 2:** Analisar a manipulação de escassez: criar relógios falsos de expiração é uma prática antiética que explora a vulnerabilidade emocional do usuário para impedir a deliberação racional do orçamento pessoal."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP11",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "No ecossistema de memes e paródias de redes sociais, surge frequentemente o conflito jurídico entre o 'direito à paródia e liberdade artística' e o 'aproveitamento parasitário de marca alheia'. A jurisprudência brasileira estabelece que a paródia é legítima quando:",
        "alternativas": {
            "a": "Possui finalidade humorística, cultural ou crítica evidente, não induz o público a confusão com o produto original e não visa a desviar clientela para obter enriquecimento comercial ilícito.",
            "b": "Copia integralmente a fórmula química de refrigerantes famosos para vendê-los em garrafas sem rotulagem.",
            "c": "Utiliza logotipos de concorrentes para publicar mentiras que destruam a fábrica da empresa rival.",
            "d": "É divulgada apenas por pessoas que comprovem registro profissional de ator cômico de teatro de revista.",
            "e": "Exclui qualquer menção a nomes de empresas que possuam filiais em capitais do litoral brasileiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diferenciar criação cultural de oportunismo comercial: a legislação protege a manifestação do humor e a livre criação artística (artigo 47 da Lei de Direitos Autorais), desde que não haja difamação nem intenção dolosa de prejudicar a honra do autor original.\n- **Etapa 2:** Reprimir a concorrência desleal: se uma empresa rival disfarça sua publicidade sob a capa de meme com o intuito de roubar mercado ou ridicularizar sem fundamento técnico o adversário, comete ilícito civil passível de reparação indenizatória."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP03",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "O fenômeno discursivo da 'mercantilização da vulnerabilidade' ocorre nas redes sociais quando criadores de conteúdo utilizam momentos reais de luto familiar, diagnósticos de enfermidades ou crises emocionais como:",
        "alternativas": {
            "a": "Ganchos emotivos hiperestimulados para elevar índices de engajamento e, logo em seguida, introduzir um publipost de vitaminas, cursos ou cosméticos associados à superação.",
            "b": "Oportunidades solenes para incentivar a doação anônima de órgãos humanos para transplantes públicos.",
            "c": "Mecanismos para ensinar técnicas de escrita lírica elegíaca típica da poesia neoclássica do arcadismo.",
            "d": "Formas de renunciar voluntariamente a todas as parcerias comerciais e patrocínios corporativos futuros.",
            "e": "Iniciativas para transferir o controle de suas redes sociais para os conselhos regionais de psicologia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a lógica de engajamento do sofrimento: relatos de dor, perda e fragilidade pessoal geram fortes ondas de solidariedade, compartilhamento e comentários empáticos de seguidores.\n- **Etapa 2:** Desvelar a conversão comercial predatória: transformar a comoção pública em alavanca para vender um produto na sequência rompe o pacto ético de confiança com a audiência, reduzindo o sentimento humano a mero insumo monetizável."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP11",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "Ao discutir a eficácia do sistema de regulação publicitária no Brasil, analistas do direito do consumidor debatem os limites da autorregulação privada exercida pelo CONAR em relação à regulação estatal do PROCON e do Ministério Público. Essa discussão evidencia que a autorregulação:",
        "alternativas": {
            "a": "Apresenta grande agilidade técnica, mas carece de poder de coerção penal e de aplicação de multas pecuniárias estatais, exigindo a atuação integrada com os órgãos públicos da lei.",
            "b": "Substitui totalmente o poder judiciário brasileiro e os tribunais constitucionais em matéria de consumo.",
            "c": "Só possui validade jurídica para peças publicitárias veiculadas em jornais impressos do século passado.",
            "d": "Impede que os consumidores insatisfeitos ingressem com ações judiciais individuais de reparação civil.",
            "e": "É mantida exclusivamente com recursos orçamentários arrecadados por impostos federais diretos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a natureza do CONAR: é um órgão civil voluntário criado pelo próprio mercado publicitário para julgar desvios éticos com rapidez (recomendando alteração ou suspensão de anúncios).\n- **Etapa 2:** Identificar a necessidade da tutela estatal: por não ser um tribunal estatal, o CONAR não pode impor indenizações nem aplicar sanções criminais; por isso, a repressão a fraudes em ambientes digitais requer a força de império do Ministério Público e dos órgãos de defesa do consumidor."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A criação de 'influenciadores virtuais gerados por computação gráfica e inteligência artificial' (como a Lu do Magalu ou perfis virtuais hiper-realistas de moda) inaugura um novo estágio na publicidade contemporânea porque:",
        "alternativas": {
            "a": "Permite às corporações controle absoluto sobre a mensagem, eliminando riscos de escândalos pessoais humanos e programando respostas milimetricamente ajustadas às metas de venda.",
            "b": "Reduz a zero a necessidade de conexões de internet nos telefones celulares de todos os consumidores.",
            "c": "Obriga os cidadãos reais a se vestirem de acordo com as cores do computador que desenhou a imagem.",
            "d": "Extingue todas as leis trabalhistas do setor industrial em decorrência de acordos com robôs digitais.",
            "e": "Impede que empresas comerciais vendam seus produtos para pessoas que não tenham cursos de robótica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a vantagem corporativa do avatar virtual: não adoece, não envelhece, não se envolve em polêmicas espontâneas e fala exatamente o que o departamento de marketing aprova no roteiro.\n- **Etapa 2:** Identificar os desafios éticos: esses personagens simulam sentimentos, empatia e rotinas humanas que não vivenciam, exigindo do leitor discernimento redobrado para não personificar um algoritmo corporativo de vendas."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP11",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "A legislação brasileira impõe rígidas restrições de horários e advertências sanitárias obrigatórias à publicidade de bebidas alcoólicas na televisão aberta. Para contornar essas barreiras legais tradicionais, as marcas de bebidas passaram a investir pesadamente em:",
        "alternativas": {
            "a": "Patrocínios indiretos de transmissões ao vivo de shows de música na internet e contratação de influenciadores em viagens festivas, explorando a menor fiscalização do ambiente online.",
            "b": "Distribuição de garrafas de vinho em feiras de ciências escolares para crianças do ensino fundamental.",
            "c": "Publicação de poemas parnasianos sobre a antiguidade greco-romana em jornais de circulação restrita.",
            "d": "Construção de hospitais públicos de atendimento a queimaduras em cidades do interior do país.",
            "e": "Doação de instrumentos musicais de percussão para bandas de marcha de instituições de caridade."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a fuga regulatória para o meio digital: as transmissões online e as redes sociais funcionam muitas vezes como terra sem fronteiras onde a fiscalização da publicidade de álcool é mais frouxa do que nas concessões públicas de TV aberta.\n- **Etapa 2:** Avaliar a repercussão social: associar o consumo de álcool à descontração festiva de jovens celebridades nas redes sem as devidas travas sanitárias expõe adolescentes precocemente aos riscos do consumo precoce de substâncias."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP12",
        "dificuldade": "dificil",
        "objeto": "publicidade-digital-advergame-unboxing-influenciadores",
        "enunciado": "No projeto pedagógico da BNCC para a área de Linguagens no Ensino Médio, o letramento crítico diante dos textos publicitários contemporâneos é compreendido como competência indispensável para a cidadania porque:",
        "alternativas": {
            "a": "Capacita o estudante a compreender as engrenagens de sedução simbólica do mercado, promovendo a autonomia ética, a defesa de seus direitos de consumidor e o compromisso com um futuro sustentável.",
            "b": "Ensina os jovens a desenhar anúncios comerciais em programas de edição de fotos para abrir agências privadas de publicidade.",
            "c": "Obriga os concluintes do ensino secundário a decorarem o código tributário municipal antes de fazerem compras a prazo.",
            "d": "Exige que os estudantes doem todos os seus bens eletrônicos para instituições estatais de patrimônio histórico.",
            "e": "Proíbe de modo irrevogável o acesso de adolescentes a plataformas de streaming de música e vídeo na internet."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Integrar as dimensões formativas da BNCC: ler publicidade criticamente não é apenas identificar figuras de linguagem isoladas, mas compreender como a linguagem molda desejos, identidades e estilos de vida.\n- **Etapa 2:** Afirmar a emancipação cidadã: o jovem leitor que decodifica o apelo publicitário resiste à pressão consumista desenfreada, protege seu orçamento e adota padrões de consumo conscientes e ecologicamente responsáveis."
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
    print(f"Distribuição de Gabarito Cap 34: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "Publicidade Contemporânea: Marketing de Conteúdo, Advergames, Unboxing e a Retórica dos Influenciadores"')
    md.append('ebook_fonte: "em-lp-c34-obj1-publicidade-digital-advergame-unboxing-influenciadores.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP03, EM13LP05, EM13LP11, EM13LP12"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: Publicidade Contemporânea: Marketing de Conteúdo, Advergames, Unboxing e a Retórica dos Influenciadores")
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
    md.append("- BAUDRILLARD, Jean. *A Sociedade de Consumo*. Tradução de Artur Morão. Lisboa: Edições 70, 2008.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CARRASCOZA, João Anzanello. *A Evolução do Texto Publicitário: A Associação de Palavras como Elemento de Sedução na Publicidade*. 5. ed. São Paulo: Futura, 2004.")
    md.append("- CONSELHO NACIONAL DE AUTORREGULAMENTAÇÃO PUBLICITÁRIA (CONAR). *Guia de Publicidade por Influenciadores Digitais*. São Paulo: CONAR, 2021.")
    md.append("- SANTAELLA, Lúcia. *Semiótica Aplicada*. São Paulo: Cengage Learning, 2012.")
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
    draft_path = "temp_draft_lp_em_c34.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-34-publicidade-contemporanea-persuasao/ebooks/em-lp-c34-obj1-publicidade-digital-advergame-unboxing-influenciadores-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n🏆 SUCESSO: Capítulo 34 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

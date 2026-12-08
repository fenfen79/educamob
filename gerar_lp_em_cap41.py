# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 41: O Quinhentismo no Brasil: Literatura de Viagem, Crônicas da Conquista e a Catequese de José de Anchieta
Objeto de Conhecimento: O Quinhentismo no Brasil: Literatura de Viagem, Crônicas da Conquista e a Catequese de José de Anchieta
E-book Fonte: em-lp-c41-obj1-quinhentismo-caminha-gandavo-anchieta.md
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis)
Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0
"""

import subprocess
import re

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Foco: Identificação direta, conceitos primários da Literatura de Informação e Catequese.
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A produção textual produzida no Brasil durante o século XVI (1500 a 1601) divide-se fundamentalmente em duas grandes vertentes denominadas:",
        "alternativas": {
            "a": "Literatura de Informação (ou dos viajantes) e Literatura de Catequese (ou dos jesuítas).",
            "b": "Literatura de Cordel nordestino e Teatro de Vanguarda modernista.",
            "c": "Romance Naturalista determinista e Poesia Parnasiana de sonetos.",
            "d": "Contos de Fadas infantis e Crônicas de Humor jornalístico urbano.",
            "e": "Novelas de Cavalaria medievais e Farsas satíricas vicentinas."
        },
        "gabarito": "a",
        "resolucao": "O Quinhentismo brasileiro é composto pela Literatura de Informação (relatos de cronistas e navegadores) e pela Literatura de Catequese (textos religiosos dos padres da Companhia de Jesus)."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O documento inaugural redigido em 1º de maio de 1500, considerado tradicionalmente como a 'certidão de nascimento' documental e literária do Brasil, é:",
        "alternativas": {
            "a": "A Carta de Pero Vaz de Caminha ao rei D. Manuel I.",
            "b": "O Tratado da Terra do Brasil de Pero de Magalhães Gandavo.",
            "c": "O Auto de São Lourenço do Padre José de Anchieta.",
            "d": "A Primeira Constituição Republicana do Brasil de 1891.",
            "e": "O Manifesto Antropófago de Oswald de Andrade."
        },
        "gabarito": "a",
        "resolucao": "A Carta de Caminha relata o primeiro contato oficial da frota de Pedro Álvares Cabral com a terra e com os habitantes nativos em Porto Seguro."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Pero Vaz de Caminha desempenhava na armada de Pedro Álvares Cabral a função profissional de:",
        "alternativas": {
            "a": "Escrivão oficial encarregado do registro documental da viagem.",
            "b": "Capitão-mor com poderes militares absolutos sobre as caravelas.",
            "c": "Sacerdote jesuíta líder da evangelização de povos gentios.",
            "d": "Médico cirurgião encarregado de combater epidemias tropicais.",
            "e": "Cartógrafo desenhista de mapas astronômicos celestes."
        },
        "gabarito": "a",
        "resolucao": "Caminha era o escrivão da feitoria que seria fundada na Índia; cabia a ele registrar fielmente ao rei D. Manuel os acontecimentos e o achamento da nova terra."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Na descrição dos corpos dos povos indígenas em Porto Seguro, Caminha assinala com espanto e curiosidade a característica de que:",
        "alternativas": {
            "a": "Andavam totalmente nus, sem vergonha ou malícia, exibindo corpos fortes e pinturas coloridas.",
            "b": "Vestiam armaduras pesadas de ferro e capacetes de aço semelhantes aos cavaleiros europeus.",
            "c": "Cobriam-se com mantos de seda bordados em fios de ouro importados da Pérsia antiga.",
            "d": "Usavam uniformes militares idênticos aos dos soldados da armada portuguesa.",
            "e": "Recusavam-se a sair de suas cabanas de madeira durante a claridade da luz do sol."
        },
        "gabarito": "a",
        "resolucao": "Caminha registra a nudez nativa com a inocência do mito do paraíso terrestre: 'Andam nus, sem cobertura alguma. Nem fazem mais caso de encobrir ou deixar de encobrir suas vergonhas do que de mostrar a cara'."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Ao concluir sua Carta ao monarca português, Caminha sintetiza o que considera 'o melhor fruto' a ser colhido na nova terra descoberta. Esse fruto idealizado é:",
        "alternativas": {
            "a": "Salvar a alma daquela gente, convertendo os povos indígenas à fé católica cristã.",
            "b": "Construir fábricas de fundição de ferro para armamento de infantaria marcial.",
            "c": "Vender todas as terras para banqueiros e mercadores da cidade de Gênova.",
            "d": "Transformar a floresta atlântica em um zoológico particular da corte de Lisboa.",
            "e": "Abandonar o território por considerá-lo pantanoso e desprovido de ar puro."
        },
        "gabarito": "a",
        "resolucao": "Caminha afirma textualmente: 'Porém o melhor fruto que nela se pode fazer me parece que será salvar esta gente. E esta deve ser a principal semente que Vossa Alteza em ela deve lançar'."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Os primeiros sacerdotes católicos enviados oficialmente ao Brasil em 1549 para iniciar a catequese pertenciam a qual ordem religiosa?",
        "alternativas": {
            "a": "Companhia de Jesus (Jesuítas).",
            "b": "Ordem dos Frades Menores Franciscanos.",
            "c": "Ordem dos Pregadores Dominicanos.",
            "d": "Ordem dos Monges Beneditinos da clausura.",
            "e": "Ordem Militar dos Cavaleiros Templários."
        },
        "gabarito": "a",
        "resolucao": "Os padres jesuítas, sob a liderança do Padre Manuel da Nóbrega, chegaram em 1549 com o primeiro governador-geral Tomé de Sousa para estruturar a evangelização e a educação colonial."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O missionário jesuíta nascido nas Ilhas Canárias, conhecido como o 'Apóstolo do Brasil' e autor da primeira gramática da língua tupi, foi:",
        "alternativas": {
            "a": "Padre José de Anchieta.",
            "b": "Padre Antônio Vieira.",
            "c": "Frei Vicente do Salvador.",
            "d": "Gabriel Soares de Sousa.",
            "e": "Hans Staden."
        },
        "gabarito": "a",
        "resolucao": "O Padre José de Anchieta chegou ao Brasil em 1553, notabilizando-se pela criação de autos teatrais, poemas devocionais e pela sistematização gramatical da língua indígena."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A monumental obra linguística publicada por José de Anchieta em Coimbra no ano de 1595 intitula-se:",
        "alternativas": {
            "a": "Arte de Gramática da Língua mais Usada na Costa do Brasil.",
            "b": "Dicionário Prático de Verbos Portugueses Modernos.",
            "c": "Gramática Latina Clássica para Noviços da Companhia.",
            "d": "Tratado Geral de Fonologia e Sintaxe Francesa.",
            "e": "Manual de Conversação em Idiomas Asiáticos Orientais."
        },
        "gabarito": "a",
        "resolucao": "A 'Arte de Gramática da Língua mais Usada na Costa do Brasil' (1595) foi a primeira gramática da língua tupi antiga, permitindo aos padres missionários aprenderem e instrumentalizarem o idioma na catequese."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O teatro de catequese criado por José de Anchieta para evangelizar os povos indígenas e colonos inspirou-se formalmente em qual tradição dramática?",
        "alternativas": {
            "a": "Nos autos religiosos e populares de tradição vicentina medievalizante.",
            "b": "Nas tragédias gregas de Sófocles encenadas em anfiteatros de pedra.",
            "c": "Nas óperas italianas renascentistas cantadas por tenores solistas.",
            "d": "Nos musicais contemporâneos da Broadway com orquestras completas.",
            "e": "No cinema mudo expressionista baseado em sombras e legendas."
        },
        "gabarito": "a",
        "resolucao": "Anchieta adaptou a estrutura dos autos de Gil Vicente (versos em redondilha, personagens alegóricos de anjos e diabos, humor e lições morais) para o contexto colonial da catequese."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Uma característica marcante e inovadora dos autos teatrais de José de Anchieta (como o 'Auto de São Lourenço') era o seu caráter multilíngue, combinando falas em:",
        "alternativas": {
            "a": "Tupi antigo, português, espanhol e latim.",
            "b": "Inglês britânico, alemão gótico, russo e mandarim.",
            "c": "Grego clássico, hebraico antigo, aramaico e fenício.",
            "d": "Francês cortesão, holandês comercial e dinamarquês.",
            "e": "Árabe clássico, persa medieval e dialetos turcos."
        },
        "gabarito": "a",
        "resolucao": "Os autos de Anchieta utilizavam quatro línguas para atender a seu público heterogêneo: o tupi para os indígenas, o português e o espanhol para os colonos e o latim para os ritos sagrados."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O célebre 'Poema à Virgem' (*De Beata Virgine Dei Matre Maria*), composto por José de Anchieta em versos latinos dísticos elegíacos, possui a lenda histórica de ter sido redigido:",
        "alternativas": {
            "a": "Na areia da praia de Iperoig enquanto o jesuíta permanecia como refém dos tamoios.",
            "b": "Em pergaminhos dourados doados pelos imperadores da corte de Madri.",
            "c": "Nos murais das primeiras gráficas industriais fundadas na Bahia.",
            "d": "Nas paredes de celas de pedra da Torre do Tombo na capital de Lisboa.",
            "e": "Em pedras talhadas com ferro nas minas auríferas de Ouro Preto."
        },
        "gabarito": "a",
        "resolucao": "A tradição biográfica relata que Anchieta compôs e memorizou os milhares de versos latinos traçando-os na areia da praia enquanto mantinha negociações de paz em Iperoig (atual Ubatuba)."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O cronista português Pero de Magalhães Gandavo, autor do 'Tratado da Terra do Brasil' (1576), celebrizou uma observação etnocêntrica preconceituosa sobre a língua dos nativos, afirmando que nela faltavam três letras fundamentais:",
        "alternativas": {
            "a": "O F, o L e o R, dizendo que não tinham Fé, nem Lei, nem Rei.",
            "b": "O A, o E e o O, dizendo que não conheciam vogais sonoras.",
            "c": "O B, o C e o D, dizendo que não tinham Bens, nem Casas, nem Dinheiro.",
            "d": "O P, o Q e o T, dizendo que não tinham Pátria, nem Querer, nem Tribunal.",
            "e": "O X, o Y e o Z, dizendo que não sabiam ler mapas de navegação."
        },
        "gabarito": "a",
        "resolucao": "Gandavo utilizou a ausência dos fonemas /f/, /l/ e /r/ no inventário fonológico tupi para associá-la pejorativamente à falta de Fé (religião cristã), Lei (código civil) e Rei (governo monárquico)."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O marinheiro alemão Hans Staden escreveu um dos relatos de viagem mais famosos e ilustrados do Quinhentismo, narrando sua experiência de:",
        "alternativas": {
            "a": "Ter sido feito prisioneiro pelos índios Tupinambá e sobrevivido à ameaça de antropofagia ritual.",
            "b": "Ter fundado a primeira faculdade de engenharia naval na cidade de Salvador da Bahia.",
            "c": "Ter descoberto grandes jazidas de esmeraldas nas matas do interior de Goiás.",
            "d": "Ter assinado acordos de comércio livre com diplomatas do imperador do Japão.",
            "e": "Ter comandado a esquadra de caravelas que derrotou piratas franceses no Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "Hans Staden publicou em 1557 sua obra 'Duas Viagens ao Brasil', na qual relata seus meses de cativeiro entre os Tupinambá de Ubatuba, descrevendo minuciosamente o ritual antropofágico."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Na obra 'História do Brasil' (1627), Frei Vicente do Salvador elaborou a célebre metáfora que criticava o modelo colonizador português no século XVI, afirmando que os colonos:",
        "alternativas": {
            "a": "'Andam arranhando as costas do mar como caranguejos', recusando-se a povoar o interior.",
            "b": "'Voam pelos ares como gaivotas ligeiras buscando ilhas de ouro puro'.",
            "c": "'Mergulham nas profundezas como peixes dourados sem olhar as praias'.",
            "d": "'Constroem palácios de mármore como imperadores romanos em Roma'.",
            "e": "'Cultivam jardins de flores exóticas como os monges em seus claustros'."
        },
        "gabarito": "a",
        "resolucao": "Frei Vicente criticou a postura puramente extrativista e litorânea dos colonizadores portugueses, comparando-os a caranguejos que apenas arranhavam as praias sem desbravar e fixar raízes no sertão."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O conceito sociológico e antropológico de 'Etnocentrismo' define a atitude de:",
        "alternativas": {
            "a": "Julgar a cultura, os valores e os costumes de outro povo tomando a sua própria cultura como padrão absoluto de superioridade.",
            "b": "Aprender fluentemente todas as línguas estrangeiras para viver em perfeita harmonia pacífica global.",
            "c": "Preservar intactas as florestas tropicais sem intervir na vida dos animais e vegetais silvestres.",
            "d": "Comprar mercadorias agrícolas diretamente dos produtores rurais sem intermediários comerciais.",
            "e": "Estudar a formação geológica das bacias sedimentares através de escavações arqueológicas."
        },
        "gabarito": "a",
        "resolucao": "Etnocentrismo é a visão de mundo na qual o próprio grupo ou sociedade é tomado como centro e régua moral de todas as coisas, desqualificando o diferente como 'selvagem' ou 'inferior'."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP50",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Comete-se um erro histórico comum nos estudos literários quando se afirma que a Carta de Pero Vaz de Caminha é:",
        "alternativas": {
            "a": "O primeiro romance ficcional brasileiro, com enredo inventado e personagens imaginários.",
            "b": "Um documento histórico oficial de teor informativo e testemunhal enviado à coroa portuguesa.",
            "c": "Um texto epistolar escrito no século XVI por um escrivão da corte portuguesa.",
            "d": "Uma crônica de viagem com descrições do relevo, do clima e dos habitantes de Porto Seguro.",
            "e": "Um manuscrito preservado no arquivo da Torre do Tombo em Lisboa."
        },
        "gabarito": "a",
        "resolucao": "A Carta de Caminha não é romance nem obra de ficção; trata-se de um relatório epistolar de viagem (literatura de informação) com finalidade administrativa e descritiva real."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP50",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Sob o ponto de vista da formação do sistema literário brasileiro, os textos do Quinhentismo não constituem uma 'literatura nacional brasileira' porque:",
        "alternativas": {
            "a": "São manifestações escritas por europeus com olhar estrangeiro sobre o território, voltadas para o público leitor e interesses de Portugal.",
            "b": "Foram queimados em fogueiras inquisitoriais sem que nenhuma linha fosse impressa.",
            "c": "Foram redigidos exclusivamente no idioma alemão antigo por comerciantes de Hamburgo.",
            "d": "Tratam unicamente da história militar da Inglaterra durante a Guerra dos Cem Anos.",
            "e": "Não foram aceitos pelos correios de Lisboa por falta de selos postais oficiais."
        },
        "gabarito": "a",
        "resolucao": "Como observa Antonio Candido, o Quinhentismo é 'literatura sobre o Brasil' e não 'literatura do Brasil'; faltavam-lhe autores locais, público leitor autóctone e sentimento de nacionalidade."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP50",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O filósofo e ensaísta renascentista francês Michel de Montaigne publicou em 1580 o célebre ensaio 'Dos Canibais', no qual utilizou informações sobre os indígenas brasileiros para:",
        "alternativas": {
            "a": "Criticar a hipocrisia e a violência da civilização europeia, que cometia atrocidades piores sob o pretexto da religião.",
            "b": "Defender a invasão imediata das terras americanas para extermínio físico de todas as tribos.",
            "c": "Comprovar que os franceses tinham direitos hereditários sobre as praias de Porto Seguro.",
            "d": "Vender livros didáticos de filosofia para os colégios fundados por jesuítas em Coimbra.",
            "e": "Exigir a proibição da língua francesa e a adoção do tupi como idioma oficial de Paris."
        },
        "gabarito": "a",
        "resolucao": "Montaigne realizou uma crítica pioneira ao etnocentrismo europeu: ao analisar a antropofagia ritual, concluiu que torturar e queimar homens vivos em guerras religiosas na Europa era mais bárbaro do que os costumes nativos."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP02",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Palavras de nosso vocabulário cotidiano como 'pipoca', 'mandioca', 'abacaxi', 'jacaré' e 'maracanã' atestam a imensa herança linguística deixada no português brasileiro por qual língua matriz nativa?",
        "alternativas": {
            "a": "Pelo tronco linguístico tupi-guarani.",
            "b": "Pelo latim eclesiástico arcaico.",
            "c": "Pelo idioma francês clássico renascentista.",
            "d": "Pela língua inglesa anglo-saxônica.",
            "e": "Pelo castelhano do reino de Castela."
        },
        "gabarito": "a",
        "resolucao": "O tupi antigo legou centenas de termos fundamentais da culinária, flora, fauna e toponímia que caracterizam singularmente a variedade do português falado no Brasil."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP50",
        "dificuldade": "basico",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A utilização de termos genéricos como 'o índio' para se referir a todas as comunidades originárias que habitavam as Américas constitui um equívoco histórico e antropológico porque:",
        "alternativas": {
            "a": "Apaga a imensa pluralidade, a diversidade cultural, as diferentes línguas e os modos de vida próprios de centenas de etnias distintas.",
            "b": "Dá a impressão de que os nativos eram diplomatas do império mongol viajando de carruagem.",
            "c": "Substitui os nomes de deuses gregos clássicos por personagens fictícios de teatro infantil.",
            "d": "Impede que os arqueólogos encontrem cerâmicas e instrumentos de pedra nas escavações.",
            "e": "Obriga os linguistas a afirmarem que todos os povos nativos falavam o idioma hebraico antigo."
        },
        "gabarito": "a",
        "resolucao": "O termo genérico 'índio' homogeneíza falsamente centenas de povos com sistemas sociais, línguas e crenças profundamente variadas (como tupiniquins, tupinambás, guaranis, aimorés, entre outros)."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Aplicação, análise documental, objetivos da catequese e conexões.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Leia o trecho da Carta de Pero Vaz de Caminha:\n\n'Eram pardos, todos nus, sem coisa alguma que lhes cobrisse suas vergonhas. Nas mãos traziam arcos com suas setas. Vinham todos rijos para o batel; e Nicolau Coelho lhes fez sinal que pousassem os arcos. E eles os pousaram.'\n\nEsse primeiro contato narrado pelo escrivão revela uma estratégia discursiva que enfatiza:",
        "alternativas": {
            "a": "A docilidade presumida e a receptividade pacífica dos povos nativos perante os sinais dos navegadores europeus, sugerindo facilidade de dominação.",
            "b": "A fúria incontrolável dos indígenas, que atacaram as caravelas com canhões de ferro e pólvora.",
            "c": "A assinatura formal de um tratado internacional de limites territoriais registrado em cartório.",
            "d": "O desinteresse completo dos portugueses pelas terras, desejando partir imediatamente para Lisboa.",
            "e": "A superioridade militar dos nativos, que obrigaram os marinheiros a entregarem todas as suas armas."
        },
        "gabarito": "a",
        "resolucao": "Caminha constrói uma narrativa em que a entrega pacífica dos arcos sinaliza a pretensa facilidade de sujeição e conversão daquele povo à coroa portuguesa e à fé católica."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Na Carta de Caminha, o interesse econômico e o zelo religioso aparecem entrelaçados como os dois pilares da expansão portuguesa. Essa fusão fica evidente na passagem em que o escrivão anota:",
        "alternativas": {
            "a": "Que até aquele momento não puderam saber se na terra havia ouro ou prata, mas que a salvação das almas daquela gente justificava plenamente o empreendimento colonial.",
            "b": "Que a coroa deveria renunciar a qualquer lucro material para doar as terras aos monges franciscanos.",
            "c": "Que os navegadores encontraram montanhas de diamantes lapidados prontas para exportação imediata.",
            "d": "Que o papa havia proibido a exploração de pau-brasil e a fundação de feitorias comerciais.",
            "e": "Que o único objetivo da viagem era construir templos de oração sem qualquer cobrança de tributos."
        },
        "gabarito": "a",
        "resolucao": "O binômio 'a cruz e a espada' resume a lógica mercantil-religiosa: Caminha registra a ausência de metais preciosos imediatos, mas compensa a corte oferecendo a promessa de almas para a Igreja e riquezas agrícolas potenciais."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A respeito da celebração da primeira missa no ilhéu da Coroa Vermelha, Caminha relata com entusiasmo a atitude dos indígenas presentes. O escrivão interpretou a postura dos nativos como:",
        "alternativas": {
            "a": "Sinal espontâneo de reverência e desejo de se tornarem cristãos, porque os indígenas imitavam os gestos de ajoelhar, erguer as mãos e beijar a cruz.",
            "b": "Um ato deliberado de zombaria e deboche contra os sacerdotes católicos que conduziam os ritos sagrados.",
            "c": "Uma declaração de guerra imediata contra os marinheiros armados da armada de Pedro Álvares Cabral.",
            "d": "Uma tentativa planejada de roubar as vestimentas litúrgicas de seda do sacerdote celebrante.",
            "e": "Um protesto político organizado exigindo a demarcação formal de reservas territoriais para as tribos."
        },
        "gabarito": "a",
        "resolucao": "Sob a ótica etnocêntrica do escrivão, a mímica curiosa e respeitosa dos indígenas perante os rituais da missa foi tomada como prova cabal de sua facilidade para a conversão cristã."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No contexto da pedagogia jesuítica no Brasil quinhentista, o aprendizado e a sistematização da língua tupi antiga por José de Anchieta tinham como objetivo prioritário:",
        "alternativas": {
            "a": "Servir como instrumento pragmático de evangelização, controle social e tradução dos dogmas cristãos para a mente dos povos convertidos.",
            "b": "Promover o multiculturalismo e incentivar a preservação irrestrita das religiões e costumes ancestrais nativos.",
            "c": "Substituir o idioma português em todo o reino de Portugal por um dialeto americano mais sonoro.",
            "d": "Permitir que os padres jesuítas abandonassem o sacerdócio para viverem como guerreiros nas tribos.",
            "e": "Redigir contratos bancários internacionais de importação de tecidos entre o Brasil e a Holanda."
        },
        "gabarito": "a",
        "resolucao": "A gramatização do tupi antigo foi uma notável façanha linguística guiada por fins de controle e catequese: era preciso dominar o código do outro para desconstruir suas crenças e inculcar os valores cristãos europeus."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No 'Auto de São Lourenço', de José de Anchieta, os demônios Guaixará e Aimbirê representam alegoricamente no tablado cênico:",
        "alternativas": {
            "a": "Os costumes, rituais e hábitos indígenas tradicionais (como a antropofagia, as festas com cauim e a poligamia) associados pelas forças da catequese ao mal infernal.",
            "b": "Os bispos e cardeais da cúria de Roma que cobravam dízimos exorbitantes dos colonos portugueses.",
            "c": "Os reis de Espanha e de França disputando as possessões ultramarinas na foz do rio da Prata.",
            "d": "Os comerciantes de escravizados africanos que atuavam nos portos da costa do Marrocos.",
            "e": "Os filósofos gregos do período clássico ateniense debatendo princípios de justiça democrática."
        },
        "gabarito": "a",
        "resolucao": "Para tornar a mensagem inteligível aos indígenas, Anchieta apropriou-se de nomes de chefes tamoios rebeldes para os diabos de sua peça, demonizando a cultura nativa e celebrando sua submissão a Cristo."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A respeito do poema épico em latim 'De Gestis Mendi de Saa' (1563), de autoria de José de Anchieta, a crítica historiográfica destaca que a obra tem como tema principal:",
        "alternativas": {
            "a": "A celebração militar e cristã das campanhas do governador-geral Mem de Sá contra os invasores franceses de Villegaignon e seus aliados indígenas no Rio de Janeiro.",
            "b": "A expedição botânica pacífica pelas florestas amazônicas em busca de ervas medicinais raras.",
            "c": "O relato comovente da vida doméstica dos pescadores de pérolas da ilha de Marajó no Pará.",
            "d": "A condenação definitiva da colonização portuguesa em favor da autonomia dos povos tupis.",
            "e": "A descrição detalhada da fundação das primeiras universidades de direito no litoral baiano."
        },
        "gabarito": "a",
        "resolucao": "Considerado o primeiro poema épico composto na América, a obra em hexâmetros latinos louva as vitórias de Mem de Sá contra a França Antártica calvinista, exaltando o triunfo da fé católica e da coroa portuguesa."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No livro 'Tratado Descritivo do Brasil' (1587), o cronista Gabriel Soares de Sousa ofereceu uma contribuição singular para a literatura de informação ao compor:",
        "alternativas": {
            "a": "Um inventário detalhado e enciclopédico da geografia, rios, portos, fauna, flora, madeiras e potencialidades econômicas da capitania da Bahia e do território brasileiro.",
            "b": "Um romance de ficção policial ambientado nas ruas estreitas da cidade do Salvador da Bahia.",
            "c": "Uma coletânea de sonetos de amor dedicados às damas nobres da corte do rei D. João III.",
            "d": "Uma farsa cômica com diálogos em versos decassílabos ridicularizando os governadores-gerais.",
            "e": "Um tratado teológico refutando as teorias astronômicas do heliocentrismo de Nicolau Copérnico."
        },
        "gabarito": "a",
        "resolucao": "A obra de Gabriel Soares de Sousa é uma das fontes mais ricas do século XVI, apresentando rigorosa descrição científica, geográfica e botânica do solo e da vida colonial na Bahia."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP50",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O conceito historiográfico da 'Ilusão da Tábua Rasa', frequentemente aplicado à ação evangelizadora dos primeiros colonizadores e missionários no Brasil, define a crença de que:",
        "alternativas": {
            "a": "Os povos indígenas não possuíam qualquer cultura, religião ou moral prévias, sendo como papéis em branco onde os europeus poderiam imprimir livremente a fé e a civilização cristã.",
            "b": "A madeira do pau-brasil era o único material vegetal resistente para a construção de móveis palacianos.",
            "c": "A terra descoberta era uma planície perfeitamente reta sem montanhas, vales ou cursos de água navegáveis.",
            "d": "Os navegadores europeus deveriam esquecer toda a sua educação clássica para adotarem os rituais das florestas.",
            "e": "Os documentos da coroa portuguesa deveriam ser arquivados em caixas seladas de pedra calcária."
        },
        "gabarito": "a",
        "resolucao": "A 'tábua rasa' (da expressão latina de Aristóteles e Locke) resumia o pressuposto colonial etnocêntrico: ignorando a complexidade das cosmologias indígenas, os jesuítas supunham que os nativos nada tinham de espiritual e poderiam ser moldados a partir do zero."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Na poesia lírica de José de Anchieta composta em língua portuguesa e espanhola, predomina a métrica em redondilha (cinco ou sete sílabas) e a temática sacra. Esse estilo filia-se esteticamente a qual tradição:",
        "alternativas": {
            "a": "Ao lirismo popular da Idade Média e do Humanismo ibérico (vilancetes, cantigas devocionais e canções a Nossa Senhora).",
            "b": "Ao verso livre e aos poemas visuais geométricos das vanguardas futuristas europeias.",
            "c": "À poesia épica em versos alexandrinos rimados criada pelos monges trovadores franceses.",
            "d": "Aos tratados forenses em prosa jurídica produzidos pelos magistrados da Casa de Suplicação.",
            "e": "À literatura satírica de calúnia nominal característica das cantigas de maldizer galegas."
        },
        "gabarito": "a",
        "resolucao": "Anchieta utilizava a medida velha (redondilhas populares) em seus vilancetes e cantigas marianas, conferindo ritmo musical e afetividade lírica à sua catequese poética."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O Padre Manuel da Nóbrega redigiu entre 1556 e 1557 a obra 'Diálogo sobre a Conversão do Gentio'. Essa obra tem relevância fundamental para a história das ideias no Brasil colonial porque:",
        "alternativas": {
            "a": "Encena um debate profundo e dilemático entre dois padres sobre a natureza dos povos indígenas e os métodos legítimos para a sua conversão (pelo amor e pregação pacífica ou pela força militar).",
            "b": "Instrui os marinheiros portugueses sobre técnicas modernas de pesca de baleias com arpões de ferro.",
            "c": "Apresenta um regulamento trabalhista garantindo descanso remunerado aos indígenas nas feitorias.",
            "d": "Condena a Companhia de Jesus e aconselha todos os jesuítas a abandonarem as missões no ultramar.",
            "e": "Consiste em um livro de receitas de pratos típicos preparados à base de mandioca brava e peixe seco."
        },
        "gabarito": "a",
        "resolucao": "O texto de Nóbrega é o primeiro texto de reflexão filosófico-teológica escrito no Brasil, debatendo os impasses da catequese: Gonçalo Álvares defende a sujeição pela força ('pela espada') e Mateus Nogueira a persuasão pela palavra ('pelo amor')."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP50",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A respeito do ritual da antropofagia praticado por povos como os Tupinambá, a moderna antropologia histórica corrige os relatos horrorizados dos cronistas do século XVI demonstrando que o canibalismo nativo:",
        "alternativas": {
            "a": "Não era motivado por necessidade alimentar ou crueldade bárbara irracional, mas sim por um complexo ritual sagrado e guerreiro de vingança e incorporação da força moral do inimigo valoroso.",
            "b": "Era praticado unicamente com o objetivo de vender carne salgada aos corsários franceses e espanhóis.",
            "c": "Nunca existiu na realidade, sendo uma invenção completa de marinheiros alemães para vender livros na Europa.",
            "d": "Consistia em uma punição médica aplicada pelos curandeiros da tribo para curar doentes de varíola.",
            "e": "Era uma tradição herdada de navegadores fenícios que aportaram na costa brasileira na Antiguidade."
        },
        "gabarito": "a",
        "resolucao": "A antropofagia tupi era uma prática de teor simbólico e cosmológico: comia-se o guerreiro aprisionado que se mostrara bravo para perpetuar a memória dos mortos da tribo e absorver as virtudes do adversário."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Na Carta de Caminha, observa-se o emprego frequente do adjetivo 'graciosa' e de comparações hiperbólicas para descrever as águas e a fertilidade da terra. Esse procedimento estilístico contribuiu para a construção do mito de que o Brasil era:",
        "alternativas": {
            "a": "Um verdadeiro Paraíso Terrestre de abundância infinita e natureza acolhedora, onde a vida humana seria farta e sem esforço.",
            "b": "Um deserto inóspito de areias movediças incapaz de sustentar plantações ou povoamento civil.",
            "c": "Uma colônia penal abandonada destinada exclusivamente ao degredo perpétuo de criminosos violentos.",
            "d": "Um arquipélago vulcânico em permanente erupção com rios de lava e cinzas quentes.",
            "e": "Um império altamente industrializado com pontes de aço e palácios de pedra sólida."
        },
        "gabarito": "a",
        "resolucao": "Caminha ajudou a fundar o topos literário da terra edênica: 'Águas são muitas; infindas. E em tal maneira é graciosa que, querendo-a aproveitar, dar-se-á nela tudo, por bem das águas que tem'."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Os aldeamentos missionários (ou 'reduções') organizados pelos jesuítas no século XVI para reunir as populações indígenas causaram, a longo prazo, o seguinte impacto social e demográfico:",
        "alternativas": {
            "a": "Facilitaram o contágio acelerado por epidemias de doenças europeias (como varíola e gripe) e provocaram a desagregação das estruturas sociais comunitárias ancestrais.",
            "b": "Garantiram a sobrevivência biológica de 100% da população nativa sem qualquer perda de vidas por enfermidades.",
            "c": "Promoveram a independência política dos povos indígenas, que formaram reinos soberanos armados contra Portugal.",
            "d": "Eliminaram totalmente a presença de colonos portugueses em todo o território da costa brasileira.",
            "e": "Transformaram os chefes indígenas em embaixadores da coroa com assento permanente no parlamento de Lisboa."
        },
        "gabarito": "a",
        "resolucao": "Ao retirar os indígenas de suas aldeias dispersas e confiná-los em aldeamentos compactos sob rígida disciplina religiosa, os jesuítas facilitaram a propagação devastadora de vírus europeus contra os quais os nativos não tinham imunidade."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP50",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O termo 'literatura de formação' ou 'de catequese' diferencia-se da 'literatura de informação' porque aquela tinha como função primordial:",
        "alternativas": {
            "a": "A doutrinação pedagógica, a reforma dos hábitos morais e a conversão espiritual das almas à fé católica tridentina.",
            "b": "A cobrança de tarifas aduaneiras e a fiscalização de embarques de pau-brasil em caravelas comerciais.",
            "c": "A redação de romances policiais e folhetins de entretenimento para leitura de damas burguesas.",
            "d": "A análise puramente estatística do solo sem qualquer vínculo com valores religiosos ou éticos.",
            "e": "O ensino exclusivo de línguas mortas como o hebraico antigo aos filhos dos governadores-gerais."
        },
        "gabarito": "a",
        "resolucao": "Enquanto a literatura de informação visava relatar e explorar os recursos materiais da colônia para a metrópole, a de catequese objetivava moldar a conduta e salvar as almas segundo a cartilha da Contrarreforma católica."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No Brasil colonial, o tupi antigo transformou-se gradualmente em uma língua veicular comum falada por colonos, indígenas e mamelucos em todo o território. Essa modalidade linguística histórica ficou conhecida como:",
        "alternativas": {
            "a": "Língua Geral (Língua Geral Paulista e Língua Geral Amazônica ou Nheengatu).",
            "b": "Latim vulgar peninsular ibérico dos séculos medievais.",
            "c": "Castelhano renascentista ensinado em colégios reais espanhóis.",
            "d": "Dialeto provençal da língua d'oc dos trovadores do sul da França.",
            "e": "Língua artificial internacional criada por diplomatas europeus."
        },
        "gabarito": "a",
        "resolucao": "A Língua Geral foi a forma supradialetal do tupi sistematizada pelos jesuítas e falada majoritariamente no Brasil até ser proibida no século XVIII pelo Marquês de Pombal."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Em um trecho da Carta, Caminha descreve a tentativa de presentear os indígenas com iguarias da culinária portuguesa (pão, peixe cozido, confeitos e vinho). A reação dos nativos foi de:",
        "alternativas": {
            "a": "Recusa e estranhamento imediato: provaram pequenas porções e cuspiram fora com repugnância, lavando a boca.",
            "b": "Alegria incontida, consumindo todo o vinho das caravelas e pedindo mais barris aos marinheiros.",
            "c": "Agressão física contra os cozinheiros dos navios, exigindo a entrega de ouro em troca de peixes.",
            "d": "Fuga apavorada para o alto das montanhas acreditando que o pão continha venenos mágicos mortais.",
            "e": "Adoração religiosa dos alimentos como se fossem divindades enviadas pelas estrelas do céu."
        },
        "gabarito": "a",
        "resolucao": "Caminha anota com fidelidade o choque cultural: 'Deram-lhes de comer: pão e peixe cozido, confeitos, fartéis, mel, figos passados. Não quiseram comer quase nada daquilo; e se alguma coisa provavam, logo a lançavam fora'."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A respeito do martírio de São Sebastião e da vitória contra os invasores franceses, Anchieta produziu o 'Auto da Festa de São Sebastião' (1583) para ser encenado no Rio de Janeiro. A função cívico-religiosa dessa peça consistia em:",
        "alternativas": {
            "a": "Celebrar a fundação da cidade do Rio de Janeiro, reafirmando a lealdade dos colonos à coroa portuguesa e o triunfo católico contra o protestantismo calvinista.",
            "b": "Exigir a entrega do governo da cidade a uma comissão formada por guerreiros indígenas tupiniquins.",
            "c": "Pedir a intervenção da rainha Elizabeth I da Inglaterra para garantir a liberdade de comércio nos portos.",
            "d": "Proibir que os moradores da cidade comprassem peixes pescados na baía de Guanabara.",
            "e": "Incentivar os jovens colonos a abandonarem a religião cristã para praticarem danças indígenas na serra."
        },
        "gabarito": "a",
        "resolucao": "O teatro anchietano aliava fé e política colonial: ao honrar o santo padroeiro da cidade, legitimava a expulsão dos franceses de Villegaignon e consolidava a soberania luso-católica na Guanabara."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP50",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O crítico literário Antonio Candido, em 'Formação da Literatura Brasileira' (1959), cunhou o conceito de 'Sistema Literário', que exige a presença articulada de:",
        "alternativas": {
            "a": "Um corpo de produtores (autores), um conjunto de receptores (público leitor ativo) e um mecanismo de transmissão (obras que dialogam entre si).",
            "b": "Três tipografias modernas a vapor instaladas nas capitais dos estados federados.",
            "c": "Apenas um autor genial isolado escrevendo cartas para imperadores distantes sem leitores locais.",
            "d": "Um decreto governamental que torne obrigatória a leitura de poemas em repartições públicas.",
            "e": "Um conjunto de leis trabalhistas garantindo aposentadoria integral a escritores profissionais."
        },
        "gabarito": "a",
        "resolucao": "Candido demonstra que uma literatura nacional só existe quando há continuidade e integração orgânica entre autores, público e obras em diálogo cultural contínuo, o que não existia no Quinhentismo."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A descrição da beleza feminina nativa feita por Caminha destaca a jovem que chamou a atenção de toda a marujada:\n\n'Ali andava uma moça, bem gentil, com cabelos muito pretos, compridos pelas espáduas, e suas vergonhas tão altas e tão cerradinhas que, de as muito bem olharmos, não tínhamos nenhuma vergonha.'\n\nEssa passagem revela com nitidez a coexistência de dois sentimentos no olhar do colonizador:",
        "alternativas": {
            "a": "O fascínio estético perante a harmonia física da mulher indígena e a perplexidade moral diante da naturalidade de sua nudez.",
            "b": "A condenação moral imediata e a ordem do capitão para que a jovem fosse presa na carceragem da nau.",
            "c": "O desinteresse completo dos marinheiros, que preferiram olhar as pedras do fundo do mar da praia.",
            "d": "A exigência de que a moça vestisse túnicas de freira beneditina confeccionadas em lã grossa de ovelha.",
            "e": "O espanto dos navegadores por acreditarem que se tratava de uma estátua grega abandonada na areia."
        },
        "gabarito": "a",
        "resolucao": "O texto de Caminha equilibra-se entre a admiração sensual e o encanto estético renascentista, fascinado por uma inocência corporal que contrastava frontalmente com o pudor repressivo europeu."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Costumes cotidianos fundamentais da sociedade brasileira contemporânea, como o banho diário repetido, o uso da farinha de mandioca e o hábito de dormir em rede, têm sua matriz originária em:",
        "alternativas": {
            "a": "Práticas higiênicas, culinárias e culturais milenares dos povos indígenas nativos do Brasil.",
            "b": "Decretos sanitários promulgados pelo rei D. João VI após a chegada da família real em 1808.",
            "c": "Normas médicas trazidas por imigrantes alemães e italianos no final do século XIX.",
            "d": "Regulamentos de saúde pública impostos por banqueiros ingleses durante a construção de ferrovias.",
            "e": "Tradições monásticas dos mosteiros trapistas da França medieval ensinadas em seminários."
        },
        "gabarito": "a",
        "resolucao": "Os europeus do século XVI não tinham o hábito do banho cotidiano; o contato estreito com a cultura indígena legou ao povo brasileiro padrões de higiene corporal, culinária e mobiliário que perduram até hoje."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Foco: Resoluções em duas etapas lógicas (- **Etapa 1:** e - **Etapa 2:**),
    # crítica pós-colonial, análise discursiva da alteridade e rigor conceitual.
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Ao analisar a Carta de Pero Vaz de Caminha sob a ótica dos estudos discursivos e pós-coloniais, identifica-se a construção de um olhar que projeta sobre a terra americana o modelo do Éden bíblico. Esse procedimento ideológico atua no texto com a finalidade de:",
        "alternativas": {
            "a": "Legitimar a apropriação imperial da terra e de seus habitantes, apresentando a colonização não como conquista violenta de povos soberanos, mas como missão divina providencial de resgate e ordenamento de um paraíso desabitado de verdadeira cultura.",
            "b": "Exigir a devolução de todas as caravelas à cidade de Lisboa para evitar que os marinheiros perdessem a sua fé religiosa no mar.",
            "c": "Provar perante o tribunal do Santo Ofício que as terras da América pertenciam legalmente aos deuses do Olimpo grego.",
            "d": "Demonstrar a incapacidade biológica da agricultura portuguesa de competir com os cultivos agrícolas de Porto Seguro.",
            "e": "Proibir que a corte de Portugal enviasse sacerdotes ou mercadores para além dos limites do oceano Atlântico norte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a retórica da 'invenção da América': ao retratar os indígenas como criaturas puras, sem cobiça e sem crenças ('não têm nem entendem em nenhuma crença'), Caminha esvazia a humanidade nativa de sua espessura histórica e política real.\n- **Etapa 2:** Compreender a legitimação colonial: a figuração da terra como um jardim edênico à espera de seu 'senhor' converte a usurpação territorial e a imposição da cruz em dever moral generoso da coroa, desculpabilizando o projeto de espoliação mercantil."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Leia atentamente a reflexão de Caminha sobre a receptividade dos indígenas aos gestos cristãos durante a segunda missa:\n\n'Eles sentaram-se conosco e ouviram a pregação... Pareceu-me gente de tal inocência que, se nós entendêssemos a sua fala e eles a nossa, seriam logo cristãos, visto que não têm nem entendem em nenhuma crença, segundo parece.'\n\nSob o ponto de vista da antropologia cultural contemporânea, a afirmação 'não têm nem entendem em nenhuma crença' desvela:",
        "alternativas": {
            "a": "A cegueira etnocêntrica do observador europeu, que, condicionado pela matriz do templo de pedra, do livro sagrado e do sacerdócio formal, foi incapaz de perceber os complexos sistemas míticos, rituais xamânicos e a cosmogonia espiritual viva dos povos nativos.",
            "b": "A confirmação científica rigorosa de que as sociedades indígenas brasileiras eram compostas por filósofos iluministas ateus e laicos.",
            "c": "A denúncia corajosa de Caminha contra a Igreja Católica por tentar converter povos que já conheciam o Evangelho cristão.",
            "d": "A descoberta de manuscritos bíblicos em língua tupi antiga preservados nas cavernas litorâneas de Porto Seguro.",
            "e": "A recusa de todos os tripulantes portugueses em partilharem a pregação do evangelho com homens sem títulos nobres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a categoria ocidental de 'religião': o europeu quinhentista só reconhecia a espiritualidade quando institucionalizada em dogmas codificados em escrita, templos monumentais e hierarquias clericais visíveis.\n- **Etapa 2:** Denunciar a violência interpretativa: ao constatar a ausência de ídolos de pedra ou templos físicos, Caminha conclui apressadamente pela ausência total de crença; esse equívoco fundamentou o mito da 'página em branco', apagando a densidade dos mitos da Terra sem Mal e a relação sagrada com a natureza."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A célebre passagem de Pero de Magalhães Gandavo em sua 'História da Província Santa Cruz' (1576), afirmando que a língua nativa não possui as letras F, L e R ('porque não têm Fé, nem Lei, nem Rei'), opera nos estudos históricos como exemplo contundente de:",
        "alternativas": {
            "a": "Arbitrariedade ideológica e preconceito linguístico, na qual características fonológicas particulares de um idioma são abusivamente manipuladas para justificar o estigma de inferioridade social e a submissão política de um povo.",
            "b": "Elogio poético à simplicidade fonética da língua tupi, que facilitava a comunicação entre marinheiros europeus.",
            "c": "Demonstração filológica irrefutável de que as línguas indígenas americanas procediam do latim clássico romano.",
            "d": "Regulamento gramatical normativo criado pelo Ministério da Educação de Portugal para padronizar o ensino colonial.",
            "e": "Proposta diplomática formulada por chefes indígenas para abolir as consoantes das línguas faladas na Europa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a falácia linguística de Gandavo: a ausência casual de fonemas consonantais específicos (/f/, /l/, /r/) é um fato estritamente fonológico natural a inúmeras línguas humanas (como o japonês ou o árabe) e nada tem a ver com a moral ou a organização política de seus falantes.\n- **Etapa 2:** Revelar a engrenagem colonial: ao criar um trocadilho entre fonemas e instituições ocidentais (Fé/Igreja, Lei/Código Civil, Rei/Estado absolutista), Gandavo naturaliza a tese de que a colonização e a evangelização forçada eram 'benefícios civilizatórios' para resgatar os indígenas da barbárie."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No teatro pedagógico de José de Anchieta, a peça 'Auto de São Lourenço' estrutura-se na oposição maniqueísta entre o bem divino e as forças infernais. No entanto, ao personificar o mal nos demônios Guaixará e Aimbirê, Anchieta promove uma operação de desestruturação cultural que os historiadores contemporâneos caracterizam como:",
        "alternativas": {
            "a": "Demonização da alteridade indígena, na qual a pajelança, a antropofagia de honra, a poligamia e o consumo ritual de cauim são rebaixados à condição de pecados diabólicos que exigem punição e renúncia como condição de salvação.",
            "b": "Defesa apaixonada da autonomia religiosa das tribos tamoias contra as determinações do Concílio de Trento.",
            "c": "Incentivo aos colonos portugueses para que adotassem o culto aos deuses da tempestade e dos rios florestais.",
            "d": "Tentativa deliberada de expulsar todos os padres jesuítas das aldeias para garantir a paz com os caciques.",
            "e": "Criação de um espetáculo cômico pastelão sem qualquer compromisso doutrinário, político ou pedagógico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a estratégia retórica do auto: Anchieta coloca na boca de Guaixará a defesa dos antigos costumes nativos ('Esta terra é minha! Eu bebo cauim, fumo tabaco e como carne humana'); com isso, a cultura indígena tradicional é dramatizada como usurpação satânica.\n- **Etapa 2:** Evidenciar o impacto formador da peça: a vitória dos santos Lourenço e Sebastião sobre os demônios ensina aos jovens indígenas catequizados que permanecer leal à tradição dos ancestrais é condenar-se ao inferno cristão, cindindo as famílias nativas e legitimando a assimilação colonial."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Ao redigir a 'Arte de Gramática da Língua mais Usada na Costa do Brasil' (1595), José de Anchieta utilizou como modelo metodológico a gramática latina tradicional de Manuel Álvares. Esse enquadramento linguístico ocidental resultou em:",
        "alternativas": {
            "a": "Uma admirável sistematização pioneira que viabilizou a alfabetização e a comunicação catequética, mas que frequentemente forçou categorias gramaticais greco-latinas (como tempos verbais e declinações) sobre a estrutura aglutinante e polissintética do tupi antigo.",
            "b": "A destruição definitiva de todas as palavras indígenas, que foram substituídas por termos importados da língua italiana.",
            "c": "A proibição imediata de que colonos e jesuítas conversassem em língua portuguesa nos colégios da Bahia.",
            "d": "A criação de um dicionário secreto comercial reservado unicamente aos banqueiros e armadores da marinha mercante.",
            "e": "A invenção de uma língua que nunca existiu na realidade e que nenhum indígena foi capaz de compreender."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o pioneirismo intelectual: Anchieta analisou a fonética e a morfologia de uma língua ágrafa de imensa complexidade, criando uma ferramenta pedagógica notável sem predecessores no Novo Mundo.\n- **Etapa 2:** Apontar os limites do prisma clássico: como todo humanista do século XVI, Anchieta lia os idiomas a partir das matrizes do latim; desse modo, categorias típicas indo-europeias foram transpostas para um idioma com funcionamento sintático profundamente distinto, moldando o tupi segundo a fôrma greco-latina."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No célebre ensaio 'Dos Canibais' (1580), Michel de Montaigne desconstrói o etnocentrismo da Europa quinhentista ao formular uma reflexão seminal sobre o conceito de 'bárbaro':\n\n'Acho que não há nada de bárbaro e selvagem nessa nação, a não ser que cada qual chama de barbárie aquilo que não é de seu costume... Eles são selvagens no mesmo sentido em que chamamos de selvagens os frutos que a natureza produz por si mesma.'\n\nEssa passagem antecipa uma das teses centrais da filosofia moderna da cultura, que se expressa em:",
        "alternativas": {
            "a": "O relativismo cultural crítico, que questiona a pretensa superioridade civilizatória dos padrões europeus e denuncia que as atrocidades cometidas pelos colonizadores sob a bandeira da razão superavam em barbárie os rituais das comunidades nativas.",
            "b": "A defesa dogmática de que todos os povos do planeta deveriam adotar a monarquia absoluta e as leis civis francesas.",
            "c": "A confirmação de que os frutos da floresta atlântica eram venenosos e impróprios para a alimentação humana.",
            "d": "A proposta de isolar o continente europeu por meio de muralhas de pedra para evitar o contato com povos estrangeiros.",
            "e": "O elogio à crueldade militar nas guerras de conquista como única forma de educar nações sem governo civil."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Interpretar a metáfora dos frutos da natureza: Montaigne inverte o sentido pejorativo de 'selvagem'; os nativos são comparados a frutos colhidos direto da árvore da criação, enquanto os europeus são os frutos artificializados, corrompidos e amargados pelo vício civilizado.\n- **Etapa 2:** Evidenciar o alcance da crítica: confrontado com os horrores reais das guerras de religião na França (a Noite de São Bartolomeu, a tortura inquisitorial), Montaigne demonstra que a verdadeira barbárie moral residia na crueldade calculista dos civilizados, fundando a tradição da crítica da razão colonial."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A respeito do armistício de Iperoig (1563), episódio histórico em que os jesuítas Manuel da Nóbrega e José de Anchieta negociaram a paz entre os portugueses e os líderes da Confederação dos Tamoios, a historiografia crítica contemporânea aponta uma grave consequência dessa intervenção religiosa:",
        "alternativas": {
            "a": "A pacificação permitiu desmobilizar a aliança defensiva das tribos tamoias, isolando-as e abrindo caminho para o massacre e a escravização subsequentes dessas populações pelas forças militares de Estácio e Mem de Sá.",
            "b": "A vitória imediata e definitiva da França Antártica de Villegaignon, que assumiu o controle colonial permanente do Rio de Janeiro.",
            "c": "A concessão de independência territorial perpétua às tribos indígenas, com fronteiras reconhecidas pelas coroas de Espanha e França.",
            "d": "A expulsão de todos os colonos brancos do litoral fluminense e a restituição integral das terras aos caciques.",
            "e": "O abandono do catolicismo pelos padres jesuítas, que passaram a praticar rituais xamânicos nas aldeias do planalto paulista."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a função tática da mediação jesuítica: em 1563, a aliança entre tamoios e franceses ameaçava varrer a presença portuguesa do sudeste; a missão de Nóbrega e Anchieta em Iperoig tinha o objetivo de quebrar a coalizão guerreira nativa por meio de promessas de paz.\n- **Etapa 2:** Analisar o desfecho histórico trágico: com a trégua obtida com os tamoios, os portugueses ganharam tempo para reorganizar sua armada e expulsar os franceses (1567); imediatamente em seguida, os tamoios foram sistematicamente perseguidos, dizimados e escravizados nas expedições militares da coroa."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A Carta de Pero Vaz de Caminha permaneceu manuscrita e inédita nos arquivos da Torre do Tombo em Lisboa por quase trezentos anos, sendo resgatada e publicada pela primeira vez apenas em 1817 pelo padre historiador Manuel Aires de Casal. Essa tardia circulação pública da Carta atesta que:",
        "alternativas": {
            "a": "O texto não integrava um debate literário aberto em sua época de produção, mas funcionava como correspondência oficial de Estado submetida ao sigilo diplomático e aos interesses geopolíticos estratégicos da monarquia portuguesa.",
            "b": "O documento havia sido extraviado no fundo do mar durante o naufrágio da caravela de Bartolomeu Dias no Cabo da Boa Esperança.",
            "c": "Os reis de Portugal não sabiam ler cartas manuscritas e precisaram esperar a fundação da imprensa moderna.",
            "d": "O texto foi condenado como heresia doutrinária pela Inquisição e queimado em praça pública na cidade de Coimbra.",
            "e": "Os marinheiros da esquadra de Cabral proibiram expressamente a leitura do texto por qualquer cidadão da Europa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contextualizar o sigilo de Estado marítimo: no século XVI, as potências ibéricas mantinham em rigoroso segredo as cartas de navegação e relatos de descoberta para proteger suas rotas comerciais contra a cobiça de corsários franceses, ingleses e holandeses.\n- **Etapa 2:** Reforçar a tese do sistema literário: como o texto não circulava entre leitores contemporâneos nem dialogava com outras obras públicas, sua condição literária foi construída postumamente no século XIX pelo Romantismo e pelo Instituto Histórico e Geográfico Brasileiro (IHGB)."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Leia o relato do prisioneiro alemão Hans Staden em 'Duas Viagens ao Brasil' (1557):\n\n'Eles me amarraram com cordas de algodão e me levaram para a cabana... Disseram-me: 'Lá vem a nossa comida!'. Eu chorei e cantei hinos sagrados ao meu Deus pedindo socorro; eles, rindo, disseram que eu não devia temer como mulher, mas morrer como guerreiro bravo.'\n\nNessa passagem, o contraste entre a reação de Staden e a resposta dos captores Tupinambá elucida a seguinte divergência cultural profunda:",
        "alternativas": {
            "a": "Enquanto para o marinheiro europeu o choro e o apelo a Deus eram atitudes piedosas de súplica perante a morte, para os guerreiros Tupinambá o medo revelava indignidade e covardia, violando a ética guerreira nativa segundo a qual apenas homens corajosos eram dignos de serem devorados em ritual.",
            "b": "Os indígenas acreditavam que os marinheiros alemães eram deuses imortais que não sentiam fome ou sede.",
            "c": "O prisioneiro estava comemorando o banquete porque desejava ingressar formalmente na nobreza da tribo.",
            "d": "Os captores tupinambás recusavam-se a guerrear e desejavam vender todas as suas armas em feiras comerciais.",
            "e": "A tribo nativa desconhecia o significado da morte e supunha que as cordas eram enfeites de vestuário."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Decodificar a ética guerreira tupi: no ritual antropofágico, a vítima deveria insultar seus captores até o último instante, prometendo que seus parentes viriam vingá-la; demonstrar terror diminuía o valor da vítima e desonrava o banquete.\n- **Etapa 2:** Analisar o choque de horizontes culturais: Hans Staden atua sob a piedade protestante de lamentação e entrega à vontade divina; aos olhos dos tupis, a ausência de bravura guerreira gerava estranhamento e desprezo, adiando sucessivamente a execução."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A poesia devocional de José de Anchieta frequentemente recorre a imagens de humildade, ternura mariana e exaltação do sofrimento em comunhão com Cristo. Sob o prisma da poética de transição do século XVI, essa lírica situa-se esteticamente:",
        "alternativas": {
            "a": "Entre a piedade popular ibérica herdada da Idade Média tardia e a espiritualidade militante da Contrarreforma católica tridentina, utilizando a doçura rítmica dos vilancetes como veículo eficiente de catequização afetiva.",
            "b": "No epicurismo renascentista laico que rejeitava qualquer ideia de transcendência para celebrar o prazer sensorial imediato.",
            "c": "No pessimismo niilista moderno que nega o valor da existência humana e prega a extinção de todas as manifestações de fé.",
            "d": "No determinismo científico positivista do século XIX fundamentado em leis biológicas e na hereditariedade.",
            "e": "Nas cantigas satíricas trovadorescas que tinham por finalidade difamar as autoridades da igreja em público."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Situar o projeto inaciano de Anchieta: como discípulo de Inácio de Loyola, Anchieta via a arte como instrumento 'ad majorem Dei gloriam' (para a maior glória de Deus), integrando os sentidos, a música e a poesia na conversão moral.\n- **Etapa 2:** Valorizar a forma tradicional: recusando o academicismo decassílabo aristocrático da corte, Anchieta escolhe a métrica popular da redondilha e a devoção a Nossa Senhora, falando diretamente à sensibilidade simples de colonos rústicos e neófitos indígenas."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Em vários trechos de seus autos de catequese, José de Anchieta adota uma estratégia de acomodação cultural (ou inculturação) que consistia em:",
        "alternativas": {
            "a": "Apropriar-se de nomes de entidades mitológicas e espirituais tupis (como Tupã para designar o Deus cristão supremo, e Anhangá para nomear o Diabo), ressignificando as crenças nativas sob a ótica da doutrina católica.",
            "b": "Proibir expressamente que qualquer palavra de origem tupi fosse pronunciada dentro dos limites das capitanias hereditárias.",
            "c": "Converter todos os sacerdotes jesuítas aos cultos xamânicos e abandonar o catecismo da Igreja Católica.",
            "d": "Exigir que todas as peças fossem traduzidas para a língua árabe medieval antes de sua apresentação no litoral.",
            "e": "Eliminar todos os personagens de demônios e anjos para encenar debates científicos sobre astronomia ptolomaica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o método da tradução cultural: a Companhia de Jesus utilizava a acomodação linguística para aproximar o Evangelho de povos sem tradição bíblica prévia.\n- **Etapa 2:** Analisar as ambiguidades teológicas: ao igualar Tupã (o trovão/força cósmica) ao Deus Criador Pai e Anhangá (espírito protetor das matas) ao Satanás, os jesuítas operaram uma profunda mutação semântica, facilitando a catequese ao mesmo tempo em que adulteravam o sentido originário da cosmogonia tupi."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A proibição do uso da Língua Geral (tupi) em todo o território brasileiro e a imposição exclusiva da língua portuguesa em 1757, decretadas pelo Marquês de Pombal através do 'Diretório dos Índios', representaram:",
        "alternativas": {
            "a": "Uma medida política e linguística deliberada de centralização do poder imperial e homogeneização cultural do Estado português, visando erradicar a influência dos jesuítas e forçar a assimilação definitiva das populações indígenas.",
            "b": "Uma homenagem pacífica à literatura trovadoresca galego-portuguesa dos séculos medievais.",
            "c": "A concessão de plena autonomia democrática para que cada capitania escolhesse seu idioma oficial.",
            "d": "O reconhecimento da superioridade estética das cantigas de amigo sobre todas as outras línguas da Europa.",
            "e": "A abolição de todas as escolas públicas e colégios religiosos mantidos pela coroa em território colonial."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o projeto pombalino: no século XVIII, a Coroa portuguesa percebia a Língua Geral como uma barreira à autoridade da metrópole e uma fonte de poder autônomo dos jesuítas sobre as massas coloniais.\n- **Etapa 2:** Avaliar as consequências históricas: com o decreto de 1757 e a expulsão dos jesuítas em 1759, o português foi violentamente imposto como língua única de administração e ensino, desencadeando um processo acelerado de declínio e extinção da Língua Geral em quase todo o Brasil."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Na Carta de Caminha, o trecho em que os indígenas são levados à presença do capitão-mor Pedro Álvares Cabral na nau capitânia apresenta um dos momentos mais ricos de semiologia cultural do texto quinhentista:\n\n'Viu um deles umas contas de rosário brancas; acenou que lhas dessem, e folgou muito com elas, e lançou-as ao pescoço... Depois olhou para uma salva de prata, e começou a acenar para a terra, como se ali houvesse prata.'\n\nA interpretação feita pelos marinheiros portugueses a partir dos gestos do indígena ilustra o mecanismo discursivo de:",
        "alternativas": {
            "a": "Projeção dos desejos e anseios mercantis do colonizador sobre os sinais corporais ambíguos do interlocutor nativo, enxergando confirmação imediata da existência de riquezas metálicas na terra onde só havia curiosidade sensorial.",
            "b": "Compreensão perfeita e sem ruídos comunicativos entre povos que dominavam a mesma língua falada.",
            "c": "Tentativa deliberada do indígena de vender a caravela para mercadores franceses que aguardavam no litoral.",
            "d": "Recusa violenta dos marinheiros em presentearem os indígenas com qualquer tipo de mercadoria ou objeto de valor.",
            "e": "Descoberta de uma mina de prata a céu aberto pelos tripulantes logo nos primeiros dez minutos de desembarque."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o viés de confirmação mercantil: os navegadores portugueses viajavam com a obsessão febril de encontrar ouro e prata; dessa forma, qualquer movimento de mão ou aceno em direção à praia era decodificado como indicação de jazidas minerais.\n- **Etapa 2:** Apontar a ilusão semiológica: o próprio Caminha reconhece a dúvida adiante ('mas isto podíamos nós entender por assim o desejarmos'); a necessidade colonial criava a sua própria ilusão de evidência nas entrelinhas do relato."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "O cronista Pero de Magalhães Gandavo dedicou capítulos inteiros de suas obras à descrição dos animais prodigiosos e monstros marinhos da costa brasileira (como o lendário 'Hipupiara' ou homem-marinho). Essa presença do insólito e do maravilhoso na literatura de informação quinhentista atesta:",
        "alternativas": {
            "a": "A sobrevivência do imaginário fantástico medieval e dos bestiários míticos europeus, que projetavam sobre a fauna desconhecida do Novo Mundo os temores, fascínios e lendas monstruosas da Idade Média.",
            "b": "A precisão da biologia marinha moderna, que comprovou a existência de sereias e monstros inteligentes nas praias paulistas.",
            "c": "O plágio deliberado de tratados botânicos antigos escritos por filósofos chineses da dinastia Han.",
            "d": "A exigência dos reis da França para que os livros coloniais contivessem histórias de terror para assustar pescadores.",
            "e": "A invenção de personagens cômicos destinados à encenação de peças de circo nos navios mercantes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Situar o horizonte mental do cronista: o homem do Renascimento não abandonou subitamente as categorias medievais; a imaginação geográfica ainda era povoada por bestiários, monstros marinhos e homens silvestres.\n- **Etapa 2:** Analisar a filtragem da fauna americana: ao se deparar com animais desconhecidos na Europa (como o peixe-boi, o jacaré ou a anta), o cronista decodificava essas espécies através do filtro do lendário fantástico, alimentando a curiosidade dos leitores europeus."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A respeito do 'Diálogo sobre a Conversão do Gentio' (1556-1557), do Padre Manuel da Nóbrega, a historiografia destaca o pioneirismo da obra por constituir a primeira peça de prosa ensaística e de reflexão filosófica redigida no Brasil colonial. O núcleo dramático do diálogo confronta duas posições éticas inconciliáveis:",
        "alternativas": {
            "a": "A via evangélica da persuasão amorosa e da paciência missionária (representada pelo padre Mateus) versus a via autoritária da sujeição forçada pela espada e do trabalho servil disciplinador (representada pelo padre Gonçalo).",
            "b": "A defesa do ateísmo laico iluminista versus a exigência de fundação de um mosteiro budista nas florestas da capitania da Bahia.",
            "c": "A opção de transferir o governo do Brasil para os imperadores incas versus a aliança militar com piratas da Inglaterra.",
            "d": "A decisão de proibir a língua portuguesa na corte versus a concessão de terras régias aos mercadores de tecidos da Flandres.",
            "e": "A recusa de toda manifestação de fé cristã versus a obrigação de os colonos viverem exclusivamente de caça e pesca."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o impasse vivido pelos primeiros jesuítas: após o entusiasmo inicial com a suposta 'docilidade' nativa, os padres depararam-se com a recusa indígena em abandonar costumes como a antropofagia e a liberdade nômade, provocando profunda crise de método.\n- **Etapa 2:** Articular o desfecho ideológico de Nóbrega: no diálogo, a posição da 'sujeição prévia' ganha terreno; Nóbrega conclui que, sem a autoridade militar da coroa para submeter os corpos dos gentios à disciplina civil, a palavra evangélica não frutificaria de forma duradoura."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No Canto V de seu poema mariano 'De Beata Virgine', José de Anchieta recorre com frequência à associação entre a pureza celestial da Virgem Maria e as flores e elementos naturais dos trópicos. Essa estratégia lírica cumpre o objetivo pedagógico e poético de:",
        "alternativas": {
            "a": "Aclimatar a teologia e a estética mariana clássica ao ambiente físico do Novo Mundo, utilizando a beleza exuberante das matas americanas como degrau sensível para a contemplação espiritual da Mãe de Deus.",
            "b": "Criticar a liturgia eclesiástica católica por considerá-la fria e inadequada aos povos de climas ensolarados.",
            "c": "Transformar a Virgem Maria em uma guerreira armada líder de expedições de caça ao ouro no sertão de Minas Gerais.",
            "d": "Comprovar que o poema foi redigido com auxílio de feiticeiros e alquimistas contratados pelos caciques tamoios.",
            "e": "Defender o plantio em larga escala de lírios europeus para substituir as espécies vegetais nativas da mata atlântica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a sensibilidade estética anchietana: mesmo mantendo a rigorosa métrica do dístico elegíaco latino clássico, Anchieta não se isola do espaço geográfico em que viveu e sofreu; o poema respira o calor das praias, o murmúrio das vagas e as folhagens atlânticas.\n- **Etapa 2:** Avaliar a transfiguração espiritual: a natureza tropical deixa de ser apenas cenário exótico para tornar-se signo visível da glória invisível do Criador, coroando a vocação de Anchieta de cristianizar tanto o homem nativo quanto a própria terra americana."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "A leitura crítica contemporânea das crônicas do Quinhentismo exige do estudante uma postura de desconfiança crítica e atenta diante dos documentos históricos coloniais. Essa postura justifica-se pelo fato de que:",
        "alternativas": {
            "a": "Os textos foram produzidos com intencionalidade política, ideológica e econômica clara, registrando a história a partir do ponto de vista exclusivo dos conquistadores europeus e silenciando a voz e a perspectiva dos povos nativos espoliados.",
            "b": "Os documentos foram falsificados por advogados do século XIX para obterem indenizações territoriais fraudulentas.",
            "c": "Os escrivães do século XVI eram pessoas analfabetas que contratavam escribas franceses para redigirem suas memórias.",
            "d": "Todos os fatos narrados nas cartas de viagem foram inventados por monges enclausurados em mosteiros da Áustria.",
            "e": "Os textos não possuem valor documental algum para a compreensão do processo de colonização do litoral brasileiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Questionar a ilusão de neutralidade do documento histórico: nenhuma carta ou crônica quinhentista é um espelho passivo da realidade; são discursos que atendem a interesses de conquista territorial, arrecadação fiscal e poder eclesiástico.\n- **Etapa 2:** Reconstruir o silêncio das fontes: os povos indígenas aparecem como objetos da descrição e nunca como sujeitos com voz própria na escrita; cabe ao leitor contemporâneo ler esses textos 'a contrapelo' (como ensinou Walter Benjamin), enxergando neles o testemunho vivo de um massacre cultural e físico."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No plano fonológico e sintático, a influência das línguas indígenas do tronco tupi-guarani sobre a constituição do português brasileiro falado diferencia-se da influência das línguas africanas do tronco banto. Essa diferenciação manifesta-se no fato de que:",
        "alternativas": {
            "a": "O tupi antigo forneceu maciçamente termos nominais de toponímia geográfica, fauna, flora e hábitos corporais, ao passo que as línguas africanas atuaram com extraordinária força na prosódia, nas estruturas morfossintáticas e no ritmo da oralidade popular brasileira.",
            "b": "O tupi influenciou unicamente a ortografia da língua culta escrita de cartórios e tratados diplomáticos.",
            "c": "As línguas africanas desapareceram sem deixar nenhuma palavra no vocabulário de qualquer região do Brasil.",
            "d": "As línguas nativas brasileiras eram idênticas aos idiomas germânicos falados na foz do rio Reno no século X.",
            "e": "O português falado no Brasil recusou terminantemente qualquer influência de povos não europeus em sua história."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear os estratos do léxico e da cultura: o vocabulário de origem tupi é predominantemente referencial e concreto, batizando a geografia continental que o colonizador não conhecia (Curitiba, Taubaté, Piratininga) e as espécies vivas das florestas.\n- **Etapa 2:** Analisar a fecundação linguística profunda: as línguas bantas e iorubás, somando-se à base tupi e ao português popular arcaico, remodelaram a sintaxe cotidiana (colocação pronominal proclítica, simplificação de concordâncias nominais e verbais) e a musicalidade cantante que singulariza o português do Brasil perante o padrão lusitano."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "Ao comparar o teatro de catequese de José de Anchieta com a dramaturgia clássica renascentista do século XVI, a crítica teatral contemporânea aponta uma contradição estética fundamental na obra do missionário jesuíta:",
        "alternativas": {
            "a": "Embora tenha sido composto no século do Renascimento e do Classicismo, o teatro de Anchieta é formal e filosoficamente medievalizante (versos em redondilha, alegorias maniqueístas de anjos e demônios e finalidade moralizante), desvinculado dos cânones clássicos da tragédia grega.",
            "b": "Anchieta respeitou rigorosamente a regra das três unidades aristotélicas de tempo, espaço e ação em todos os seus autos cênicos.",
            "c": "Todas as peças anchietanas foram compostas em versos decassílabos de padrão italiano petrarquiano com rimas emparelhadas.",
            "d": "O dramaturgo jesuíta recusava a utilização de cenários naturais ou praças públicas, encenando suas obras apenas em salas fechadas.",
            "e": "As peças de Anchieta defendiam o paganismo renascentista e ridicularizavam abertamente os sacramentos da Igreja Católica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar tempo histórico e estilo formal: Anchieta escreve no auge do Renascimento europeu (segunda metade do século XVI), mas sua ferramenta dramática é o auto da tradição ibérica popular e medieval, cuja raiz remonta ao teatro de Gil Vicente e aos mistérios religiosos medievais.\n- **Etapa 2:** Compreender a funcionalidade pragmática: o teatro jesuítico não buscava a 'catarse trágica' estética ou o refinamento aristocrático das cortes; almejava a comunicação direta com plateias populares e nativas, utilizando a linguagem dinâmica das redondilhas e o maniqueísmo moral para converter almas de forma imediata."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "quinhentismo-caminha-gandavo-anchieta",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio (EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49 e EM13LP50), o estudo das produções textuais do Quinhentismo (Carta de Caminha, crônicas e autos de Anchieta) consolida na formação dos estudantes contemporâneos:",
        "alternativas": {
            "a": "A competência de analisar criticamente as raízes da formação cultural brasileira, reconhecendo o choque violento da colonização, desconstruindo estereótipos etnocêntricos sobre os povos indígenas e valorizando a diversidade cultural e linguística como pilares da cidadania democrática.",
            "b": "A memorização mecânica de datas de partidas de caravelas e nomes secundários de marinheiros da frota de Cabral.",
            "c": "A exigência de que todos os estudantes brasileiros passem a redigir suas redações do ENEM exclusivamente em tupi antigo.",
            "d": "A defesa apaixonada da colonização violenta como um modelo pacífico e irrepreensível de progresso social da humanidade.",
            "e": "A exclusão do estudo das culturas indígenas e africanas da grade curricular das escolas públicas do território nacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Articular os objetivos humanísticos e pedagógicos da BNCC: revisitar o Quinhentismo não é decorar anedotas de livros antigos; é examinar a gênese dos preconceitos, das desigualdades e da matriz identitária do Brasil contemporâneo.\n- **Etapa 2:** Formar a consciência ética do cidadão: ao confrontar o discurso dos viajantes e jesuítas com as reivindicações e saberes dos povos originários atuais, o jovem desenvolve empatia histórica, rigor analítico e compromisso ético na luta contra todas as formas de racismo e intolerância cultural."
    }
]


def rebalancear_gabarito(questoes):
    """
    Rebalanceia o gabarito das 60 questões para o padrão determinístico:
    Exatamente 12 A, 12 B, 12 C, 12 D e 12 E (4 de cada letra a cada 20 questões).
    Zero repetições consecutivas.
    """
    PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
    GABARITO_ALVO = PADRAO_20 * 3
    
    assert len(GABARITO_ALVO) == 60
    
    from collections import Counter
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 41: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "O Quinhentismo no Brasil: Literatura de Viagem, Crônicas da Conquista e a Catequese de José de Anchieta"')
    md.append('ebook_fonte: "em-lp-c41-obj1-quinhentismo-caminha-gandavo-anchieta.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Quinhentismo no Brasil: Literatura de Viagem, Crônicas da Conquista e a Catequese de José de Anchieta")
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
    md.append("- ANCHIETA, José de. *Teatro de Anchieta*. Organização, introdução e notas de Armando Cardoso. São Paulo: Loyola, 1977.")
    md.append("- BOSI, Alfredo. *História concisa da literatura brasileira*. 50. ed. São Paulo: Cultrix, 2015.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CAMINHA, Pero Vaz de. *Carta a el-rei dom Manuel sobre o achamento do Brasil*. Edição crítica de Manuel Rodrigues Lapa. Lisboa: Imprensa Nacional, 1974.")
    md.append("- CANDIDO, Antonio. *Formação da literatura brasileira: momentos decisivos*. 14. ed. Rio de Janeiro: Ouro sobre Azul, 2014.")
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
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor[aá]vel\w*\b',
        r'\bsubjacente\w*\b', r'\bef[eê]mer\w*\b', r'\benseja\w*\b',
        r'\bcorrobor\w*\b', r'\bhermen[eê]utic\w*\b', r'\bperpass\w*\b',
        r'\bfulcral\b', r'\bestribad\w*\b', r'\bami[uú]de\b',
        r'\bcond[aã]o\b', r'\bexordial\b', r'\bcedi[cç]o\b',
        r'\bademais\b', r'\bidiossincrasi\w*\b', r'\bauferir\b',
        r'\bassertiva\b', r'\bmitig\w*\b', r'\bteleol[oó]gic\w*\b',
        r'\bfomentar\b'
    ]
    
    for padrao in blacklist:
        ocorrencias = re.findall(padrao, corpo_questoes, re.IGNORECASE)
        if ocorrencias:
            raise ValueError(f"Violação da Blacklist detectada no corpo das questões: padrão '{padrao}', ocorrências: {ocorrencias}")
            
    # Proibição de R$
    if "R$" in conteudo_md:
        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")
        
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c41.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-41-quinhentismo-brasil-cronicas-catequese/ebooks/em-lp-c41-obj1-quinhentismo-caminha-gandavo-anchieta-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 41 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

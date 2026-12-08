# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 39: As Origens da Literatura Lusófona: Trovadorismo Feudal, Cantigas Galego-Portuguesas e a Transição Humanista com Gil Vicente
Objeto de Conhecimento: As Origens da Literatura Lusófona: Trovadorismo Feudal, Cantigas Galego-Portuguesas e a Transição Humanista com Gil Vicente
E-book Fonte: em-lp-c39-obj1-trovadorismo-cantigas-humanismo-gil-vicente.md
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis)
Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0
"""

import subprocess
import re

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Foco: Identificação direta, conceitos primários, sem pegadinhas.
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "O Trovadorismo marca o início da literatura em língua portuguesa durante a Idade Média. A língua utilizada na composição das cantigas medievais entre os séculos XII e XIV era:",
        "alternativas": {
            "a": "O galego-português, idioma lírico comum compartilhado pelo noroeste da Península Ibérica.",
            "b": "O latim eclesiástico clássico ensinado exclusivamente nos mosteiros de Roma.",
            "c": "O castelhano renascentista padronizado pelas cortes imperiais de Madri.",
            "d": "O francês provençal traduzido por diplomatas italianos sem adaptação fonética.",
            "e": "O português moderno consolidado no século XVIII pelas reformas pombalinas."
        },
        "gabarito": "a",
        "resolucao": "Durante a Idade Média ibérica, o galego-português consolidou-se como a língua de prestígio para a poesia lírica e satírica na região ocidental da Península Ibérica."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na sociedade feudal do Trovadorismo, o autor nobre que compunha a letra e a melodia das cantigas era chamado de:",
        "alternativas": {
            "a": "Trovador.",
            "b": "Jogral.",
            "c": "Menestrel.",
            "d": "Segrel.",
            "e": "Soldadeira."
        },
        "gabarito": "a",
        "resolucao": "O trovador pertencia à nobreza ou ao clero letrado, sendo o criador intelectual da poesia e da música das cantigas medievais."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "O artista popular que viajava por feiras e castelos executando cantigas alheias com instrumentos musicais e acrobacias era o:",
        "alternativas": {
            "a": "Jogral.",
            "b": "Trovador.",
            "c": "Doutor da lei.",
            "d": "Cavaleiro andante.",
            "e": "Cronista-mor."
        },
        "gabarito": "a",
        "resolucao": "O jogral era um artista de extração popular que animava vilas, feiras e praças, executando cantigas compostas por trovadores em troca de pagamento."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Os manuscritos medievais que reuniram e preservaram os textos das cantigas galego-portuguesas são chamados de:",
        "alternativas": {
            "a": "Cancioneiros.",
            "b": "Autos sacramentais.",
            "c": "Folhetins.",
            "d": "Epigramas.",
            "e": "Almanaques."
        },
        "gabarito": "a",
        "resolucao": "Os cancioneiros (como o da Ajuda, o da Vaticana e o da Biblioteca Nacional) foram coletâneas manuscritas que guardaram a produção poética medieval."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na cantiga de amor galego-portuguesa, a voz lírica (o eu poético) expressa-se a partir de qual ponto de vista?",
        "alternativas": {
            "a": "Masculino, declarando submissão amorosa e veneração inatingível por sua senhora nobre.",
            "b": "Feminino, lamentando a partida do namorado para as guerras marítimas no litoral.",
            "c": "Infantil, pedindo brinquedos e presentes aos pais durante os festejos de aldeia.",
            "d": "Clerical, condenando todos os prazeres terrenos em tom de sermão eclesiástico.",
            "e": "Coletivo operário, exigindo aumento salarial e redução da jornada de trabalho nas minas."
        },
        "gabarito": "a",
        "resolucao": "A cantiga de amor adota voz lírica masculina inspirada no amor cortês provençal, na qual o poeta coloca-se na posição de vassalo devotado à 'senhor'."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "O sentimento de dor extrema e desespero causado pela recusa ou pela distância da mulher amada na cantiga de amor recebe o nome medieval de:",
        "alternativas": {
            "a": "Coita amorosa.",
            "b": "Catarse trágica.",
            "c": "Ironia socrática.",
            "d": "Aliteração barroca.",
            "e": "Mímesis aristotélica."
        },
        "gabarito": "a",
        "resolucao": "A 'coita' amorosa é a dor profunda e insuperável sentida pelo amante rejeitado ou não correspondido pela dama na tradição trovadoresca."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na cantiga de amigo, quem assume a voz poética (o eu lírico) do texto?",
        "alternativas": {
            "a": "Uma jovem mulher do povo, que expressa seus sentimentos afetivos e anseios amorosos.",
            "b": "Um guerreiro cruzado nobre, comemorando vitórias militares no Oriente Médio.",
            "c": "Um monge beneditino, recitando orações em latim diante do altar de um claustro.",
            "d": "Um marinheiro genovês, cartografando novas rotas comerciais no mar Adriático.",
            "e": "Um rei absolutista, redigindo decretos administrativos para cobrança de tributos."
        },
        "gabarito": "a",
        "resolucao": "A cantiga de amigo caracteriza-se pelo eu lírico feminino de origem popular, embora fosse composta por autores masculinos (trovadores ou jograis)."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A quem a jovem apaixonada da cantiga de amigo costuma confiar seus desabafos, temores e saudades?",
        "alternativas": {
            "a": "À mãe, às amigas da aldeia e aos elementos da natureza como as ondas do mar.",
            "b": "Ao tribunal inquisitorial e aos guardas armados da muralha do castelo real.",
            "c": "Aos senadores romanos e aos generais de infantaria do império carolíngio.",
            "d": "Aos banqueiros florentinos e aos contadores de moedas de prata e ouro.",
            "e": "Aos filósofos gregos do período clássico ateniense reunidos em assembleia."
        },
        "gabarito": "a",
        "resolucao": "Na cantiga de amigo, a donzela dialoga com confidentes íntimas (a mãe, as irmãs, as amigas) ou com a própria natureza circundante (flores, pinheiros, ondas do mar)."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A principal distinção formal entre a cantiga de escárnio e a cantiga de maldizer reside em:",
        "alternativas": {
            "a": "A cantiga de escárnio utiliza ironia e não cita o nome da pessoa; a de maldizer ataca diretamente e cita o nome da vítima.",
            "b": "A cantiga de escárnio é cantada em latim na igreja; a de maldizer é escrita em prosa jurídica em cartórios.",
            "c": "A cantiga de escárnio elogia virtudes de santos católicos; a de maldizer homenageia reis vitoriosos em batalhas.",
            "d": "A cantiga de escárnio trata de amor cortês; a de maldizer narra lendas pastoris de fadas e dragões míticos.",
            "e": "A cantiga de escárnio não possui ritmo musical; a de maldizer é sempre acompanhada por órgão de tubos barroco."
        },
        "gabarito": "a",
        "resolucao": "Na cantiga de escárnio, a crítica é velada e utiliza trocadilhos de duplo sentido sem revelar o nome da pessoa satirizada; na de maldizer, a ofensa é direta, nominal e agressiva."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Nas cantigas de amigo, um recurso poético muito comum caracterizado pela repetição alternada de versos com pequenas variações de rima chama-se:",
        "alternativas": {
            "a": "Paralelismo.",
            "b": "Polifonia.",
            "c": "Catarse.",
            "d": "Hiperonímia.",
            "e": "Oxímoro."
        },
        "gabarito": "a",
        "resolucao": "O paralelismo é o recurso rítmico no qual estrofes pareadas repetem a mesma ideia básica, alternando apenas a palavra rimada, seguido quase sempre de um refrão."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "O período literário do Humanismo em Portugal marca a transição entre quais épocas históricas?",
        "alternativas": {
            "a": "A Idade Média teocêntrica e o Renascimento antropocêntrico da Idade Moderna.",
            "b": "A Antiguidade Clássica de Homero e o Feudalismo agrário dos séculos X e XI.",
            "c": "O Iluminismo das Luzes e o Romantismo nacionalista da Revolução Industrial.",
            "d": "O Barroco da Contrarreforma e o Arcadismo bucólico da Ilustração europeia.",
            "e": "O Modernismo de vanguarda de 1922 e a literatura digital das redes sociais."
        },
        "gabarito": "a",
        "resolucao": "O Humanismo português (século XV ao início do XVI) atuou como ponte histórica de transição entre o pensamento medieval e os novos valores renascentistas."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A monumental coletânea de poesia palaciana organizada em 1516 por Garcia de Resende, marcando o Humanismo lírico português, intitula-se:",
        "alternativas": {
            "a": "Cancioneiro Geral.",
            "b": "Os Lusíadas.",
            "c": "Mensagem.",
            "d": "Auto da Barca do Inferno.",
            "e": "Crônica de El-Rei D. João I."
        },
        "gabarito": "a",
        "resolucao": "O *Cancioneiro Geral* de Garcia de Resende (1516) compilou a produção poética dos salões nobres portugueses dos reinados de D. Afonso V, D. João II e D. Manuel I."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Diferente das cantigas medievais, a poesia palaciana do Humanismo caracterizou-se por:",
        "alternativas": {
            "a": "Separar-se do acompanhamento musical obrigatório, sendo feita para leitura e declamação nos salões da corte.",
            "b": "Ser escrita exclusivamente em latim eclesiástico por monges enclausurados em conventos afastados.",
            "c": "Adotar os versos decassílabos italianos e a forma do soneto petrarquiano em todas as estrofes.",
            "d": "Ser cantada apenas por operários grevistas durante protestos fabris nas ruas de Lisboa.",
            "e": "Rejeitar a métrica em redondilha para adotar poemas em prosa livres de rima e ritmo."
        },
        "gabarito": "a",
        "resolucao": "No Humanismo, o texto poético desvincula-se dos instrumentos e jograis; a poesia ganha autonomia verbal e passa a ser recitada nos saraus da corte palaciana."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Considerado o 'pai da historiografia portuguesa' e cronista-mor da Torre do Tombo no período do Humanismo, o autor de crônicas sobre reis medievais é:",
        "alternativas": {
            "a": "Fernão Lopes.",
            "b": "Luís de Camões.",
            "c": "Padre Antônio Vieira.",
            "d": "Bocage.",
            "e": "Gregório de Matos."
        },
        "gabarito": "a",
        "resolucao": "Fernão Lopes é a grande figura da prosa humanista em Portugal, notabilizado por pesquisar documentos verídicos e retratar o dinamismo do povo nas Crônicas régias."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "O dramaturgo considerado o iniciador do teatro nacional em Portugal, autor de autos e farsas nos reinados de D. Manuel I e D. João III, é:",
        "alternativas": {
            "a": "Gil Vicente.",
            "b": "Machado de Assis.",
            "c": "Almeida Garrett.",
            "d": "Eça de Queirós.",
            "e": "Gonçalves Dias."
        },
        "gabarito": "a",
        "resolucao": "Gil Vicente inaugurou o teatro em língua portuguesa a partir de 1502 com o 'Monólogo do Vaqueiro', criando vasta obra dramática de grande penetração popular."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na célebre peça dramática 'Auto da Barca do Inferno' (1517), de Gil Vicente, as duas embarcações ancoradas no porto da morte são comandadas por quais figuras?",
        "alternativas": {
            "a": "Pelo Diabo (Barca do Inferno) e pelo Anjo (Barca da Glória/Paraíso).",
            "b": "Por Netuno e por Mercúrio, deuses mitológicos dos mares gregos antigos.",
            "c": "Por Cristóvão Colombo e por Pedro Álvares Cabral em suas caravelas oceânicas.",
            "d": "Por dois piratas saqueadores de tesouros do mar das Antilhas e do Caribe.",
            "e": "Por cientistas da expedição darwinista viajando pelas Ilhas Galápagos no Pacífico."
        },
        "gabarito": "a",
        "resolucao": "Na alegoria vicentina do Juízo Final, as almas recém-falecidas apresentam-se no porto para serem julgadas pelo Diabo (condenação) ou pelo Anjo (salvação celeste)."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Qual dos seguintes personagens do 'Auto da Barca do Inferno' é o primeiro a ser julgado e condenado à barca infernal por sua vaidade, tirania e orgulho social?",
        "alternativas": {
            "a": "O Fidalgo.",
            "b": "O Parvo.",
            "c": "O Quatro Cavaleiros.",
            "d": "A Alcoviteira.",
            "e": "O Sapateiro."
        },
        "gabarito": "a",
        "resolucao": "O Fidalgo (Dom Anrique) é a primeira figura a comparecer perante o porto; apesar de seu manto nobre e servo carregador de cadeira, é condenado pelo pecado da soberba."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "No 'Auto da Barca do Inferno', o Parvo (Joane), caracterizado por sua simplicidade ingênua e ausência de malícia calculada, conquista qual destino:",
        "alternativas": {
            "a": "A entrada na Barca da Glória rumo ao Paraíso, pois sua inocência o isenta do pecado consciente.",
            "b": "A condenação imediata ao fogo eterno por não ter diploma universitário ou títulos nobres.",
            "c": "O naufrágio solitário nas ondas revoltas sem autorização para subir em barco algum.",
            "d": "A transformação em timoneiro da barca infernal sob as ordens cruéis do Diabo.",
            "e": "O retorno ao mundo dos vivos com riquezas e joias doadas pelo Anjo guardião."
        },
        "gabarito": "a",
        "resolucao": "O Parvo Joane é salvo pelo Anjo porque seus atos não foram movidos por malícia, hipocrisia ou avareza; a pureza do coração simples é acolhida na barca divina."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A frase em latim 'ridendo castigat mores', frequentemente associada ao propósito crítico do teatro de Gil Vicente, traduz-se livremente por:",
        "alternativas": {
            "a": "Rindo castigam-se os costumes da sociedade.",
            "b": "Chorando consolam-se as almas pecadoras.",
            "c": "Lutando conquistam-se reinos e territórios ultramarinos.",
            "d": "Silenciando protegem-se os segredos da corte imperial.",
            "e": "Mentindo obtêm-se favores de ministros e juízes corruptos."
        },
        "gabarito": "a",
        "resolucao": "'Ridendo castigat mores' expressa o ideal moralizante da comédia e da farsa: utilizar o riso para expor o ridículo dos vícios humanos e educar a sociedade."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na farsa vicentina 'Farsa de Inês Pereira', a protagonista sintetiza seu dilema de escolha amorosa e casamento no famoso ditado popular:",
        "alternativas": {
            "a": "'Mais quero asno que me carregue que cavalo que me derrube'.",
            "b": "'Quem vê cara não vê coração de amigos fiéis'.",
            "c": "'Em casa de ferreiro o espeto deve ser feito de pau resistente'.",
            "d": "'Água mole em pedra dura tanto bate até que a fura toda'.",
            "e": "'Mais vale um pássaro voando na mata que dois engaiolados em casa'."
        },
        "gabarito": "a",
        "resolucao": "Após sofrer com o marido galante e tirânico (Brás da Mata), Inês casa-se com o rústico Pero Marques, concluindo que é melhor segurança com simplicidade do que ilusão com sofrimento."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Aplicação prática, análise comparativa, causa-efeito e contexto.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A cantiga de amor galego-portuguesa transpõe para a esfera lírica as relações contratuais do sistema feudal europeu. Essa transposição fica evidente no fato de que:",
        "alternativas": {
            "a": "O trovador posiciona-se como vassalo que jura servidão incondicional à sua dama ('senhor'), esperando em vão a recompensa de sua graça afetuosa.",
            "b": "O poeta compra a alforria da amada entregando sacas de trigo e moedas de prata ao bispo da catedral.",
            "c": "A mulher amada organiza milícias de cavaleiros para atacar os castelos de pretendentes rejeitados.",
            "d": "Os amantes assinam tratados comerciais em cartório prevendo a partilha equitativa de feudos e terras.",
            "e": "O nobre renuncia às suas armas e terras para viver como camponês assalariado na fazenda da amada."
        },
        "gabarito": "a",
        "resolucao": "O código do amor cortês mimetiza a fidelidade feudal: a dama é tratada por 'senhor' (do latim 'senior', em gênero comum) e o amante atua como súdito obediente e submisso."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Analise os versos da célebre cantiga atribuída ao rei D. Dinis:\n\n'Ai flores, ai flores do verde pino,\nse sabedes novas do meu amigo!\nai Deus, e u é?'\n\nA presença desse diálogo com a natureza revela uma característica fundamental da:",
        "alternativas": {
            "a": "Cantiga de amigo, na qual o eu lírico feminino expressa sua solidão e incerteza compartilhando sua dor com elementos naturais.",
            "b": "Cantiga de maldizer, cujo objetivo é difamar com termos vulgares os moradores das matas da região.",
            "c": "Epopeia clássica, que descreve grandes guerras de conquista colonial em estrofes decassílabas.",
            "d": "Crônica humanista em prosa, registrando acontecimentos políticos e econômicos do reino de Portugal.",
            "e": "Farsa teatral barroca, com atores mascarados representando alegorias morais da Igreja."
        },
        "gabarito": "a",
        "resolucao": "O poema de D. Dinis exemplifica o lirismo da cantiga de amigo: voz feminina, presença do refrão interrogativo ('ai Deus, e u é?') e personificação da natureza como confidente amorosa."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A respeito do contexto de produção das cantigas medievais, comete-se um erro histórico comum quando se afirma que:",
        "alternativas": {
            "a": "As cantigas de amigo eram compostas e redigidas por mulheres camponesas que publicavam seus manuscritos em livrarias medievais.",
            "b": "Apesar do eu lírico feminino na cantiga de amigo, a autoria dos textos preservados pertencia a trovadores masculinos.",
            "c": "A circulação inicial das cantigas dava-se por via oral cantada, acompanhada por instrumentos de corda e percussão.",
            "d": "A sociedade medieval portuguesa e galega impedia a participação autoral feminina formal na produção letrada dos cancioneiros.",
            "e": "Os cancioneiros conhecidos hoje são compilações e cópias manuscritas tardias elaboradas a partir do século XIII."
        },
        "gabarito": "a",
        "resolucao": "Na Idade Média ibérica, as mulheres não tinham acesso à alfabetização formal nem à autoria reconhecida nos cancioneiros; a voz feminina da cantiga de amigo é uma construção poética masculina."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Enquanto a cantiga de amor reflete o ambiente sofisticado e solene dos castelos feudais provençais, a cantiga de amigo caracteriza-se por um ambiente:",
        "alternativas": {
            "a": "Popular, campestre e litorâneo, ligado às tarefas cotidianas das aldeias e ao mar da Galiza e de Portugal.",
            "b": "Científico e acadêmico, ambientado nos laboratórios de química das universidades medievais.",
            "c": "Industrial e urbano moderno, retratando o trabalho em esteiras rolantes de fábricas de tecidos.",
            "d": "Burocrático e imperial, centrado em gabinetes ministeriais e votações de assembleias gerais.",
            "e": "Eclesiástico fechado, exclusivo aos mosteiros trapistas que faziam voto perpétuo de silêncio absoluto."
        },
        "gabarito": "a",
        "resolucao": "A cantiga de amigo possui raiz autóctone peninsular, ambientando seus relatos em fontes de água, praias, capelas de romaria e campos rurais da Galiza e do norte português."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A cantiga de escárnio difere essencialmente da cantiga de maldizer porque nesta última:",
        "alternativas": {
            "a": "O trovador cita expressamente o nome da pessoa satirizada e utiliza linguagem desabrida e agressiva.",
            "b": "O poeta esconde a crítica em trocadilhos refinados para que ninguém compreenda a mensagem.",
            "c": "O objetivo é homenagear atos de bravura militar de generais da corte do rei Afonso Henriques.",
            "d": "O texto é declamado em silêncio fúnebre sem provocar o riso ou a reação da plateia.",
            "e": "A voz narrativa pede perdão aos pecadores e oferece consolo espiritual aos necessitados."
        },
        "gabarito": "a",
        "resolucao": "Conforme a Poética das Cantigas medievais, a cantiga de maldizer é difamatória, explícita ('dizer mal abertamente') e nominal, ao passo que a de escárnio ataca por 'palavras cobertas' (ambiguidade)."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "As cantigas satíricas galego-portuguesas (escárnio e maldizer) constituem fontes históricas valiosas para os pesquisadores contemporâneos porque:",
        "alternativas": {
            "a": "Revelam os conflitos cotidianos, os costumes morais, a corrupção do clero e as rivalidades da nobreza medieval com realismo mordaz.",
            "b": "Demonstram que a sociedade medieval vivia em harmonia celestial e pacífica sem qualquer tipo de disputa.",
            "c": "Apresentam mapas astronômicos precisos das rotas espaciais para planetas do sistema solar exterior.",
            "d": "Comprovam a existência real de dragões, sereias marinhas e magos voadores nos castelos portugueses.",
            "e": "Substituem totalmente os livros de economia e história pela invenção de mitologias gregas clássicas."
        },
        "gabarito": "a",
        "resolucao": "A sátira trovadoresca oferece um painel desmitificador do cotidiano medieval, expondo cobiça, fraudes, homofobia, anticlericalismo e tensões entre nobres e vilãos."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na transição do Trovadorismo para o Humanismo, a poesia portuguesa passou por uma mudança formal decisiva. Essa transformação consistiu em:",
        "alternativas": {
            "a": "Desvincular o texto poético do canto e do acompanhamento musical, consolidando a poesia lírica para leitura nos salões da corte.",
            "b": "Eliminar todas as rimas e métricas regulares para instituir o verso livre modernista de vanguarda.",
            "c": "Proibir o uso da língua portuguesa nos poemas, admitindo apenas a escrita em hebraico clássico.",
            "d": "Substituir todas as estrofes por tabelas financeiras de despesas contábeis da coroa portuguesa.",
            "e": "Restringir a literatura exclusivamente a orações fúnebres de réquiem entoadas em igrejas de vilas."
        },
        "gabarito": "a",
        "resolucao": "No Humanismo (poesia palaciana do Cancioneiro Geral), a poesia separa-se da música dos instrumentos jogralescos; os textos ganham apuro verbal, trocadilhos e rítmica autônoma para leitura e récita."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A poesia palaciana reunida no 'Cancioneiro Geral' de Garcia de Resende explorava com frequência os recursos de:",
        "alternativas": {
            "a": "Mote e voltas (ou glosas), com jogos espirituosos de palavras em versos de redondilha maior (sete sílabas) e menor (cinco sílabas).",
            "b": "Sonetos decassílabos de métrica italiana estrita com duas quadras e dois tercetos clássicos.",
            "c": "Cantos épicos narrativos em oitava rima camoniana dedicados à viagem para as Índias orientais.",
            "d": "Tratados de botânica medicinal escritos em prosa sem divisão de linhas poéticas ou estrofes.",
            "e": "Poemas concretos geométricos que utilizavam apenas fontes tipográficas vazadas sem sentido verbal."
        },
        "gabarito": "a",
        "resolucao": "A métrica genuinamente ibérica do Humanismo é a redondilha (maior ou menor); a estrutura poética mais apreciada nos saraus reais era o desenvolvimento (voltas) a partir de um mote temático conciso."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "O cronista Fernão Lopes revolucionou a historiografia medieval portuguesa ao introduzir em suas crônicas a inovação de:",
        "alternativas": {
            "a": "Dar protagonismo à 'arraia-miúda' (as massas populares e artesãos urbanos) como agente determinante nas reviravoltas políticas do reino.",
            "b": "Inventar milagres e intervenções de anjos para justificar cada vitória militar do monarca reinante.",
            "c": "Escrever crônicas em língua inglesa moderna para exportar livros às colônias do mar do norte.",
            "d": "Limitar seus relatos exclusivamente à descrição minuciosa das refeições servidas nos banquetes da nobreza.",
            "e": "Negar o valor dos documentos de arquivo da Torre do Tombo em favor de fofocas recolhidas nas tabernas."
        },
        "gabarito": "a",
        "resolucao": "Fernão Lopes é moderno por reconhecer o papel político do povo lisboeta (a 'arraia-miúda') na Revolução de Avis (1383-1385), aliando rigor na checagem documental e vívido talento dramático."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na crônica de Fernão Lopes sobre a Revolução de Avis, o povo de Lisboa cerca o paço real para defender o Mestre de Avis acreditando que ele estava sendo assassinado. Essa cena é construída literariamente com:",
        "alternativas": {
            "a": "Dinamismo narrativo cinematográfico, diálogos diretos das ruas e uma intensa pulsação coletiva que retrata o medo e a coragem popular.",
            "b": "Linguagem fria e burocrática de balanço financeiro que impede o leitor de visualizar a agitação da cidade.",
            "c": "Versos de romance heróico em latim com rimas emparelhadas que escondem a presença dos cidadãos comuns.",
            "d": "Discursos teológicos sobre o inferno que paralisam a ação dos amotinados em oração contemplativa contínua.",
            "e": "Acusações de feitiçaria contra todos os ferreiros, alfaiates e padeiros que participaram da insurreição civil."
        },
        "gabarito": "a",
        "resolucao": "Fernão Lopes antecipa técnicas da prosa moderna ao capturar o clamor das ruas, a psicologia das multidões em pânico e a atmosfera quase teatral da crise de sucessão portuguesa."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "No teatro vicentino, os personagens não são indivíduos com complexidade psicológica moderna, mas sim:",
        "alternativas": {
            "a": "Tipos sociais e figuras alegóricas que encarnam vícios, fraquezas ou grupos específicos da sociedade de sua época.",
            "b": "Deuses do panteão olímpico dotados de superpoderes e imortais diante de batalhas cósmicas.",
            "c": "Monstros cibernéticos programados por algoritmos digitais em cenários de ficção científica futurista.",
            "d": "Cidadãos silenciosos que não se comunicam e permanecem imóveis durante todo o espetáculo cênico.",
            "e": "Estátuas de mármore clássico que ganham vida apenas quando a luz do sol atinge o palco de madeira."
        },
        "gabarito": "a",
        "resolucao": "O teatro de Gil Vicente trabalha com tipos sociais representativos: o Fidalgo representa a nobreza parasitária, o Onzeneiro a usura comercial, o Frade a corrupção moral do clero, etc."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "No 'Auto da Barca do Inferno', o Onzeneiro tenta salvar-se da condenação eterna apelando para o argumento de que:",
        "alternativas": {
            "a": "Deseja retornar à terra firme apenas para resgatar o dinheiro de suas cobranças que ficou guardado em sua bolsa.",
            "b": "Nunca cobrou juros e sempre doou todas as suas terras e colheitas para asilos e hospitais municipais.",
            "c": "Lutou como cavaleiro cruzado em defesa de Jerusalém e converteu milhares de povos ao catolicismo.",
            "d": "Era amigo de infância do Anjo timoneiro e tinha passaporte diplomático assinado pelo rei de Espanha.",
            "e": "Desejava ingressar em um convento de franciscanos para viver na mais estrita mendicância e humildade."
        },
        "gabarito": "a",
        "resolucao": "O Onzeneiro (agiota que cobrava juros de onze por cento ou usura extorsiva) morre apegado ao dinheiro e chega ao barco com um 'bolsão' vazio, desesperado por não poder voltar para buscar suas riquezas."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "No 'Auto da Barca do Inferno', a crítica vicentina atinge com dureza a hipocrisia religiosa da Igreja Católica na figura do Frade. Esse religioso é condenado ao inferno porque:",
        "alternativas": {
            "a": "Chega ao porto dançando, trazendo consigo uma moça amante (Florença) e armas de esgrima, traindo seus votos monásticos.",
            "b": "Esqueceu de traduzir a Bíblia sagrada para a língua guarani antes de comparecer perante o tribunal divino.",
            "c": "Recusou-se a celebrar missas rezadas em catedrais por sofrer de dores intensas nas cordas vocais.",
            "d": "Doou todas as suas batinas aos pobres e alimentou famintos nas praças públicas da cidade de Évora.",
            "e": "Defendeu a separação total entre o Estado republicano e as religiões tradicionais em comícios populares."
        },
        "gabarito": "a",
        "resolucao": "Frei Babriel entra em cena cantarolando e praticando passos de esgrima com sua amante Florença; ele supunha que o hábito religioso e as orações mecânicas o salvariam, mas é condenado pelos atos desregrados."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A figura do Parvo (Joane), no 'Auto da Barca do Inferno', desempenha um papel dramático de extrema relevância crítica porque:",
        "alternativas": {
            "a": "Sua ingenuidade popular permite que ele diga verdades inconvenientes e desmascare os nobres e magistrados corruptos no tribunal cênico.",
            "b": "Ele convence o Diabo a abandonar a barca infernal e tornar-se pescador de sardinhas no estuário do Tejo.",
            "c": "Ele atua como juiz oficial nomeado pela corte régia para aplicar multas tributárias aos marinheiros.",
            "d": "Ele impede a saída das barcas armando canhões de defesa na praia contra invasões de corsários franceses.",
            "e": "Ele é um filósofo escolástico que discursa em grego clássico sobre tratados metafísicos aristotélicos."
        },
        "gabarito": "a",
        "resolucao": "O Parvo é o bobo sagrado: falando sem filtros ou polidez hipócrita, suas injúrias cômicas expõem a futilidade, a ladroagem e a hipocrisia de nobres, padres e magistrados que passam pelo cais."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Ao julgar o Juiz e o Procurador no 'Auto da Barca do Inferno', o Anjo e o Diabo apontam como pecado imperdoável desses profissionais da lei:",
        "alternativas": {
            "a": "A corrupção na administração da justiça, com o recebimento de propinas ('peitas') e a manipulação das leis contra os desvalidos.",
            "b": "O fato de terem estudado na Universidade de Coimbra sem pagar as mensalidades dos cursos de medicina.",
            "c": "A assinatura de alianças diplomáticas com imperadores da China durante as viagens de descobrimento.",
            "d": "A defesa apaixonada dos direitos dos pobres e camponeses contra as cobranças abusivas dos senhores feudais.",
            "e": "O erro de escrever relatórios judiciais em folhas de papel sulfite em vez de utilizar pergaminho vegetal."
        },
        "gabarito": "a",
        "resolucao": "Os magistrados vicentinos chegam carregados de processos e livros de direito; o Diabo acolhe-os com escárnio lembrando que eles vendiam sentenças em favor dos ricos e oprimiam os camponeses ignorantes."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Os únicos personagens do 'Auto da Barca do Inferno' que sobem diretamente para a Barca da Glória sem passar por interrogatório nem contestação do Diabo são:",
        "alternativas": {
            "a": "Os Quatro Cavaleiros que morreram em batalha contra os mouros combatendo pela fé católica nas terras da África.",
            "b": "O Fidalgo soberbo e seus criados armados com espadas de prata e joias de esmeralda.",
            "c": "O Onzeneiro e os mercadores italianos que financiavam as armadas marítimas do reino português.",
            "d": "O Sapateiro Joan'Antão e os alfaiates de calçados da rua dos sapateiros de Lisboa.",
            "e": "A Alcoviteira Brízida Vaz e as jovens dançarinas contratadas para recepções diplomáticas."
        },
        "gabarito": "a",
        "resolucao": "Os Quatro Cavaleiros da Ordem de Cristo morreram em cruzada na defesa do cristianismo contra os mouros; na ética medieval da época, o martírio guerreiro pela fé garantia remissão automática das culpas."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Apesar de suas sátiras ácidas contra bispos, padres e nobres corruptos, a obra teatral de Gil Vicente não pode ser considerada revolucionária ou laica moderna porque:",
        "alternativas": {
            "a": "Seu horizonte moral é teocêntrico e conservador, pretendendo reformar os costumes individuais para restaurar a ordem social cristã medieval.",
            "b": "O autor defendia abertamente o ateísmo e a expulsão de todos os sacerdotes católicos do território português.",
            "c": "O dramaturgo rejeitava a existência da nobreza e exigia a fundação de repúblicas operárias democráticas.",
            "d": "As peças eram financiadas por ordens religiosas islâmicas vindas do norte da África e do Oriente Médio.",
            "e": "Seus personagens declaravam abertamente que a Bíblia era uma obra de pura ficção sem qualquer valor moral."
        },
        "gabarito": "a",
        "resolucao": "Gil Vicente não contesta as hierarquias feudais ou a autoridade dogmática da Igreja; ele ataca o desvio moral dos indivíduos para que o corpo social volte a funcionar segundo o ideal teocêntrico medieval."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na 'Farsa de Inês Pereira', a protagonista recusa o pretendente Pero Marques inicialmente por considerá-lo rústico e desejar um marido que:",
        "alternativas": {
            "a": "Soubesse tanger viola, compor versos românticos, ter boas maneiras e cortejá-la com galanteios palacianos.",
            "b": "Fosse um oficial da corte com imensas jazidas de carvão mineral e fábricas modernas de tecelagem a vapor.",
            "c": "Pertencesse à tripulação dos navios da esquadra de Vasco da Gama e viajasse continuamente pelo oceano.",
            "d": "Vivesse como anacoreta no deserto sem pronunciar qualquer palavra pelo resto de seus dias na terra.",
            "e": "Fosse analfabeto e aceitasse ser agredido fisicamente pelas criadas da casa sem jamais reclamar."
        },
        "gabarito": "a",
        "resolucao": "Inês alimenta fantasias de ascensão romântica alimentadas pela poesia palaciana: rejeita o prático camponês Pero Marques para casar com o falso escudeiro Brás da Mata, que a tranca em casa sob tirania."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Em termos métricos e estruturais, as peças teatrais de Gil Vicente foram integralmente escritas em:",
        "alternativas": {
            "a": "Versos regulares de redondilha (maior ou menor), mantendo a tradição poética popular portuguesa em detrimento dos decassílabos italianos.",
            "b": "Prosa jurídica em parágrafos corridos sem qualquer preocupação rítmica ou rimas consonantais.",
            "c": "Versos decassílabos heroicos no modelo das epopeias clássicas renascentistas de Virgílio e Homero.",
            "d": "Versículos bíblicos traduzidos para a língua grega arcaica para consumo da corte vaticana.",
            "e": "Poemas concretos pontuados por silêncios e intervalos gráficos sem encenação falada no tablado."
        },
        "gabarito": "a",
        "resolucao": "Gil Vicente permaneceu fiel ao ritmo da medida velha (redondilhas de cinco e sete sílabas); ele nunca utilizou os versos decassílabos da medida nova introduzidos pelo classicismo de Sá de Miranda."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "No Brasil contemporâneo, a tradição poética medieval trovadoresca (jograis, cantigas de amigo e sátira em versos) mantém sobrevivência viva e fecunda em manifestações como:",
        "alternativas": {
            "a": "A literatura de cordel e os desafios de repentistas e cantadores ao som de viola no Nordeste brasileiro.",
            "b": "Os artigos acadêmicos publicados em periódicos científicos de universidades federais e estaduais.",
            "c": "Os relatórios de auditoria financeira apresentados a acionistas de bancos de investimento de São Paulo.",
            "d": "As peças de teatro de vanguarda que proíbem o som vocal e a presença física de atores no tablado.",
            "e": "Os romances de realismo naturalista do século XIX dedicados à patologia biológica urbana."
        },
        "gabarito": "a",
        "resolucao": "Os repentistas nordestinos e os poetas de cordel herdam diretamente dos jograis ibéricos a métrica em redondilha (sextilhas, décimas), a oralidade musicalizada e as pelejas satíricas de improviso."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Foco: Resoluções em duas etapas lógicas obrigatórias (- **Etapa 1:** e - **Etapa 2:**),
    # análise crítica aprofundada, intertextualidade e rigor filológico-conceitual.
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na análise comparativa entre a lírica amorosa medieval (cantiga de amor versus cantiga de amigo), os historiadores da literatura apontam origens culturais e matrizes antropológicas distintas para cada uma. Esse contraste manifesta-se no fato de que:",
        "alternativas": {
            "a": "A cantiga de amor deriva da tradição cortesã provençal do sul da França, marcada pela vassalagem aristocrática, ao passo que a cantiga de amigo procede do substrato autóctone ibérico e mozárabe, marcado pela lírica popular feminina comunitária.",
            "b": "A cantiga de amor é fruto da cultura celta da Escócia medieval, enquanto a cantiga de amigo foi inventada por mercadores árabes de Alexandria.",
            "c": "A cantiga de amor destinava-se à alfabetização de crianças nobres, ao passo que a cantiga de amigo servia como hino patriótico das legiões militares.",
            "d": "A cantiga de amor era cantada unicamente em procissões eclesiásticas fúnebres, enquanto a cantiga de amigo era lida em sessões secretas da Inquisição.",
            "e": "A cantiga de amor rejeitava o sofrimento e celebrava a união carnal imediata, enquanto a cantiga de amigo pregava o ascetismo e a renúncia total ao prazer."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar as matrizes genealógicas da lírica medieval ibérica: a cantiga de amor importa o código do amor cortês dos trovadores provençais (Langue d'Oc), com sua vassalagem estilizada e artificialismo solene.\n- **Etapa 2:** Reconhecer a raiz autóctone da cantiga de amigo: as cantigas de amigo estão ligadas às 'kharjas' hispano-árabes e aos cantos rurais da Península, onde donzelas do povo cantavam sua saudade em comunhão com a natureza e o ambiente comunitário."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Leia com atenção este fragmento de cantiga medieval atribuída a Martim Codax:\n\n'Ondas do mar de Vigo,\nse vistes meu amigo!\ne ai Deus, se verra cedo!\n\nOndas do mar levado,\nse vistes meu amado!\ne ai Deus, se verra cedo!'\n\nSob o ponto de vista da fatura formal e poética da cantiga de amigo, a estrutura estrófica baseia-se em:",
        "alternativas": {
            "a": "Paralelismo semântico e fônico com dísticos leixa-pren e refrão final, criando um efeito musical de vaga marítima que mimetiza o fluxo das águas e a ansiedade da espera.",
            "b": "Estrofes decassílabas renascentistas com rima interpolada ABBA que rompem com a tradição oral popular.",
            "c": "Prosa poética moderna fragmentada inspirada no cubismo e na livre associação de ideias psicanalíticas.",
            "d": "Versos brancos livres sem repetição vocabular concebidos para leitura silenciosa em tratados filosóficos.",
            "e": "Formato de diálogo dramático para encenação teatral renascentista com marcações explícitas de cenário e palco."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a mecânica construtiva do texto: observa-se a presença de dísticos emparelhados em que os versos da segunda estrofe repetem os da primeira mudando apenas a rima ('amigo/cedo' e 'amado/cedo').\n- **Etapa 2:** Avaliar a função expressiva da forma: o paralelismo e o refrão ('leixa-pren') reproduzem o movimento ondulatório do mar de Vigo, tornando o recurso rítmico uma imagem sensível da expectativa aflita da donzela enamorada."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A representação da mulher na lírica trovadoresca galego-portuguesa apresenta uma cisão estrutural entre a cantiga de amor e a cantiga de amigo. Essa diferença de concepção expressa-se na seguinte análise:",
        "alternativas": {
            "a": "Na cantiga de amor, a mulher é a 'senhor' inacessível, idealizada e entronizada na esfera aristocrática feudal; na cantiga de amigo, ela é a mulher concreta, expressando desejos afetivos, ciúmes, saudade e vínculos materiais com sua aldeia.",
            "b": "Na cantiga de amor, a mulher é uma feiticeira maligna perseguida por inquisidores; na cantiga de amigo, ela é uma guerreira armada comandante de exércitos.",
            "c": "Na cantiga de amor, a mulher trabalha nas lavouras coletivas de trigo; na cantiga de amigo, ela governa reinos imperiais com poder absolutista.",
            "d": "Na cantiga de amor, a mulher é poetisa com plenos direitos civis; na cantiga de amigo, ela é uma monja enclausurada sem permissão de falar.",
            "e": "Na cantiga de amor, a mulher rejeita o casamento cristão em favor do celibato; na cantiga de amigo, ela assina tratados de paz diplomática internacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar a 'senhor' da cantiga de amor: ela não possui traços físicos ou psicológicos reais; é um ícone distante de status social inalcançável para o qual o vassalo dirige sua adoração dolorosa.\n- **Etapa 2:** Examinar a donzela da cantiga de amigo: dotada de corporeidade, ela lava camisas no rio, vai à romaria em busca de encontros, queixa-se de traições e chora a ausência física do amante que partiu."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na sátira trovadoresca, o texto da 'Arte de Trobar' (tratado de poética presente no Cancioneiro da Biblioteca Nacional) define com precisão a técnica da cantiga de escárnio: 'as cantigas d'escárnio são aquelas que os trovadores fazem querendo dizer mal d'alguém, e dizem-lho por palavras cobertas que tenham dois entendimentos'. Sob o ponto de vista da pragmática linguística medieval, essa definição destaca:",
        "alternativas": {
            "a": "O uso deliberado da equivocidade, da ironia e do duplo sentido (trocadilhos semânticos), desafiando a perspicácia dos ouvintes sem incorrer em processo judicial explícito ou vingança física imediata.",
            "b": "A recusa de figuras de linguagem em favor de insultos vulgares e acusações explícitas com nome e sobrenome da vítima.",
            "c": "A proibição de cantar essas cantigas fora dos templos sagrados durante as orações da quaresma católica.",
            "d": "O emprego obrigatório do idioma árabe clássico para ocultar o significado dos versos dos nobres de origem portuguesa.",
            "e": "A confissão pública de pecados do próprio trovador para obter indulgências e perdão papal no tribunal eclesiástico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Interpretar o conceito filológico de 'palavras cobertas': trobar por palavras cobertas significa dissimular o ataque através da ambiguidade verbal e de termos com duplo significado moral ou erótico.\n- **Etapa 2:** Analisar a função social da cantiga de escárnio: sem citar nomes próprios, o trovador exercita a inteligência satírica, provocando risos cumplices na plateia aristocrática enquanto protege sua própria segurança jurídica e física."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Em contraste com a sutileza da cantiga de escárnio, a cantiga de maldizer recorre ao 'dizer mal às claras', empregando frequentemente palavrões e zombarias cruas. No sistema literário do Trovadorismo, essa agressividade desabrida cumpria o papel sociopolítico de:",
        "alternativas": {
            "a": "Servir como arma de retaliação pública e desmoralização de adversários políticos, clérigos corruptos e traidores de guerra, atuando como punição pela vergonha social coletiva.",
            "b": "Promover a alfabetização básica de camponeses sem acesso às escolas e conventos da Idade Média.",
            "c": "Garantir a canonização de santos mártires católicos perante o colégio de cardeais reunido em Roma.",
            "d": "Distribuir honrarias e condecorações honoríficas aos diplomatas franceses enviados à corte de Lisboa.",
            "e": "Instituir um código formal de polidez e etiqueta refinada entre os guerreiros da guarda real palaciana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o mecanismo discursivo do maldizer: a ausência de máscaras retóricas e o ataque nominal direto expõem a pessoa visada à execração pública nos banquetes senhoriais.\n- **Etapa 2:** Compreender a sanção moral medieval: na cultura da honra e da vergonha da nobreza feudal, a difamação poética funcionava como destruição do prestígio social e castigo perante toda a comunidade letrada."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A crise do século XIV na Europa (marcada pela Guerra dos Cem Anos, pela Peste Negra e por crises de subsistência) abalou a ordem feudal e preparou a transição para o Humanismo. Em Portugal, o acontecimento histórico decisivo que inaugurou uma nova dinâmica social e fortaleceu a burguesia mercantil foi:",
        "alternativas": {
            "a": "A Revolução de Avis (1383-1385), que levou ao trono o Mestre de Avis (D. João I) com o apoio crucial dos comerciantes urbanos e da arraia-miúda, consolidando a independência nacional contra Castela.",
            "b": "A invasão das tropas napoleônicas comandadas pelo general Junot, que forçou a transferência da corte portuguesa para o Rio de Janeiro.",
            "c": "A assinatura do Tratado de Tordesilhas com os reis da França para a partilha equitativa dos continentes recém-descobertos.",
            "d": "A expulsão pacífica de todos os reis e nobres para a fundação da primeira república socialista da Europa medieval.",
            "e": "A abolição imediata da escravidão em todos os portos do império ultramarino com indenização aos trabalhadores rurais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contextualizar a crise dinástica de 1383: com a morte de D. Fernando sem herdeiros masculinos, a rainha D. Leonor Teles pretendia entregar a coroa portuguesa ao rei de Castela, gerando indignação patriótica.\n- **Etapa 2:** Analisar as consequências da ascensão de Avis: apoiado pela arraia-miúda lisboeta e pelos mercadores, D. João I vence os castelhanos em Aljubarrota, iniciando uma era de expansão marítima e florescimento da cultura humanista."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na historiografia de Fernão Lopes, a narração dos acontecimentos distingue-se profundamente das crônicas medievais anteriores (como as croniquetas nobiliárquicas ou hagiografias). Essa distinção funda-se no princípio metodológico de:",
        "alternativas": {
            "a": "Consultar documentos autênticos nos cartórios régios, confrontar testemunhos divergentes e buscar a verdade fática com isenção e senso crítico, superando a mera glorificação bajuladora dos monarcas.",
            "b": "Aceitar lendas orais e fábulas mitológicas antigas como verdades absolutas e incontestáveis da história nacional.",
            "c": "Criar narrativas inteiramente ficcionais sem base documental para divertir a rainha e as damas de honra da corte.",
            "d": "Atribuir todos os acontecimentos políticos à vontade mágica de feiticeiros e astrólogos contratados pela coroa.",
            "e": "Omitir completamente os nomes de reis, rainhas e generais para focar apenas nas movimentações climáticas da Península."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a atitude proto-científica de Fernão Lopes: no prólogo da 'Crônica de D. João I', ele declara expressamente seu compromisso de não escrever por afeto ou ódio, mas sim pela verdade das certidões e livros autênticos.\n- **Etapa 2:** Avaliar o alcance dessa inovação: ao fundamentar a narrativa em fontes empíricas de arquivo (Torre do Tombo), Fernão Lopes rompe com o dogmatismo medieval e funda a consciência histórica moderna em língua portuguesa."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "No célebre episódio da morte do Conde Andeiro narrado por Fernão Lopes na 'Crônica de El-Rei D. João I', o autor constrói uma cena de altíssima voltagem dramática. O conflito central dessa cena reside em:",
        "alternativas": {
            "a": "O assassinato do cortesão castelhano Andeiro pelo Mestre de Avis dentro do palácio real e a imediata mobilização do povo nas ruas em resposta ao boato de que o Mestre estava em perigo mortal.",
            "b": "Um duelo pacífico de xadrez entre o bispo de Lisboa e o embaixador inglês para decidir a posse do castelo de Sintra.",
            "c": "A renúncia voluntária do Conde Andeiro às suas riquezas para fundar uma ordem de caridade para navegadores órfãos.",
            "d": "O bombardeio marítimo da cidade de Lisboa por caravelas espanholas comandadas pela imperatriz de Castela.",
            "e": "A condenação do Mestre de Avis ao exílio perpétuo nas florestas do norte da Europa por ordem do tribunal papal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o núcleo do acontecimento político: o Conde João Fernandes Andeiro era amante da regente Leonor Teles e representava a traição aos interesses lusitanos; sua execução pelo Mestre desencadeia o processo revolucionário.\n- **Etapa 2:** Observar a técnica narrativa de Fernão Lopes: o cronista entrelaça a tensão fechada no interior do aposento com a explosão das massas lisboetas do lado de fora, que arrombam portais armadas de ferramentas em defesa de seu herói."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A respeito da produção lírica contida no 'Cancioneiro Geral' (1516), de Garcia de Resende, a crítica literária destaca a transição da 'medida velha' para a modernidade. Contudo, essa coletânea NÃO apresenta ainda:",
        "alternativas": {
            "a": "A adoção dos decassílabos de padrão italiano (dolce stil novo) e a estrutura formal dos sonetos petrarquianos, que seriam introduzidos apenas por Sá de Miranda em 1527.",
            "b": "O emprego de versos em redondilhas com rimas ricas e tiradas de humor cortês entre os nobres dos salões régios.",
            "c": "A presença de cantigas com motes e voltas escritas em língua portuguesa e em língua castelhana por fidalgos da corte.",
            "d": "Composições satíricas e reflexões sobre a passagem do tempo e as desilusões da vida palaciana.",
            "e": "A separação definitiva entre o texto lírico autônomo e o acompanhamento musical dos instrumentos medievais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Situar o 'Cancioneiro Geral' no tempo: publicado em 1516, ele coroa o apogeu da 'medida velha' ibérica (redondilha de 5 e 7 sílabas), exibindo apuro formal e jogos de salão.\n- **Etapa 2:** Identificar a virada renascentista posterior: os sonetos, as oitavas, os tercetos e a métrica decassílaba italiana ('medida nova') só foram trazidos a Portugal por Sá de Miranda ao retornar da Itália em 1527."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Na dramaturgia de Gil Vicente, as peças dividem-se tradicionalmente em 'Autos' e 'Farsas'. Essa classificação funda-se na seguinte distinção de gênero e temática:",
        "alternativas": {
            "a": "Os autos possuem caráter marcadamente alegórico, moralizante e religioso (como na Trilogia das Barcas), enquanto as farsas retratam situações cotidianas profanas, conflitos matrimoniais e enganos cômicos da vida civil.",
            "b": "Os autos são tragédias sangrentas com mortes em cena, enquanto as farsas são poemas épicos narrando batalhas marítimas.",
            "c": "Os autos eram encenados unicamente em hospitais psiquiátricos, enquanto as farsas eram representadas nos tribunais de justiça.",
            "d": "Os autos foram escritos em prosa castelhana, enquanto as farsas foram compostas em latim eclesiástico arcaico.",
            "e": "Os autos utilizam cenários eletrônicos modernos, enquanto as farsas dispensam a atuação de atores e palavras verbais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir a natureza do auto vicentino: o auto medievalizante é uma representação de teor espiritual, litúrgico ou sacramental, na qual virtudes, vícios e destinos eternos confrontam-se em moldura teológica.\n- **Etapa 2:** Definir a natureza da farsa vicentina: a farsa enfoca a comédia profana e doméstica, explorando a psicologia popular, o adultério, a hipocrisia das aparências e os costumes terrenos com humor impiedoso."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "No 'Auto da Barca do Inferno', o Diabo acolhe cada pecador no cais com ironia mordaz, desconstruindo os símbolos terrenos de prestígio que cada alma carrega consigo. Essa desconstrução cênica evidencia o tema medieval de:",
        "alternativas": {
            "a": "O poder equalizador e democratizante da Morte, perante a qual nenhuma riqueza material, título nobiliárquico ou privilégio social terreno tem validade no julgamento eterno.",
            "b": "A superioridade indiscutível da nobreza feudal de sangue sobre todas as outras classes de trabalhadores da sociedade.",
            "c": "A invenção de um sistema financeiro de compra de passaportes diplomáticos no além-túmulo mediante pagamento em ouro.",
            "d": "A condenação indiscriminada de todas as criaturas humanas ao tormento irremediável sem possibilidade de graça divina.",
            "e": "A defesa do individualismo liberal moderno e da acumulação ilimitada de bens de capital na bolsa de valores."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o simbolismo dos objetos cênicos: o Fidalgo traz manto longo e pajem; o Onzeneiro, o bolsão de dinheiro; o Frade, espada e amante; o Juiz, processos jurídicos. Todos esses objetos revelam as culpas terrenas.\n- **Etapa 2:** Relacionar com o imaginário da Dança Macabra: Gil Vicente atualiza o tema clássico da morte como grande niveladora; perante a barca final, reis, mendigos, religiosos e juízes respondem unicamente por suas virtudes morais."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Analise a fala do Diabo ao receber o Fidalgo no cais do 'Auto da Barca do Inferno':\n\n'DIABO: À barca, à barca, senhores!\nOh! que maré tão de proa!\nEmbarcai, mui boa gente!\nQue haveis vós de estranhar?\nFIDALGO: Não há aqui outro navio?\nDIABO: Não, senhor, que este é o vosso...'\n\nA eficácia satírica desse diálogo reside primariamente em:",
        "alternativas": {
            "a": "A inversão irônica da subserviência: o Diabo trata o fidalgo com falso respeito cortesão para desferir o golpe da condenação inevitável ao inferno.",
            "b": "O pânico do Diabo perante a espada do nobre guerreiro, que o força a fugir e abandonar a embarcação no mar.",
            "c": "A apresentação de provas documentais cartorárias demonstrando que o fidalgo comprou a barca para seu uso particular.",
            "d": "A concordância imediata e alegre do fidalgo em viajar rumo ao fogo eterno para reencontrar amigos mundanos.",
            "e": "O desconhecimento do Diabo sobre a identidade social do nobre, acreditando tratar-se de um simples pescador de rio."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Examinar o tom empregado pelo Diabo: ele usa o vocabulário de deferência palaciana ('senhor', 'mui boa gente') com cinismo corrosivo, imitando a adulação a que o fidalgo estava habituado em vida.\n- **Etapa 2:** Interpretar a quebra da soberba: a resposta seca 'este é o vosso' aniquila a pretensão de privilégios aristocráticos do fidalgo; o nobre descobre repentinamente que sua barca exclusiva é justamente o navio da perdição eterna."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A figura de Brízida Vaz, a alcoviteira do 'Auto da Barca do Inferno', comparece ao porto trazendo 'seiscentos virgos postiços' e três arcas de feitiçarias. Em sua defesa perante o Anjo, ela argumenta ter prestado serviços essenciais à sociedade. Essa personagem exemplifica a sátira vicentina ao denunciar:",
        "alternativas": {
            "a": "O comércio clandestino da prostituição e a conivência hipócrita da alta sociedade e do clero, que contratavam seus serviços em segredo enquanto a condenavam em público.",
            "b": "A pureza e a santidade das freiras de clausura que oravam continuamente pela salvação de almas nobres.",
            "c": "A invasão de piratas espanhóis que sequestravam donzelas indefesas nas costas marítimas do reino português.",
            "d": "O trabalho diligente de enfermeiras voluntárias em hospitais de campanha durante epidemias de cólera.",
            "e": "A invenção de cosméticos e perfumes medicinais para tratamento dermatológico de doentes da corte régia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o ofício de Brízida Vaz: como alcoviteira (intermediária de encontros amorosos ilegítimos e 'consertadora de virgos'), ela abastecia os prazeres de clérigos e fidalgos lisboetas.\n- **Etapa 2:** Desvelar a hipocrisia social: ao afirmar que 'criou donzelas para os cônegos da Sé', Brízida expõe a podridão moral e a cumplicidade das próprias instituições religiosas que deveriam zelar pela moralidade pública."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Ao comparar o 'Auto da Barca do Inferno' (1517) com a 'Farsa de Inês Pereira' (1523), percebe-se a amplitude do gênio dramático de Gil Vicente. Enquanto o primeiro ancora-se na alegoria escatológica do Juízo Final, a segunda estrutura-se como comédia de costumes. Sob o ponto de vista da crítica social vicentina, a continuidade entre as duas obras reside em:",
        "alternativas": {
            "a": "O desmascaramento das ilusões provocadas pelas aparências enganosas, condenando tanto a hipocrisia moral religiosa perante a morte quanto a vaidade romântica e o cinismo conjugal na vida terrena.",
            "b": "A apologia irrestrita do enriquecimento veloz através da agiotagem bancária e do comércio de escravizados africanos.",
            "c": "A exigência de que todas as mulheres portuguesas abandonassem o lar para fundar companhias de navegação transatlântica.",
            "d": "A defesa intransigente do dogma calvinista da predestinação absoluta das almas sem livre-arbítrio ético.",
            "e": "O abandono completo da poesia e do humor em favor de tragédias sangrentas com canibalismo e crimes de guerra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Correlacionar os eixos temáticos: na 'Barca', as almas julgam-se salvas por roupas e títulos vazios; na 'Farsa', Inês ilude-se com os galanteios falsos do escudeiro e depois trai abertamente o marido rústico.\n- **Etapa 2:** Sintetizar o vetor crítico vicentino: em ambos os registros (sagrado e profano), Gil Vicente combate a falsidade das aparências, demonstrando que as máscaras sociais desmoronam perante a verdade dos fatos e da morte."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "No desfecho da 'Farsa de Inês Pereira', a protagonista sobe nas costas do segundo marido (Pero Marques) para atravessar um rio rumo a um encontro amoroso com um ermitão galante. Essa cena cênica expressa o ápice da farsa vicentina porque:",
        "alternativas": {
            "a": "Materializa visualmente o provérbio 'mais quero asno que me carregue', transformando o marido tolo em montaria física de sua própria traição e consolidando a desfaçatez da mulher emancipada pelo engano.",
            "b": "Comprova a devoção religiosa sincera de Inês, que viajava em peregrinação ao santuário de Santiago de Compostela.",
            "c": "Demonstra o respeito absoluto e o carinho devotado entre esposos em casamentos arranjados da nobreza medieval.",
            "d": "Encena uma tragédia dolorosa na qual a protagonista morre afogada nas águas turbulentas do rio da aldeia.",
            "e": "Mostra a intervenção de anjos descidos do céu para reconciliar o casal em bênção sacramental do matrimônio."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o sentido literal e figurado da ação: Pero Marques age literalmente como 'asno que carrega', cantando inocentemente enquanto transporta a esposa nos ombros pelas águas para os braços do amante.\n- **Etapa 2:** Avaliar a contundência da crítica: a cena subverte os papéis tradicionais de autoridade patriarcal; a esperteza de Inês explora a ingenuidade do marido acomodado, coroando o triunfo da malícia cómica sobre a moralidade convencional."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Em 'O Velho da Horta' (1512), outra célebre farsa de Gil Vicente, um idoso proprietário apaixona-se perdidamente por uma jovem donzela que visita sua horta e é depenado financeiramente por uma alcoviteira esperta (Branca Gil). Essa obra articula uma crítica moral e estética a:",
        "alternativas": {
            "a": "O ridículo da paixão tardia e descompassada em homens velhos ('amor senil'), que abandonam a prudência da idade para cair em armadilhas de parasitas e intermediários inescrupulosos.",
            "b": "A cobrança excessiva de impostos sobre legumes e verduras promovida pela câmara municipal de Lisboa.",
            "c": "O perigo do vegetarianismo e do consumo de hortaliças cultivadas em solos com excesso de calcário.",
            "d": "A falta de água encanada e sistemas de irrigação artificial nas fazendas produtoras de frutas do Alentejo.",
            "e": "A proibição de casamentos entre nobres portugueses e damas da corte imperial da dinastia Ming da China."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o tipo cômico clássico: o 'senex amans' (o velho apaixonado) é uma matriz cômica que vem do teatro latino de Plauto e Terêncio, na qual o descontrole afetivo do idoso provoca o riso e a ruína econômica.\n- **Etapa 2:** Analisar a lição vicentina: ao tentar comprar a simpatia da donzela através de joias e promessas intermediadas pela alcoviteira, o velho perde hortas, dinheiro e dignidade, sendo punido pela própria ilusão cega."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP02",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "A língua utilizada por Gil Vicente em suas peças é um rico mosaico polifônico que atesta a encruzilhada cultural de Portugal nos primeiros anos do século XVI. Essa diversidade linguística caracteriza-se por:",
        "alternativas": {
            "a": "O bilinguismo luso-castelhano (muitas falas e peças inteiras são em espanhol da corte), mesclado ao linguajar rústico dos camponeses ('sayaguês'), ao latim macarrônico dos clérigos e aos jargões jurídicos.",
            "b": "A exigência de tradução de todas as réplicas dos atores para a língua francesa padrão ensinada na Sorbonne.",
            "c": "O uso exclusivo do grego ático antigo para afastar o público iletrado e atrair filósofos de Florença.",
            "d": "A criação de uma língua artificial codificada por números binários e símbolos matemáticos abstratos.",
            "e": "A abolição total das palavras verbais para que os atores se expressassem apenas por assobios e palmas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a situação sociolinguística da corte manuelina: o castelhano era língua de prestígio e da família real (D. Manuel casou-se com princesas espanholas), justificando a produção vicentina bilíngue.\n- **Etapa 2:** Reconhecer a caracterização linguística dos personagens: o dramaturgo faz da língua um índice de classe; o vilão fala linguajar arrevesado da serra, o padre um latim truncado e o fidalgo um português cerimonioso e artificial."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Sob o ponto de vista da periodização literária, alguns manuais classificavam erroneamente Gil Vicente como um autor 'renascentista clássico'. Os estudos filológicos modernos corrigem esse equívoco demonstrando que:",
        "alternativas": {
            "a": "A dramaturgia vicentina ignora a regra das três unidades aristotélicas (tempo, lugar e ação), não adota a métrica decassílaba italiana e permanece estruturalmente vinculada à tradição e ao moralismo medievalizante de transição.",
            "b": "Gil Vicente nasceu na cidade de Roma e jamais pisou no território de Portugal ou aprendeu a falar galego-português.",
            "c": "Todas as obras de Gil Vicente foram queimadas durante o terremoto de Lisboa sem deixar manuscritos remanescentes.",
            "d": "O dramaturgo pertencia a um movimento de vanguarda futurista do século XX defensor das máquinas velozes e aviões.",
            "e": "A Inquisição proibiu as peças de Gil Vicente por considerá-las escritas em defesa da reforma protestante luterana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a técnica construtiva vicentina: o teatro de Gil Vicente é episódico, livre de compartimentações rígidas de atos, e desloca-se livremente no espaço sem obedecer aos dogmas clássicos de Poética.\n- **Etapa 2:** Avaliar a fatura formal e filosófica: utilizando a redondilha tradicional, cenários simultâneos e moralismo teocêntrico, sua obra situa-se com perfeição no Humanismo de transição, anterior ao Classicismo camoniano de 1527."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Em uma perspectiva diacrônica da língua portuguesa, o estudo filológico das cantigas medievais galego-portuguesas (séculos XII a XIV) refuta com firmeza o preconceito linguístico de que o galego-português constituía um 'português primitivo ou errado'. A linguística histórica fundamenta essa refutação no fato de que:",
        "alternativas": {
            "a": "O galego-português era um sistema linguístico autônomo, plenamente estruturado, de altíssimo prestígio lírico na Península Ibérica, adotado inclusive por reis de Castela (como Afonso X) para a composição de poesia.",
            "b": "Essa língua foi inventada por gramáticos franceses que desejavam substituir o latim por um dialeto simplificado.",
            "c": "O idioma não possuía regras fonológicas nem flexões verbais, sendo falado apenas por crianças pequenas e animais.",
            "d": "Tratava-se de um código secreto de guerra utilizado por espiões ingleses para burlar as alfândegas reais.",
            "e": "A língua nunca foi registrada em manuscritos escritos, sobrevivendo apenas em gravuras rupestres de cavernas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a visão linear, anacrônica e preconceituosa: uma língua histórica não é um rascunho imperfeito de suas fases futuras; possui coerência interna, vocabulário refinado e ricas soluções sintáticas e poéticas.\n- **Etapa 2:** Comprovar o prestígio supranacional do galego-português: mesmo os monarcas castelhanos, como Afonso X, o Sábio (que oficializou o castelhano para a prosa jurídica), escolheram o galego-português para compor as grandiosas 'Cantigas de Santa Maria'."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "trovadorismo-cantigas-humanismo-gil-vicente",
        "enunciado": "Ao integrar as habilidades da BNCC para o Ensino Médio (EM13LP01, EM13LP02, EM13LP45, EM13LP46 e EM13LP49), o estudo das origens da literatura lusófona (Trovadorismo e Humanismo) consolida-se na formação cidadã dos estudantes contemporâneos ao:",
        "alternativas": {
            "a": "Promover a compreensão crítica das raízes históricas da língua portuguesa e o desenvolvimento de um olhar perspicaz sobre o riso satírico e o teatro como instrumentos perenes de denúncia social e emancipação humana.",
            "b": "Obrigar os jovens a abandonarem a língua falada atual para conversarem unicamente em galego-português arcaico no dia a dia.",
            "c": "Restringir o acesso à arte literária apenas aos estudantes que comprovarem ascendência genealógica nobre europeia.",
            "d": "Treinar estudantes para a memorização passiva de datas régias sem qualquer reflexão sobre os problemas do presente.",
            "e": "Substituir todas as disciplinas científicas e exatas da grade curricular pela leitura exclusiva de farsas vicentinas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Alinhar os propósitos pedagógicos da BNCC: estudar as origens não é mero exercício de erudição arqueológica; é entender a constituição da identidade linguística e cultural dos povos de língua portuguesa.\n- **Etapa 2:** Evidenciar a formação ético-estética: da dor lírica das cantigas ao riso corrosivo de Gil Vicente e ao olhar realista de Fernão Lopes, o estudante adquire ferramentas críticas para desmascarar falsidades do seu tempo e valorizar a palavra como força transformadora."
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
    print(f"Distribuição de Gabarito Cap 39: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "As Origens da Literatura Lusófona: Trovadorismo Feudal, Cantigas Galego-Portuguesas e a Transição Humanista com Gil Vicente"')
    md.append('ebook_fonte: "em-lp-c39-obj1-trovadorismo-cantigas-humanismo-gil-vicente.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: As Origens da Literatura Lusófona: Trovadorismo Feudal, Cantigas Galego-Portuguesas e a Transição Humanista com Gil Vicente")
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
    md.append("- BERARDINELLI, Cleonice. *Cantigas de trovadores medievais em português moderno*. Rio de Janeiro: Nova Fronteira, 2013.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- LOPES, Graça Videira. *A sátira trovadoresca galego-portuguesa*. Lisboa: Estampa, 1994.")
    md.append("- SARAIVA, António José; LOPES, Óscar. *História da literatura portuguesa*. 17. ed. Porto: Porto Editora, 1996.")
    md.append("- SPINA, Segismundo. *A lírica trovadoresca*. 2. ed. São Paulo: Edusp, 1991.")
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
    draft_path = "temp_draft_lp_em_c39.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-39-trovadorismo-humanismo-origens/ebooks/em-lp-c39-obj1-trovadorismo-cantigas-humanismo-gil-vicente-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 39 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()

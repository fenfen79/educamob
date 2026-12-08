# -*- coding: utf-8 -*-
"""
Script de Geração e Validação das 60 Questões de Língua Portuguesa - Ensino Médio
Capítulo 51: A Semana de Arte Moderna de 1922 e a Primeira Fase do Modernismo: Vanguardas Europeias, Ruptura Estética e Identidade Nacional
Objeto: em-lp-c51-obj1-semana-arte-moderna-vanguardas-mario-oswald
"""

import os
import re
import subprocess
import collections

PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

QUESTOES_RAW = [
    # ==========================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # ==========================================
    {
        "id": "q01",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A Semana de Arte Moderna, acontecimento catalisador da Primeira Fase do Modernismo brasileiro, realizou-se historicamente em:",
        "alternativas": {
            "a": "Fevereiro de 1922, nas dependências do Theatro Municipal de São Paulo.",
            "b": "Novembro de 1889, nos salões da Quinta da Boa Vista no Rio de Janeiro.",
            "c": "Setembro de 1930, nas praças públicas da cidade de Porto Alegre.",
            "d": "Maio de 1914, nas galerias de arte da cidade de Salvador.",
            "e": "Julho de 1945, no Museu Imperial da cidade de Petrópolis."
        },
        "gabarito": "a",
        "resolucao": "A Semana de Arte Moderna realizou-se nos dias 13, 15 e 17 de fevereiro de 1922 no Theatro Municipal de São Paulo, congregando artistas e escritores renovadores."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "No plano simbólico e cívico, o ano de 1922 ganhou enorme relevância nacional por coincidir com:",
        "alternativas": {
            "a": "As comemorações do Centenário da Independência Política do Brasil (1822–1922).",
            "b": "O primeiro centenário da Proclamação da República e do fim da monarquia.",
            "c": "A promulgação da primeira Constituição democrática e dos direitos sociais.",
            "d": "O cinquentenário da abolição formal do trabalho escravo no país.",
            "e": "O jubileu de ouro da fundação da Academia Brasileira de Letras."
        },
        "gabarito": "a",
        "resolucao": "O marco de 1922 celebrava cem anos da emancipação política de Portugal, motivando os modernistas a exigirem uma segunda independência: a emancipação cultural e mental."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "No contexto sociopolítico de 1922, o esgotamento do pacto oligárquico do 'café com leite' foi evidenciado por eventos como:",
        "alternativas": {
            "a": "O levante tenentista dos Dezoito do Forte de Copacabana e a fundação do Partido Comunista Brasileiro (PCB).",
            "b": "A vitória pacífica de candidatos socialistas em todas as prefeituras do interior fluminense.",
            "c": "A restauração compulsória dos títulos de nobreza imperial pelas câmaras de vereadores.",
            "d": "A dissolução voluntária das forças armadas regulares para a criação de guardas cívicas.",
            "e": "O fechamento de todas as indústrias paulistas por falta de fornecimento de energia a vapor."
        },
        "gabarito": "a",
        "resolucao": "O ano de 1922 foi marcado pela agitação política com a rebelião dos 18 do Forte de Copacabana e a fundação do PCB, revelando a crise profunda da República Velha."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O principal estopim que uniu os jovens modernistas paulistas em torno de uma causa comum ocorreu em 1917, quando:",
        "alternativas": {
            "a": "Monteiro Lobato publicou um artigo feroz atacando a Exposição de Pintura Moderna de Anita Malfatti.",
            "b": "Olavo Bilac proibiu a circulação de revistas poéticas no Theatro Municipal.",
            "c": "Raimundo Correia destruiu os manuscritos inéditos de Guilherme de Almeida.",
            "d": "Alberto de Oliveira expulsou os pintores vanguardistas da redação de seu jornal.",
            "e": "Graça Aranha renunciou à carreira diplomática para fundar um partido operário."
        },
        "gabarito": "a",
        "resolucao": "O artigo de Monteiro Lobato ('Paranoia ou Mistificação?') acusava a arte expressionista de Anita de demência mental; o ataque indignou jovens intelectuais que formaram o núcleo de 1922."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A apropriação do Futurismo italiano pelos modernistas brasileiros da Primeira Fase caracterizou-se pela:",
        "alternativas": {
            "a": "Celebração do dinamismo urbano e da simultaneidade moderna com expressa rejeição ao militarismo fascista.",
            "b": "Cópia cega de todos os manifestos belicistas de Filippo Marinetti em favor de guerras de extermínio.",
            "c": "Destruição sistemática de todas as locomotivas a vapor e veículos automotores da cidade.",
            "d": "Adoção exclusiva do latim clássico em partituras orquestrais e versos líricos de cordel.",
            "e": "Proibição da representação de bondes elétricos e fábricas em telas plásticas e poesias."
        },
        "gabarito": "a",
        "resolucao": "Os modernistas assimilaram a velocidade, a técnica e as máquinas do Futurismo, mas repeliram terminantemente a apologia da violência e da guerra pregada por Marinetti."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A técnica cubista de fragmentação e montagem de múltiplos planos da realidade influenciou na literatura brasileira a criação de:",
        "alternativas": {
            "a": "Poemas-pílula caracterizados pela concisão visual, justaposição instantânea de cenas e humor telegráfico.",
            "b": "Tratados enciclopédicos em latim com descrições detalhadas da anatomia de animais marinhos.",
            "c": "Sermões eclesiásticos redigidos segundo a retórica conceptista barroca do padre Antônio Vieira.",
            "d": "Romances de costumes burgueses de quatrocentos capítulos com enredos sentimentais melodramáticos.",
            "e": "Sonetos em decassílabos heroicos rigorosamente submetidos às regras das rimas ricas e raras."
        },
        "gabarito": "a",
        "resolucao": "Oswald de Andrade utilizou a técnica cubista de corte e colagem de imagens para estruturar seus poemas-pílula, sintetizando cenas inteiras em flashes telegráficos."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A vanguarda do Expressionismo destacou-se nas artes plásticas modernistas de Anita Malfatti e Lasar Segall por meio de:",
        "alternativas": {
            "a": "Distorções dramáticas das figuras, cores não miméticas e exteriorização da angústia psíquica interior.",
            "b": "Cópia fotográfica minuciosa de vasos gregos com acabamentos polidos de porcelana imperial.",
            "c": "Quadros geométricos monocromáticos que recusavam qualquer representação de figuras humanas.",
            "d": "Ilustrações científicas de botânica para manuais agrícolas de exportação cafeeira.",
            "e": "Painéis renascentistas dedicados à glorificação pacífica de reis absolutistas portugueses."
        },
        "gabarito": "a",
        "resolucao": "O Expressionismo prioriza a emoção e o sofrimento da alma sobre a cópia fiel da realidade, manifestando-se nas pinceladas tensas e deformações anatômicas de Anita."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A influência do Surrealismo nas obras da Primeira Fase manifestou-se principalmente na exploração de:",
        "alternativas": {
            "a": "Mitos populares, fluxos oníricos, escrita desacorrentada e elementos do inconsciente, como em Macunaíma.",
            "b": "Fórmulas matemáticas exatas para calcular o número de sílabas poéticas em redondilhas.",
            "c": "Registros policiais e laudos periciais de homicídios ocorridos no cais do porto santista.",
            "d": "Manuais burocráticos de procedimentos administrativos das secretarias de finanças.",
            "e": "Cartilhas de boas maneiras europeias para moças casadoiras da aristocracia cafeeira."
        },
        "gabarito": "a",
        "resolucao": "A liberdade do inconsciente e a imaginação mítica surrealista nutriram o universo fabular e rapsódico de Mário de Andrade em Macunaíma."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Na primeira noite da Semana de Arte Moderna (13 de fevereiro de 1922), a conferência inaugural foi realizada por:",
        "alternativas": {
            "a": "Graça Aranha, que discursou sobre 'A emoção estética na Arte Moderna'.",
            "b": "Olavo Bilac, que defendeu a permanência eterna da métrica clássica parnasiana.",
            "c": "Coelho Neto, que exigiu a interdição imediata de esculturas de vanguarda.",
            "d": "Castro Alves, que declamou poesias cívicas sobre a abolição da escravatura.",
            "e": "Raimundo Correia, que apresentou um estudo detalhado sobre o pombo-correio."
        },
        "gabarito": "a",
        "resolucao": "O escritor Graça Aranha, respeitado membro da Academia Brasileira de Letras, deu peso institucional ao evento ao proferir o discurso que abriu a Semana de 1922."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O momento mais tumultuado da segunda noite da Semana (15 de fevereiro) deu-se quando Ronald de Carvalho declamou o poema:",
        "alternativas": {
            "a": "'Os Sapos', de Manuel Bandeira, provocando vaias ensurdecedoras, miados e pateadas da plateia.",
            "b": "'Navio Negreiro', de Castro Alves, comovendo o auditório até às lágrimas de devoção cívica.",
            "c": "'Canção do Exílio', de Gonçalves Dias, recebendo aplausos unânimes dos barões presentes.",
            "d": "'Vaso Chinês', de Alberto de Oliveira, elogiado pela nobreza de sua rima rica e métrica severa.",
            "e": "'Meus Oito Anos', de Casimiro de Abreu, entoado em coro por senhoras da sociedade paulista."
        },
        "gabarito": "a",
        "resolucao": "A declamação de 'Os Sapos' ridicularizou impiedosamente o Parnasianismo, levando a elite conservadora a vaiar e vaiar ruidosamente no Theatro Municipal."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "No poema 'Os Sapos', a expressão 'O sapo-tanoeiro, / Parnasiano aguado' destina-se a ridicularizar:",
        "alternativas": {
            "a": "Os poetas parnasianos que tratavam a poesia como martelamento mecânico e obsessão por regras métricas.",
            "b": "Os músicos eruditos alemães que compunham sinfonias para orquestras barrocas.",
            "c": "Os pintores expressionistas que utilizavam cores berrantes em suas telas modernas.",
            "d": "Os operários italianos que trabalhavam no conserto de trilhos de bondes elétricos.",
            "e": "Os jangadeiros nordestinos que cantavam toadas populares no litoral alagoano."
        },
        "gabarito": "a",
        "resolucao": "Ao comparar o parnasiano a um tanoeiro (fabricante de tonéis) que martela versos sem inspiração poética real, Bandeira demoliu o prestígio acadêmico da escola rival."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Na terceira noite da Semana (17 de fevereiro), o público do Theatro Municipal vaiou o compositor Heitor Villa-Lobos porque:",
        "alternativas": {
            "a": "Entrou no palco de casaca e chinelo em um dos pés em virtude de um furúnculo, o que foi interpretado como deboche.",
            "b": "Recusou-se a reger os instrumentos da orquestra sinfônica por motivos de disputa salarial.",
            "c": "Executou marchas militares da Prússia em homenagem à infantaria do marechal Floriano Peixoto.",
            "d": "Quebrou intencionalmente seu violoncelo no tablado como demonstração de repúdio à música.",
            "e": "Apresentou canções tradicionais portuguesas do tempo das navegações cabralinas."
        },
        "gabarito": "a",
        "resolucao": "Villa-Lobos usava chinelo devido a uma infecção dolorosa no pé, mas o auditório exasperado com as inovações musicais julgou a cena como afronta deliberada às normas sociais."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Considerado o marco inaugural da lírica modernista brasileira, o livro 'Pauliceia Desvairada' (1922) foi escrito por:",
        "alternativas": {
            "a": "Mário de Andrade.",
            "b": "Manuel Bandeira.",
            "c": "Oswald de Andrade.",
            "d": "Menotti Del Picchia.",
            "e": "Guilherme de Almeida."
        },
        "gabarito": "a",
        "resolucao": "'Pauliceia Desvairada' consolidou a revolução lírica em 1922, trazendo a metrópole paulistana como protagonista e instituindo o verso livre descondicionado."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "No 'Prefácio Interessantíssimo' de 'Pauliceia Desvairada', Mário de Andrade formulou a teoria do:",
        "alternativas": {
            "a": "Polifonismo Poético, baseado na emissão de sensações líricas simultâneas e superpostas como acordes musicais.",
            "b": "Parnasianismo Tropical, exigindo o retorno do rigor alexandrino e o culto das rimas ricas.",
            "c": "Teatro do Absurdo, prevendo o cancelamento total da comunicação oral entre os seres humanos.",
            "d": "Determinismo Climático, segundo o qual a poesia depende do índice pluviométrico regional.",
            "e": "Realismo Socialista, determinando que todo poema deve louvar os planos de metas industriais."
        },
        "gabarito": "a",
        "resolucao": "Inspirando-se nas harmonias e dissonâncias musicais, Mário postulou que os versos deveriam soar simultaneamente para espelhar a multiplicidade viva da cidade grande."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Em 'Macunaíma' (1928), o subtítulo 'O herói sem nenhum caráter' indica em sentido antropológico que:",
        "alternativas": {
            "a": "O povo brasileiro estava em processo de formação, possuindo uma identidade aberta, fluida e sincrética.",
            "b": "O protagonista era um indivíduo desonesto e ladrão condenado pelas leis penais vigentes.",
            "c": "A população nacional carecia de inteligência para governar suas próprias instituições republicanas.",
            "d": "Os indígenas eram incapazes de expressar sentimentos morais de nobreza e dignidade.",
            "e": "O autor desejava ofender a memória dos pioneiros bandeirantes paulistas da época colonial."
        },
        "gabarito": "a",
        "resolucao": "Em termos culturais, 'sem nenhum caráter' não significa desonestidade moral, mas ausência de um traço psicológico estático e cristalizado: o brasileiro ainda está se definindo."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Na rapsódia 'Macunaíma', o gigante comedor de gente que retém a pedra mágica muiraquitã na cidade de São Paulo intitula-se:",
        "alternativas": {
            "a": "Venceslau Pietro Pietra (Piaimã).",
            "b": "Cassi Jones de Todos os Santos.",
            "c": "Major Policarpo Quaresma.",
            "d": "Ricardo Coração dos Outros.",
            "e": "Padre Belchior de Pontes."
        },
        "gabarito": "a",
        "resolucao": "Piaimã é o gigante devorador que sintetiza a predação capitalista de São Paulo e contra o qual Macunaíma trava batalhas para recuperar o talismã sagrado."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "No 'Manifesto da Poesia Pau-Brasil' (1924), Oswald de Andrade defendeu a formulação de uma poesia que:",
        "alternativas": {
            "a": "Fosse de exportação, substituindo a cópia de modelos europeus pela valorização da imaginação brasileira.",
            "b": "Copiasse integralmente os modelos épicos da tragédia clássica grega de Sófocles.",
            "c": "Proibisse o uso de palavras de origem tupi e africana em composições líricas urbanas.",
            "d": "Exaltasse os generais monarquistas responsáveis pelo combate a movimentos populares sertanejos.",
            "e": "Limitasse a literatura ao relato burocrático de transações de café no porto de Santos."
        },
        "gabarito": "a",
        "resolucao": "Oswald propunha inverter o fluxo colonial: o Brasil, que sempre exportara matérias-primas e importara cultura da Europa, deveria exportar sua poesia viva e espontânea para o mundo."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Publicado em 1928, o 'Manifesto Antropófago' de Oswald de Andrade propunha simbolicamente a:",
        "alternativas": {
            "a": "Devoração crítica da cultura e da técnica estrangeiras para recriá-las de modo autônomo e brasileiro.",
            "b": "Prática literal do canibalismo de prisioneiros militares capturados em quartéis da capital.",
            "c": "Interdição de qualquer intercâmbio cultural ou comercial com as nações do continente europeu.",
            "d": "Destruição de bibliotecas públicas para substituir os livros por transmissões telegráficas.",
            "e": "Adoção compulsória da língua inglesa em todas as correspondências do comércio atacadista."
        },
        "gabarito": "a",
        "resolucao": "A antropofagia cultural não é isolacionismo: é a deglutição do conhecimento colonizador, filtrando o que interessa e gerando uma arte autenticamente híbrida e nacional."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP52",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "No célebre poema manifesto 'Poética', de Manuel Bandeira, o eu lírico proclama com rebeldia:",
        "alternativas": {
            "a": "'Estou farto do lirismo comedido / Do lirismo bem-comportado / Do lirismo funcionário público...'",
            "b": "'Batemos asas para os céus augustos / Onde repousam anjos celestiais...'",
            "c": "'Minha terra tem palmeiras onde canta o sabiá / As aves que aqui gorjeiam não gorjeiam como lá...'",
            "d": "'Deus te guarde, herói sublime / Que combates a tirania nas matas...'",
            "e": "'Pelas estradas desertas cavalgam os cavaleiros / Procurando a donzela do castelo encantado...'"
        },
        "gabarito": "a",
        "resolucao": "Em 'Poética' (do livro 'Libertinagem'), Bandeira rasga as regras do bom-mocismo poético e reivindica a liberdade total de expressão lírica."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP52",
        "dificuldade": "basico",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O poema 'Vou-me embora pra Pasárgada', antológico texto de Manuel Bandeira, constrói Pasárgada como:",
        "alternativas": {
            "a": "Um reino mítico de refúgio interior onde reina a liberdade absoluta e todos os desejos são acolhidos.",
            "b": "Uma colônia penal de trabalhos forçados no deserto para punir desertores da guarda civil.",
            "c": "Uma repartição ministerial do Rio de Janeiro onde os funcionários assinam o livro de ponto.",
            "d": "Uma estação ferroviária da Central do Brasil dominada pela criminalidade suburbana.",
            "e": "Um hospital psiquiátrico público reservado à internação de intelectuais doentes da corte."
        },
        "gabarito": "a",
        "resolucao": "Pasárgada é a utopia lírica de Bandeira: o país imaginário onde o poeta doente encontra acolhimento, afeto, prazer e liberdade irrestrita."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # ==========================================
    {
        "id": "q21",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A contradição histórica inerente à realização da Semana de Arte Moderna de 1922 no Theatro Municipal de São Paulo residia no fato de que:",
        "alternativas": {
            "a": "O festival revolucionário e antiburguês foi financiado e patrocinado pela própria elite cafeeira paulista.",
            "b": "O evento foi promovido clandestinamente por sindicatos operários armados nos porões das fábricas.",
            "c": "Os ingressos eram distribuídos gratuitamente apenas para os lavradores sem-terra do vale do Paraíba.",
            "d": "Os artistas participantes foram expulsos da capital pelo governo estadual antes da abertura oficial.",
            "e": "A Igreja Católica proibiu qualquer manifestação musical no interior do teatro por motivos dogmáticos."
        },
        "gabarito": "a",
        "resolucao": "Houve uma tensão dialética: barões e industriais de São Paulo, desejando conferir ares de metrópole moderna à sua cidade, financiaram artistas que atacavam a cultura conservadora dessa mesma elite."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A reação inicial da imprensa e do público paulistano às apresentações e exposições da Semana de 1922 demonstrou que:",
        "alternativas": {
            "a": "O movimento foi recebido com hostilidade, escândalo e zombarias, longe de obter consagração imediata.",
            "b": "Houve imediata adesão popular e aclamação unânime por todas as academias literárias do país.",
            "c": "O evento passou totalmente despercebido sem qualquer linha publicada nos jornais da época.",
            "d": "A elite comprou todos os quadros expostos no primeiro dia para formar coleções estatais.",
            "e": "Os críticos parnasianos elogiaram a moderação e o respeito às normas métricas tradicionais."
        },
        "gabarito": "a",
        "resolucao": "A Semana foi um escândalo barulhento; as vaias e charges zombeteiras na imprensa comprovaram o choque causado pelas vanguardas na mentalidade provinciana da época."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A metáfora da Antropofagia formulada por Oswald de Andrade diferencia-se de um nacionalismo xenófobo porque:",
        "alternativas": {
            "a": "Não fecha as fronteiras ao estrangeiro, mas exige a ingestão crítica de suas inovações para nutrição da arte nacional.",
            "b": "Prega o retorno nostálgico e puro às florestas intocadas anteriores à chegada das caravelas portuguesas.",
            "c": "Determina a destruição física de todos os livros científicos e literários impressos na Europa.",
            "d": "Exige a renúncia da identidade brasileira em favor da assimilação passiva das modas parisienses.",
            "e": "Defende o isolamento geográfico absoluto do país para evitar contaminações culturais externas."
        },
        "gabarito": "a",
        "resolucao": "A Antropofagia precisa do 'outro' para se alimentar: devora as vanguardas e a técnica forasteira, mastiga suas virtudes, expele o veneno colonial e produz algo novo e soberano."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "No poema 'Erro de Português' ('Quando o português chegou / Debaixo duma bruta chuva / Vestiu o índio...'), Oswald de Andrade opera:",
        "alternativas": {
            "a": "Uma desconstrução irônica do mito colonial da catequese civilizadora aliada a uma ambiguidade sobre a língua portuguesa.",
            "b": "Uma denúncia violenta contra os meteorologistas que não previram tempestades na costa da Bahia.",
            "c": "Um tratado antropológico formal que defende o uso de armaduras de ferro no calor dos trópicos.",
            "d": "Um ataque rancoroso aos povos originários por não utilizarem calçados de couro manufaturados.",
            "e": "Um elogio apaixonado aos jesuítas coloniais pela introdução da gramática lusitana nos aldeamentos."
        },
        "gabarito": "a",
        "resolucao": "O poema desconstrói a imposição das roupas morais e religiosas da Europa aos nativos e joga com o duplo sentido de 'português' (o colonizador lusitano e as regras gramaticais rígidas da língua)."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O bordão recorrente de Macunaíma ('Ai! que preguiça!...') assume uma dimensão crítica profunda porque:",
        "alternativas": {
            "a": "Subverte a moral burguesa e disciplinar do trabalho fabril que a elite industrial tentava impor ao país.",
            "b": "Confirma as teses racistas europeias de que os trópicos produzem seres biologicamente incapazes de raciocinar.",
            "c": "Comprova a necessidade de introduzir castigos físicos compulsórios nas oficinas mecânicas da capital.",
            "d": "Representa um pedido desesperado de socorro médico em virtude de uma endemia parasitária grave.",
            "e": "Demonstra o fracasso absoluto de qualquer forma de narrativa mítica inspirada em lendas indígenas."
        },
        "gabarito": "a",
        "resolucao": "A preguiça do herói é resistência poética e recusa à alienação da esteira industrial moderna, afirmando o tempo mítico da fruição da vida contra a obsessão pelo lucro."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Do ponto de vista linguístico, a narrativa de 'Macunaíma' constitui um marco revolucionário por:",
        "alternativas": {
            "a": "Construir um laboratório estilístico unificador que funde falares regionais, giros orais e vocábulos tupis e iorubás.",
            "b": "Impor o modelo gramatical arcaico dos sermões renascentistas portugueses do século XVI.",
            "c": "Proibir o emprego de qualquer neologismo ou termo popular consagrado pelas massas urbanas.",
            "d": "Copiar a sintaxe estrita dos manuais acadêmicos de retórica jurídica da corte imperial.",
            "e": "Utilizar exclusivamente diálogos monossilábicos em código Morse para imitar telégrafos modernos."
        },
        "gabarito": "a",
        "resolucao": "Mário de Andrade combinou elementos do falar caipira, nordestino, amazônico e suburbano, forjando uma tessitura literária própria que emancipou a escrita brasileira do purismo de Lisboa."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Ao proclamar no poema 'Os Sapos' que 'Não há mais poesia, / Mas há artes poéticas...', Manuel Bandeira denuncia que:",
        "alternativas": {
            "a": "Os poetas acadêmicos dominavam todas as normas técnicas da métrica, mas haviam sufocado a alma emotiva da poesia.",
            "b": "A língua portuguesa tornara-se incapaz de produzir versos após a derrocada do império romano.",
            "c": "As escolas de arte deveriam ser fechadas para que a população aprendesse apenas contabilidade comercial.",
            "d": "Os animais aquáticos eram os únicos seres dotados de sensibilidade lírica genuína na natureza.",
            "e": "A arte da poesia deveria ser substituída por transmissões radiofônicas de boletins de tempo."
        },
        "gabarito": "a",
        "resolucao": "O dístico zomba da esterilidade parnasiana: de nada adianta dominar as regras manuais ('artes poéticas') se a verdadeira vibração poética e o sopro lírico estão ausentes."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP52",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A convivência cotidiana de Manuel Bandeira com a ameaça precoce da morte por tuberculose refletiu-se em sua poética na:",
        "alternativas": {
            "a": "Celebração do milagre das coisas simples do cotidiano e no abandono de afetações grandiloquentes.",
            "b": "Composição de tratados teológicos que negavam a existência de qualquer prazer terreno aos homens.",
            "c": "Exaltação enfática de cavaleiros medievais que venciam batalhas sangrentas sem sofrer ferimentos.",
            "d": "Adesão cega ao positivismo científico que prometia a imortalidade física por meio de maquinismos.",
            "e": "Recusa em escrever sobre a vida privada para dedicar-se unicamente a hinos patrióticos oficiais."
        },
        "gabarito": "a",
        "resolucao": "A fragilidade biológica levou Bandeira a despir sua poesia de ornamentos fúteis, encontrando a mais comovente beleza nos gestos mínimos, na ternura humilde e na verdade da existência."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A estrutura telegráfica e visual do poema-pílula de Oswald de Andrade dialoga diretamente com:",
        "alternativas": {
            "a": "Os recursos expressivos da publicidade comercial moderna e a velocidade dos meios de comunicação de massa.",
            "b": "Os manuscritos religiosos em pergaminho redigidos lentamente por copistas nos conventos medievais.",
            "c": "Os autos sacros de transição humanista encenados nas capelas ibéricas do século XVI.",
            "d": "Os discursos parlamentares solenes pronunciados pelos senadores vitalícios da monarquia brasileira.",
            "e": "Os romances de cavalaria que descreviam em centenas de páginas os torneios da corte do rei Arthur."
        },
        "gabarito": "a",
        "resolucao": "O poema-pílula absorveu a rapidez dos cartazes de rua, dos jornais diários e da linguagem dos reclames publicitários, unindo concisão, humor e choque reflexivo."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Telas capitais de Tarsila do Amaral, como 'A Negra' (1923) e 'Abaporu' (1928), consolidaram visualmente a Primeira Fase ao:",
        "alternativas": {
            "a": "Unir a síntese formal e as cores vivas tropicais à representação vigorosa e telúrica das raízes populares brasileiras.",
            "b": "Copiar a iluminação sombria e acadêmica das academias de pintura histórica do império francês.",
            "c": "Retratar exclusivamente paisagens geladas das estepes russas e das florestas coníferas nórdicas.",
            "d": "Recusar quaisquer tonalidades quentes em favor de composições puramente cinzentas e burocráticas.",
            "e": "Pintar retratos oficiais de embaixadores da corte britânica trajando perucas brancas aristocráticas."
        },
        "gabarito": "a",
        "resolucao": "Tarsila do Amaral forjou a visualidade modernista definitiva: linhas geométricas cubistas preenchidas por cores caipiras e tropicais, dando corpo aos manifestos Pau-Brasil e Antropófago."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A apropriação seletiva das vanguardas europeias pelos modernistas brasileiros diferenciava-se do mero mimetismo colonial porque:",
        "alternativas": {
            "a": "Submetia os procedimentos técnicos importados às urgências e especificidades históricas e culturais do Brasil.",
            "b": "Exigia que todos os poemas nacionais fossem traduzidos e aprovados previamente por academias de Paris.",
            "c": "Proibia a circulação de revistas e quadros produzidos por artistas que residissem em território brasileiro.",
            "d": "Defendia a destruição de todas as manifestações populares tradicionais do sertão e do litoral.",
            "e": "Declarava a superioridade moral dos impérios colonialistas europeus sobre os povos colonizados."
        },
        "gabarito": "a",
        "resolucao": "Em vez de copiar fórmulas passivamente, o Modernismo utilizou as ferramentas libertárias das vanguardas (como a quebra de sintaxe e o verso livre) para expressar a realidade brasileira autêntica."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O contraste entre o indígena Peri, de 'O Guarani' (José de Alencar), e o herói Macunaíma, de Mário de Andrade, evidencia que:",
        "alternativas": {
            "a": "Peri foi idealizado como um cavaleiro europeu civilizado, enquanto Macunaíma encarna a contradição e a força telúrica do povo real.",
            "b": "Peri representava a malandragem urbana do subúrbio carioca, enquanto Macunaíma era um nobre cortesão diplomado em direito.",
            "c": "Ambos compartilhavam a mesma aversão às matas tropicais e o desejo de residir nos palácios de Londres.",
            "d": "Alencar e Mário de Andrade pertenciam à mesma corrente naturalista devotada a patologias anatômicas.",
            "e": "Nenhum dos dois personagens possuía ligação com as tradições culturais originárias do território brasileiro."
        },
        "gabarito": "a",
        "resolucao": "Enquanto o Romantismo enquadrou o indígena nos moldes do nobre herói cavaleiresco branco, o Modernismo desmistificou essa pose: Macunaíma é feio, esperto, preguiçoso e complexo, como a vida real."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O interesse fervoroso dos modernistas de 1922 em redescobrir as cidades históricas de Minas Gerais e a arte de Aleijadinho comprova que:",
        "alternativas": {
            "a": "O movimento não repudiava o passado brasileiro, mas buscava as raízes autênticas e originais da nacionalidade.",
            "b": "O grupo modernista pretendia restaurar o absolutismo monárquico português no estado de Minas Gerais.",
            "c": "Os escritores planejavam destruir as igrejas de ouro para edificar fábricas de automóveis em Ouro Preto.",
            "d": "A arte barroca mineira era considerada pelos modernistas como uma cópia servil dos manuais de Lisboa.",
            "e": "Os artistas paulistas buscavam refúgio religioso para abandonar em definitivo as vanguardas estéticas."
        },
        "gabarito": "a",
        "resolucao": "A célebre 'viagem de descoberta do Brasil' a Minas Gerais em 1924 revelou aos modernistas que o Barroco mestiço de Aleijadinho já continha a semente de uma arte verdadeiramente nacional e original."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O influxo do Dadaísmo na produção modernista da Primeira Fase manifestou-se preferencialmente através de:",
        "alternativas": {
            "a": "Humor iconoclasta, irreverência, deboche de regras consagradas e paródia aos monumentos culturais solenes.",
            "b": "Submissão rigorosa às regras de concordância sintática estipuladas pelos gramáticos lusitanos.",
            "c": "Composição de hinos oficiais encomendados pelas secretarias de educação para desfiles escolares.",
            "d": "Desenho milimétrico de figuras mitológicas clássicas em gravuras de cobre para coleções raras.",
            "e": "Construção de templos neorromânicos destinados a abrigar cinzas de poetas acadêmicos falecidos."
        },
        "gabarito": "a",
        "resolucao": "O Dadaísmo alimentou o espírito anárquico e provocador do Modernismo de 1922, dinamitando a seriedade pomposa dos bacharéis por meio da gargalhada e do escárnio libertador."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A incorporação das pesquisas do etnólogo alemão Theodor Koch-Grünberg em 'Macunaíma' demonstra o empenho de Mário de Andrade em:",
        "alternativas": {
            "a": "Fundamentar sua recriação mítica em relatos verídicos recolhidos diretamente junto a povos indígenas do norte do país.",
            "b": "Provar que os contos orais dos povos da Amazônia deveriam ser destruídos em nome da fé cristã.",
            "c": "Demonstrar a superioridade da civilização industrial sobre as cosmologias e saberes tradicionais dos povos originários.",
            "d": "Substituir os mitos afro-indígenas por fábulas pastoris recolhidas nos bosques da Baviera germânica.",
            "e": "Redigir um compêndio escolar de botânica destinado a produtores rurais da serra fluminense."
        },
        "gabarito": "a",
        "resolucao": "Mário de Andrade utilizou o material etnográfico rigoroso de Koch-Grünberg sobre os mitos dos índios Taulipang e Arecuná, transformando-o na matéria poética viva da rapsódia."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "No combate à diglossia no Brasil, os modernistas da Primeira Fase insurgiram-se contra a clivagem artificial entre:",
        "alternativas": {
            "a": "A 'língua dos bacharéis' (pedante, artificial e lusitana) e a 'língua do povo' (viva, pulsante e espontânea).",
            "b": "O latim eclesiástico praticado nas catedrais e o grego clássico falado nos tribunais estaduais.",
            "c": "A língua espanhola utilizada nas fronteiras e a língua francesa ensinada nas fazendas de café.",
            "d": "O tupi-guarani falado pelos diplomatas e o dialeto vêneto adotado pelas câmaras municipais.",
            "e": "A gíria militar dos quartéis e os discursos em prosa proferidos por navegadores da Marinha."
        },
        "gabarito": "a",
        "resolucao": "Os escritores de 1922 defenderam que a literatura deveria aproximar-se da sintaxe viva falada nas ruas brasileiras, repudiando o falar postiço dos doutores de cartola."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A atitude do escritor Graça Aranha ao liderar a abertura da Semana de 1922 causou espanto no meio cultural porque:",
        "alternativas": {
            "a": "Era um consagrado membro da Academia Brasileira de Letras e rompia publicamente com a rigidez de seus pares.",
            "b": "Exercia a função de ministro da Guerra e apoiava motins de soldados nas fortalezas marítimas.",
            "c": "Jamais havia lido uma obra de literatura até o momento em que subiu ao tablado do Theatro Municipal.",
            "d": "Defendia que os escritores brasileiros fossem deportados para colônias penais na África ocidental.",
            "e": "Recusava a pintura a óleo por considerá-la uma invenção diabólica proibida pelas encíclicas papais."
        },
        "gabarito": "a",
        "resolucao": "Graça Aranha pertencia à elite do cânone acadêmico nacional; ao patrocinar e defender as inovações dos jovens rebeldes modernistas, provocou um abalo sísmico na ABL."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A proposta sonora de Heitor Villa-Lobos nas apresentações musicais da Semana de 1922 rompeu com a tradição ao:",
        "alternativas": {
            "a": "Incorporar polirritmias afro-indígenas, toadas rurais e sons da floresta tropical à orquestração sinfônica erudita.",
            "b": "Executar exclusivamente marchas militares austríacas com fanfarras de cornetas douradas.",
            "c": "Proibir o uso de instrumentos de corda e percussão em teatros e auditórios municipais.",
            "d": "Exigir que as sinfonias fossem cantadas unicamente em língua russa por corais de imigrantes.",
            "e": "Impor o silêncio fúnebre aos músicos durante os concertos como manifestação pacifista."
        },
        "gabarito": "a",
        "resolucao": "Villa-Lobos revolucionou a música ao quebrar a subserviência aos moldes europeus, inserindo chocalhos, berimbaus, atabaques e ritmos populares no repertório sinfônico."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "Em 'Pauliceia Desvairada', a cidade de São Paulo não é descrita sob a ótica pastoral bucólica, mas como:",
        "alternativas": {
            "a": "Uma metrópole industrial dissonante, cosmopolita, febril e dilacerada por conflitos de classes e etnias.",
            "b": "Uma aldeia pacata de pescadores caiçaras que viviam da colheita manual de mariscos no manguezal.",
            "c": "Um feudo medieval cercado por muralhas de pedra habitado exclusivamente por nobres cavaleiros.",
            "d": "Um convento silencioso onde religiosos passavam o dia copiando textos litúrgicos da patrística.",
            "e": "Um balneário marítimo de águas cristalinas pontilhado por iates de embaixadores britânicos."
        },
        "gabarito": "a",
        "resolucao": "A Pauliceia de Mário de Andrade é a cidade do 'arlequinal', dos bondes em disparada, das multidões de imigrantes operários e da fumaça das fábricas, capturada em versos livres polifônicos."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP52",
        "dificuldade": "intermediario",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A publicação de 'Libertinagem' (1930), de Manuel Bandeira, encerra a Primeira Fase do Modernismo marcando:",
        "alternativas": {
            "a": "A maturação estética do movimento, unindo a liberdade formal modernista à mais profunda reflexão existencial cotidiana.",
            "b": "O retorno voluntário e unânime de todos os poetas às regras métricas do Parnasianismo oitocentista.",
            "c": "A interdição da linguagem coloquial nos periódicos em prol da restauração da gramática portuguesa de Coimbra.",
            "d": "O encerramento de todas as atividades literárias no Brasil em virtude da censura monárquica imperial.",
            "e": "A conversão de todos os escritores modernistas a doutrinas religiosas herméticas orientais."
        },
        "gabarito": "a",
        "resolucao": "'Libertinagem' representa o apogeu da fase heroica: a destruição inicial dos cânones dá lugar a uma voz lírica plenamente senhora de si, livre, emotiva e soberanamente brasileira."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # ==========================================
    {
        "id": "q41",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A dialética entre cosmopolitismo e nacionalismo na Primeira Fase do Modernismo articula-se em duas etapas interpretativas:",
        "alternativas": {
            "a": "Apropria-se das técnicas das vanguardas internacionais para romper com o academicismo e canaliza essas formas para a descoberta e afirmação do Brasil profundo.",
            "b": "Importa acriticamente os manifestos políticos do fascismo italiano e impõe a expulsão de todas as populações tradicionais dos centros urbanos.",
            "c": "Exige o isolamento econômico do país nos mercados mundiais e propõe a cópia estrita dos romances góticos da era vitoriana britânica.",
            "d": "Promove a destruição de toda a memória colonial brasileira e estabelece o latim clássico como língua obrigatória nas escolas públicas.",
            "e": "Submete a literatura nacional aos cânones dos salões de Versalhes e recusa qualquer contato com a música popular urbana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o contato com as vanguardas: os modernistas viajaram à Europa e assimilaram as rupturas do Cubismo, Futurismo e Surrealismo não para imitá-las passivamente, mas para adquirir instrumentos técnicos de libertação estética contra o formalismo acadêmico oitocentista.\n- **Etapa 2:** Evidenciar a destinação nacional do projeto: de posse dessa linguagem descondicionada (verso livre, montagem, coloquialismo), eles voltaram os olhos para o interior do Brasil, resgatando a cultura popular, as raízes indígenas e a oralidade viva como esteio da soberania cultural."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A audácia descolonizadora do 'Manifesto Antropófago' de Oswald de Andrade desdobra-se em duas etapas de reflexão teórica:",
        "alternativas": {
            "a": "Ressignifica o ritual de deglutição guerreira como recusa à submissão passiva e proclama a soberania híbrida da cultura nacional diante do colonizador.",
            "b": "Propõe o canibalismo físico de generais do exército e decreta a queima compulsória de todas as máquinas industriais da capital paulista.",
            "c": "Defende que os países colonizados devem apagar integralmente suas memórias originárias para adotar a língua francesa nos tribunais.",
            "d": "Comprova que o desenvolvimento cultural da América Latina dependia exclusivamente da imitação cega das cortes monárquicas europeias.",
            "e": "Sustenta que as artes plásticas devem abster-se de debates políticos para retratar apenas paisagens pastoris desprovidas de conflito."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a oposição colonial simplista: a Antropofagia recusa tanto a idolatria servil ao colonizador europeu quanto o isolamento xenófobo ingênuo; os tupinambás não comiam o inimigo por ódio, mas para assimilar sua força e sua bravura.\n- **Etapa 2:** Afirmar a soberania criativa: ao deglutir a técnica ocidental e triturá-la na digestão telúrica nacional, a cultura brasileira liberta-se do complexo de subalternidade e afirma sua capacidade de produzir uma arte própria, crítica, universal e híbrida."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O estatuto do 'herói sem nenhum caráter' em 'Macunaíma' analisa-se em duas etapas de fundamentação estética e identitária:",
        "alternativas": {
            "a": "Supera a concepção estática de identidade nacional herdada do Romantismo e constrói um mosaico sincrético de uma coletividade aberta e em formação.",
            "b": "Condena a população brasileira ao opróbrio perpétuo em razão da ausência congênita de escrúpulos éticos na administração pública.",
            "c": "Limita o universo ficcional a uma caricatura jocosa sem qualquer compromisso com a pesquisa etnológica dos saberes amazônicos.",
            "d": "Afirma a superioridade intelectual dos imigrantes europeus em relação às populações tradicionais caboclas e ribeirinhas.",
            "e": "Demonstra que a literatura de vanguarda deve evitar reflexões sociais para se dedicar unicamente a charadas gramaticais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Romper com as cristalizações românticas: Mário de Andrade recusa o nacionalismo ufanista que tentava inventar um 'caráter nacional' homogêneo e virtuoso como o dos heróis cavalheirescos medievais europeus.\n- **Etapa 2:** Reconhecer a mobilidade identitária do povo: Macunaíma transita da mata para o asfalto, muda de cor e assimila costumes múltiplos; sua ausência de 'caráter' rígido expressa a potência transformadora de um país jovem, múltiplo, contraditório e em permanente invenção."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A batalha linguística empreendida pelos modernistas de 1922 em favor da 'língua brasileira' estrutura-se em duas etapas críticas:",
        "alternativas": {
            "a": "Desmascara a artificialidade do purismo beletrista lusitano e legitima literariamente as soluções sintáticas e fonéticas da oralidade viva do povo.",
            "b": "Obriga os jornais da capital a utilizarem exclusivamente termos técnicos da medicina legal em todas as reportagens de costumes.",
            "c": "Defende a substituição de todas as vogais por consoantes guturais para acelerar o processo de industrialização pesada do país.",
            "d": "Proíbe a leitura de autores clássicos da língua portuguesa para impor manuais traduzidos do esperanto internacional.",
            "e": "Afirma que o falar cotidiano das periferias e dos cortiços era uma anomalia linguística que precisava ser erradicada pelos tribunais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desarmar o preconceito colonial: os modernistas atacaram o mito de que o português correto era apenas o falado em Lisboa, expondo que o apego cego à mesóclise e à colocação pronominal lusitana gerava uma língua morta e elitista nos livros brasileiros.\n- **Etapa 2:** Estabelecer a dignidade da fala nacional: ao introduzir próclises no início de frases, regências populares e termos regionais na grande literatura, anteciparam as conclusões da sociolinguística sobre o direito à variação e a soberania idiomática do Brasil."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A tensão de classe manifestada no interior do Theatro Municipal durante a Semana de 1922 desdobra-se em duas etapas sociológicas:",
        "alternativas": {
            "a": "Revela o confronto entre a sensibilidade provocadora dos jovens artistas e o conservadorismo moral da burguesia que pagara pelos ingressos esperando entretenimento decorativo.",
            "b": "Demonstra a união incondicional de operários anarquistas e banqueiros industriais para expulsar os palestrantes acadêmicos da tribuna.",
            "c": "Comprova que o público presente nas três noites era formado unicamente por camponeses analfabetos trazidos em caravanas do interior.",
            "d": "Evidencia o patrocínio estatal da Presidência da República para intimidar com fuzilamentos qualquer pessoa que vaiasse as telas expostas.",
            "e": "Mostra a passividade absoluta de uma plateia desinteressada que assistiu a todos os discursos em silêncio fúnebre sem emitir reações."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar a expectativa da elite patronal: a burguesia paulistana do café e da indústria desejava um evento grandioso para rivalizar com Paris e ostentar civilidade cosmopolita, esperando sinfonias harmoniosas e belas estátuas de adorno.\n- **Etapa 2:** Analisar o choque da ruptura estética: ao se deparar com a sátira cruel aos acadêmicos em 'Os Sapos', esculturas deformadas e dissonâncias ruidosas, a elite sentiu-se ultrajada em sua pose civilizada, explodindo em vaias, miados e pateadas histéricas."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A proposição estética do 'Manifesto da Poesia Pau-Brasil' (1924) desdobra-se em duas etapas de renovação lírica:",
        "alternativas": {
            "a": "Resgata o olhar cândido e a poesia bruta presente nos fatos cotidianos da terra e propõe a inversão das trocas desiguais com a metrópole colonizadora.",
            "b": "Exige o retorno das regras métricas clássicas e proíbe o emprego de termos coloquiais em poemas de circulação pública.",
            "c": "Defende a substituição de versos livres por sonetos em decassílabos heroicos dedicados à celebração de heróis monarquistas.",
            "d": "Propõe que os escritores brasileiros abandonem a observação do território nacional para traduzir tragédias nórdicas em prosa.",
            "e": "Sustenta que a boa poesia deve abster-se de referências à natureza e às cidades para manter a pureza formal da arte pela arte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Olhar a realidade com olhos desarmados: Oswald proclama que a poesia não precisa de rapapés ou musas helênicas; a poesia existe na favela, nos bondes, no caipira e na exuberância das cores primárias ('a poesia existe nos fatos').\n- **Etapa 2:** Transformar a identidade em arte de exportação: ao invés de continuar importando cânones rançosos da Europa e exportando apenas sacas de café, o Brasil passava a exportar a singularidade de sua lírica autêntica e telúrica para o mundo."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A eficácia da paródia do Parnasianismo em 'Os Sapos', de Manuel Bandeira, desdobra-se em duas etapas de desmontagem retórica:",
        "alternativas": {
            "a": "Animaliza os eminentes bacharéis em sapos coaxantes enfunando papos na lama e expõe a inanidade mecânica da métrica que assassina a emoção lírica.",
            "b": "Elogia o virtuosismo artesanal dos escultores de vasos gregos e defende a adoção perpétua do alexandrino nas escolas públicas.",
            "c": "Convoca os anfíbios da capital federal para formar batalhões armados de defesa territorial contra as potências marítimas.",
            "d": "Comprova que a versificação clássica camoniana era a única modalidade expressiva capaz de traduzir a dor das massas operárias.",
            "e": "Afirma a superioridade estética da poesia de Olavo Bilac sobre qualquer tentativa de inovação formal do século XX."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Rebaixar a pose dos mestres sagrados: ao transformar os veneráveis membros da Academia em sapos que pulam na penumbra deslumbrizados pela luz moderna, Bandeira retira-lhes a aura de sumidades intocáveis.\n- **Etapa 2:** Denunciar o fetiche da técnica: através da fala orgulhosa do 'sapo-tanoeiro' (que se gaba de martelar versos e não rimar cognatos), o poema demonstra que a obsessão métrica cega produziu regras burocráticas ('artes poéticas'), mas matou o sopro genuíno da poesia."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A teoria do Polifonismo poético formulada por Mário de Andrade articula-se em duas etapas conceituais:",
        "alternativas": {
            "a": "Transpõe a harmonia e a dissonância simultânea da música moderna para o texto literário e capta a cacofonia febril da grande cidade industrial.",
            "b": "Determina que todos os poemas modernistas sejam cantados em uníssono gregoriano por corais de monges beneditinos.",
            "c": "Proíbe a justaposição de temas múltiplos para garantir a linearidade cronológica estrita da poesia narrativa tradicional.",
            "d": "Comprova que o ritmo dos versos líricos decorre exclusivamente da contagem matemática de batimentos cardíacos do autor.",
            "e": "Sustenta que as metrópoles modernas devem abolir os bondes e máquinas para restabelecer a quietude bucólica das aldeias coloniais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mobilizar o modelo da composição musical: Mário de Andrade, que era musicólogo de formação erudita, percebeu que a poesia verbal clássica era linear e melódica (um som sucedendo ao outro), enquanto a orquestra moderna produz acordes de notas simultâneas.\n- **Etapa 2:** Espelhar a experiência da metrópole: a teoria polifônica propõe que o poema moderno emita sensações visuais e acústicas superpostas e dissonantes ao mesmo tempo, traduzindo o tumulto sensorial de São Paulo repleta de bondes, fábricas e multidões."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A relação simbiótica entre a tela 'Abaporu', de Tarsila do Amaral, e o 'Manifesto Antropófago' desdobra-se em duas etapas de diálogo interdisciplinar:",
        "alternativas": {
            "a": "A figura monumental com pé gigante enraizado no chão tropical inspira visualmente a tese da devoração telúrica da modernidade técnica universal.",
            "b": "O quadro representa um nobre fidalgo português desembarcando no cais de Salvador com roupas luxuosas de seda bordada.",
            "c": "A pintura constitui um manifesto contra a reforma agrária ao retratar fazendas cafeeiras devastadas por tempestades tropicais.",
            "d": "A tela ilustra com fidelidade fotográfica os experimentos botânicos realizados no Jardim Botânico da cidade do Rio de Janeiro.",
            "e": "O quadro de Tarsila objetivava defender a deportação compulsória de todos os artistas que utilizassem tintas coloridas em telas plásticas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a composição plástica do 'Abaporu': a cabeça diminuta em contraste com o pé e o braço gigantescos e nus plantados no solo verdejante sob o sol escaldante representa o homem ligado às entranhas materiais e orgânicas da terra brasileira.\n- **Etapa 2:** Gerar o conceito antropofágico: ao contemplar a tela que ganhou de presente de Tarsila, Oswald de Andrade enxergou o mito do 'homem que come gente' (o Abaporu tupi), fundando a metáfora do canibalismo cultural que devoraria a cultura europeia para transformá-la em arte nacional soberana."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP52",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A poética de Manuel Bandeira em 'Libertinagem' (1930) articula em duas etapas interpretativas:",
        "alternativas": {
            "a": "Extrai a mais alta voltagem lírica das cenas simples e precárias do cotidiano e afirma a plenitude da existência perante a consciência dolorosa da finitude.",
            "b": "Abandona as referências à vida pessoal para compor poemas épicos grandiloquentes dedicados a batalhas navais do império britânico.",
            "c": "Prega a resignação fatalista e a negação de qualquer contato humano em face das dores causadas pela moléstia pulmonar.",
            "d": "Defende a instauração de tribunais de censura poética para punir os autores que não utilizassem rimas ricas em decassílabos.",
            "e": "Limita o fazer poético ao relato de transações comerciais imobiliárias na zona portuária da capital federal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Transfigurar o prosaico: Bandeira não busca seus temas nos salões de mármore ou em castelos medievais; seus poemas acolhem o homem bêbado na calçada, o menino jogando bola, o pardalzinho no quintal e as lembranças carinhosas de Recife.\n- **Etapa 2:** Vencer a morte pela intensidade lírica: sabendo que a tuberculose encurtava seus dias, o poeta recusa a pose solene e o vitimismo, celebrando com humor terno e melancolia lúcida cada sopro de vida como uma dádiva suprema e irrevogável."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A recriação das tradições orais e mitos indígenas na rapsódia 'Macunaíma' analisa-se em duas etapas de crítica antropológica:",
        "alternativas": {
            "a": "Funde saberes etnográficos verídicos a narrativas populares contemporâneas e desvela a complexidade sincrética e não eurocêntrica da formação cultural do país.",
            "b": "Comprova a necessidade de apagar os saberes dos povos originários para permitir a implantação de indústrias petroquímicas na floresta.",
            "c": "Demonstra que os povos indígenas da Amazônia viviam em constante estado de guerra mútua sem possuir quaisquer códigos morais ou espirituais.",
            "d": "Reduz as narrativas fabulares a peças decorativas destinadas a entreter turistas estrangeiros nos hotéis luxuosos da capital.",
            "e": "Sustenta que as lendas amazônicas foram inventadas por padres jesuítas no século XVIII para catequizar colonos italianos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Valorizar a substância dos saberes nativos: Mário não inventa um exotismo superficial de cartão-postal; ele estuda profundamente os mitos ameríndios recolhidos por Koch-Grünberg, preservando o frescor, o humor e as lógicas mágicas dos povos da floresta.\n- **Etapa 2:** Integrar a multiplicidade nacional: o autor entrelaça essas cosmologias amazônicas a lendas afro-brasileiras, ditados do interior de São Paulo e anedotas da metrópole fabril, forjando uma rapsódia que rompe de forma pioneira com a hegemonia da tradição branca e eurocêntrica."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A distância crítica entre o Futurismo de Marinetti e o projeto dos modernistas de São Paulo desdobra-se em duas etapas históricas:",
        "alternativas": {
            "a": "Acolhe a velocidade da técnica e a ruptura sintática da vanguarda e recusa frontalmente a apologia fascista da guerra e do patriarcado militar.",
            "b": "Adere entusiasticamente à destruição armada de todos os museus e bibliotecas da América Latina mediante bombardeios de infantaria.",
            "c": "Demonstra que os escritores paulistas rejeitavam o uso da eletricidade por considerá-la prejudicial à recitação de versos decassílabos.",
            "d": "Comprova que o fascismo italiano foi a principal fonte inspiradora das políticas educacionais defendidas por Mário de Andrade.",
            "e": "Afirma a superioridade das carroças de tração animal sobre os aviões mecânicos e as locomotivas elétricas da ferrovia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Incorporar o dinamismo formal: Mário e Oswald fascinaram-se com o manifesto de Marinetti de 1909 pela coragem de destruir a sintaxe tradicional e cantar a eletricidade, as chaminés e os motores da era moderna.\n- **Etapa 2:** Repudiar a barbárie política: enquanto o Futurismo italiano degenerou no culto fascista da guerra como 'higiene do mundo' e no ódio misógino às mulheres, os modernistas brasileiros adotaram uma postura humanista, pacifista, lírica e acolhedora da pluralidade cultural."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A postura dos intelectuais da Semana de 1922 diante das comemorações oficiais do Centenário da Independência estrutura-se em duas etapas:",
        "alternativas": {
            "a": "Confronta a retórica ufanista dos banquetes governamentais e denuncia que a verdadeira independência dependia da superação da vassalagem cultural às potências europeias.",
            "b": "Elogia o sucesso econômico da política cafeeira e defende a prorrogação perpétua do mandato presidencial dos generais monarquistas.",
            "c": "Propõe que o Brasil renuncie à sua soberania territorial para solicitar a reintegração graciosa ao império ultramarino português.",
            "d": "Comprova que os escritores parnasianos foram os únicos responsáveis pela construção da malha ferroviária do interior paulista.",
            "e": "Afirma a necessidade de proibir desfiles escolares para evitar que os estudantes conheçam os símbolos cívicos e a bandeira nacional."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Criticar a farsa dos ritos oficiais: o governo da República Velha gastava fortunas em feiras internacionais e discursos patrióticos vazios no Rio de Janeiro para celebrar os cem anos de 1822, escondendo as fraturas sociais sob a maquiagem ufanista.\n- **Etapa 2:** Exigir a emancipação da mente: os modernistas apontaram o dedo na ferida nacional, proclamando que o Brasil continuava colonizado nas academias, nas livrarias e na linguagem; a Semana de 1922 colocou-se como o grito inaugural da segunda e verdadeira independência cultural do povo."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O aproveitamento estético dos 'erros' gramaticais da fala popular pelos poetas da Primeira Fase desdobra-se em duas etapas programáticas:",
        "alternativas": {
            "a": "Transforma o estigma linguístico em recurso expressivo de alta voltagem artística e afirma a autenticidade dos usos coloquiais do português brasileiro.",
            "b": "Obriga as crianças das escolas públicas a repetirem exercícios de declinação latina durante as jornadas matutinas de aula.",
            "c": "Demonstra a incapacidade dos poetas modernistas de compreender as regras elementares de acentuação gráfica do vocabulário comum.",
            "d": "Exige a interdição imediata de jornais de bairro que imprimam anúncios comerciais redigidos com construções coloquiais.",
            "e": "Sustenta que as variações regionais do idioma devem ser banidas das manifestações culturais populares para preservar o padrão clássico."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Deslocar o critério de correção: o que os gramáticos preconceituosos chamavam de 'erro' ou 'corrupção da língua' (iniciar frases com pronome oblíquo, suprimir plurais redundantes) era, na verdade, a regra viva da fala de milhões de brasileiros.\n- **Etapa 2:** Consagrar a oralidade na literatura: poetas como Oswald ('Dê-me um cigarro / Diz a gramática / Do professor e do aluno / E do mulato sabido / Mas o bom negro e o bom branco / Da Nação Brasileira / Dizem todos os dias / Deixa disso camarada / Me dá um cigarro') elevaram o falar do povo à condição de matéria estética nobre e soberana."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A análise historiográfica sobre a canonização posterior da Semana de Arte Moderna de 1922 estrutura-se em duas etapas críticas:",
        "alternativas": {
            "a": "Reconhece o fracasso de bilheteria e a fúria da crítica conservadora em 1922 e desvela a construção retrospectiva do mito de origem do Modernismo pelo grupo vitorioso nas décadas seguintes.",
            "b": "Comprova que o festival foi aclamado no próprio dia 13 de fevereiro por todas as autoridades políticas e institutos históricos como divisor de águas absoluto.",
            "c": "Demonstra que o evento foi inteiramente esquecido pelos próprios participantes que nunca mais publicaram livros ou manifestos artísticos.",
            "d": "Afirma que a Semana de 1922 não exerceu qualquer influência sobre as gerações literárias de 1930 e 1945 no Brasil.",
            "e": "Mostra que os barões cafeeiros de São Paulo assumiram a liderança dos manifestos poéticos para combater os intelectuais de vanguarda."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar a realidade empírica do evento: em fevereiro de 1922, a Semana foi um empreendimento caótico, ruidoso, vaiado pelo público que ocupava o Theatro e tratado com desdém ou deboche pelos grandes jornais de São Paulo e do Rio de Janeiro.\n- **Etapa 2:** Compreender a consagração histórica posterior: foi principalmente a partir dos anos 1930 e 1940, mediante a atuação institucional do próprio Mário de Andrade, a difusão universitária da USP e a historiografia de Antonio Candido, que a Semana foi consagrada como o 'marco zero' fundador da modernidade cultural brasileira."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A representação lírica da cidade de São Paulo em 'Pauliceia Desvairada' opera-se em duas etapas de apreensão estética:",
        "alternativas": {
            "a": "Constrói uma tessitura poética fragmentada e alucinada que espelha o choque do progresso fabril com a pose hipócrita da burguesia conservadora.",
            "b": "Descreve os campos agrícolas suburbanos com versos bucólicos que homenageiam o cultivo manual de hortaliças pelos meeiros.",
            "c": "Proíbe a representação de operários e bondes elétricos para manter o foco exclusivo nos banquetes palacianos da corte imperial.",
            "d": "Afirma que a metrópole paulista superou todas as desigualdades econômicas com a instalação de indústrias farmacêuticas alemãs.",
            "e": "Sustenta que as composições poéticas devem evitar referências geográficas concretas para manter a abstração da beleza pura."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Capturar a velocidade da transformação urbana: Mário de Andrade retrata São Paulo como um 'arlequim' vestindo roupas de retalhos (as chaminés do Brás, as mansões da Avenida Paulista, a fumaça, a garoa e o ruído ensurdecedor das avenidas).\n- **Etapa 2:** Desferir o golpe irônico contra a classe dominante: no antológico poema 'Ode ao Burguês', o autor insulta a mesquinharia moral da burguesia bem-comportada ('Eu insulto o burguês-funesto! / O burguês-burguês! a digestão bem feita de São Paulo!'), transformando a metrópole em teatro vivo da luta de classes."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A definição de 'Macunaíma' como 'rapsódia' em lugar de 'romance' fundamenta-se em duas etapas de inovação estrutural:",
        "alternativas": {
            "a": "Acolhe a forma musical da colcha de retalhos ao costurar lendas orais dispersas e subverte a linearidade cronológica e psicológica do romance burguês clássico.",
            "b": "Limita o texto a uma partitura estrita executada exclusivamente por violinos barrocos sem emprego de palavras faladas.",
            "c": "Obriga os leitores a memorizarem as centenas de páginas em redondilhas maiores para encenação em feiras comunitárias.",
            "d": "Comprova a adesão do autor ao modelo realista machadiano baseado no foco exclusivo nos dilemas matrimoniais da alta classe média.",
            "e": "Afirma que a narrativa literária deve copiar a fórmula dos folhetins franceses publicados em jornais de circulação matutina."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Resgatar a raiz da rapsódia popular: na tradição musical e poética, a rapsódia é uma composição livre que agrupa melodias e temas folclóricos variados; Mário reuniu narrativas ameríndias, causos caipiras, provérbios e anedotas urbanas em um só tecido narrativo.\n- **Etapa 2:** Desmontar as convenções do romance oitocentista: 'Macunaíma' não possui tempo cronológico rígido, verossimilhança realista burguesa ou coerência geográfica convencional (o herói cruza o Brasil de norte a sul em um pulo mágico), criando uma épica fabular inteiramente nova e emancipada."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP52",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A revolta do sujeito lírico em 'Poética', de Manuel Bandeira, analisa-se em duas etapas de libertação expressiva:",
        "alternativas": {
            "a": "Rejeita com indignação as etiquetas sufocantes do bom-mocismo parnasiano e reivindica o direito ao lirismo visceral dos amantes, dos bêbados e da loucura.",
            "b": "Defende a subordinação de todos os poetas nacionais às diretrizes emitidas pela Academia Francesa de Letras em Paris.",
            "c": "Propõe a queima compulsória de todos os violões suburbanos para impor a exclusividade do piano nos saraus da corte fluminense.",
            "d": "Exige a condenação penal de qualquer escritor que utilize versos livres sem rimas decassílabas perfeitas nos jornais diários.",
            "e": "Sustenta que a atividade poética deve limitar-se à redação de pareceres orçamentários nas secretarias de fazenda estadual."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Denunciar o academicismo burocrático: Bandeira ataca o 'lirismo comedido', o 'lirismo funcionário público' que pede licença, assina livro de ponto e vive bajulando o senhor diretor, demonstrando que a poesia acadêmica havia virado um departamento de subserviência social.\n- **Etapa 2:** Restaurar a soberania do delírio poético: o poeta proclama: 'Quero antes o lirismo dos loucos / O lirismo dos bêbados / O lirismo difícil e pungente dos bêbados / O lirismo dos clowns de Shakespeare / — Não quero mais saber do lirismo que não é libertação'."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "O desfecho do poema 'Erro de Português' ('Fosse uma manhã de sol / O índio tinha despido / O português') desdobra-se em duas etapas de sentido emancipatório:",
        "alternativas": {
            "a": "Inverte a hierarquia da dominação colonial ao sugerir que a exuberância natural e a liberdade corporal dos povos originários triunfariam sobre a repressão civilizatória europeia.",
            "b": "Critica a ausência de casacos impermeáveis de lã nas embarcações marítimas dos navegadores portugueses da armada de Cabral.",
            "c": "Comprova que as chuvas tropicais foram a causa exclusiva da vitória militar das forças portuguesas contra os nativos na costa.",
            "d": "Propõe que os povos indígenas abandonem as aldeias litorâneas para residir em cortiços do centro da capital paulista.",
            "e": "Afirma a superioridade moral dos dogmas da Inquisição espanhola sobre as cosmologias dos povos de língua tupi."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmontar a narrativa da 'superioridade' colonizadora: a chegada do português não trouxe a salvação de um povo selvagem; foi apenas um acidente histórico e climático ('debaixo duma bruta chuva') que resultou no sufocamento corporal e moral dos nativos.\n- **Etapa 2:** Visibilizar a utopia da liberdade nativa: a hipótese do dia de sol tropical ('o índio tinha despido o português') inverte os papéis do poder; despindo o colonizador de suas roupas pesadas e de seus preconceitos sufocantes, o indígena libertaria o próprio europeu para a fruição corporal e sensorial dos trópicos."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "semana-arte-moderna-vanguardas-mario-oswald",
        "enunciado": "A perenidade do legado estético da Primeira Fase modernista para as vanguardas brasileiras posteriores (como o Tropicalismo e a Poesia Concreta) analisa-se em duas etapas:",
        "alternativas": {
            "a": "Fincou as bases do experimentalismo formal livre e consolidou a matriz antropofágica como método soberano para devorar criticamente as inovações universais sem perder as raízes populares do país.",
            "b": "Determinou que a arte do final do século XX retornasse compulsoriamente aos moldes métricos e aos versos alexandrinos do Parnasianismo.",
            "c": "Proibiu qualquer diálogo entre os gêneros da música popular e as artes visuais conceituais na cultura contemporânea.",
            "d": "Comprovou que a renovação estética de 1922 era inviável e precisava ser apagada dos currículos do ensino básico nacional.",
            "e": "Impos a exclusividade da língua inglesa em festivais de música popular e exposições de artes plásticas no território brasileiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Legar a liberdade da invenção formal: a audácia da Semana de 1922 derrubou as barreiras acadêmicas e autorizou os poetas concretos dos anos 1950 (Décio Pignatari, Haroldo e Augusto de Campos) a tratarem a palavra como matéria visual, espacial e sonora em continuidade direta com Oswald de Andrade.\n- **Etapa 2:** Oferecer a chave metodológica da Antropofagia: nos anos 1960, Caetano Veloso, Gilberto Gil e os tropicalistas retomaram explicitamente Oswald de Andrade para justapor guitarras elétricas estrangeiras ao berimbau e ao samba, comprovando que devorar criticamente o mundo para reinventar o Brasil é o coração pulsante da nossa modernidade artística."
    }
]

def balancear_questoes():
    distribuicao = collections.Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 51: {dict(distribuicao)}")
    
    questoes_finais = []
    letras = ['a', 'b', 'c', 'd', 'e']
    
    for i, q in enumerate(QUESTOES_RAW):
        alvo = GABARITO_ALVO[i]
        alt_original = q["alternativas"]
        correta_texto = alt_original[q["gabarito"]]
        
        incorretas = [alt_original[k] for k in letras if k != q["gabarito"]]
        
        novas_alts = {}
        idx_incorretas = 0
        for l in letras:
            if l == alvo:
                novas_alts[l] = correta_texto
            else:
                novas_alts[l] = incorretas[idx_incorretas]
                idx_incorretas += 1
                
        nova_q = {
            "id": q["id"],
            "habilidade": q["habilidade"],
            "dificuldade": q["dificuldade"],
            "objeto": q["objeto"],
            "enunciado": q["enunciado"],
            "alternativas": novas_alts,
            "gabarito": alvo,
            "resolucao": q["resolucao"]
        }
        questoes_finais.append(nova_q)
        
    return questoes_finais

def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "A Semana de Arte Moderna de 1922 e a Primeira Fase do Modernismo (Mário de Andrade, Oswald de Andrade, Manuel Bandeira e Vanguardas Europeias)"')
    md.append('ebook_fonte: "em-lp-c51-obj1-semana-arte-moderna-vanguardas-mario-oswald.md"')
    md.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    md.append('total_exercicios: 60')
    md.append('distribuicao:')
    md.append('  basico: 20')
    md.append('  intermediario: 20')
    md.append('  dificil: 20')
    md.append("---\n")
    
    md.append("# Exercícios: A Semana de Arte Moderna de 1922 e a Primeira Fase do Modernismo\n")
    
    # Bloco Básico
    md.append("## Nível Básico (Questões 1-20)\n")
    for q in questoes[:20]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Bloco Intermediário
    md.append("## Nível Intermediário (Questões 21-40)\n")
    for q in questoes[20:40]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:** {q['resolucao']}\n")
        
    # Bloco Difícil
    md.append("## Nível Difícil (Questões 41-60)\n")
    for q in questoes[40:]:
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"**{int(q['id'][1:])}.** {q['enunciado']}\n")
        for l in ['a', 'b', 'c', 'd', 'e']:
            md.append(f"{l}) {q['alternativas'][l]}")
        md.append(f"\n**Gabarito:** {q['gabarito'].upper()}")
        md.append(f"**Resolução:**\n{q['resolucao']}\n")
        
    md.append("## Referências Bibliográficas\n")
    md.append("- ANDRADE, Mário de. *Pauliceia desvairada*. São Paulo: Casa Mayença, 1922. Edição crítica comentada: São Paulo: Companhia das Letras, 2013.")
    md.append("- ANDRADE, Mário de. *Macunaíma: o herói sem nenhum caráter*. Edição crítica coordenada por Telê Ancona Lopez. Paris/Madri: ALLCA XX / Coleção Arquivos, 1988.")
    md.append("- ANDRADE, Oswald de. *Manifesto da Poesia Pau-Brasil (1924) e Manifesto Antropófago (1928)*. In: *Do Pau-Brasil à Antropofagia e às Utopias: manifestos, teses de concursos e ensaios*. Rio de Janeiro: Civilização Brasileira, 1970.")
    md.append("- BANDEIRA, Manuel. *Libertinagem & Estrela da manhã*. Edição comentada. São Paulo: Global Editora, 2014.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *A revolução de 1922 e a literatura*. In: *Literatura e sociedade*. 9. ed. Rio de Janeiro: Ouro sobre Azul, 2006.")
    md.append("- TELES, Gilberto Mendonça. *Vanguardas europeias e modernismo brasileiro: apresentação e antologia crítica dos grandes manifestos do século XX*. 17. ed. Petrópolis: Vozes, 2009.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = balancear_questoes()
    conteudo = gerar_markdown(questoes)
    
    # 1. Filtro Preventivo de Blacklist
    blacklist = [
        r'\bsupracitad\w*\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se que a assertiva\b',
        r'\bassertiva\w*\b', r'\bmormente\b', r'\bno tocante a\b', r'\batinente\w*\b',
        r'\bconcernente\w*\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind[ií]ve\w*\b', r'\binexor[aá]ve\w*\b',
        r'\bidiossincrasia\w*\b', r'\ban[aá]tema\w*\b', r'\bprerrogativa\w*\b',
        r'\bcorrobor\w*\b', r'\bintr[ií]nsec\w*\b', r'\bextr[ií]nsec\w*\b',
        r'\bdicotomia\w*\b', r'\bsubjacente\w*\b', r'\bef[eê]mer\w*\b',
        r'\bmitigar\w*\b', r'\bfomentar\w*\b', r'\bhegem[oô]nic\w*\b',
        r'\bepistemol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b', r'\baxiol[oó]gic\w*\b',
        r'\bteleol[oó]gic\w*\b', r'\bhermen[eê]utic\w*\b', r'\bproped[eê]utic\w*\b',
        r'\bvern[aá]cul\w*\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b', r'\baqueloutro\w*\b'
    ]
    for termo in blacklist:
        matches = re.findall(termo, conteudo, re.IGNORECASE)
        if matches:
            raise ValueError(f"ERRO: Detectado termo proibido da Blacklist: '{matches[0]}'")
            
    # 2. Filtro de Cifrão R$
    if "R$" in conteudo:
        raise ValueError("ERRO: Detectada menção proibida a 'R$'. Use 'reais' ou 'centavos'.")
        
    # 3. Filtro de Diversidade de Abertura de Enunciados
    prefixos = []
    for q in questoes:
        words = q["enunciado"].strip().split()
        prefixo = " ".join(words[:3]).lower()
        prefixos.append(prefixo)
    contagem_prefixos = collections.Counter(prefixos)
    for pref, count in contagem_prefixos.items():
        if count > 6:
            raise ValueError(f"ERRO: Prefixo de enunciado '{pref}' repete-se {count} vezes (limite máximo é 6)!")

    # 4. Salvar Rascunho Temporário
    draft_path = "temp_draft_lp_em_c51.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # 5. Executar o Validador Oficial da Educamob
    target_path = "content/medio/volume-unico/lingua-portuguesa/cap-51-modernismo-1-fase-semana-1922/ebooks/em-lp-c51-obj1-semana-arte-moderna-vanguardas-mario-oswald-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:\n", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 51 validado e salvo com sucesso em {target_path}!")

if __name__ == "__main__":
    validar_e_gerar()

# -*- coding: utf-8 -*-
"""
Script de Geração e Validação das 60 Questões de Língua Portuguesa - Ensino Médio
Capítulo 50: A Voz Rebelde e Periférica de Lima Barreto: O Subúrbio, o Combate ao Racismo e a Desilusão com a República
Objeto: em-lp-c50-obj1-lima-barreto-policarpo-quaresma-clara-anjos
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
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Afonso Henriques de Lima Barreto (1881–1922) destacou-se no panorama literário brasileiro do início do século XX por:",
        "alternativas": {
            "a": "Retratar as contradições do pós-abolição e transformar os subúrbios cariocas em centro dramático de sua literatura militante.",
            "b": "Compor epopeias ufanistas em versos alexandrinos para exaltar a aristocracia cafeeira do Vale do Paraíba.",
            "c": "Defender a pureza parnasiana da língua portuguesa e presidir por duas décadas a Academia Brasileira de Letras.",
            "d": "Celebrar os salões luxuosos da Belle Époque e enaltecer as reformas higienistas de demolição do centro urbano.",
            "e": "Escrever romances pastoris de exaltação ingênua à vida pacífica dos seringueiros na floresta amazônica."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto rompeu com o ufanismo das elites e fez da literatura uma trincheira cívica para denunciar o racismo, a exclusão social e a farsa da República Velha a partir da realidade dos subúrbios cariocas."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Na geografia urbana dos romances de Lima Barreto, o espaço que adquire protagonismo inédito na literatura nacional é:",
        "alternativas": {
            "a": "O subúrbio ferroviário carioca ligado pela Estrada de Ferro Central do Brasil, como Todos os Santos e Engenho de Dentro.",
            "b": "O balneário aristocrático de Copacabana habitado por diplomatas e embaixadores estrangeiros.",
            "c": "O centro financeiro da Avenida Paulista povoado por barões do café e banqueiros industriais.",
            "d": "As fazendas escravistas do interior mineiro descritas sob o prisma do bucolismo árcade clássico.",
            "e": "Os palacetes coloniais do Pelourinho baiano marcados por festas religiosas barrocas suntuosas."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto foi o pioneiro a deslocar o foco narrativo dos bairros nobres litorâneos para os subúrbios ferroviários da Central do Brasil, retratando o cotidiano de funcionários modestos, carteiros e lavadeiras."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "No romance 'Triste Fim de Policarpo Quaresma' (1915), o protagonista exerce no início da narrativa a função pública de:",
        "alternativas": {
            "a": "Subsecretário burocrático no Arsenal de Guerra do Rio de Janeiro.",
            "b": "Embaixador diplomático da República brasileira em tribunais europeus.",
            "c": "Capelão-mor do Exército encarregado de catequizar sertanejos rebeldes.",
            "d": "Comissário de polícia responsável pela vigilância dos trens suburbanos.",
            "e": "Engenheiro-chefe das reformas higienistas de Pereira Passos no centro da capital."
        },
        "gabarito": "a",
        "resolucao": "Policarpo Quaresma é apresentado como um modesto e metódico subsecretário do Arsenal de Guerra, autodidata e devotado aos estudos patrióticos sobre o Brasil."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Durante a primeira fase de seu nacionalismo extremado, Policarpo Quaresma busca resgatar as tradições populares brasileiras ao:",
        "alternativas": {
            "a": "Ter aulas de modinhas nacionais ao violão com o mestre suburbano Ricardo Coração dos Outros.",
            "b": "Aprender a tocar piano com professoras francesas para animar os saraus elegantes da corte.",
            "c": "Fundar uma orquestra sinfônica dedicada a executar exclusivamente sinfonias sacras barrocas.",
            "d": "Proibir as apresentações de serestas e cantigas populares nas ruas e praças do subúrbio.",
            "e": "Compor marchas militares alemãs para homenagear os batalhões de artilharia da Armada."
        },
        "gabarito": "a",
        "resolucao": "Em sua busca pela alma genuína do país, Policarpo desafia o preconceito da elite contra o violão e aprende modinhas com o violeiro popular Ricardo Coração dos Outros."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O clímax cômico da primeira parte de 'Triste Fim de Policarpo Quaresma' acontece quando o major envia um requerimento formal à Câmara exigindo:",
        "alternativas": {
            "a": "A oficialização da língua tupi-guarani como o idioma verdadeiro e soberano da República brasileira.",
            "b": "A adoção compulsória do francês nos tribunais de justiça e repartições alfandegárias.",
            "c": "A restauração imediata do regime monárquico parlamentarista sob tutela britânica.",
            "d": "O fechamento definitivo de todas as escolas públicas suburbanas do Distrito Federal.",
            "e": "A substituição das forças armadas regulares por legiões de voluntários mercenários."
        },
        "gabarito": "a",
        "resolucao": "Policarpo protocola um requerimento pedindo a oficialização do tupi-guarani, argumentando que a língua portuguesa era um idioma colonial estrangeiro."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Após redigir um ofício burocrático no Arsenal de Guerra inteiramente redigido em tupi, Policarpo Quaresma sofre como consequência imediata:",
        "alternativas": {
            "a": "A suspensão administrativa do cargo e a internação forçada em um hospício de alienados.",
            "b": "A promoção automática a ministro da Educação e Cultura pelo voto popular.",
            "c": "O envio em missão diplomática secreta para negociar tratados de paz na Europa.",
            "d": "A condecoração com medalha de ouro pela Academia Brasileira de Letras.",
            "e": "A transferência voluntária para comandar batalhões na fronteira com o Uruguai."
        },
        "gabarito": "a",
        "resolucao": "A atitude de redigir documentos oficiais em tupi é interpretada pelas autoridades como prova irrefutável de demência mental, resultando em sua internação em um asilo de alienados."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Na segunda parte da narrativa, desiludido com o meio urbano, Policarpo Quaresma decide investir em seu nacionalismo agrário ao:",
        "alternativas": {
            "a": "Comprar o sítio Sossego no interior de São Gonçalo para demonstrar a fertilidade natural das terras brasileiras.",
            "b": "Montar uma fábrica têxtil a vapor na cidade de Santos para concorrer com a indústria inglesa.",
            "c": "Construir ferrovias privadas no sertão nordestino com financiamento de bancos franceses.",
            "d": "Adquirir uma frota de barcos pesqueiros para explorar a costa marítima do Espírito Santo.",
            "e": "Instituir uma cooperativa de garimpo de diamantes nas serras de Minas Gerais."
        },
        "gabarito": "a",
        "resolucao": "Na fase agrária, Policarpo muda-se com a irmã Adelaide para o sítio Sossego, em São Gonçalo, crente no provérbio colonial de que no Brasil 'em se plantando, tudo dá'."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "No sítio Sossego, a ilusão agrícola de Policarpo Quaresma é devastada no plano ambiental pela ação destruidora de:",
        "alternativas": {
            "a": "Enxames incontroláveis de formigas saúvas que dizimam suas plantações de frutas e cereais.",
            "b": "Inundações sazonais causadas pelo transbordamento violento do Rio Paraíba do Sul.",
            "c": "Secas extremas que esterilizam completamente o solo e secam os poços artesianos.",
            "d": "Geadas severas atípicas que congelam os pomares de laranjas e cafezais.",
            "e": "Pragas de gafanhotos migratórios vindos das regiões desérticas da Patagônia."
        },
        "gabarito": "a",
        "resolucao": "A tese ufanista da terra milagrosa colide com a realidade biológica: as saúvas devoram implacavelmente as colheitas do major, frustrando seus experimentos teóricos."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Além das pragas agrícolas, o projeto de Policarpo no sítio Sossego fracassa no plano social em razão de:",
        "alternativas": {
            "a": "Sua recusa em submeter-se ao compadrio político do coronel local, atraindo perseguições fiscais e boicotes.",
            "b": "Um assalto armado promovido por bandos de cangaceiros liderados por Lampião na baixada fluminense.",
            "c": "A desapropriação sumária de suas terras para a construção de um porto militar pelo governo federal.",
            "d": "A revolta dos trabalhadores rurais assalariados que exigiam a implantação imediata de leis trabalhistas.",
            "e": "Uma epidemia repentina de febre amarela que despovoou todos os distritos da região metropolitana."
        },
        "gabarito": "a",
        "resolucao": "Ao negar vassalagem política ao chefe oligárquico da comarca, Policarpo comprova que o campo brasileiro era regido pela prepotência do coronelismo e da corrupção."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Na terceira e última parte do romance, o contexto histórico real em que Policarpo Quaresma se engaja politicamente é:",
        "alternativas": {
            "a": "A Revolta da Armada (1893), na qual o major se apresenta como voluntário para defender o marechal Floriano Peixoto.",
            "b": "A Guerra do Paraguai (1864), alistando-se nos Voluntários da Pátria para combater em território inimigo.",
            "c": "A Revolta da Chibata (1910), marchando ao lado dos marinheiros sublevados contra os castigos corporais.",
            "d": "A Revolução Federalista gaúcha, combatendo a cavalo nas fronteiras do Rio Grande do Sul.",
            "e": "O Levante dos Dezoito do Forte de Copacabana (1922), enfrentando as tropas governistas na orla."
        },
        "gabarito": "a",
        "resolucao": "Policarpo abandona o campo e vai ao Rio de Janeiro apoiar o governo do marechal Floriano Peixoto ('Marechal de Ferro') contra os revoltosos da Marinha."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Durante os combates da Revolta da Armada na capital federal, Policarpo Quaresma é nomeado pelo comando militar para atuar como:",
        "alternativas": {
            "a": "Carcereiro e encarregado dos detidos na prisão militar da Ilha das Enxadas.",
            "b": "Comandante de esquadra naval encarregado de bombardear as fortalezas rebeldes da baía.",
            "c": "Secretário particular encarregado da redação dos despachos confidenciais da presidência.",
            "d": "Médico de campanha responsável pela triagem de soldados feridos no hospital central.",
            "e": "Juiz militar com autoridade exclusiva para decretar a pena de morte sumaríssima."
        },
        "gabarito": "a",
        "resolucao": "Policarpo assume a custódia de rebeldes e marinheiros aprisionados na Ilha das Enxadas, onde entra em contato direto com a crueldade da repressão oficial."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A prisão de Policarpo Quaresma como traidor da pátria decorre do fato de ele ter:",
        "alternativas": {
            "a": "Enviado uma carta indignada a Floriano Peixoto repudiando a degola clandestina de prisioneiros de guerra.",
            "b": "Fornecido munições e armamentos secretos para os rebeldes monarquistas da esquadra inimiga.",
            "c": "Fugido covardemente de seu posto de sentinela na Ilha das Enxadas durante a noite escura.",
            "d": "Desviado recursos financeiros dos cofres públicos para comprar terras particulares no exterior.",
            "e": "Tentado assassinar o marechal Floriano Peixoto durante um desfile comemorativo no centro."
        },
        "gabarito": "a",
        "resolucao": "Chocado com o massacre de homens desarmados, Policarpo escreve a Floriano protestando contra a barbárie estatal. Em resposta, Floriano ordena sua prisão sumária."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O desfecho trágico da trajetória de Policarpo Quaresma na prisão militar da Ilha das Cobras culmina em:",
        "alternativas": {
            "a": "Sua condenação injusta e execução sumária por fuzilamento pelas forças do Estado republicano.",
            "b": "Sua fuga triunfante para o exterior a bordo de um paquete comercial inglês com a afilhada Olga.",
            "c": "Sua anistia política concedida por decreto presidencial com retorno honroso ao serviço público.",
            "d": "Seu recolhimento perpétuo em um mosteiro beneditino para traduzir textos sagrados em tupi.",
            "e": "Sua eleição como deputado federal com expressiva votação popular dos bairros periféricos."
        },
        "gabarito": "a",
        "resolucao": "Policarpo é fuzilado no silêncio da noite, sacrificado pela mesma República despótica que ele amara de maneira ingênua e desinteressada."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "No romance 'Clara dos Anjos' (1922), a trama central desenvolve-se em torno de:",
        "alternativas": {
            "a": "A vulnerabilidade e o drama da mulher negra e pobre no subúrbio diante do preconceito racial e social.",
            "b": "A disputa de herança imobiliária entre duas famílias abastadas de barões aristocráticos de Petrópolis.",
            "c": "A ascensão econômica vertiginosa de um industrial imigrante italiano no comércio de tecidos finos.",
            "d": "O cotidiano bucólico de poetas parnasianos nos cafés elegantes da Avenida Central da corte.",
            "e": "As intrigas românticas de moças brancas da alta sociedade fluminense em bailes de gala."
        },
        "gabarito": "a",
        "resolucao": "'Clara dos Anjos' expõe a dupla vulnerabilidade de raça e gênero vivida pelas mulheres periféricas no pós-abolição brasileiro."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Na narrativa de 'Clara dos Anjos', a personagem Cassi Jones representa o tipo social do:",
        "alternativas": {
            "a": "Malandro branco de classe remediada, predador sexual contumaz de moças pobres suburbanas.",
            "b": "Funcionário público honrado que se dedica com abnegação ao auxílio caritativo de viúvas desamparadas.",
            "c": "Líder operário combativo que organiza greves de ferroviários por melhores salários na Central.",
            "d": "Comerciante honesto e trabalhador que constrói escolas comunitárias no bairro de Todos os Santos.",
            "e": "Estudante bolsista de medicina que renuncia aos privilégios para tratar doentes nos morros."
        },
        "gabarito": "a",
        "resolucao": "Cassi Jones é um sedutor covarde e preconceituoso que explora a ingenuidade de jovens pobres, apoiado na cumplicidade racista da mãe e na impunidade policial."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O doloroso desfecho de 'Clara dos Anjos' é marcado pelo choro da protagonista que diz à sua mãe a seguinte frase emblemática:",
        "alternativas": {
            "a": "'Nós não somos nada nesta vida, mãe... Não somos nada!...'",
            "b": "'Amanhã seremos ricas e vingadas de todas as ofensas recebidas!'",
            "c": "'A justiça dos homens haverá de coroar nossa virtude e castigar os soberbos!'",
            "d": "'Deus perdoará os algozes que feriram a honra de nossa família!'",
            "e": "'O futuro pertence àqueles que trabalham com honestidade e devoção!'"
        },
        "gabarito": "a",
        "resolucao": "A frase de Clara expressa a consciência crua do racismo estrutural que desumaniza a população negra e suburbana na sociedade brasileira."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O romance autobiográfico 'Recordações do Escrivão Isaías Caminha' (1909), primeiro livro de Lima Barreto, focaliza:",
        "alternativas": {
            "a": "As barreiras do preconceito racial enfrentadas por um jovem mulato letrado e a venalidade da grande imprensa.",
            "b": "A saga de navegadores portugueses no período das grandes navegações pelo Oceano Índico.",
            "c": "A rotina pastoral de monges copistas em bibliotecas medievais isoladas nas montanhas suíças.",
            "d": "As disputas jurídicas entre fazendeiros cafeicultores e comerciantes ingleses pelo porto de Santos.",
            "e": "O enriquecimento rápido de especuladores financeiros na Bolsa de Valores de Nova York."
        },
        "gabarito": "a",
        "resolucao": "Isaías Caminha relata o choque do jovem provinciano com o racismo carioca e os bastidores corruptos do fictício jornal 'O Globo' (paródia de 'A Imprensa')."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Nas obras testemunhais 'Diário do Hospício' e 'O Cemitério dos Vivos', Lima Barreto relata:",
        "alternativas": {
            "a": "As condições degradantes do Hospício Nacional de Alienados da Praia Vermelha e o isolamento dos excluídos sociais.",
            "b": "As festas aristocráticas oferecidas pela presidência da República no Palácio do Catete.",
            "c": "Os experimentos botânicos realizados nas estufas científicas do Jardim Botânico imperial.",
            "d": "As viagens de lazer realizadas pelo escritor a balneários termais no interior de Minas Gerais.",
            "e": "A celebração cívica do centenário da Independência com comitivas internacionais no cais do porto."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto testemunha a violência manicomial, revelando que os asilos funcionavam como depósitos higienistas de homens negros, pobres e indesejados pela ordem republicana."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Em oposição aos cânones parnasianos e acadêmicos dominantes de sua época, o estilo de prosa praticado por Lima Barreto caracteriza-se por:",
        "alternativas": {
            "a": "Linguagem direta, comunicativa e despojada, atenta à oralidade e voltada à intervenção crítica na vida social.",
            "b": "Sintaxe rebuscada com hipérbatos complexos, mesóclises raras e vocabulário arcaico lusitano.",
            "c": "Uso obrigatório de redondilhas maiores em prosas poéticas para imitar cantigas provençais.",
            "d": "Culto à erudição greco-latina hermética compreensível apenas por doutores diplomados em Coimbra.",
            "e": "Abundância de termos técnicos de cirurgia cardíaca integrados a tratados de direito canônico."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto recusou o pedantismo gramatical e defendeu que a literatura deveria ser a expressão viva da sociedade, antecipando conquistas modernistas."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Embora Machado de Assis e Lima Barreto fossem ambos grandes prosadores negros do Rio de Janeiro, eles se diferenciam porque:",
        "alternativas": {
            "a": "Machado enfoca a elite burguesa com ironia sutil, enquanto Lima Barreto retrata os subúrbios com denúncia militante e explícita.",
            "b": "Machado defendia a volta da escravidão, ao passo que Lima Barreto propunha a expulsão de todos os operários do centro.",
            "c": "Machado redigia exclusivamente poesias parnasianas, enquanto Lima Barreto publicou apenas crônicas de turismo.",
            "d": "Machado apoiava a monarquia absolutista medieval, ao passo que Lima Barreto comandou revoluções operárias armadas.",
            "e": "Machado viveu no sertão nordestino, enquanto Lima Barreto jamais residiu na cidade do Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "Enquanto Machado de Assis usava a máscara irônica para dissecar a classe dominante, Lima Barreto trouxe a dor visceral dos excluídos, combatendo o racismo de peito aberto."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # ==========================================
    {
        "id": "q21",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A representação das reformas urbanas da Belle Époque promovidas no Rio de Janeiro pelo prefeito Pereira Passos ganha na obra de Lima Barreto um sentido de:",
        "alternativas": {
            "a": "Modernização excludente e cosmética que expulsou os pobres para as periferias para construir uma Paris tropical de aparências.",
            "b": "Triunfo absoluto da justiça distributiva que garantiu moradia digna a todos os trabalhadores suburbanos da capital.",
            "c": "Restauração perfeita da arquitetura colonial portuguesa financiada por donativos caritativos da cúria metropolitana.",
            "d": "Criação de vilas operárias autossuficientes com saneamento básico modelo para a América Latina inteira.",
            "e": "Incentivo generoso à preservação de cortiços históricos no coração comercial da cidade velha."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto desmascara o higienismo excludente, demonstrando que as reformas serviram para embelezar o litoral das elites e empurrar as populações pobres para a margem da cidade."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "As recusas sucessivas da Academia Brasileira de Letras em admitir Lima Barreto em seus quadros revelam historicamente:",
        "alternativas": {
            "a": "O preconceito racial e social de uma instituição elitista que não tolerava a linguagem despojada nem a denúncia cívica do escritor.",
            "b": "O fato de Lima Barreto não saber ler nem escrever em língua portuguesa até a idade adulta madura.",
            "c": "A exigência regimental de que todos os acadêmicos fossem generais das forças armadas reformados com honras.",
            "d": "A falta de manuscritos impressos do autor, que se recusava a registrar suas obras em editoras comerciais.",
            "e": "O desinteresse deliberado dos intelectuais modernistas em concorrer a prêmios ou associações da capital."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto foi rejeitado três vezes pela ABL devido ao conservadorismo estético da agremiação, avessa a um escritor negro suburbano que atacava abertamente a hipocrisia das elites."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A caracterização de Policarpo Quaresma como um 'Dom Quixote brasileiro' apoia-se no fato de o protagonista:",
        "alternativas": {
            "a": "Agir impulsionado por um idealismo patriótico puro e abstrato, colidindo reiteradamente com a rudeza da realidade material.",
            "b": "Combater moinhos de vento mecânicos montado a cavalo nas serras áridas da província mineira de Diamantina.",
            "c": "Recusar a leitura de obras literárias e históricas por considerá-las fontes de perversão da juventude católica.",
            "d": "Enriquecer por meio de transações fraudulentas na bolsa de valores mantendo uma fachada de piedade cristã.",
            "e": "Inventar linhagens de nobreza imperial para usurpar propriedades rurais de pequenos meeiros suburbanos."
        },
        "gabarito": "a",
        "resolucao": "Assim como o cavaleiro de Cervantes, Policarpo lê a realidade a partir de seus livros e utopias mentais; ao tentar aplicá-los ao Brasil concreto, é esmagado pela estrutura corrupta do país."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A personagem Ricardo Coração dos Outros desempenha um papel estrutural decisivo no romance 'Triste Fim de Policarpo Quaresma' porque:",
        "alternativas": {
            "a": "Encarna a autenticidade da cultura musical popular suburbana e permanece fiel ao major até os momentos finais de seu calvário.",
            "b": "Age como espião secreto a serviço do marechal Floriano para vigiar os passos de opositores monarquistas.",
            "c": "Trai a confiança da família Quaresma ao vender os instrumentos musicais do sítio a agiotas da comarca.",
            "d": "Representa a autoridade repressiva do Exército que ordena a demolição dos barracões suburbanos.",
            "e": "Abandona a música de serenata para dedicar-se ao jornalismo marrom nos jornais corporativos do centro."
        },
        "gabarito": "a",
        "resolucao": "Ricardo é a expressão calorosa da sensibilidade suburbana e, junto a Olga, é um dos raros personagens que mostram coragem e solidariedade ao visitar Policarpo na prisão."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Ao descrever os fracassos sucessivos no cultivo do sítio Sossego, Lima Barreto constrói uma crítica implacável a:",
        "alternativas": {
            "a": "O mito ufanista e ufanoso herdado do Romantismo sobre a fertilidade espontânea e inesgotável das terras brasileiras.",
            "b": "A introdução de adubos químicos e maquinários modernos no solo virgem da serra do mar.",
            "c": "O trabalho diligente de agricultores familiares que contavam com farto crédito bancário do governo.",
            "d": "As cooperativas agrícolas formadas por trabalhadores estrangeiros recém-desembarcados no porto.",
            "e": "A distribuição gratuita de mudas de café promovida pelo Ministério da Agricultura da época."
        },
        "gabarito": "a",
        "resolucao": "A terra brasileira não dá colheitas mágicas sem tecnologia, estudo agronômico sério e políticas públicas; o mito romântico de Pero Vaz de Caminha é demolido pela invasão das saúvas."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A reação hostil do coronel e delegado de São Gonçalo contra Policarpo Quaresma no sítio Sossego demonstra que:",
        "alternativas": {
            "a": "No interior do Brasil da República Velha, a cidadania independente era punida com violência e perseguição política pelas oligarquias.",
            "b": "A Justiça eleitoral da Primeira República era exemplarmente neutra e protegia os direitos individuais de todos os posseiros.",
            "c": "Os chefes políticos municipais mantinham-se alheios às disputas eleitorais locais em respeito à Constituição federal.",
            "d": "O voto secreto e universal garantia a total soberania das escolhas partidárias dos pequenos camponeses.",
            "e": "Os delegados de polícia recusavam qualquer ingerência eleitoral para preservar a ordem pública nas fazendas."
        },
        "gabarito": "a",
        "resolucao": "Policarpo recusa-se a assinar atas eleitorais fraudulentas e a prestar subserviência ao mandachuva local, revelando que a política interiorana funcionava na base da coação coronelista."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A transformação da imagem de Floriano Peixoto no espírito de Policarpo Quaresma ao longo da terceira parte do romance revela:",
        "alternativas": {
            "a": "A desilusão trágica com o salvacionismo militarista, descobrindo no suposto 'herói republicano' um tirano sanguinário e desalmado.",
            "b": "O fortalecimento da devoção patriótica do major, que passa a defender o fuzilamento em massa de todos os opositores.",
            "c": "A constatação de que Floriano Peixoto era um presidente subserviente aos interesses monarquistas da família imperial.",
            "d": "A descoberta de que o marechal abandonara o palácio para ingressar na clandestinidade junto a guerrilhas operárias.",
            "e": "O arrependimento do major por não ter participado da conspiração para assassinar os membros do Supremo Tribunal Federal."
        },
        "gabarito": "a",
        "resolucao": "Policarpo idolatrava Floriano como salvador da República; ao presenciar os assassinatos ordenados pelo poder legalista, percebe a crueldade cínica do militarismo."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A reflexão de Policarpo na cela úmida ('A pátria que quisera ter era um mito; era um fantasma criado por ele no silêncio do seu gabinete') traduz:",
        "alternativas": {
            "a": "A tomada de consciência desoladora sobre a distância entre a pátria idealizada e o país real marcado pela violência institucional.",
            "b": "A convicção de que ele fora o responsável exclusivo por todas as derrotas militares da República no mar.",
            "c": "O desinteresse definitivo do major por assuntos nacionais em virtude do cansaço físico da velhice.",
            "d": "A confirmação de que os estudos sobre as línguas indígenas eram a causa primária da desunião das províncias.",
            "e": "O desejo de renunciar à nacionalidade brasileira para naturalizar-se cidadão do império austro-húngaro."
        },
        "gabarito": "a",
        "resolucao": "O desengano de Policarpo Quaresma é o ponto alto do romance: a pátria generosa e fraterna nunca existiu fora de seus livros; a pátria concreta era a dos coronéis e algozes fardados."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O papel da personagem Olga, afilhada de Policarpo Quaresma, destaca-se na estrutura do romance por representar:",
        "alternativas": {
            "a": "A consciência lúcida e crítica que enxerga as ilusões do padrinho e luta corajosamente para tentar salvá-lo da morte.",
            "b": "A futilidade burguesa de moças ricas que se preocupavam apenas com roupas parisienses e casamentos de conveniência.",
            "c": "A adesão incondicional ao autoritarismo de Floriano, exigindo punições severas para os amigos do major.",
            "d": "A indiferença egoísta dos moradores da zona sul diante do destino trágico dos prisioneiros das ilhas.",
            "e": "A pregação religiosa fanática que atribui as desgraças de Policarpo a um castigo de ordem celestial."
        },
        "gabarito": "a",
        "resolucao": "Olga é a voz feminina lúcida, inteligente e generosa da obra, capaz de admirar a pureza moral do padrinho sem compartilhar de seus delírios patrióticos ufanistas."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Em 'Clara dos Anjos', a superproteção doméstica imposta à jovem Clara por seus pais, Joaquim e Dona Engrácia, decorre de:",
        "alternativas": {
            "a": "Um esforço desesperado de pais negros suburbanos para blindar a filha dos perigos e do assédio racista da cidade.",
            "b": "Uma tentativa de casá-la à força com um velho fidalgo português proprietário de trapiches no porto.",
            "c": "Uma exigência religiosa fanática que proibia as mulheres da família de aprenderem a falar em público.",
            "d": "O receio de que a jovem gastasse a herança milionária deixada por antepassados fidalgos do interior fluminense.",
            "e": "Um plano calculado para enviá-la para estudar artes cênicas nas capitais cosmopolitas da Europa."
        },
        "gabarito": "a",
        "resolucao": "Os pais de Clara procuravam isolá-la do mundo por saberem o quão desprotegida estava uma mulher negra e pobre no subúrbio; essa redoma, porém, alimentou sua ingenuidade diante de Cassi Jones."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A atitude de Dona Salustiana, mãe de Cassi Jones, ao proteger reiteradamente os abusos do filho revela socialmente:",
        "alternativas": {
            "a": "A condescendência racista e classista que naturaliza a exploração de corpos negros como mero divertimento juvenil legítimo.",
            "b": "O respeito escrupuloso às leis republicanas de proteção à infância e à maternidade desamparada.",
            "c": "O compromisso materno de educar o rapaz para torná-lo um cidadão ético e solidário no bairro.",
            "d": "O medo de que a polícia suburbana confiscasse os bens de sua família para indenizar os sindicatos.",
            "e": "A adesão sincera a princípios igualitários que rejeitavam quaisquer privilégios hereditários de nascimento."
        },
        "gabarito": "a",
        "resolucao": "Dona Salustiana personifica a hipocrisia das famílias brancas remediadas que encobrem as vilanias dos filhos contra moças pobres por considerarem que os negros não merecem consideração moral."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A humilhação sofrida por Dona Engrácia ao procurar a casa de Cassi Jones para pedir apoio à filha grávida concretiza no romance:",
        "alternativas": {
            "a": "A violência explícita do racismo institucional que nega qualquer dignidade moral à mãe negra trabalhadora.",
            "b": "O sucesso de um acordo civil pacífico firmado amigavelmente perante o juiz de paz da paróquia.",
            "c": "A solidariedade entre mulheres de diferentes classes sociais para a criação conjunta do recém-nascido.",
            "d": "A oferta generosa de uma renda mensal vitalícia oferecida pela família Jones à jovem do subúrbio.",
            "e": "A retratação pública do sedutor na imprensa diária por meio de um anúncio em página inteira."
        },
        "gabarito": "a",
        "resolucao": "Ao ser expulsa aos berros e ofensas da sala de visitas, Dona Engrácia experimenta o peso da hierarquia racial, na qual a dor da mulher negra é tratada com deboche pelas elites."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O desfecho sem punição para Cassi Jones e sem reparação para Clara dos Anjos afasta o romance de Lima Barreto de:",
        "alternativas": {
            "a": "Fórmulas folhetinescas e soluções morais açucaradas que premiam a virtude com finais felizes miraculosos.",
            "b": "Crônicas sociológicas realistas empenhadas em demonstrar a dura crueza dos conflitos urbanos contemporâneos.",
            "c": "Relatos documentais verídicos sobre o abandono da juventude periférica nas cidades brasileiras.",
            "d": "Estudos críticos sobre a impunidade desfrutada por rapazes da classe média nos tribunais do país.",
            "e": "Denúncias engajadas da estrutura de castas que herdou as assimetrias violentas da escravidão."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto não faz concessões ao sentimentalismo romântico: encerra o romance com o choque cru da exclusão, mostrando que para os pobres e negros a realidade republicana não oferece redenção fácil."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Em 'Recordações do Escrivão Isaías Caminha', a crítica contundente à redação do jornal fictício 'O Globo' expõe:",
        "alternativas": {
            "a": "A mercantilização da notícia e a venalidade da imprensa corporativa a serviço de chantagens e conchavos políticos.",
            "b": "O papel heroico e desinteressado dos grandes periódicos na defesa dos direitos fundamentais dos desvalidos.",
            "c": "A imparcialidade absoluta dos jornalistas da corte na cobertura dos escândalos das oligarquias.",
            "d": "A distribuição gratuita de jornais de alta qualidade cultural a todos os bairros periféricos da cidade.",
            "e": "O combate destemido dos donos da imprensa contra o militarismo autoritário e o latifúndio cafeeiro."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto desmistifica o mito do 'quarto poder', mostrando como os grandes jornais funcionavam como empresas inescrupulosas que chantageavam figuras públicas e manipulavam a opinião das massas."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "No 'Diário do Hospício', ao registrar suas internações na Praia Vermelha, Lima Barreto define o asilo público não como um hospital, mas como:",
        "alternativas": {
            "a": "Um depósito higienista de exclusão social para varrer da vista pública os pobres, os negros e os dependentes químicos.",
            "b": "Uma clínica de repouso de luxo voltada à recuperação do estresse mental de altos funcionários ministeriais.",
            "c": "Um centro de estudos científicos de vanguarda que dispensava remédios e tratava pacientes com arte e música.",
            "d": "Um refúgio voluntário e seguro escolhido por intelectuais para redigir suas obras sem interrupções do cotidiano.",
            "e": "Um colégio interno modelo mantido pela congregação jesuíta para educar jovens talentos suburbanos."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto constatou a olho nu a função asilar segregacionista: o hospício não tratava doentes; trancafiava aqueles que a sociedade higienista branca desejava expurgar de suas ruas."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Ao denunciar a violência dos asilos psiquiátricos no início do século XX, os escritos de Lima Barreto anteciparam em décadas o debate sobre:",
        "alternativas": {
            "a": "A luta antimanicomial e a crítica às instituições de sequestro formulada por pensadores como Franco Basaglia e Michel Foucault.",
            "b": "A necessidade de confinar em solitárias perpétuas todos os indivíduos diagnosticados com transtornos de humor.",
            "c": "O confinamento compulsório de mendigos em fazendas industriais para acelerar o desenvolvimento agrícola.",
            "d": "A legalização de castigos corporais dentro de enfermarias públicas como técnica disciplinar curativa.",
            "e": "O encerramento do atendimento médico gratuito para estimular a contratação de planos privados de saúde."
        },
        "gabarito": "a",
        "resolucao": "O escritor compreendeu com pioneirismo que os manicômios funcionavam como instrumentos de controle e disciplina de corpos indesejáveis, antecipando a reforma psiquiátrica contemporânea."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A obra ficcional e ensaística de Lima Barreto desmente de forma pioneira no pensamento social brasileiro a tese de que:",
        "alternativas": {
            "a": "O Brasil seria um paraíso de harmonia racial sem preconceitos de cor ou barreiras institucionais de mobilidade social.",
            "b": "A escravidão africana deixou marcas profundas de desigualdade na estrutura econômica nacional.",
            "c": "As populações suburbanas sofriam com a precariedade dos transportes coletivos e dos serviços públicos.",
            "d": "A burocracia dos ministérios operava mediante apadrinhamentos pessoais e favorecimento de compadres.",
            "e": "A polícia republicana agia com rigor desproporcional ao reprimir manifestações culturais negras."
        },
        "gabarito": "a",
        "resolucao": "Muito antes das críticas sociológicas ao mito da 'democracia racial', Lima Barreto mostrou na ficção que o preconceito de cor era um mecanismo cotidiano, perverso e implacável de barramento social."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O trem da Central do Brasil ganha nas crônicas e romances de Lima Barreto uma relevância sociológica porque:",
        "alternativas": {
            "a": "Regula os ritmos da jornada operária, conecta o subúrbio esquecido ao centro rico e serve de teatro vivo para os dramas populares.",
            "b": "Era um meio de transporte exclusivo de barões diplomáticos que se recusavam a cruzar o caminho de trabalhadores.",
            "c": "Transportava ouro e pedras preciosas das minas de Minas Gerais diretamente para navios de guerra ingleses no porto.",
            "d": "Operava de graça aos finais de semana para levar famílias suburbanas a passeios nas praias da zona sul.",
            "e": "Permaneceu desativado durante toda a República Velha em decorrência de greves operárias perpétuas."
        },
        "gabarito": "a",
        "resolucao": "O trem suburbano é o pulsar da vida do homem comum em Lima Barreto: marca os atrasos, a fadiga do trabalho mal pago e as conversas da gente humilde entre uma estação e outra."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Diferentemente do Naturalismo científico de Aluísio Azevedo, que retratava os pobres sob o prisma do determinismo zoomórfico, Lima Barreto:",
        "alternativas": {
            "a": "Confere dignidade humana, sensibilidade ética e espessura psicológica às suas personagens periféricas e marginalizadas.",
            "b": "Trata seus protagonistas como bestas selvagens desprovidas de raciocínio lógico e sentimentos morais.",
            "c": "Afirma que a degeneração racial é uma lei biológica fatal contra a qual nenhuma reforma social pode atuar.",
            "d": "Reduz o comportamento de operários a reações químicas mecânicas provocadas pelo clima tropical úmido.",
            "e": "Isola seus personagens em jaulas de laboratório para observar o impacto da hereditariedade nos reflexos nervosos."
        },
        "gabarito": "a",
        "resolucao": "Lima Barreto supera a frieza reducionista dos naturalistas: seus personagens periféricos pensam, sentem e sofrem como seres humanos completos cuja tragédia é fruto da injustiça social, não de taras biológicas."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP01",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A defesa apaixonada que Lima Barreto fez de uma escrita fluida e coloquial antecipou decisivamente a plataforma estética de:",
        "alternativas": {
            "a": "Os poetas e prosadores da Semana de Arte Moderna de 1922, como Mário de Andrade e Oswald de Andrade.",
            "b": "Os poetas parnasianos devotados à métrica impecável de Olavo Bilac e Raimundo Correia.",
            "c": "Os escritores ultrarromânticos que imitavam o desespero fúnebre do lorde Byron inglês.",
            "d": "Os cronistas barrocos seiscentistas que empregavam sermões cultistas cheios de trocadilhos bíblicos.",
            "e": "Os gramáticos puristas de Lisboa que exigiam o uso rigoroso da ênclise em todos os contextos."
        },
        "gabarito": "a",
        "resolucao": "Ao libertar a prosa da camisa de força do academicismo lusitano, Lima Barreto abriu as portas pelas quais a geração modernista de 1922 entraria com suas reivindicações de liberdade idiomática."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # ==========================================
    {
        "id": "q41",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A trajetória ideológica de Policarpo Quaresma, ao longo das três partes do romance, estrutura-se em duas etapas interpretativas:",
        "alternativas": {
            "a": "Inicia-se com um nacionalismo burocrático e ingênuo baseado em livros teóricos e culmina no choque trágico com o terror e a violência real do Estado republicano.",
            "b": "Começa com o apoio aos revoltosos da esquadra monarquista e termina na liderança de guerrilhas camponesas no sertão nordestino.",
            "c": "Parte do ódio cego às manifestações culturais indígenas e encerra-se com a redação de tratados gramaticais em língua francesa.",
            "d": "Nasce de ambições mesquinhas de enriquecimento ilícito na alfândega e conclui-se com sua ordenação sacerdotal na corte.",
            "e": "Origina-se da defesa do coronelismo oligárquico e desemboca na nomeação vitalícia para a presidência do Senado federal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a gênese da ilusão quixotesca: Policarpo constrói seu patriotismo no silêncio de seu gabinete, acreditando que a restauração de ritos culturais (o tupi, as modinhas) e a riqueza natural do solo bastariam para erguer a nação à grandeza sonhada.\n- **Etapa 2:** Evidenciar o colapso trágico no mundo real: ao se envolver no conflito militar da Revolta da Armada, o major depara-se com a matança clandestina de prisioneiros e com a tirania de Floriano, descobrindo que o país real era governado por assassinos e burocratas covardes."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A recusa de Policarpo Quaresma em compactuar com as práticas eleitorais do coronel de São Gonçalo no sítio Sossego analisa-se em duas etapas:",
        "alternativas": {
            "a": "Revela a integridade ética de um cidadão que rejeita a corrupção do clientelismo e expõe a ausência de garantias democráticas básicas no campo.",
            "b": "Demonstra o plano do major para fundar um partido operário anarquista e proibir o cultivo de alimentos em terras privadas.",
            "c": "Confirma que as oligarquias rurais apoiavam o voto consciente e estimulavam a independência política de pequenos produtores.",
            "d": "Comprova que o conflito no campo resultava exclusivamente de desavenças religiosas em torno da construção de capelas.",
            "e": "Evidencia a tentativa do protagonista de monopolizar o comércio de aguardente e fumo na baixada fluminense inteira."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a recusa moral do protagonista: Policarpo nega-se a assinar atas falsificadas e a votar nos apaniguados do coronel da comarca, pautando sua conduta por princípios de justiça universal.\n- **Etapa 2:** Desvelar a violência estrutural da Primeira República: a recusa do major acarreta represálias imediatas (multas forjadas e isolamento comercial), desmascarando a farsa do federalismo republicano, que nada mais era do que o poder sem freios dos grandes latifundiários."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A carta escrita por Policarpo a Floriano Peixoto repudiando a execução clandestina de prisioneiros militares desdobra-se em duas etapas críticas:",
        "alternativas": {
            "a": "Confronta a autoridade de um regime autoritário em nome de direitos humanos fundamentais e sela o destino de morte do missivista pelo Estado repressor.",
            "b": "Parabeniza o presidente pelo sucesso das execuções sumárias e solicita sua nomeação para o comando do Ministério da Guerra.",
            "c": "Propõe que os detidos sejam deportados para trabalhar compulsoriamente nas plantações de seringa na floresta do Acre.",
            "d": "Suplica o perdão papal para os marinheiros revoltosos em troca de donativos para a irmandade da Santa Casa de Misericórdia.",
            "e": "Exige o desarmamento imediato de todos os destacamentos da polícia para garantir a segurança dos navios estrangeiros."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a indignação ética do personagem: Policarpo não consegue silenciar diante do assassinato noturno de homens que já haviam entregue as armas, recusando o cálculo covarde da conveniência política.\n- **Etapa 2:** Analisar a resposta fulminante do arbítrio: Floriano vê no gesto ético de Policarpo uma insolência imperdoável e ordena sua prisão e fuzilamento, demonstrando que o poder autoritário não tolera testemunhas de sua própria covardia moral."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A solidariedade final prestada por Olga e Ricardo Coração dos Outros a Policarpo na prisão articula em duas etapas interpretativas:",
        "alternativas": {
            "a": "Opõe a nobreza dos vínculos de amizade e lealdade pessoal à deserção covarde de toda a classe política e burocrática da capital.",
            "b": "Demonstra a tentativa armada dos suburbanos de invadir o quartel militar e libertar todos os sentenciados à forca.",
            "c": "Revela o interesse financeiro de Olga em apoderar-se dos títulos de dívida pública guardados pelo padrinho na gaveta.",
            "d": "Confirma que os seresteiros de violão dominavam a política carioca e gozavam de imunidade parlamentar absoluta.",
            "e": "Comprova a passividade dos intelectuais do período diante da perseguição e censura de livros científicos estrangeiros."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Observar o abandono social do herói: os deputados, os colegas de repartição e os falsos amigos de Policarpo fingem não conhecê-lo assim que ele cai em desgraça junto ao marechal de ferro.\n- **Etapa 2:** Valorizar a resistência ética dos marginalizados: a jovem Olga e o violeiro Ricardo enfrentam o medo da repressão policial e vão até a Ilha das Cobras visitá-lo, salvando a honra da compaixão humana em meio ao cinismo geral."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A construção dramática da vulnerabilidade de Clara dos Anjos articula-se em duas etapas de análise sociológica:",
        "alternativas": {
            "a": "Combina a segregação racial do pós-abolição à opressão de gênero, deixando a mulher negra suburbana desprovida de proteção jurídica e moral.",
            "b": "Exalta a independência financeira das jovens periféricas que comandavam o comércio de importação de calçados na corte.",
            "c": "Demonstra que a intervenção estatal garantia apoio psicológico e pensão alimentar a todas as mães solteiras da cidade.",
            "d": "Atribui a sedução amorosa sofrida pela protagonista à sua ambição desmedida de casar-se com herdeiros de latifúndios.",
            "e": "Retrata o subúrbio ferroviário como um espaço pacificado onde a polícia agia com rigor exemplar contra os ricos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o nó górdio de raça e classe: Clara pertence à camada dos remediados negros suburbanos cuja subsistência depende do trabalho braçal e cuja respeitabilidade não é reconhecida pelas famílias brancas da cidade.\n- **Etapa 2:** Analisar a sobreposição da dominação patriarcal: como mulher, ela é tratada pelo predador Cassi Jones e pela sociedade como presa fácil e descartável, comprovando a inexistência prática de cidadania plena para a mulher negra na Primeira República."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A cumplicidade tácita da polícia suburbana em relação aos crimes cometidos por Cassi Jones desdobra-se em duas etapas críticas:",
        "alternativas": {
            "a": "Expõe o funcionamento seletivo do aparelho repressor do Estado, que criminaliza a pobreza e garante a impunidade a criminosos de pele clara.",
            "b": "Revela o desmantelamento das delegacias policiais por falta de verbas públicas durante as crises cambiais republicanas.",
            "c": "Comprova a eficácia das investigações forenses que protegiam as honras de todas as famílias do bairro de Todos os Santos.",
            "d": "Demonstra que o rapaz agia sob as ordens secretas do comissário de polícia para desarticular quadrilhas de bicheiros.",
            "e": "Evidencia a total subordinação das forças policiais aos decretos emancipatórios da liderança operária da Central."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar a inação deliberada das autoridades: as queixas contra Cassi Jones nunca prosperam nas delegacias suburbanas porque ele é filho de gente remediada e conta com a proteção de bacharéis influentes.\n- **Etapa 2:** Desmascarar o viés de classe e raça: enquanto os pobres e negros do subúrbio são perseguidos e encarcerados por vadiagem ao menor pretexto, o malandro branco goza de salvo-conduto para reincidir impunemente no abuso contra moças indefesas."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A frase conclusiva de Clara ('Nós não somos nada nesta vida, mãe... Não somos nada!...') desdobra-se em duas etapas de sentido existencial e político:",
        "alternativas": {
            "a": "Sintetiza a aniquilação subjetiva produzida pelo racismo estrutural e sepulta qualquer ilusão de igualdade cívica na República dos bacharéis.",
            "b": "Expressa a alegria de quem descobriu a fé religiosa e perdoou de coração todos os erros praticados pelos homens perversos.",
            "c": "Representa um manifesto de revolta armada convocando os moradores do subúrbio a incendiarem os vagões de trem da Central.",
            "d": "Confirma a decisão da jovem de ingressar em um convento de carmelitas descalças para rezar pela salvação de Cassi Jones.",
            "e": "Anuncia sua partida voluntária para trabalhar em fazendas do interior paulista com promessas de casamento burguês."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o sentimento de desamparo existencial e humano: ao compreender que sua dor de mulher e de negra não tem eco nem valor moral para os brancos da cidade, Clara é esmagada pela percepção da invisibilidade social absoluta.\n- **Etapa 2:** Desconstruir a promessa republicana: a frase rasga o discurso oficial da igualdade perante a lei, provando que para a juventude negra e pobre do subúrbio a abolição legal não se converteu em cidadania real."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "Em 'Recordações do Escrivão Isaías Caminha', a trajetória do protagonista desdobra-se em duas etapas de amadurecimento e decepção:",
        "alternativas": {
            "a": "Chega à capital entusiasmado com a promessa de ascensão pelo mérito intelectual e esbarra na barreira do preconceito de cor e na venalidade da imprensa.",
            "b": "Alista-se voluntariamente nas tropas rebeldes de Canudos e conclui que o beato Antônio Conselheiro era um diplomata inglês disfarçado.",
            "c": "Inicia sua carreira como empresário de teatro de revista e termina sua vida como proprietário das maiores companhias marítimas.",
            "d": "Dedica-se aos estudos de astronomia no observatório imperial e é nomeado embaixador do Brasil nas conferências de Haia.",
            "e": "Combate o jornalismo sensacionalista fundando um periódico operário financiado integralmente pelo Partido Conservador da monarquia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o sonho da meritocracia burguesa: Isaías é um jovem provinciano culto, bom redator e cheio de esperança em ingressar na Faculdade de Medicina pelo próprio esforço.\n- **Etapa 2:** Evidenciar o choque com a hipocrisia das elites: na corte, sua cor de pele fecha-lhe todas as portas honestas; para sobreviver, é forçado a trabalhar no submundo chantagista da grande imprensa, tornando-se cúmplice da engrenagem que o desumaniza."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A abordagem testimonial presente no 'Diário do Hospício' e em 'O Cemitério dos Vivos' articula-se em duas etapas críticas:",
        "alternativas": {
            "a": "Descreve os suplícios corporais infligidos aos internos no manicômio e desmascara a psiquiatria higienista como braço da exclusão social e racial.",
            "b": "Elogia o conforto das instalações públicas da Praia Vermelha e defende a ampliação dos leitos para abrigar ministros de Estado.",
            "c": "Propõe a internação imediata de todos os poetas simbolistas da capital sob a acusação de perturbação da ordem gramatical clássica.",
            "d": "Demonstra que os doentes mentais eram submetidos a tratamentos espirituais baseados na teologia católica tridentina.",
            "e": "Narra as conferências médicas proferidas pelo próprio autor nos congressos psiquiátricos internacionais de Genebra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Registrar a barbárie institucional: Lima Barreto expõe sem censura o frio, a fome, as camisas de força, os banhos gelados e a superlotação de pacientes deixados em estado de abandono animal.\n- **Etapa 2:** Analisar a função política do confinamento: o autor constata que a imensa maioria dos asilados era de negros e pobres sem família, provando que o hospício operava como depósito higienista para manter a capital limpa dos 'indesejáveis' da ordem burguesa."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A oposição radical de Lima Barreto à literatura ornamental dos bacharéis da Belle Époque desdobra-se em duas etapas programáticas:",
        "alternativas": {
            "a": "Recusa o formalismo parnasiano como máscara de alienação das elites e constrói uma prosa ágil voltada para o desnudamento das feridas sociais do país.",
            "b": "Exige o retorno das regras métricas clássicas e proíbe o emprego de termos coloquiais em folhetins de grande circulação.",
            "c": "Defende a substituição dos romances em prosa por tragédias em versos alexandrinos para consumo das damas aristocráticas.",
            "d": "Propõe que os escritores brasileiros abandonem temas nacionais para se dedicarem à tradução de sagas mitológicas germânicas.",
            "e": "Sustenta que a boa literatura deve abster-se de qualquer debate político para preservar a pureza metafísica da arte pela arte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmascarar o pedantismo estilístico: Lima Barreto denunciava que a linguagem pomposa e cheia de arcaísmos servia apenas para deslumbrar plateias fúteis e esconder a ignorância dos bacharéis perante o sofrimento do povo.\n- **Etapa 2:** Propor a literatura como intervenção pública: para o autor, escrever era um dever cívico de combate; a linguagem precisava ser direta, viva e inteligível por todos para que a crítica social chegasse ao leitor sem os subterfúgios da retórica acadêmica."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A visão de Lima Barreto sobre a Reforma Pereira Passos (o 'Bota-Abaixo') na capital federal analisa-se em duas etapas:",
        "alternativas": {
            "a": "Identifica a violência da demolição de habitações populares no centro e denuncia a maquiagem francesa que escondeu a miséria sem enfrentá-la.",
            "b": "Comemora o embelezamento da Avenida Central como prova inquestionável de que o Brasil superara a pobreza e o analfabetismo.",
            "c": "Defende a extensão das demolições até os subúrbios para construir castelos neogóticos para os embaixadores europeus.",
            "d": "Critica a reforma por ter preservado excessivamente os cortiços coloniais no cais do porto em detrimento das ferrovias.",
            "e": "Afirma que o prefeito cometeu um crime contra o progresso ao asfaltar ruas em vez de manter estradas de terra batida."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Evidenciar o custo social das reformas: a derrubada de centenas de cortiços e pensões baratas expulsou milhares de trabalhadores pobres do centro para as encostas dos morros e para os subúrbios distantes.\n- **Etapa 2:** Condenar a hipocrisia elitista: a criação de avenidas largas e cafés parisienses no litoral serviu para as elites fingirem que o Rio de Janeiro era a Europa, ignorando deliberadamente que a poucos quilômetros dali fervilhava a miséria suburbana."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A tensão dialética entre a loucura clínica e a lucidez moral nos textos de Lima Barreto manifesta-se em duas etapas de leitura:",
        "alternativas": {
            "a": "Mostra que a sociedade autoritária rotula como 'loucos' aqueles que ousam desafiar suas hipocrisias e revela a integridade superior dos marginalizados.",
            "b": "Afirma que as perturbações mentais decorrem exclusivamente de leituras científicas avançadas proibidas para operários e carteiros.",
            "c": "Comprova que a lucidez ética é monopólio exclusivo dos generais governistas e dos deputados que aprovavam execuções sem julgamento.",
            "d": "Sustenta que as internações psiquiátricas eram terapias bem-sucedidas capazes de curar o inconformismo político de jovens letrados.",
            "e": "Defende que os artistas devem fingir insanidade mental perante os tribunais para obter pensões vitalícias dos cofres federais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir o diagnóstico do poder: tanto Policarpo Quaresma quanto o próprio Lima Barreto são taxados de loucos por não aceitarem as mentiras cômodas da sociedade republicana (o preconceito, a corrupção, a matança militar).\n- **Etapa 2:** Reafirmar a verdade dos renegados: a suposta 'loucura' de Policarpo e de Lima Barreto é, em verdade, o ponto máximo da lucidez moral perante a barbárie institucional de um país governado por covardes e tiranos."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O confronto sociocultural entre o violão popular suburbano e o piano aristocrático na obra de Lima Barreto desdobra-se em duas etapas:",
        "alternativas": {
            "a": "Simboliza a disputa entre a identidade popular genuína do subúrbio e a afetação europeizada alienada das elites burguesas da capital.",
            "b": "Demonstra que os instrumentos de corda acústicos eram importados clandestinamente por contrabandistas de armas da Argentina.",
            "c": "Comprova que as modinhas de violão eram proibidas por bulas papais em virtude de suas melodias de origem pagã.",
            "d": "Revela a intenção de Policarpo de destruir todos os instrumentos musicais do país para impor o silêncio fúnebre nos saraus.",
            "e": "Afirma a superioridade técnica da valsa vienense executada ao piano sobre quaisquer manifestações melódicas brasileiras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a estigmatização da música popular: no início do século XX, o violão era considerado pela polícia e pela elite como um instrumento de desocupados, malandros e gente de baixa extração social.\n- **Etapa 2:** Analisar a reabilitação estética do violão: Policarpo e Lima Barreto resgatam o violão como a autêntica voz da alma nacional, opondo o calor espontâneo das modinhas suburbanas à frieza ornamental dos pianos dos salões elegantes."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A desmistificação das teorias racistas do determinismo biológico pelo projeto literário de Lima Barreto opera-se em duas etapas:",
        "alternativas": {
            "a": "Demonstra na prática ficcional o talento intelectual dos protagonistas negros e denuncia que seu impedimento social decorre da opressão política e econômica.",
            "b": "Confirma as teses racistas europeias ao mostrar que personagens mulatos nasciam naturalmente inclinados ao crime e à mentira.",
            "c": "Defende o isolamento compulsório da população afro-brasileira em quilombos rurais fechados no centro-oeste do país.",
            "d": "Comprova que a aptidão intelectual depende exclusivamente do consumo equilibrado de alimentos importados da França.",
            "e": "Propõe a adoção de medidas eugenistas nas maternidades públicas para acelerar o branqueamento da população litorânea."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Romper com as teses de inferioridade: ao criar personagens negros eruditos, sensíveis e dotados de vasta cultura (como Isaías Caminha e o próprio narrador de suas obras), o autor desmoraliza as teorias do racismo científico vigentes no período.\n- **Etapa 2:** Apontar as causas históricas reais: o fracasso ou a exclusão dos indivíduos negros não resulta de deficiências genéticas, mas sim das barreiras estruturais do preconceito de cor e da concentração de riquezas nas mãos das oligarquias brancas."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O contraste ético entre a atitude solitária de Policarpo Quaresma e a covardia dos deputados governistas na Revolta da Armada estrutura-se em duas etapas:",
        "alternativas": {
            "a": "Evidencia o desprendimento do cidadão honesto que desafia a injustiça mesmo sabendo dos riscos e condena o servilismo dos políticos que aplaudem o sangue.",
            "b": "Revela o conluio financeiro entre o major e os parlamentares para aprovar empréstimos com juros exorbitantes na Inglaterra.",
            "c": "Demonstra que os deputados renunciavam aos mandatos legislativos para lutar lado a lado com os prisioneiros na Ilha das Enxadas.",
            "d": "Comprova que o marechal Floriano submetia todas as ordens de fuzilamento militar ao escrutínio prévio do Supremo Tribunal Federal.",
            "e": "Mostra a tentativa da Câmara de proclamar o major como presidente honorário da República dos Estados Unidos do Brasil."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a pureza moral do protagonista: Policarpo não busca lucros, promoções na carreira ou vantagens eleitorais; seu único motivo ao redigir a carta a Floriano é o imperativo moral de honrar a vida humana.\n- **Etapa 2:** Desmascarar a venalidade do parlamento: os deputados bajulavam o 'Marechal de Ferro' por medo e ganância de cargos burocráticos, aplaudindo massacres covardes enquanto silenciavam diante da degola de seus concidadãos."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A representação da rotina dos funcionários públicos de escalões modestos nas repartições cariocas analisa-se em duas etapas críticas:",
        "alternativas": {
            "a": "Retrata o cotidiano cinzento de burocratas mal remunerados que sofrem com o clientelismo e expõe a humilhação imposta pelo compadrio das elites.",
            "b": "Descreve os funcionários públicos modestos como aristocratas mimados que passavam as tardes jogando tênis nos clubes náuticos.",
            "c": "Afirma que o funcionalismo republicano contava com os maiores salários do mundo ocidental e gozava de estabilidade plena.",
            "d": "Demonstra que os cargos nos arsenais de guerra eram herdados hereditariamente por títulos nobiliárquicos medievais.",
            "e": "Comprova que as promoções ministeriais dependiam exclusivamente de exames públicos universais sem interferência política."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Descrever o desamparo material: em vez da pose arrogante dos bacharéis, o escritor mostra a vida difícil de amanuenses, escreventes e carteiros que moravam no subúrbio e dependiam do salário magro para não passarem fome.\n- **Etapa 2:** Evidenciar o sistema de favorecimento: a progressão nas carreiras públicas não dependia do talento ou da honestidade do trabalhador, mas sim da subserviência bajuladora aos chefes políticos e de cartas de recomendação de padrinhos poderosos."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A dimensão autoficcional e testimonial que costura as obras de Lima Barreto a sua biografia histórica articula-se em duas etapas:",
        "alternativas": {
            "a": "Transforma os traumas pessoais do preconceito racial e da exclusão manicomial em matéria estética de profunda denúncia cívica coletiva.",
            "b": "Utiliza a escrita para fabular uma ascendência nobre europeia com o intuito de obter passaportes diplomáticos franceses.",
            "c": "Limita-se ao relato memorialístico ingênuo de passatempos infantis sem qualquer reflexão sobre a conjuntura política do país.",
            "d": "Busca justificar e absolver as violências cometidas pela polícia contra os operários durante as revoltas do início do século.",
            "e": "Inventa personagens fictícios milionários para disfarçar o fato de o escritor ter enriquecido no mercado financeiro da corte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a fonte biográfica das feridas: o sofrimento de Isaías Caminha na imprensa, a internação psiquiátrica de Policarpo e as angústias dos excluídos nascem das dores reais vividas pelo próprio Lima Barreto na pele de negro e suburbano.\n- **Etapa 2:** Elevar o sofrimento pessoal à estatura de manifesto histórico: em vez de cultivar o vitimismo estéril, o autor faz de sua dor um diagnóstico sociológico implacável das fraturas de toda a nação brasileira, legando à literatura uma força cívica imorredoura."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A superação do modelo do romance de tese naturalista tradicional pela prosa crítica de Lima Barreto manifesta-se em duas etapas:",
        "alternativas": {
            "a": "Substitui as teses frias do cientificismo determinista pelo compromisso ético e humanizado com a dor e a dignidade dos oprimidos.",
            "b": "Retorna à idealização romântica mágica em que fadas e milagres celestiais resolvem as contradições materiais dos subúrbios.",
            "c": "Proíbe qualquer análise psicológica dos protagonistas para registrar exclusivamente dados estatísticos de importação têxtil.",
            "d": "Defende que os comportamentos humanos são determinados unicamente pelo formato do crânio segundo a frenologia europeia.",
            "e": "Adota a fórmula do romance policial inglês em que o detetive descobre culpados sem questionar as estruturas sociais vigentes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Afastar-se do determinismo reducionista: os naturalistas viam o homem como refém passivo do clima e da raça, frequentemente desumanizando os pobres e reduzindo-os a patologias clínicas.\n- **Etapa 2:** Afirmar a soberania da ética e da crítica social: Lima Barreto investiga como a violência das instituições estatais e as desigualdades de classe moldam o destino humano, sem jamais retirar de suas personagens a sensibilidade e a integridade de sua condição humana."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP01",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "O impacto precursor da prosa de Lima Barreto na revolução estilística operada pelos modernistas de 1922 analisa-se em duas etapas:",
        "alternativas": {
            "a": "Inaugura a incorporação da coloquialidade e do ritmo da fala brasileira na literatura e abre espaço para a legitimação de temas periféricos.",
            "b": "Consolida a obediência estrita aos modelos lusitanos de Coimbra e expulsa os regionalismos das redações de jornais.",
            "c": "Obriga os poetas do modernismo paulista a escreverem exclusivamente sonetos em decassílabos heroicos com rimas ricas.",
            "d": "Desestimula o debate sobre a identidade nacional ao propor a cópia literal dos manifestos futuristas de Filippo Marinetti.",
            "e": "Isola a produção literária brasileira de qualquer diálogo com a cultura popular dos terreiros e dos subúrbios operários."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Libertar a sintaxe: ao abandonar o purismo de gabinete em favor da agilidade da língua viva falada pelo povo carioca, Lima Barreto desmontou o mito parnasiano de que o português do Brasil precisava copiar os cânones arcaicos de Portugal.\n- **Etapa 2:** Alargar o cânone temático: o escritor ensinou aos modernistas de 1922 que a matéria da grande arte nacional não estava nos deuses gregos de mármore, mas sim nos dramas da gente humilde, no batuque dos trens e nas ruas de terra dos subúrbios."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-policarpo-quaresma-clara-anjos",
        "enunciado": "A atualidade sociológica do diagnóstico de Lima Barreto sobre a desigualdade brasileira fundamenta-se em duas etapas reflexivas:",
        "alternativas": {
            "a": "Comprova que o racismo estrutural e a violência seletiva das instituições do Estado continuam a desumanizar as periferias e constata a perenidade de sua denúncia.",
            "b": "Demonstra que todos os conflitos sociais denunciados pelo autor foram superados com a total extinção da pobreza no século XXI.",
            "c": "Revela que a literatura de ficção perdeu qualquer relevância política e serve hoje apenas como entretenimento escapista de luxo.",
            "d": "Confirma que a malha ferroviária dos subúrbios tornou-se o modelo mais sofisticado e moderno de transporte coletivo do mundo.",
            "e": "Mostra que o mito da democracia racial revelou-se plenamente verdadeiro após a proclamação das leis de diretrizes orçamentárias."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar a permanência das estruturas coloniais: a segregação espacial entre centro rico e subúrbio esquecido, a violência policial contra corpos negros e a vulnerabilidade de mulheres como Clara dos Anjos permanecem feridas abertas no Brasil de hoje.\n- **Etapa 2:** Reconhecer o vigor emancipatório da literatura: a leitura de Lima Barreto não é um exercício de arqueologia do passado; é um instrumento urgente de conscientização crítica que nos interpela a transformar o país e a honrar a memória dos que lutaram pela dignidade humana."
    }
]

def balancear_questoes():
    distribuicao = collections.Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 50: {dict(distribuicao)}")
    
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
    md.append('objeto_de_conhecimento: "A Voz Rebelde e Periférica de Lima Barreto: O Subúrbio, o Combate ao Racismo e a Desilusão com a República"')
    md.append('ebook_fonte: "em-lp-c50-obj1-lima-barreto-policarpo-quaresma-clara-anjos.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append('total_exercicios: 60')
    md.append('distribuicao:')
    md.append('  basico: 20')
    md.append('  intermediario: 20')
    md.append('  dificil: 20')
    md.append("---\n")
    
    md.append("# Exercícios: A Voz Rebelde e Periférica de Lima Barreto: O Subúrbio, o Combate ao Racismo e a Desilusão com a República\n")
    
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
    md.append("- BARRETO, Lima. *Clara dos Anjos*. Edição crítica com introdução e notas de Beatriz Resende. São Paulo: Penguin Classics Companhia das Letras, 2012.")
    md.append("- BARRETO, Lima. *Diário do Hospício e O Cemitério dos Vivos*. Organização e notas de Alfredo Bosi. São Paulo: Companhia das Letras, 2010.")
    md.append("- BARRETO, Lima. *Triste Fim de Policarpo Quaresma*. Edição crítica de Ivan Teixeira. São Paulo: Martins Fontes, 2001.")
    md.append("- BOSI, Alfredo. *História Concisa da Literatura Brasileira*. 50. ed. São Paulo: Cultrix, 2015.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Linguagens e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- SCHWARCZ, Lilia Moritz. *Lima Barreto: Triste Visionário*. São Paulo: Companhia das Letras, 2017.")
    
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
    draft_path = "temp_draft_lp_em_c50.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # 5. Executar o Validador Oficial da Educamob
    target_path = "content/medio/volume-unico/lingua-portuguesa/cap-50-pre-modernismo-lima-barreto/ebooks/em-lp-c50-obj1-lima-barreto-policarpo-quaresma-clara-anjos-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:\n", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 50 validado e salvo com sucesso em {target_path}!")

if __name__ == "__main__":
    validar_e_gerar()

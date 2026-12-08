# -*- coding: utf-8 -*-
"""
Gerador de Exercícios de História EM - Capítulo 47
Objeto de Conhecimento: O Século das Luzes: O Racionalismo Iluminista, a Enciclopédia e as Liberdades
Gera 60 exercícios perfeitamente alinhados, com gabarito cíclico (12 de cada letra),
sem vocabulário pedante e estritamente aderente ao e-book fonte.
"""

import sys
from collections import Counter

def generate_c47():
    cycle = ["A", "B", "C", "D", "E"]
    
    # 20 Básicas (1 a 20)
    raw_basico = [
        # Q1 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "O movimento intelectual e filosófico que marcou o século XVIII europeu e colocou a Razão como guia soberana da humanidade denomina-se:",
            "correta": "Iluminismo ou Século das Luzes.",
            "distratores": [
                "Feudalismo Tardio.",
                "Romantismo Nacionalista.",
                "Idealismo Helenístico.",
                "Escolástica Medieval."
            ],
            "resolucao": "O Iluminismo consolidou a crença na capacidade da razão humana para superar as superstições e o autoritarismo do Antigo Regime."
        },
        # Q2 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "Segundo o filósofo inglês John Locke, os direitos naturais inalienáveis inerentes a todo ser humano desde o nascimento são:",
            "correta": "a vida, a liberdade e a propriedade privada.",
            "distratores": [
                "a servidão, a obediência e o pagamento de tributos.",
                "a nobreza de sangue, o privilégio fiscal e a fé cega.",
                "a submissão ao clero, a caridade e o isolamento cívico.",
                "o monopólio comercial, o dízimo e a lealdade feudal."
            ],
            "resolucao": "Locke postulava que vida, liberdade e bens constituem direitos naturais que nenhum governante tem o direito de violar."
        },
        # Q3 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "A teoria da tábula rasa, desenvolvida por John Locke em suas investigações filosóficas, afirmava que:",
            "correta": "a mente humana nasce sem ideias inatas, sendo preenchida a partir da experiência sensível e da educação.",
            "distratores": [
                "todos os homens herdam conhecimentos matemáticos prontos de seus antepassados nobres.",
                "as verdades religiosas são gravadas por milagres divinos na alma antes do parto materno.",
                "a sabedoria popular é fruto exclusivo da revelação direta transmitida por sacerdotes ordenados.",
                "o destino dos indivíduos é definido de forma irrevogável pela posição dos astros no céu."
            ],
            "resolucao": "A tábula rasa expressa o empirismo de Locke: o ser humano nasce como uma folha em branco, aprendendo por meio das impressões sensoriais do mundo."
        },
        # Q4 -> D
        {
            "hab": "EM13CHS603",
            "enunciado": "O pensador francês Voltaire tornou-se célebre no Século das Luzes principalmente por sua defesa apaixonada de:",
            "correta": "tolerância religiosa e liberdade irrestrita de expressão contra o fanatismo clerical.",
            "distratores": [
                "restabelecimento dos tribunais da Inquisição em todas as cidades da França.",
                "censura prévia obrigatória a qualquer folheto ou livro publicado em Paris.",
                "submissão das leis do reino às ordens diretas emanadas da cúria pontifícia de Roma.",
                "fechamento das oficinas tipográficas para evitar a circulação de críticas à coroa."
            ],
            "resolucao": "Voltaire combateu o obscurantismo e a perseguição religiosa com ironia fina e defesa intransigente do direito de manifestação do pensamento."
        },
        # Q5 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "A obra 'O Espírito das Leis' (1748), de autoria do barão de Montesquieu, propôs como garantia contra o despotismo:",
            "correta": "a separação equilibrada do poder estatal em três funções autônomas: Legislativo, Executivo e Judiciário.",
            "distratores": [
                "a centralização de todas as decisões políticas e judiciais na pessoa física do monarca.",
                "a extinção de qualquer assembleia representativa eleita por cidadãos nas províncias.",
                "a entrega dos tribunais e das cadeias públicas à administração das ordens monásticas.",
                "a eliminação de qualquer código escrito de leis civis em favor da tradição oral dos nobres."
            ],
            "resolucao": "Montesquieu formulou a teoria da tripartição dos poderes para que o poder freie o poder, evitando a concentração absolutista e garantindo a liberdade civil."
        },
        # Q6 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "No 'Discurso sobre a Origem da Desigualdade', Jean-Jacques Rousseau identificou como raiz primordial das divisões sociais:",
            "correta": "a instituição da propriedade privada da terra e a divisão entre possuidores e despossuídos.",
            "distratores": [
                "a falta de crença religiosa na imortalidade da alma e no castigo eterno.",
                "a introdução da imprensa de tipos móveis que espalhou mentiras entre os servos.",
                "o excesso de estudos matemáticos ensinados nas academias filosóficas de Paris.",
                "a recusa dos camponeses em aceitar a autoridade feudal dos duques e marqueses."
            ],
            "resolucao": "Para Rousseau, a desigualdade moral e política surgiu quando o primeiro ser humano cercou um terreno e disse 'isto é meu', dando início às disputas sociais."
        },
        # Q7 -> B
        {
            "hab": "EM13CHS502",
            "enunciado": "Na obra 'Do Contrato Social' (1762), Rousseau sustentou que a legitimidade do poder político reside:",
            "correta": "na soberania inalienável do povo guiada pela Vontade Geral em busca do bem comum.",
            "distratores": [
                "no direito divino concedido pelo papa ao monarca durante a unção cerimonial.",
                "na riqueza financeira acumulada pelas companhias mercantis marítimas nos portos.",
                "na capacidade militar de generais mercenários para subjugar rebeliões nas aldeias.",
                "no privilégio de linhagem que apenas famílias de barões e condes possuem por natureza."
            ],
            "resolucao": "Rousseau afirmava que o povo soberano é a única fonte justa do poder político, devendo as leis expressar a vontade coletiva voltada para o interesse público."
        },
        # Q8 -> C
        {
            "hab": "EM13CHS603",
            "enunciado": "A 'Enciclopédia, ou Dicionário Racional das Ciências, Artes e Ofícios' foi idealizada e coordenada por:",
            "correta": "Denis Diderot e Jean le Rond d'Alembert.",
            "distratores": [
                "Nicolau Maquiavel e Thomas Hobbes.",
                "Martinho Lutero e Inácio de Loyola.",
                "René Descartes e Isaac Newton.",
                "Sebastião de Carvalho e Melo e Frederico II."
            ],
            "resolucao": "A Enciclopédia foi dirigida por Diderot e d'Alembert entre 1751 e 1772, reunindo o saber científico e filosófico das Luzes em uma colossal obra editorial."
        },
        # Q9 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "O Despotismo Esclarecido adotado por soberanos de vários reinos europeus no século XVIII pode ser sintetizado pelo lema:",
            "correta": "'Tudo para o povo, mas nada pelo povo'.",
            "distratores": [
                "'O Estado sou eu e as leis sou eu que faço'.",
                "'Cada príncipe com sua religião e cada vassalo sem voz'.",
                "'Liberdade, Igualdade e Fraternidade universal'.",
                "'A força das armas é o único direito supremo da terra'."
            ],
            "resolucao": "A máxima expressa a política dos déspotas esclarecidos: implementar reformas modernizadoras de cima para baixo sem abrir mão do controle absolutista."
        },
        # Q10 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "Entre as ações reformistas implementadas por Frederico II da Prússia sob inspiração iluminista, destaca-se:",
            "correta": "a abolição da tortura jurídica e o incentivo à instrução primária obrigatória em seus domínios.",
            "distratores": [
                "a destruição imediata de todas as forjas militares e quartéis de Berlim.",
                "a entrega do poder legislativo para sovietes de camponeses sem terras.",
                "a conversão forçada de todos os seus vassalos ao catolicismo romano mais estrito.",
                "a proibição da leitura de livros científicos impressos em idioma alemão."
            ],
            "resolucao": "Frederico II modernizou a administração da Prússia, aboliu métodos de tortura e estimulou a educação, mantendo contudo o apoio da aristocracia dos junkers."
        },
        # Q11 -> A
        {
            "hab": "EM13CHS502",
            "enunciado": "A política religiosa da imperatriz Catarina II da Rússia durante o Século das Luzes foi marcada por:",
            "correta": "proteger intelectuais como Diderot e financiar academias, mas mantendo a servidão camponesa no campo.",
            "distratores": [
                "libertar imediatamente todos os camponeses e doar terras coletivas para a plebe russa.",
                "declarar a religião islâmica como a única fé oficial de todo o império de São Petersburgo.",
                "fechar as rotas comerciais marítimas com a Europa ocidental e banir o idioma francês.",
                "submeter o exército czarista às decisões de um parlamento operário popular eleito."
            ],
            "resolucao": "Catarina II correspondeu-se com filósofos e modernizou as cidades, mas sufocou a revolta camponesa de Pugachev e manteve a servidão senhorial intacta."
        },
        # Q12 -> B
        {
            "hab": "EM13CHS603",
            "enunciado": "A atuação do Marquês de Pombal em Portugal (1750-1777) revelou o caráter contraditório do despotismo esclarecido ao:",
            "correta": "expulsar a Companhia de Jesus e reformar o ensino, ao mesmo tempo em que reforçou o fiscalismo sobre o Brasil.",
            "distratores": [
                "proclamar a república parlamentar em Lisboa e abdicar de todas as possessões ultramarinas.",
                "entregar a cobrança de tributos coloniais aos caciques indígenas do vale amazônico.",
                "proibir a circulação de açúcar e ouro nos portos de Salvador e do Rio de Janeiro.",
                "restabelecer a Inquisição medieval como órgão soberano acima do próprio monarca d. José I."
            ],
            "resolucao": "Pombal usou as ideias ilustradas para secularizar a educação e modernizar o Estado português, aumentando o controle fiscal e o monopólio mercantil sobre as colônias."
        },
        # Q13 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "Em relação à ciência moderna, os pensadores iluministas basearam sua visão de mundo nas descobertas de Isaac Newton, porque a Física newtoniana demonstrou que:",
            "correta": "o universo é regido por leis mecânicas universais e compreensíveis pela razão humana.",
            "distratores": [
                "os corpos celestes movimentam-se impulsionados por vontades de anjos e santos guardiões.",
                "a gravidade da Terra decorre de milagres imprevisíveis revelados apenas a reis católicos.",
                "a observação empírica é inútil para entender o funcionamento dos fenômenos físicos.",
                "a ciência deve submeter todas as suas conclusões aos dogmas fixados nos conclaves clericais."
            ],
            "resolucao": "Newton provou que o cosmos funciona sob leis naturais e matemáticas regulares, inspirando os iluministas a procurarem leis racionais para a sociedade."
        },
        # Q14 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "A maior parte dos filósofos iluministas professava o deísmo, postura que consistia em:",
            "correta": "acreditar na existência de Deus como criador inteligente do universo, sem aceitar dogmas clericais ou milagres.",
            "distratores": [
                "defender o ateísmo absoluto e a queima imediata de qualquer texto que mencione fé.",
                "adorar deuses politeístas recuperados dos mitos da Babilônia e do Egito antigo.",
                "pregar que o papa de Roma é a única encarnação divina viva e infalível na Terra.",
                "proibir qualquer reunião comunitária em que se faça reflexão espiritual ou oração íntima."
            ],
            "resolucao": "O deísmo concebia Deus como um Supremo Relojoeiro que arquitetou a máquina do cosmos, rejeitando superstições míticas e revelações dogmáticas das igrejas."
        },
        # Q15 -> E
        {
            "hab": "EM13CHS502",
            "enunciado": "Na França pré-revolucionária, a sociedade do Antigo Regime combatida pelos iluministas organizava-se em três ordens sociais, conhecidas como:",
            "correta": "Primeiro Estado (Clero), Segundo Estado (Nobreza) e Terceiro Estado (Burguesia, Camponeses e Povo).",
            "distratores": [
                "Patrícios, Plebeus e Clientes sob patronato.",
                "Bárbaros, Cidadãos e Escravos da gleba.",
                "Senhores de Engenho, Feitores e Escravizados.",
                "Cônsules, Senadores e Tribunos militares da plebe."
            ],
            "resolucao": "O Terceiro Estado arcava com todos os impostos que sustentavam os privilégios jurídicos e a isenção tributária do Clero (Primeiro Estado) e da Nobreza (Segundo Estado)."
        },
        # Q16 -> A
        {
            "hab": "EM13CHS603",
            "enunciado": "O direito de insurreição cívica teorizado por John Locke prescreve que os governados têm a direito legítimo de se rebelarem quando:",
            "correta": "o governante rompe o pacto social e usurpa a vida, as liberdades ou a propriedade dos cidadãos.",
            "distratores": [
                "o clero local exige que as celebrações de culto dominical sejam realizadas em língua alemã.",
                "os preços de tecidos importados caem nas lojas de artigos manufaturados da capital.",
                "o soberano decide aumentar a quantidade de colégios públicos gratuitos nas aldeias.",
                "os vizinhos discordam da escolha do candidato mais votado para o conselho paroquial."
            ],
            "resolucao": "Para Locke, o poder político é uma delegação de confiança; se o governo se torna tirânico e ataca os direitos naturais, o povo tem o direito justo de destituí-lo."
        },
        # Q17 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "A frase de combate 'Esmagai a infame!' (*Écrasez l'infâme!*), frequentemente utilizada por Voltaire em suas cartas, dirigia-se contra:",
            "correta": "a hipocrisia, a superstição e o obscurantismo intolerante da Igreja institucionalizada.",
            "distratores": [
                "a imprensa de tipos móveis instalada nos bairros centrais de Paris.",
                "a literatura científica e matemática publicada pelas academias de Londres.",
                "as oficinas de alfaiates e ferreiros que trabalhavam nas feiras urbanas.",
                "a constituição parlamentar votada pelos representantes da Inglaterra."
            ],
            "resolucao": "A 'infame' atacada por Voltaire era a intolerância religiosa, o preconceito fanático e a perseguição inquisitorial mantida por autoridades clericais."
        },
        # Q18 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "Em relação à economia, os filósofos fisiocratas do século XVIII (como François Quesnay) defendiam que:",
            "correta": "a terra e a atividade agrícola eram a verdadeira fonte de riqueza, sob o lema 'Laissez faire, laissez passer'.",
            "distratores": [
                "o acúmulo exclusivo de moedas de prata no tesouro real era o único indicador de prosperidade.",
                "o comércio de escravizados africanos deveria ser o motor exclusivo de toda a indústria urbana.",
                "o governo deveria fixar rigidamente o preço diário de cada pão comercializado nas padarias.",
                "a cobrança de tarifas alfandegárias proibitivas era a melhor forma de gerar abundância de alimentos."
            ],
            "resolucao": "Os fisiocratas combatiam o mercantilismo monopolista, defendendo que a natureza/terra gera riqueza líquida e que a economia funciona melhor com livre circulação de bens."
        },
        # Q19 -> D
        {
            "hab": "EM13CHS502",
            "enunciado": "Na obra 'A Riqueza das Nações' (1776), Adam Smith consolidou o liberalismo econômico formulando a teoria da 'mão invisível', cujo sentido é:",
            "correta": "a busca individual do próprio interesse no livre mercado conduz espontaneamente ao progresso e ao bem-estar geral.",
            "distratores": [
                "uma entidade sobrenatural oculta controla os preços de grãos nos armazéns estatais.",
                "o rei tem o direito misterioso de confiscar a metade de todas as colheitas dos camponeses.",
                "as corporações de ofício medievais devem tabelar os salários de todos os operários do reino.",
                "o comércio exterior deve ser totalmente extinto para evitar a fuga de capitais preciosos."
            ],
            "resolucao": "Smith propôs que o mercado competitivo se autorregula sem intervenção coercitiva do Estado, orientando os capitais para as atividades mais eficientes da sociedade."
        },
        # Q20 -> E
        {
            "hab": "EM13CHS603",
            "enunciado": "A divisa 'Sapere Aude!' ('Ousa saber!'), popularizada pelo filósofo Immanuel Kant em seu ensaio sobre o Iluminismo, expressa:",
            "correta": "a coragem do ser humano em pensar por si mesmo, superando a menoridade intelectual tutelada por autoridades externas.",
            "distratores": [
                "a ordem expressa dos generais prussianos para que a tropa marche sem fazer perguntas.",
                "o dever do cidadão de decorar todas as bulas papais sem questionar seu significado dogmático.",
                "o conselho dos nobres para que as classes populares abandonem o aprendizado da escrita.",
                "o aviso de médicos da corte contra a realização de experimentos com novos remédios químicos."
            ],
            "resolucao": "Kant definiu o Iluminismo como a maioridade da razão: a coragem de usar o próprio entendimento sem a tutela de líderes religiosos ou governantes autoritários."
        }
    ]
    
    # 20 Intermediárias (21 a 40)
    raw_inter = [
        # Q21 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "Analise o impacto da Enciclopédia de Diderot e d'Alembert na valorização dos ofícios mecânicos manuais:\\n\\nI. Ao retratar operários e ferramentas com grande detalhamento visual, a Enciclopédia rompeu com o tradicional desprezo aristocrático pelas atividades manuais.\\nII. A obra colocou o saber prático e técnico dos artesãos no mesmo nível de dignidade das especulações teóricas abstratas.\\nIII. Os verbetes técnicos tinham como meta proibir o uso de maquinários industriais para preservar o feudalismo agrário.\\n\\nEstá correto o que se afirma em:",
            "correta": "I e II, apenas.",
            "distratores": [
                "III, apenas.",
                "I e III, apenas.",
                "II e III, apenas.",
                "I, II e III."
            ],
            "resolucao": "As proposições I e II estão corretas. A proposição III é incorreta, pois a Enciclopédia celebrava a técnica e as máquinas, impulsionando a Revolução Industrial."
        },
        # Q22 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "O conceito de 'freios e contrapesos' (*checks and balances*), decorrente da teoria da separação dos poderes de Montesquieu, baseia-se no princípio empírico de que:",
            "correta": "os poderes constituídos devem vigiar-se e limitar-se mutuamente, pois todo ser humano com poder tende a abusar dele.",
            "distratores": [
                "um único governante com plenos poderes é a forma mais eficaz e rápida de aplicar a justiça social.",
                "o Poder Judiciário deve ser subordinado de forma permanente às ordens emanadas pelo Poder Executivo.",
                "o Parlamento deve ser extinto durante crises financeiras para não onerar o orçamento público.",
                "as cortes de justiça devem julgar os processos exclusivamente de acordo com a vontade dos bispos."
            ],
            "resolucao": "Montesquieu postulava que para não haver abuso é necessário que, pela disposição das coisas, o poder limite o poder, assegurando o equilíbrio democrático."
        },
        # Q23 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "A defesa apaixonada da memória do comerciante protestante Jean Calas por Voltaire em seu 'Tratado sobre a Tolerância' (1763) resultou em:",
            "correta": "uma denúncia corajosa dos erros da justiça católica francesa, motivada pelo fanatismo sectário contra minorias religiosas.",
            "distratores": [
                "um pedido formal de excomunhão para todos os pensadores que lessem obras de filósofos ingleses.",
                "a condenação do comércio marítimo e o confisco de todos os bens da família Calas pela coroa de Versalhes.",
                "uma defesa da censura estatal para impedir que huguenotes tivessem acesso a tribunais comuns.",
                "a comprovação da eficácia dos métodos de tortura inquisitoriais para obter a verdade jurídica."
            ],
            "resolucao": "O caso Calas mobilizou Voltaire para demonstrar como o fanatismo e o preconceito religioso destruíram um homem inocente, transformando a causa em símbolo de justiça cívica."
        },
        # Q24 -> D
        {
            "hab": "EM13CHS603",
            "enunciado": "A teoria política do pacto social em Rousseau diverge substancialmente da formulação liberal de John Locke porque, para o filósofo de Genebra:",
            "correta": "a soberania popular é absoluta e inalienável, e o pacto exige a submissão total dos interesses particulares ao bem comum da Vontade Geral.",
            "distratores": [
                "o Estado deve existir unicamente para garantir os lucros financeiros das grandes famílias mercantis.",
                "os governantes reais devem exercer poder hereditário vitalício sem nenhuma consulta ao corpo de cidadãos.",
                "a desigualdade material e a propriedade sem limites são bênçãos divinas indispensáveis à civilização.",
                "o ser humano em estado de natureza era um animal sanguinário que precisava de um soberano absolutista."
            ],
            "resolucao": "Rousseau defendia a democracia direta e a primazia da Vontade Geral sobre o individualismo possessivo, enquanto Locke formulou um liberalismo centrado na preservação de bens privados."
        },
        # Q25 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "Ao analisar a reforma universitária de Coimbra em 1772, promovida pelo Marquês de Pombal, constata-se a influência do Iluminismo na:",
            "correta": "introdução do método experimental, do ensino das ciências da natureza e da física moderna em substituição à escolástica aristotélica.",
            "distratores": [
                "proibição do uso da língua portuguesa nos cursos de graduação em favor do latim eclesiástico.",
                "reintegração solene da Companhia de Jesus no comando de todas as cátedras de teologia e direito.",
                "eliminação das faculdades de medicina para priorizar os rituais de cura por exorcismos e rezas.",
                "restrição da matrícula universitária aos estudantes que comprovassem votos perpétuos de castidade."
            ],
            "resolucao": "Pombal modernizou a Universidade de Coimbra criando a Faculdade de Filosofia Natural e Matemática, introduzindo laboratórios científicos e laicizando o currículo."
        },
        # Q26 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "O mito do 'bom selvagem', frequentemente associado à obra antropológica e filosófica de Rousseau, consiste em:",
            "correta": "um recurso teórico para demonstrar que o ser humano é naturalmente compassivo, tornando-se corrompido pelas instituições e pelas desigualdades da sociedade civil.",
            "distratores": [
                "uma proposta prática para que as populações europeias abandonem as cidades e vão morar nuas nas florestas.",
                "uma tese racista que afirmava a inferioridade moral dos povos originários americanos perante a nobreza francesa.",
                "uma defesa do retorno ao sistema escravista da Antiguidade clássica greco-romana.",
                "um elogio ao comportamento violento dos guerreiros medievais durante as Cruzadas no Oriente Médio."
            ],
            "resolucao": "O mito do 'bom selvagem' é uma construção conceitual de Rousseau para contrastar a harmonia originária humana com as injustiças e egoísmos gerados pela sociedade desigual."
        },
        # Q27 -> B
        {
            "hab": "EM13CHS502",
            "enunciado": "O imperador José II da Áustria destacou-se entre os soberanos do despotismo esclarecido pelo pioneirismo de suas decisões, tais como:",
            "correta": "a abolição formal da servidão camponesa e a concessão de liberdade de culto e igualdade civil a protestantes e judeus.",
            "distratores": [
                "a expulsão de todos os médicos e cientistas que não utilizassem vestimentas clericais.",
                "a restauração do pagamento obrigatório do dízimo senhorial em moedas de ouro maciço.",
                "o fechamento de todas as tipografias que imprimissem obras em língua alemã ou francesa.",
                "a subordinação irrestrita da diplomacia austríaca às ordens militares do czar da Rússia."
            ],
            "resolucao": "José II foi o mais radical dos déspotas esclarecidos: aboliu a servidão, decretou a tolerância religiosa (Édito de Tolerância) e secularizou ordens contemplativas."
        },
        # Q28 -> C
        {
            "hab": "EM13CHS603",
            "enunciado": "A circulação clandestina da 'Enciclopédia' nos países católicos no século XVIII, a despeito de sua inclusão no 'Index' do Vaticano e da censura real em Paris, demonstrou:",
            "correta": "a incapacidade dos aparatos censórios do Antigo Regime de conter a curiosidade intelectual e a expansão de uma esfera pública leitora.",
            "distratores": [
                "o total desinteresse das elites burguesas e nobres pela leitura de tratados científicos modernos.",
                "a submissão voluntária de editores e livreiros às determinações dogmáticas das cortes episcopais.",
                "o sucesso pleno da Igreja Católica em queimar todos os exemplares impressos nas oficinas da Suíça.",
                "a vitória definitiva das teorias medievais da física aristotélica sobre o mecanicismo de Newton."
            ],
            "resolucao": "A difusão da Enciclopédia via contrabando e assinaturas subterrâneas comprovou o nascimento de uma opinião pública esclarecida ávida por novidades científicas e críticas sociais."
        },
        # Q29 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "A respeito da relação entre o Iluminismo e os movimentos de independência nas Américas, é correto assinalar que:",
            "correta": "os ideais de direitos naturais, soberania popular e separação dos poderes serviram de base teórica para a emancipação das colônias.",
            "distratores": [
                "os colonos americanos recusaram todas as ideias iluministas para manter a submissão aos monarcas ibéricos.",
                "as teorias das Luzes defendiam que os povos coloniais deveriam permanecer sob escravidão e monopólio comercial eterno.",
                "os filósofos franceses financiaram armadas militares para recolonizar os portos do Atlântico sul.",
                "a Inconfidência Mineira baniu das casas de seus participantes qualquer livro que mencionasse Voltaire ou Rousseau."
            ],
            "resolucao": "O pensamento iluminista forneceu as ferramentas conceituais que inspiraram a independência dos Estados Unidos e as conjurações anticoloniais no Brasil e na América hispânica."
        },
        # Q30 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "A expulsão da Companhia de Jesus de Portugal e de todas as suas colônias em 1759, sob o governo pombalino, teve como meta estratégica:",
            "correta": "eliminar a influência jesuítica sobre a formação intelectual da juventude e submeter o sistema de ensino à autoridade direta da Coroa.",
            "distratores": [
                "adotar o protestantismo calvinista como religião exclusiva e obrigatória em todo o território luso.",
                "entregar o controle dos aldeamentos indígenas do Brasil à marinha real britânica.",
                "acabar com a cobrança de impostos sobre a mineração de ouro na capitania de Minas Gerais.",
                "transferir o trono monárquico português da cidade de Lisboa para a cidade de Salvador."
            ],
            "resolucao": "Pombal via nos jesuítas um Estado dentro do Estado que rivalizava com o absolutismo monárquico régio; a expulsão transferiu a educação para o controle estatal laico."
        },
        # Q31 -> A
        {
            "hab": "EM13CHS502",
            "enunciado": "Em 'Dois Tratados sobre o Governo Civil', John Locke contesta diretamente as teses absolutistas de Robert Filmer (autor de 'Patriarcha'), demonstrando que:",
            "correta": "o poder dos reis não tem origem na paternidade de Adão nem é uma dádiva divina hereditária, mas decorre do consentimento livre dos governados.",
            "distratores": [
                "os patriarcas bíblicos continuam governando espiritualmente as cidades portuárias britânicas.",
                "a monarquia absolutista por direito divino é a única forma de sociedade que assegura a salvação da alma.",
                "os cidadãos devem obedecer cegamente aos tiranos, pois qualquer revolta é castigada com pragas terrenas.",
                "a propriedade privada deve ser abolida por contrariar os princípios da lei patriarcal ancestral."
            ],
            "resolucao": "Locke demoliu a teoria do direito divino dos reis, afirmando que a legitimidade governamental provém do contrato social voluntário entre indivíduos livres e iguais."
        },
        # Q32 -> B
        {
            "hab": "EM13CHS603",
            "enunciado": "A reação dos monarcas absolutistas ilustrados diante de rebeliões populares camponesas, como o massacre da revolta de Pugachev por Catarina II na Rússia, comprovou que:",
            "correta": "a adesão dos déspotas às ideias iluministas era seletiva e limitada, não hesitando em usar a violência para manter privilégios senhoriais.",
            "distratores": [
                "os filósofos iluministas de Paris lideravam pessoalmente as revoltas rurais com armamentos pesados.",
                "os reis absolutistas haviam perdido o comando de seus exércitos profissionais para os monges budistas.",
                "a servidão camponesa havia desaparecido espontaneamente em todo o território do leste europeu.",
                "as cortes monárquicas renunciaram às reformas administrativas em benefício de feudos medievais."
            ],
            "resolucao": "Catarina II usou o Iluminismo como verniz de modernização para sua imagem no exterior, mas reprimiu com extrema crueldade os camponeses revoltosos de Pugachev."
        },
        # Q33 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "O filósofo e cientista René Descartes é considerado um dos pioneiros fundamentais do espírito racionalista do Século das Luzes por ter estabelecido:",
            "correta": "a dúvida metódica e a razão analítica como caminho seguro para a conquista da verdade, resumido na máxima 'Penso, logo existo'.",
            "distratores": [
                "a fé cega na astrologia dos faraós egípcios como fundamento da física dos corpos terrestres.",
                "a obrigação de todo cientista queimar seus manuscritos perante os tribunais episcopais diocesanos.",
                "o dever do povo de consultar os oráculos de Delfos antes de iniciar viagens marítimas longas.",
                "a impossibilidade do conhecimento científico sobre a gravitação dos planetas no sistema solar."
            ],
            "resolucao": "O racionalismo cartesiano forneceu o alicerce metodológico para o Iluminismo, afirmando a soberania da razão e a rejeição ao dogmatismo sem comprovação lógica."
        },
        # Q34 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "A crítica iluminista ao mercantilismo centrava-se no fato de que o sistema de exclusivos comerciais e regulamentações estatais:",
            "correta": "asfixiava a livre iniciativa burguesa, gerava monopólios artificiais e encarecia produtos essenciais ao bem-estar coletivo.",
            "distratores": [
                "incentivava excessivamente a concorrência aberta entre mercadores de tecidos e sapatos.",
                "impedia que os monarcas cobrassem qualquer taxa alfandegária sobre os navios de guerra.",
                "obrigava todos os marinheiros europeus a aprenderem idiomas asiáticos antes das viagens.",
                "proibia o transporte de mercadorias em caravelas e forçava o retorno ao pastoreio tribal."
            ],
            "resolucao": "Os iluministas viam no intervencionismo mercantilista uma barreira à liberdade de produção e circulação, advogando a livre concorrência e o fim dos monopólios régios."
        },
        # Q35 -> E
        {
            "hab": "EM13CHS502",
            "enunciado": "No campo do Direito Penal, a obra 'Dos Delitos e das Penas' (1764), do jurista iluminista italiano Cesare Beccaria, defendeu:",
            "correta": "a proporcionalidade das penas, a abolição da tortura como meio de prova e a rejeição categórica à pena de morte.",
            "distratores": [
                "o aumento das penas físicas e a queima de réus em fogueiras públicas nas praças centrais.",
                "a execução imediata de qualquer pessoa acusada de contravenções comerciais nas feiras livres.",
                "a entrega dos processos criminais às decisões arbitrárias e secretas de espiões monárquicos.",
                "a condenação hereditária que punia os filhos e netos pelos crimes cometidos pelos antepassados."
            ],
            "resolucao": "Beccaria revolucionou o pensamento jurídico penal ao propor que as penas devem ser proporcionais e educativas, repudiando a tortura e a barbárie punitiva."
        },
        # Q36 -> A
        {
            "hab": "EM13CHS603",
            "enunciado": "A respeito do papel desempenhado pelas mulheres nos salões intelectuais do Século das Luzes em Paris (como os salões de Madame Geoffrin e Madame Necker), a historiografia constata que:",
            "correta": "elas atuaram como ativas mediadoras culturais, organizando debates entre filósofos, financiando publicações e moldando a opinião pública.",
            "distratores": [
                "foram proibidas por lei real de participar de qualquer conversa que envolvesse literatura ou política.",
                "assumiram o comando militar das legiões do exército francês na guerra contra as províncias alemãs.",
                "limitaram-se a costurar uniformes para os padres dominicanos que atuavam na censura de livros.",
                "recusaram-se a permitir a entrada de autores que escrevessem sobre ciência ou física moderna."
            ],
            "resolucao": "Os salões iluministas mantidos por mulheres foram palcos centrais da vida cultural do século XVIII, onde se debatiam as novidades da Enciclopédia e as teorias das Luzes."
        },
        # Q37 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "A 'Declaração de Independência dos Estados Unidos' (1776), redigida por Thomas Jefferson, traduziu diretamente as ideias de John Locke ao proclamar como verdades evidentes:",
            "correta": "que todos os homens são criados iguais e dotados por seu Criador de certos direitos inalienáveis, como vida, liberdade e a busca da felicidade.",
            "distratores": [
                "que os reis britânicos possuem jurisdição divina perpétua sobre todas as colônias do Novo Mundo.",
                "que os colonos devem pagar tributos alfandegários sem direito a qualquer representação em assembleias.",
                "que a escravização compulsória dos nobres falidos é necessária para o equilíbrio da produção agrícola.",
                "que o Parlamento inglês pode vetar qualquer atividade de comércio entre portos americanos e franceses."
            ],
            "resolucao": "A Declaração de 1776 é uma das mais fiéis aplicações constitucionais do pensamento de Locke sobre igualdade natural e direitos inalienáveis."
        },
        # Q38 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "O confronto de ideias entre Voltaire e Rousseau em relação ao progresso das ciências e das artes revelou que:",
            "correta": "enquanto Voltaire exaltava o refinamento da civilização urbana, Rousseau advertia que o luxo e a sociedade artificial corrompiam a moralidade natural humana.",
            "distratores": [
                "ambos concordavam que as universidades deveriam ser fechadas e substituídas por abadias de monges.",
                "Voltaire defendia a vida selvagem isolada, enquanto Rousseau exigia a criação de mais manufaturas em Paris.",
                "os dois filósofos recusavam a existência de qualquer lei civil escrita nos países civilizados.",
                "eles se uniram para propor a reintrodução dos privilégios tributários para a alta nobreza cortesã."
            ],
            "resolucao": "O debate entre ambos foi célebre: Voltaire celebrava o conforto e o brilho da civilização moderna, ao passo que Rousseau apontava a hipocrisia e as desigualdades criadas por essa mesma ordem."
        },
        # Q39 -> D
        {
            "hab": "EM13CHS502",
            "enunciado": "A criação de companhias monopolistas de comércio pombalinas (como a Companhia Geral do Grão-Pará e Maranhão) no Brasil colonial comprovou que o despotismo esclarecido luso:",
            "correta": "combinava discurso de modernização técnica com a intensificação da exploração colonial mercantilista para fortalecer as finanças da metrópole.",
            "distratores": [
                "adotou o livre comércio imediato com navios da Holanda, dos Estados Unidos e da Suécia nos portos.",
                "concedeu aos colonos brasileiros o direito de não pagarem impostos sobre o transporte de produtos.",
                "aboliu totalmente o trabalho escravo em todas as lavouras açucareiras e lavras diamantinas.",
                "permitiu a criação de manufaturas industriais de ferro e tecidos em todas as cidades mineiras."
            ],
            "resolucao": "Pombal usou ferramentas do absolutismo para dinamizar a economia lusa, criando companhias que detinham o monopólio e drenavam lucros da colônia para Lisboa."
        },
        # Q40 -> E
        {
            "hab": "EM13CHS603",
            "enunciado": "Ao analisar a secularização do saber promovida pelos enciclopedistas franceses, constata-se que o objetivo essencial da obra era:",
            "correta": "libertar as ciências e as reflexões filosóficas da tutela teológica, tornando o conhecimento acessível à inteligência de toda a sociedade.",
            "distratores": [
                "provar que apenas o papa de Roma tinha autoridade científica para aprovar invenções mecânicas.",
                "converter as oficinas de ferreiros em capelas de oração perpétua com cânticos em latim.",
                "esconder os segredos de fabricação de tecidos e fundição de cobre para impedir o avanço industrial.",
                "proibir que médicos realizassem autópsias ou estudassem a circulação do sangue no corpo humano."
            ],
            "resolucao": "A Enciclopédia quis inventariar e democratizar o saber humano, retirando-o do monopólio dos conventos e tribunais religiosos e colocando-o a serviço do progresso cívico."
        }
    ]
    
    # 20 Difíceis (41 a 60)
    raw_dificil = [
        # Q41 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "Considere o texto a seguir de John Locke em seu 'Segundo Tratado sobre o Governo Civil' (1689):\\n\\n'O objetivo principal e supremo que leva os homens a se unirem em comunidades e a se colocarem sob governo é a preservação de sua propriedade.'\\n\\nCom base na teoria contratualista lockeana, examine de que modo a categoria de 'propriedade' articula as liberdades civis e o limite ao poder soberano do Estado.",
            "correta": "Locke emprega o termo propriedade em sentido amplo, abrangendo a vida, as liberdades individuais e os bens materiais adquiridos pelo trabalho, erigindo sua proteção como a única razão legítima da existência do Estado.",
            "distratores": [
                "O autor restringe o conceito unicamente à posse de escravizados agrícolas, autorizando os soberanos a confiscarem casas e terras dos colonos a qualquer momento.",
                "O texto defende que a propriedade deve ser compartilhada coletivamente pelos membros de corporações urbanas sob fiscalização dos tribunais episcopais.",
                "A frase prescreve que o governante absolutista tem a propriedade de todos os corpos de seus súditos, os quais não possuem qualquer direito natural inviolável.",
                "Locke utilizou o termo para sustentar que a nobreza de sangue é a única classe social merecedora de proteção contra assaltos em tempos de paz."
            ],
            "resolucao_etapas": [
                "Compreender que, para Locke, 'propriedade' (*property*) é um conceito amplo que integra a integridade física (vida), a liberdade de ação e os frutos materiais do esforço pessoal.",
                "Observar que a propriedade é um direito natural pré-social gerado pelo trabalho, não uma concessão graciosa de monarcas ou parlamentos.",
                "Concluir que essa formulação impõe uma barreira inviolável ao Estado: se o poder público viola esses direitos fundamentais em vez de protegê-los, torna-se ilegítimo."
            ]
        },
        # Q42 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "No 'Tratado sobre a Tolerância' (1763), Voltaire afirma: 'O direito da intolerância é, portanto, absurdo e bárbaro: é o direito dos tigres, e bem mais horrível, porque os tigres só atacam para comer, e nós nos exterminamos por parágrafos'. Avalie a fundamentação filosófica que sustenta a crítica de Voltaire à intolerância religiosa no Século das Luzes.",
            "correta": "A intolerância religiosa decorre do fanatismo e da pretensão arrogante de possuir a verdade absoluta sobre dogmas insondáveis, devendo a razão iluminista promover a concórdia civil e a convivência pacífica das crenças.",
            "distratores": [
                "A tolerância proposta por Voltaire exigia a destruição armada de todos os templos religiosos e o banimento dos fiéis para territórios desérticos.",
                "O pensador considerava que apenas os animais ferozes possuem capacidade de viver em sociedade sob leis justas aprovadas por juízes imparciais.",
                "O texto defende que as perseguições sectárias eram justificadas no passado desde que direcionadas contra mercadores de livros clandestinos.",
                "Voltaire postulava que a fé católica deveria unificar-se com os dogmas muçulmanos para formar uma única religião militar obrigatória em toda a Europa."
            ],
            "resolucao_etapas": [
                "Contextualizar a luta militante de Voltaire contra a perseguição estatal e clerical movida pelo preconceito sectário e pela rigidez dogmática.",
                "Analisar o argumento da falibilidade humana: como nenhuma mente terrena detém o monopólio da verdade divina, impor dogmas pela violência é um ato desumano.",
                "Reconhecer a tolerância e a liberdade de pensamento como pedras angulares da civilidade e do Estado de direito moderno."
            ]
        },
        # Q43 -> C
        {
            "hab": "EM13CHS502",
            "enunciado": "Ao formular a teoria da tripartição funcional dos poderes em 'O Espírito das Leis' (1748), Montesquieu adverte:\\n\\n'Quando, na mesma pessoa ou no mesmo corpo de magistratura, o Poder Legislativo está reunido ao Poder Executivo, não há liberdade [...]. Tampouco há liberdade se o poder de julgar não está separado do Legislativo e do Executivo.'\\n\\nExamine a consequência institucional dessa separação para o constitucionalismo democrático moderno.",
            "correta": "A divisão impede a concentração tirânica de poder em um único órgão ou líder, criando um sistema de freios e contrapesos no qual os poderes limitam-se reciprocamente e garantem a segurança jurídica dos cidadãos.",
            "distratores": [
                "O modelo determina a extinção definitiva dos parlamentos civis e entrega a gestão dos ministérios a generais das forças armadas monárquicas.",
                "A tripartição enfraquece a soberania nacional ao impedir que juízes emitam sentenças sem a prévia autorização unânime de chefes religiosos.",
                "A teoria busca subordinar os três poderes da nação à autoridade espiritual perpétua dos bispos e da corte papal instalada em Roma.",
                "Montesquieu propunha a rotação diária de cargos entre os cidadãos das aldeias para evitar que os governantes conhecessem as leis escritas."
            ],
            "resolucao_etapas": [
                "Identificar o postulado realista de Montesquieu: o poder corrompe e tende ao excesso se não houver diques institucionais reguladores.",
                "Compreender a necessidade da independência funcional e da paridade de força entre Executivo, Legislativo e Judiciário.",
                "Concluir que o mecanismo dos *checks and balances* (o poder detendo o poder) consagrou-se como a arquitetura estrutural de todas as democracias contemporâneas."
            ]
        },
        # Q44 -> D
        {
            "hab": "EM13CHS603",
            "enunciado": "No livro primeiro de 'Do Contrato Social' (1762), Jean-Jacques Rousseau formula o problema central de sua filosofia política: 'Encontrar uma forma de associação que defenda e proteja de toda a força comum a pessoa e os bens de cada associado, e pela qual cada um, unindo-se a todos, não obedeça todavia senão a si mesmo e permaneça tão livre como antes'. Para solucionar esse impasse, a teoria rousseauísta propõe:",
            "correta": "a alienação total de cada indivíduo com todos os seus direitos à comunidade soberana, na qual todos se tornam iguais ao se submeterem voluntariamente à Vontade Geral.",
            "distratores": [
                "a entrega perpétua de todas as decisões cívicas para um monarca absoluto esclarecido que governe em nome do direito divino dos reis.",
                "a privatização de todas as instituições públicas em proveito de mercadores de ações instalados nos centros financeiros urbanos.",
                "a destruição imediata de todas as cidades e a restauração de clãs nômades isolados sem qualquer vínculo de solidariedade civil.",
                "o pagamento compulsório de indenizações financeiras às famílias nobres por eventuais perdas de escravizados na lavoura."
            ],
            "resolucao_etapas": [
                "Compreender o paradoxo rousseauísta: como obedecer às leis de uma sociedade sem perder a liberdade individual que o homem possuía na natureza.",
                "Examinar a solução do pacto: cada cidadão doa sua pessoa e seu poder à direção suprema da Vontade Geral, recebendo de volta a cidadania protegida.",
                "Concluir que, ao obedecer à lei que ele próprio ajudou a formular como membro do corpo soberano, o cidadão permanece plenamente livre."
            ]
        },
        # Q45 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "Ao analisar o monumental projeto da 'Enciclopédia' (1751-1772), o historiador Ernst Cassirer destaca que os enciclopedistas não pretenderam apenas compilar o saber empírico acumulado, mas sim operar uma 'revolução na maneira comum de pensar'. Esse impacto revolucionário fundamentava-se em:",
            "correta": "tratar as artes mecânicas manuais e a investigação científica com a mesma dignidade filosófica, desmitificando dogmas religiosos e submetendo a realidade à crítica da razão secular.",
            "distratores": [
                "exigir que todos os autores jurassem obediência pública aos tratados de teologia da Idade Média escolástica.",
                "bloquear o acesso de artesãos e sapateiros aos textos técnicos para evitar vazamento de segredos para cidades vizinhas.",
                "reafirmar a infalibilidade do rei de Versalhes como o único detentor do saber sobre a física mecânica e a astronomia.",
                "promover o encerramento das tipografias parisienses para incentivar a cópia de pergaminhos antigos nos mosteiros."
            ],
            "resolucao_etapas": [
                "Analisar o projeto enciclopedista: inventariar todas as ciências, artes e ofícios sem subserviência a dogmas teológicos herdados.",
                "Observar a inédita dignidade atribuída ao trabalho manual e às técnicas produtivas (gravuras de teares, fundições e minas), preparando o advento industrial.",
                "Reconhecer a força da Enciclopédia como veículo subversivo que desafiou a censura do Antigo Regime e educou as elites e a burguesia leitora."
            ]
        },
        # Q46 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "A respeito do Despotismo Esclarecido e suas contradições fundamentais, avalie a seguinte passagem historiográfica: 'Os reis filósofos serviram-se das Luzes para aprimorar os mecanismos fiscais, burocráticos e militares de seus reinos, modernizando o Estado sem alterar a estrutura básica de dominação estamental e a submissão dos camponeses'. Essa contradição expressou-se claramente no fato de que:",
            "correta": "as reformas racionalizadoras aumentaram a arrecadação e a centralização do poder monárquico absolutista, mantendo a opressão social no campo para não romper com as elites aristocráticas.",
            "distratores": [
                "os soberanos abdicaram de suas coroas voluntariamente em assembleias de trabalhadores agrícolas da Europa oriental.",
                "os déspotas esclarecidos declararam a extinção de seus exércitos nacionais para atender a pregações pacifistas do calvinismo suíço.",
                "as reformas iluministas conduziram de forma pacífica e imediata a uma república socialista em toda a bacia do rio Danúbio.",
                "os reis da Prússia e da Rússia proibiram o comércio internacional para impedir a circulação de capitais burgueses nos portos."
            ],
            "resolucao_etapas": [
                "Desmistificar o ideal romântico do monarca filósofo altruísta: as reformas das Luzes foram adotadas com cálculo pragmático de sobrevivência dinástica.",
                "Perceber que os déspotas esclarecidos modernizaram leis e finanças para enriquecer o Estado sem conceder direitos políticos efetivos às populações.",
                "Constatar a manutenção da ordem senhorial: alianças com nobres militares (junkers na Prússia, boiardos na Rússia) preservaram a submissão servil dos camponeses."
            ]
        },
        # Q47 -> B
        {
            "hab": "EM13CHS502",
            "enunciado": "Em 'Resposta à Pergunta: Que É o Iluminismo?' (1784), Immanuel Kant define o Iluminismo como 'a saída do homem de sua menoridade, da qual ele próprio é culpado. A menoridade é a incapacidade de fazer uso de seu entendimento sem a direção de outro'. De acordo com Kant, qual é o principal obstáculo que mantém os seres humanos na menoridade intelectual?",
            "correta": "A preguiça e a covardia, que tornam cômodo entregar a condução da própria vida à tutela de livros dogmáticos, de guias espirituais e de autoridades autoritárias.",
            "distratores": [
                "A falta natural de inteligência biológica das classes trabalhadoras, impossibilitadas de aprender noções de matemática.",
                "A inexistência de prensas de tipos móveis para imprimir folhetos nos territórios do Sacro Império Germânico.",
                "A proibição papal estrita de que cidadãos leigos aprendam a ler ou a fazer contas nos colégios públicos.",
                "A imposição de tributos exorbitantes sobre o comércio de trigo nas cidades que mantinham contato com a Inglaterra."
            ],
            "resolucao_etapas": [
                "Analisar o conceito kantiano de 'menoridade culpada': não se trata de deficiência intelectual, mas de carência de resolução e coragem moral.",
                "Compreender como tutores interessados exploram a comodidade humana para perpetuar o controle sobre as consciências dos indivíduos.",
                "Concluir que o lema iluminista *Sapere Aude!* é um imperativo ético de autonomia e responsabilidade perante o saber."
            ]
        },
        # Q48 -> C
        {
            "hab": "EM13CHS603",
            "enunciado": "A distinção estabelecida por Jean-Jacques Rousseau entre a 'Vontade Geral' (*volonté générale*) e a 'Vontade de Todos' (*volonté de tous*) em 'Do Contrato Social' é um dos pontos mais sofisticados de sua teoria democrática. Essa distinção reside no fato de que:",
            "correta": "a Vontade Geral visa exclusivamente ao interesse comum e ao bem público da sociedade, enquanto a Vontade de Todos é a mera soma matemática dos interesses particulares e egoístas de indivíduos.",
            "distratores": [
                "a Vontade Geral expressa a decisão pessoal do soberano absolutista, enquanto a Vontade de Todos representa os decretos eclesiásticos de bispos.",
                "a Vontade de Todos é orientada pelo altruísmo dos camponeses, ao passo que a Vontade Geral reflete a ganância de corporações industriais.",
                "ambos os conceitos são idênticos e expressam sempre o resultado de eleições populares de representantes parlamentares.",
                "a Vontade Geral aplica-se exclusivamente aos conflitos comerciais marítimos, enquanto a Vontade de Todos regula o pastoreio rural."
            ],
            "resolucao_etapas": [
                "Diferenciar a agregação aritmética de interesses privados da deliberação coletiva sobre o bem público comum.",
                "Perceber que a Vontade de Todos pode degenerar em facciosismo e lobby de grupos se não estiver subordinada à perspectiva comunitária da justiça.",
                "Concluir que a Vontade Geral é a bússola ética da soberania popular, na qual os cidadãos despojam-se de privilégios particulares para legislarem para a igualdade de todos."
            ]
        },
        # Q49 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "Ao examinar o papel das reformas pombalinas no Brasil colonial sob a ótica do Iluminismo pragmático, o historiador Kenneth Maxwell ressalta que Pombal foi uma figura 'paradoxal: um iluminista no método de governo e um mercantilista clássico nos objetivos coloniais'. Esse juízo historiográfico explica-se pelo fato de que:",
            "correta": "Pombal usou técnicas científicas de administração e laicização do ensino para tornar a exploração do ouro e das mercadorias coloniais mais eficiente para o erário de Lisboa.",
            "distratores": [
                "o primeiro-ministro abriu todos os portos coloniais brasileiros ao livre comércio com navios da Holanda e dos Estados Unidos.",
                "o governo português aboliu o dízimo e concedeu independência política imediata para a capitania de Minas Gerais.",
                "as companhias monopolistas criadas por Pombal dividiram suas ações e lucros com os escravizados africanos.",
                "a administração pombalina proibiu a cobrança de impostos sobre produtos manufaturados importados da França."
            ],
            "resolucao_etapas": [
                "Caracterizar o pragmatismo pombalino: adoção seletiva da racionalidade iluminista para modernizar a máquina administrativa do Império luso.",
                "Identificar o fortalecimento do exclusivo metropolitano: criação de companhias de comércio e aumento do rigor fiscal (como a derrama em Minas Gerais).",
                "Concluir que as Luzes serviram como instrumento de revitalização do pacto colonial mercantilista e de maximização das receitas tributárias da Coroa."
            ]
        },
        # Q50 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "Considere o seguinte trecho de Voltaire em sua obra 'Cândido, ou o Otimismo' (1759), no qual satiriza a filosofia leibniziana do 'melhor dos mundos possíveis' através do personagem Doutor Pangloss:\\n\\n'É demonstrado, dizia ele, que as coisas não podem ser de outra maneira: pois, tendo tudo sido feito para um fim, tudo é necessariamente para o melhor fim. Notai que os narizes foram feitos para apoiar os óculos, e nós temos óculos.'\\n\\nO alvo filosófico central dessa sátira de Voltaire era:",
            "correta": "o conformismo cego e o fatalismo metafísico que justificavam as desgraças humanas e a inércia social, contra os quais o filósofo opunha a ação transformadora da razão prática e o trabalho humano.",
            "distratores": [
                "a produção de lentes e instrumentos de ótica pelas manufaturas urbanas da capital francesa de Paris.",
                "o uso de livros didáticos nas escolas paroquiais dedicadas à catequese de crianças das aldeias camponesas.",
                "as pesquisas sobre a circulação do sangue e a anatomia dos pulmões realizadas pelos médicos ingleses.",
                "a utilização do idioma francês em substituição ao latim nas correspondências das chancelarias reais."
            ],
            "resolucao_etapas": [
                "Compreender o contexto de Cândido, escrito logo após o devastador Terremoto de Lisboa (1755), que abalou a tese do otimismo metafísico providencialista.",
                "Analisar o ridículo atribuído por Voltaire ao personagem Pangloss, que enxerga perfeição estática mesmo diante da tortura, da peste e da guerra.",
                "Concluir que a moral iluminista do final do livro ('é preciso cultivar o nosso jardim') valoriza a ação humana concreta e o combate ao sofrimento em vez da resignação fatalista."
            ]
        },
        # Q51 -> A
        {
            "hab": "EM13CHS502",
            "enunciado": "A respeito da relação entre o pensamento iluminista e a escravidão negra colonial no século XVIII, a historiografia salienta que, embora filósofos como Montesquieu, Rousseau e Diderot tenham condenado moralmente a escravidão humana como uma violação dos direitos naturais:",
            "correta": "muitas potências europeias mantiveram o tráfico transatlântico de escravizados plenamente ativo, subordinando princípios filosóficos aos lucros do sistema colonial e dos grandes proprietários.",
            "distratores": [
                "todos os reinos absolutistas aboliram de forma espontânea e imediata a escravidão em suas possessões antes de 1760.",
                "a Enciclopédia de Diderot continha verbetes que defendiam que a escravização era um dever bíblico inegociável.",
                "os comerciantes de escravizados fecharam voluntariamente suas frotas após a publicação de 'O Espírito das Leis'.",
                "o movimento das Luzes foi inteiramente financiado pelos donos de lavouras e traficantes de escravizados de Nantes."
            ],
            "resolucao_etapas": [
                "Reconhecer a crítica humanista das Luzes: a escravidão era apontada em verbetes da Enciclopédia como crime de lesa-humanidade e violação do direito natural.",
                "Contrastar o ideal filosófico com a base material do capitalismo comercial: os impérios coloniais dependiam crucialmente do trabalho compulsório para a produção de açúcar, algodão e minérios.",
                "Concluir que esse descompasso evidenciou os limites da moral burguesa ilustrada frente aos interesses econômicos imperiais dominantes."
            ]
        },
        # Q52 -> B
        {
            "hab": "EM13CHS603",
            "enunciado": "Em 'Dois Tratados sobre o Governo Civil', John Locke sustenta que, no estado de natureza, 'cada homem tem a propriedade de sua própria pessoa; sobre esta ninguém tem direito algum além dele mesmo'. Essa premissa do 'proprietário de si mesmo' funda a teoria liberal moderna porque:",
            "correta": "ao mesclar o esforço corporal do homem com os recursos da natureza pelo trabalho, o indivíduo retira as coisas do estado comum e adquire propriedade privada legítima sem precisar do aval de um soberano.",
            "distratores": [
                "autoriza os reis a dividirem as terras agrícolas de acordo com a quantidade de filhos de cada camponês.",
                "exige que todos os operários doem os salários de seus empregos para os fundos das paróquias rurais.",
                "impede que as pessoas escolham livremente a sua profissão ou abandonem feudos senhoriais.",
                "determina que os bens materiais devem pertencer com exclusividade ao clero de ascendência nobre."
            ],
            "resolucao_etapas": [
                "Analisar o núcleo da teoria do valor-trabalho em Locke: o homem é dono soberano de seu corpo e de sua capacidade produtiva.",
                "Compreender que o trabalho individual transforma a terra inculta em riqueza, gerando um título moral de apropriação legítima e inalienável.",
                "Concluir que a propriedade privada nasce antes do Estado civil, sendo este constituído justamente para proteger o patrimônio já gerado pelos indivíduos."
            ]
        },
        # Q53 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "A respeito do papel desempenhado pelas Academias Científicas (como a Royal Society de Londres e a Academia de Ciências de Paris) e pela imprensa periódica no Século das Luzes, é correto afirmar que:",
            "correta": "consolidaram uma rede cosmopolita de circulação de experimentos e saberes (a chamada República das Letras), enfraquecendo o monopólio eclesiástico sobre a produção da verdade.",
            "distratores": [
                "foram criadas pelo Tribunal do Santo Ofício para perseguir e queimar astrônomos que apoiassem Newton.",
                "proibiram terminantemente a publicação de artigos em qualquer idioma que não fosse o latim clássico eclesiástico.",
                "restringiram seus membros exclusivamente a bispos católicos e monges beneditinos das capitais.",
                "dedicaram-se unicamente ao estudo de profecias apocalípticas e textos de adivinhação da antiguidade."
            ],
            "resolucao_etapas": [
                "Identificar os novos espaços de sociabilidade e produção de saber do século XVIII, paralelos e concorrentes às tradicionais universidades religiosas.",
                "Apreender o conceito de 'República das Letras': uma comunidade transnacional de cientistas e letrados articulada por correspondências e revistas científicas periódicas.",
                "Reconhecer que esses fóruns empíricos secularizaram o método científico e institucionalizaram a autoridade da razão investigativa."
            ]
        },
        # Q54 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "Na obra 'Discurso sobre as Ciências e as Artes' (1750), que consagrou Rousseau no meio intelectual europeu, o filósofo genebrino chocou os círculos ilustrados ao sustentar a tese provocativa de que:",
            "correta": "o progresso técnico-científico e o refinamento artístico não aperfeiçoaram a moralidade humana, mas contribuíram para corromper os costumes e mascarar a perda da liberdade.",
            "distratores": [
                "todas as crianças europeias deveriam ser enviadas aos mosteiros franciscanos para viverem em voto de pobreza perpétua.",
                "o rei de Versalhes era o único ser humano dotado de inspiração matemática para escrever leis universais.",
                "a produção de livros e gravuras deveria ser monopolizada pelas guildas têxteis das cidades livres da Flandres.",
                "os cientistas deveriam assumir o trono de todos os reinos e banir qualquer manifestação de afeto familiar."
            ],
            "resolucao_etapas": [
                "Compreender a dissidência de Rousseau frente ao otimismo triunfante dos outros pensadores das Luzes.",
                "Analisar sua tese: o avanço das ciências e das belas-artes gerou vaidade, hipocrisia cortesã e desdém pela virtude simples cívica.",
                "Concluir que essa postura crítica conferiu ao pensamento rousseauísta um tom moral profundo que inspirou a ala mais radical da Revolução Francesa."
            ]
        },
        # Q55 -> E
        {
            "hab": "EM13CHS502",
            "enunciado": "Ao comparar os sistemas de pensamento de Thomas Hobbes e John Locke acerca do estado de natureza e do contrato social, verifica-se uma divergência essencial:",
            "correta": "enquanto Hobbes via o estado de natureza como guerra de todos contra todos exigindo um soberano absolutista indiscutível, Locke o concebia como estado de liberdade e igualdade sob a lei natural, gerando um governo limitado e revogável fiduciário.",
            "distratores": [
                "Hobbes defendia a soberania popular democrática direta, enquanto Locke propunha a monarquia teocrática hereditária papal.",
                "ambos sustentavam que os cidadãos devem pegar em armas anualmente para destituir qualquer governante civil eleito.",
                "Locke julgava que o homem é mau por natureza e precisa de um soberano tirano para não exterminar sua família.",
                "Hobbes afirmava que os direitos naturais de vida e propriedade privada são intocáveis por qualquer exército monárquico."
            ],
            "resolucao_etapas": [
                "Confrontar a antropologia pessimista de Hobbes (*Homo homini lupus*) com a visão lockeana de homens livres dotados de direitos naturais.",
                "Diferenciar a finalidade do pacto: em Hobbes, transferir todo o poder a um soberano absoluto (o Leviatã) em troca de ordem física; em Locke, instituir um magistrado fiduciário para proteger vida, liberdade e bens.",
                "Concluir que Locke funda o liberalismo clássico baseado na separação de poderes, no governo das leis e no direito de insurreição legítima."
            ]
        },
        # Q56 -> A
        {
            "hab": "EM13CHS603",
            "enunciado": "A censura exercida pelo Parlamento de Paris e pela Igreja Católica contra a 'Enciclopédia' levou à revogação do privilégio real de impressão em 1759. A continuidade e o término vitorioso do projeto editorial sob o comando de Denis Diderot apoiaram-se principalmente em:",
            "correta": "uma rede de proteção subterrânea que incluía altos funcionários esclarecidos (como Chrétien de Malesherbes, diretor da Livraria Real) e a circulação clandestina via fronteiras suíças.",
            "distratores": [
                "um exército mercenário de soldados holandeses que invadiu Paris para proteger as impressoras de Diderot.",
                "uma ordem direta do papa Leão X determinando que a Enciclopédia fosse adotada como catecismo nos conventos.",
                "o financiamento naval compulsório imposto aos armadores de caravelas das capitanias do Rio de Janeiro.",
                "a substituição voluntária de todos os verbetes de filosofia por sermões de bispos católicos de Versalhes."
            ],
            "resolucao_etapas": [
                "Compreender a intriga política nos bastidores do Antigo Regime francês, na qual setores da própria corte simpatizavam com as Luzes.",
                "Identificar a figura-chave de Malesherbes, responsável pela censura régia, que escondeu manuscritos em sua própria casa para salvá-los do confisco.",
                "Reconhecer a resiliência intelectual de Diderot e a articulação editorial com impressores suíços e livreiros clandestinos que garantiram o triunfo da obra."
            ]
        },
        # Q57 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "A respeito do impacto das ideias iluministas sobre o sistema judiciário do século XVIII, o movimento das Luzes combateu com rigor a 'prova tarifada' e os processos inquisitoriais secretos, postulando em seu lugar:",
            "correta": "a presunção de inocência, o julgamento público com contraditório e ampla defesa e a motivação lógica das sentenças judiciais.",
            "distratores": [
                "a aplicação sumária da tortura como critério indispensável para apressar as decisões dos juízes togados.",
                "a eliminação dos tribunais cívicos em favor do julgamento direto por chefes de corporações de ferreiros.",
                "a prisão perpétua sem acusação formal baseada em cartas régias anônimas seladas com cera vermelha.",
                "o banimento dos advogados de defesa dos tribunais e a execução obrigatória de quem questionasse o rei."
            ],
            "resolucao_etapas": [
                "Analisar as críticas iluministas (em especial de Beccaria e Voltaire) ao sistema penal do Antigo Regime, marcado pela tortura e pela opacidade inquisitorial.",
                "Apreender as bases do garantismo processual penal moderno: publicidade dos atos judiciais, paridade de armas e direito de defesa.",
                "Concluir que essas formulações civilizatórias tornaram-se patrimônio universal consagrado nas declarações constitucionais de direitos."
            ]
        },
        # Q58 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "Em 'Do Contrato Social', Rousseau rejeita explicitamente o modelo parlamentar de representação política adotado na Inglaterra, afirmando enfaticamente que:",
            "correta": "a soberania popular não pode ser representada porque a vontade não se representa; o povo inglês pensa ser livre, mas só o é durante a eleição dos membros do parlamento, voltando a ser escravo tão logo eles sejam eleitos.",
            "distratores": [
                "o rei inglês deveria acumular também o cargo de primeiro-ministro vitalício para dispensar assembleias.",
                "a democracia direta é impossível em qualquer comunidade humana por falta de alimentos nos bairros urbanos.",
                "as eleições parlamentares deveriam ser suspensas em favor da escolha de deputados por sorteio militar de coronéis.",
                "o Parlamento britânico é o mais perfeito órgão legislativo da história e deve ser copiado sem alterações por todos os povos."
            ],
            "resolucao_etapas": [
                "Compreender a intransigente defesa rousseauísta da democracia direta e da inalienabilidade da soberania popular.",
                "Analisar sua célebre ironia sobre os ingleses: a liberdade política não consiste em delegar poder periodicamente a uma oligarquia parlamentar.",
                "Concluir que para Rousseau as leis devem ser ratificadas diretamente pelo povo reunido em praça pública, inspirando modelos participativos de soberania."
            ]
        },
        # Q59 -> D
        {
            "hab": "EM13CHS502",
            "enunciado": "A conjuntura da 'Inconfidência Mineira' (1789) exemplifica a apropriação do pensamento iluminista no contexto colonial brasileiro. Entre as ideias das Luzes assimiladas pelos conjurados e evidenciadas nos autos da devassa, destaca-se:",
            "correta": "a defesa do rompimento colonial com a coroa lusa, a proclamação de uma república soberana e a fundação de uma universidade na cidade de Vila Rica.",
            "distratores": [
                "o plano de entregar a exploração do ouro de Minas Gerais ao monopólio exclusivo da Santa Sé de Roma.",
                "a decisão unânime de abolir a propriedade privada e instituir cooperativas de plantio comunitário nas fazendas.",
                "o apoio armado e financeiro irrestrito às companhias de comércio monopolistas do Marquês de Pombal.",
                "a restauração do feudalismo medieval com subordinação direta dos fazendeiros aos reis de Espanha."
            ],
            "resolucao_etapas": [
                "Mapear as leituras e influências intelectuais dos inconfidentes (Locke, Raynal, Mably e o modelo da Revolução Americana de 1776).",
                "Observar as bandeiras centrais da revolta: rejeição ao despotismo fiscal metropolitano (a derrama), defesa de um governo republicano e criação de instituições científicas locais.",
                "Concluir que os ideais iluministas serviram como arma de contestação ideológica contra o domínio absolutista português nas Américas."
            ]
        },
        # Q60 -> E
        {
            "hab": "EM13CHS603",
            "enunciado": "Ao avaliar a posteridade e o legado histórico do Século das Luzes para a civilização contemporânea, historiadores e cientistas sociais assinalam que o maior triunfo ético e normativo do movimento foi:",
            "correta": "a consagração dos Direitos Humanos Fundamentais, da tolerância civil e da democracia constitucional baseada na igualdade de todos perante a lei e no primado da razão emancipatória.",
            "distratores": [
                "a restauração duradoura da ordem feudal e a consagração irrevogável do direito divino dos reis monárquicos.",
                "a extinção de qualquer pesquisa no campo da física mecanicista para privilegiar previsões de magos cortesãos.",
                "a entrega da administração da economia internacional para tribunais eclesiásticos de cardeais papais.",
                "a unificação forçada de todos os Estados mundiais sob a liderança autocrática de generais prussianos."
            ],
            "resolucao_etapas": [
                "Sintetizar a trajetória histórica do Iluminismo: da contestação ao Antigo Regime à formulação das matrizes do direito contemporâneo.",
                "Reconhecer que documentos fundantes (como a Declaração dos Direitos do Homem e do Cidadão de 1789 e a Declaração Universal de 1948) beberam diretamente nas fontes de Locke, Voltaire, Montesquieu e Rousseau.",
                "Concluir que a aposta na razão crítica, na liberdade de expressão e na dignidade inata do ser humano permanece como o legado vivo e inegociável do Século das Luzes."
            ]
        }
    ]
    
    all_raw = raw_basico + raw_inter + raw_dificil
    
    processed_questions = []
    
    for i, data in enumerate(all_raw, start=1):
        target_gab = cycle[(i - 1) % 5]
        nivel = "basico" if i <= 20 else ("intermediario" if i <= 40 else "dificil")
        
        opts = {}
        distratores_list = list(data["distratores"])
        
        for letter in ["A", "B", "C", "D", "E"]:
            if letter == target_gab:
                opts[letter.lower()] = data["correta"]
            else:
                opts[letter.lower()] = distratores_list.pop(0)
                
        q_obj = {
            "num": i,
            "nivel": nivel,
            "hab": data["hab"],
            "enunciado": data["enunciado"],
            "opts": opts,
            "gabarito": target_gab,
        }
        if nivel in ["basico", "intermediario"]:
            q_obj["resolucao"] = data["resolucao"]
        else:
            q_obj["resolucao_etapas"] = data["resolucao_etapas"]
            
        processed_questions.append(q_obj)
        
    lines = []
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Revolução Filosófica do Século XVIII: A Razão como Luz Capaz de Dissipar as Trevas da Ignorância, da Superstição e do Fanatismo Religioso; Os Grandes Filósofos Iluministas: John Locke (Contratualismo e Direitos Naturais Inalienáveis à Vida, Liberdade e Propriedade), Voltaire (Tolerância Religiosa e Liberdade Irrestrita de Expressão), Rousseau (O Bom Selvagem, A Vontade Geral e a Crítica à Desigualdade Social); Denis Diderot e Jean d'Alembert (A Magnitude da Enciclopédia); O Despotismo Esclarecido e suas Contradições."
ebook_fonte: "em-his-c47-seculo-luzes-racionalismo-iluminista-enciclopedia-liberdades.md"
habilidades: "EM13CHS101, EM13CHS501, EM13CHS502, EM13CHS603"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# A Revolução Filosófica do Século XVIII: A Razão como Luz Capaz de Dissipar as Trevas da Ignorância, da Superstição e do Fanatismo Religioso; Os Grandes Filósofos Iluministas: John Locke (Contratualismo e Direitos Naturais Inalienáveis à Vida, Liberdade e Propriedade), Voltaire (Tolerância Religiosa e Liberdade Irrestrita de Expressão), Rousseau (O Bom Selvagem, A Vontade Geral e a Crítica à Desigualdade Social); Denis Diderot e Jean d'Alembert (A Magnitude da Enciclopédia); O Despotismo Esclarecido e suas Contradições.

"""
    lines.append(header)
    lines.append("## Nível Básico (Questões 1-20)\n")
    for q in processed_questions:
        if q["num"] == 21:
            lines.append("## Nível Intermediário (Questões 21-40)\n")
        elif q["num"] == 41:
            lines.append("## Nível Difícil (Questões 41-60)\n")
            
        lines.append(f"<!-- id: q{q['num']:02d} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['nivel']} | objeto: a-revolucao-filosofica-do-seculo-xviii -->")
        lines.append(f"### Questão {q['num']:02d}\n")
        lines.append(f"{q['enunciado']}\n")
        for let in ["a", "b", "c", "d", "e"]:
            lines.append(f"{let}) {q['opts'][let]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito']}\n")
        
        if q["nivel"] in ["basico", "intermediario"]:
            lines.append(f"**Resolução:**\n{q['resolucao']}\n")
        else:
            lines.append("**Resolução Detalhada:**")
            for e_idx, etapa in enumerate(q["resolucao_etapas"], start=1):
                lines.append(f"- **Etapa {e_idx}:** {etapa}")
            lines.append("")
            
    referencias = """## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- CASSIRER, Ernst. *A Filosofia do Iluminismo*. São Paulo: Iluminuras, 1992.
- DIDEROT, Denis; D'ALEMBERT, Jean le Rond. *Enciclopédia, ou Dicionário Racional das Ciências, das Artes e dos Ofícios: Antologia*. Tradução de Pedro Paulo Pimenta. São Paulo: Editora Unesp, 2015.
- HAZARD, Paul. *A Crise da Consciência Europeia: 1680-1715*. Rio de Janeiro: Editora UFRJ, 2015.
- KANT, Immanuel. *Resposta à pergunta: que é o iluminismo?* In: *A Paz Perpétua e Outros Opúsculos*. Lisboa: Edições 70, 1990.
- LOCKE, John. *Segundo Tratado sobre o Governo Civil*. Tradução de E. Jacy Monteiro. São Paulo: Abril Cultural, 1978.
- MONTESQUIEU. *Do Espírito das Leis*. Tradução de Roberto Leal Ferreira. São Paulo: Martin Claret, 2002.
- ROUSSEAU, Jean-Jacques. *Do Contrato Social*. Tradução de Lourdes Santos Machado. São Paulo: Nova Cultural, 1999.
- VOLTAIRE. *Tratado sobre a Tolerância*. Tradução de Paulo Neves. São Paulo: Martins Fontes, 2008.
"""
    lines.append(referencias)
    
    conteudo = "\n".join(lines)
    with open("temp_draft_c47.md", "w", encoding="utf-8") as f_out:
        f_out.write(conteudo)
    print("temp_draft_c47.md gerado com sucesso!")

    gabs = [q["gabarito"] for q in processed_questions]
    print("Contagem de gabaritos:", Counter(gabs))

if __name__ == "__main__":
    generate_c47()

import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "A Primeira Revolução Industrial teve como berço histórico a Inglaterra na segunda metade do século XVIII. Entre os fatores geológicos decisivos para esse pioneirismo britânico, destaca-se:",
        [
            "A grande abundância de jazidas superficiais e acessíveis de carvão mineral e minério de ferro.",
            "A posse exclusiva de gigantescas reservas de petróleo leve e gás natural submarino.",
            "A inexistência total de rios de planície navegáveis no território das ilhas britânicas.",
            "A dependência absoluta da importação de madeira polar congelada da Escandinávia.",
            "A riqueza incomparável em minas de diamantes de aluvião localizadas no Tâmisa."
        ],
        "A",
        "A Grã-Bretanha possuía grandes jazidas de carvão mineral (fonte de calor e energia motriz) e minério de ferro (matéria-prima para máquinas e trilhos), o que viabilizou o salto industrial fabril."
    ),
    # Q02 (B)
    (
        "As leis parlamentares britânicas que autorizaram a expropriação e o cercamento das tradicionais terras comunais camponesas para a criação de ovelhas foram denominadas:",
        [
            "Navigation Acts.",
            "Enclosure Acts.",
            "Combination Acts.",
            "Factory Acts.",
            "Ten Hours Acts."
        ],
        "B",
        "Os Enclosure Acts (Leis de Cercamento dos Campos) privatizaram as antigas terras comunais, expulsando as famílias camponesas e forçando um massivo êxodo rural em direção aos centros urbanos."
    ),
    # Q03 (C)
    (
        "O setor industrial que funcionou como o verdadeiro motor de arranque e epicentro técnico da Primeira Revolução Industrial inglesa foi o setor:",
        [
            "Petroquímico naval.",
            "Automobilístico de passageiros.",
            "Têxtil de fiação e tecelagem de algodão.",
            "Aeroespacial militar.",
            "Siderúrgico eletrônico."
        ],
        "C",
        "A indústria têxtil algodoeira liderou a mecanização na Inglaterra, impulsionada pela demanda mundial por tecidos baratos e pelas sucessivas inovações nos teares e fusos mecânicos."
    ),
    # Q04 (D)
    (
        "Qual inovação tecnológica aperfeiçoada por James Watt entre 1769 e 1785 libertou as indústrias da dependência de margens de rios e converteu-se na principal força motriz fabril?",
        [
            "O motor de combustão interna a gasolina.",
            "A turbina hidrelétrica de grande porte.",
            "O reator nuclear termelétrico.",
            "O motor a vapor movido a carvão mineral.",
            "O moinho de vento de lâminas giratórias."
        ],
        "D",
        "O motor a vapor de James Watt transformou calor gerado pela queima de carvão mineral em energia mecânica contínua, permitindo instalar fábricas no coração das cidades e longe das quedas d'água."
    ),
    # Q05 (E)
    (
        "A evolução histórica das formas de organização da produção até a sociedade fabril seguiu a seguinte sequência cronológica e técnica:",
        [
            "Taylorismo, Artesanato e Robótica digital.",
            "Maquinofatura, Feitoria marítima e Guilda medieval.",
            "Manufatura, Automação eletrônica e Escravismo de eito.",
            "Artesanato, Monopólio mercantil e Corporação de ofício.",
            "Artesanato doméstico, Manufatura e Maquinofatura."
        ],
        "E",
        "A evolução produtiva transitou do artesanato doméstico (onde o artífice dominava ferramentas e etapas), passando pela manufatura (divisão manual de tarefas no galpão), até a maquinofatura (a máquina dita o ritmo da produção)."
    ),
    # Q06 (A)
    (
        "Conforme analisado pelo historiador E. P. Thompson, a industrialização provocou uma profunda transformação na percepção do tempo pelo trabalhador ao impor:",
        [
            "A subordinação rígida da vida ao tempo mecânico e disciplinar do relógio da fábrica.",
            "O retorno comunitário aos ciclos cósmicos da natureza e das quatro estações climáticas.",
            "A total liberdade para o operário definir seus horários de almoço e saída ao longo do dia.",
            "A abolição de qualquer instrumento mecânico de contagem de horas nos galpões fabris.",
            "O estabelecimento de jornadas laborais flexíveis e autodeterminadas pelos artesãos."
        ],
        "A",
        "A maquinofatura impôs o tempo cronometrado e abstrato do relógio fabril, punindo atrasos com multas pesadas e erradicando o ritmo flexível orientado pelas tarefas característico da era pré-industrial."
    ),
    # Q07 (B)
    (
        "Nas primeiras décadas da Revolução Industrial, a rotina de trabalho da classe operária nas fábricas inglesas caracterizava-se por:",
        [
            "Jornadas de apenas seis horas com direito a férias anuais remuneradas e previdência estatal.",
            "Jornadas extenuantes de 14 a 16 horas diárias em ambientes insalubres e sem proteção legal.",
            "Trabalho exclusivo no período noturno com fornecimento de transporte gratuito aos lares.",
            "Exigência de curso superior de engenharia para operar qualquer mecanismo de tecelagem.",
            "Proibição absoluta de cobrança de qualquer multa financeira por atraso ou desatenção."
        ],
        "B",
        "A exploração na primeira fase da industrialização não contava com leis trabalhistas protetivas, sujeitando homens, mulheres e crianças a jornadas de até dezesseis horas sob vigilância punitiva."
    ),
    # Q08 (C)
    (
        "Por quais razões os donos das fábricas têxteis inglesas do século XVIII e XIX empregavam de maneira massiva e preferencial a mão de obra de mulheres e crianças?",
        [
            "Porque as crianças dominavam as técnicas avançadas de fundição de chapas grossas de aço.",
            "Porque a legislação do Parlamento proibia que homens adultos trabalhassem em cidades industriais.",
            "Porque recebiam salários muito menores que os homens e eram vistas como mais dóceis à disciplina mecânica.",
            "Porque as mulheres eram as únicas proprietárias legais das patentes dos novos motores a vapor.",
            "Porque os industriais queriam garantir a alfabetização obrigatória de todos os menores nos galpões."
        ],
        "C",
        "Mulheres e crianças recebiam uma fração diminuta do salário masculino, eram submetidas com menor resistência às ordens dos capatazes e tinham agilidade corporal para tarefas em teares apertados."
    ),
    # Q09 (D)
    (
        "Nas fábricas têxteis, crianças pequenas de seis a oito anos eram comumente contratadas para atuar como 'catadores de fiapos' (scavengers). Sua função consistia em:",
        [
            "Vender jornais de propaganda parlamentar na porta de entrada das oficinas mecânicas.",
            "Administrar o livro contábil da diretoria e conferir o pagamento de salários semanais.",
            "Alimentar cavalos de tração que transportavam tecidos acabados até os navios mercantes.",
            "Rastejar por baixo dos teares em pleno funcionamento para limpar poeiras e resíduos de algodão.",
            "Acionar sirenes a vapor para anunciar o término das reuniões sindicais do dia."
        ],
        "D",
        "A baixa estatura das crianças fazia com que fossem exploradas rastejando de joelhos sob fusos e teares em movimento para limpar fiapos, gerando incontáveis acidentes mutiladores."
    ),
    # Q10 (E)
    (
        "O movimento operário clandestino que atuou na Inglaterra entre 1811 e 1816, notabilizado pelo ataque e destruição noturna de teares mecânicos com grandes martelos, foi o:",
        [
            "Cartismo.",
            "Iluminismo.",
            "Socialismo Fabiano.",
            "Anarquismo sindical.",
            "Ludismo."
        ],
        "E",
        "O Ludismo (os quebradores de máquinas) destruía os novos teares mecânicos para resistir ao desemprego e à perda de rendimento dos artesãos sob o símbolo lendário do 'General Ned Ludd'."
    ),
    # Q11 (A)
    (
        "A reação do Estado britânico às ações dos destruidores de máquinas do movimento ludista concretizou-se em 1812 com a aprovação parlamentar do Frame Breaking Act. Essa lei estabelecia:",
        [
            "A punição de destruição de máquinas e teares fabris com a pena de morte por enforcamento.",
            "A concessão de pensões financeiras vitalícias para todos os tecelões substituídos por máquinas.",
            "A proibição do uso de motores a vapor em todas as indústrias têxteis do Reino Unido.",
            "A obrigatoriedade de contratação imediata de artesãos qualificados como sócios das fábricas.",
            "O fechamento compulsório de todas as prisões e tribunais criminais da Inglaterra."
        ],
        "A",
        "O Frame Breaking Act de 1812 tipificou a quebra premeditada de maquinário fabril como crime capital passível de enforcamento, revelando a defesa intransigente da propriedade privada pela burguesia."
    ),
    # Q12 (B)
    (
        "O episódio de violenta repressão armada ocorrido em 1819 em Manchester, no qual a cavalaria atacou uma multidão pacífica de 60 mil trabalhadores reunidos por reformas políticas, ficou conhecido como:",
        [
            "Comuna de Paris.",
            "Massacre de Peterloo.",
            "Revolta da Vacina.",
            "Noite dos Cristais.",
            "Tomada da Bastilha."
        ],
        "B",
        "O Massacre de Peterloo (1819) ocorreu em St. Peter's Field, Manchester, onde a repressão a cavalo contra operários pacíficos gerou comoção e acelerou a luta pela legalização sindical."
    ),
    # Q13 (C)
    (
        "As primeiras entidades sindicais de operários formadas na Inglaterra para negociar salários, lutar por melhores jornadas e prestar socorro mútuo nas greves foram as:",
        [
            "Sesmarias mercantis.",
            "Lojas maçônicas da nobreza.",
            "Trade Unions.",
            "Corporações de cavaleiros templários.",
            "Companhias de Jesus."
        ],
        "C",
        "As Trade Unions foram as primeiras organizações sindicais modernas da classe trabalhadora britânica, conquistando legalização progressiva após a revogação dos Combination Acts em 1824."
    ),
    # Q14 (D)
    (
        "O primeiro grande movimento político de massas da classe trabalhadora britânica, que na década de 1830 redigiu a 'Carta do Povo' (People's Charter) para democratizar o Parlamento, foi o:",
        [
            "Taylorismo.",
            "Ludismo.",
            "Fordismo.",
            "Cartismo.",
            "Mercantilismo."
        ],
        "D",
        "O Cartismo mobilizou milhões de trabalhadores em torno de petições políticas que reivindicavam sufrágio universal masculino, voto secreto e igualdade eleitoral para influenciar o Parlamento."
    ),
    # Q15 (E)
    (
        "Entre as seis reivindicações democráticas fundamentais contidas na histórica 'Carta do Povo' de 1838 elaborada pelos líderes cartistas, figurava expressamente:",
        [
            "A restauração do poder monárquico absolutista da dinastia Stuart.",
            "O confisco de todos os livros científicos publicados em território europeu.",
            "A proibição definitiva do voto para qualquer pessoa que trabalhasse como assalariada.",
            "A criação de títulos de nobreza obrigatórios para todos os capatazes fabris.",
            "O sufrágio universal masculino e o pagamento de salário aos membros do Parlamento."
        ],
        "E",
        "A Carta do Povo exigia sufrágio universal masculino, voto secreto e remuneração pública para os deputados, permitindo que homens sem fortunas pudessem dedicar-se à representação popular."
    ),
    # Q16 (A)
    (
        "Na obra 'A Situação da Classe Trabalhadora na Inglaterra' (1845), Friedrich Engels reuniu relatórios médicos e paroquiais sobre as cidades industriais inglesas. Um dado demográfico alarmante revelado foi:",
        [
            "A expectativa de vida média de um operário em cidades industriais como Manchester não alcançava vinte anos.",
            "O aumento da longevidade operária para mais de noventa anos em razão do ar puro das tecelagens.",
            "A erradicação absoluta da mortalidade infantil nos cortiços fabris graças ao saneamento básico.",
            "A ausência total de doenças infecciosas e a inexistência de surtos de cólera e tifo.",
            "A distribuição de moradias com jardins e água encanada gratuita para toda a população de operários."
        ],
        "A",
        "Engels demonstrou empiricamente a catástrofe social da urbanização fabril desregulada: insalubridade, tifo, cólera e expectativa de vida média operária inferior a vinte anos em Manchester."
    ),
    # Q17 (B)
    (
        "A lei britânica de 1847 que representou uma das maiores conquistas da pressão do movimento operário sobre o Parlamento britânico, estabelecendo um teto para o trabalho fabril, foi a:",
        [
            "Lei de Terras.",
            "Lei das Dez Horas (Ten Hours Act).",
            "Lei dos Pobres de Elizabeth.",
            "Lei do Açúcar.",
            "Lei Marcial de Cromwell."
        ],
        "B",
        "O Ten Hours Act de 1847 restringiu a dez horas diárias o trabalho de mulheres e menores na indústria têxtil, marcando uma importante vitória da mobilização cartista e sindical."
    ),
    # Q18 (C)
    (
        "Qual autor da literatura vitoriana inglesa retratou com realismo crítico em obras como 'Tempos Difíceis' e 'Oliver Twist' a crueldade do trabalho infantil e a opressão social na cidade fabril fictícia de Coketown?",
        [
            "William Shakespeare.",
            "Lord Byron.",
            "Charles Dickens.",
            "Oscar Wilde.",
            "Walter Scott."
        ],
        "C",
        "Charles Dickens denunciou com rigor realista a degradação humana provocada pela industrialização utilitarista, expondo a violência contra menores desvalidos e a poluição das cidades carvoeiras."
    ),
    # Q19 (D)
    (
        "O conceito sociológico formulado por Karl Marx para descrever a situação na qual o trabalhador perde o controle sobre o processo de produção, tornando-se mero apêndice da máquina mecânica, é a:",
        [
            "Cooperação voluntária.",
            "Cidadania substantiva.",
            "Solidariedade mecânica durkheimiana.",
            "Alienação do trabalho.",
            "Autogestão operária."
        ],
        "D",
        "A alienação do trabalho expressa a condição em que a atividade humana perde sua autonomia e controle criativo, sendo subordinada ao ritmo implacável e mecânico da maquinaria capitalista."
    ),
    # Q20 (E)
    (
        "Karl Marx conceituou o contingente permanente de trabalhadores desempregados que, famintos e sem terras, pressionavam os salários para baixo nas metrópoles industriais, como:",
        [
            "Nobreza togada.",
            "Aristocracia operária internacional.",
            "Guilda manufatureira de ofício.",
            "Burguesia mercantil exportadora.",
            "Exército industrial de reserva."
        ],
        "E",
        "O exército industrial de reserva é a massa de desempregados disponível no meio urbano que, pela necessidade desesperada de sobrevivência, impede o aumento generalizado dos salários fabris."
    )
]

inter_list = [
    # Q21 (A)
    (
        "Ao examinar a tese de Karl Polanyi em 'A Grande Transformação' sobre a sociedade de mercado criada pela Revolução Industrial, constata-se que a grande novidade histórica desse sistema consistiu em:",
        [
            "Converter a própria atividade humana e a terra em mercadorias submetidas à lógica impessoal de preços.",
            "Proibir qualquer forma de lucro financeiro nas transações de compra e venda de carvão mineral.",
            "Garantir a distribuição de ferramentas agrícolas gratuitas a todos os cidadãos das cidades industriais.",
            "Subordinar as fábricas ao controle ético e religioso de monges franciscanos de Roma.",
            "Eliminar completamente o uso de moedas metálicas e restabelecer o escambo camponês feudal."
        ],
        "A",
        "Polanyi argumenta que a industrialização mercantilizou o que não era originalmente mercadoria (trabalho, terra e moeda), subordinando as necessidades da vida humana às leis mecânicas do mercado autorregulado."
    ),
    # Q22 (B)
    (
        "Compare o trabalho na oficina artesanal medieval com o trabalho na maquinofatura do século XIX. A principal diferença no que se refere ao controle técnico do processo produtivo reside no fato de que:",
        [
            "O artífice operava sem conhecer o formato do produto final, enquanto o operário da máquina projeta a peça inteira.",
            "O artesão dominava todas as etapas e o ritmo de feitura, enquanto o operário fabril executa movimentos parciais ditados pela máquina.",
            "A oficina medieval contava com computadores elétricos, enquanto as tecelagens inglesas dependiam de força manual simples.",
            "O tecelão fabril é proprietário dos meios mecânicos de produção, ao contrário do artesão que alugava seu martelo.",
            "A manufatura a vapor aboliu a divisão técnica de tarefas, restabelecendo a produção individual de cada objeto."
        ],
        "B",
        "No artesanato pré-industrial, o trabalhador detinha a posse dos instrumentos e o conhecimento integral do ofício; na maquinofatura, ele perdeu a propriedade das ferramentas e foi reduzido a mero operador parcelar do maquinário a vapor."
    ),
    # Q23 (C)
    (
        "A historiografia moderna (Hobsbawm, E. P. Thompson) reviu a interpretação preconceituosa que descrevia o Ludismo como mero fanatismo anti-tecnológico. Essa revisão historiográfica demonstrou que o quebra-quebra de teares era:",
        [
            "Uma encenação teatral cômica executada por estudantes universitários nos fins de semana.",
            "Uma ação planejada pelo próprio Parlamento para elevar o preço dos tecidos no mercado da China.",
            "Uma tática consciente e racional de pressão coletiva contra a queda dos salários e o desemprego dos artesãos.",
            "Um plano militar secreto elaborado por Napoleão Bonaparte para desestabilizar os portos britânicos.",
            "Um festival popular tradicional de folclore camponês sem motivações salariais ou políticas."
        ],
        "C",
        "O ludismo funcionou como 'negociação coletiva pela força': sem sindicatos legais, destruir os novos teares era a única forma material de forçar os patrões a conter a degradação salarial e a dispensa de trabalhadores."
    ),
    # Q24 (D)
    (
        "No contexto da disciplina fabril estudada por E. P. Thompson, como os proprietários de indústrias ingleses justificavam ideologicamente e aplicavam na prática o rigor dos regulamentos internos?",
        [
            "Distribuíam ações lucrativas da empresa para operários que chegassem antes do horário determinado.",
            "Defendiam que o ócio e o descanso prolongado estimulavam a inteligência e o patriotismo dos trabalhadores.",
            "Permitiam assembleias sindicais nos galpões para que os operários decidissem o valor de suas próprias multas.",
            "Consideravam a pontualidade rígida e o trabalho ininterrupto imperativos morais e econômicos, punindo desvios com sanções financeiras.",
            "Proibiam que os capatazes fiscalizassem o ritmo dos operários durante o funcionamento dos teares mecânicos."
        ],
        "D",
        "A mentalidade burguesa industrial via o tempo como dinheiro e o repouso como vício moral; por isso, impôs regulamentos severos com multas pecuniárias para cada minuto de atraso, distração ou conversa."
    ),
    # Q25 (E)
    (
        "A relação entre a acumulação primitiva de capitais decorrente da expansão colonial ultramarina e o financiamento da Revolução Industrial inglesa manifestou-se principalmente:",
        [
            "No envio de engenheiros de minas hindus para liderar a produção de tecidos em Birmingham.",
            "Na concessão de terras agrícolas na Irlanda para que nobres espanhóis investissem em ferrovias britânicas.",
            "No empréstimo de verbas por chefes indígenas norte-americanos para a compra de caravelas inglesas.",
            "Na recusa da monarquia britânica em comerciar escravizados na bacia do oceano Atlântico.",
            "No aporte de vultosos lucros do tráfico transatlântico e do comércio colonial no sistema financeiro e nas indústrias da Grã-Bretanha."
        ],
        "E",
        "O tráfico de escravizados africanos, a exploração do açúcar caribenho e o domínio do comércio asiático forneceram a liquidez e a acumulação de capital indispensáveis para financiar fábricas, canais e maquinários na Inglaterra."
    ),
    # Q26 (A)
    (
        "Em relação à segregação socioespacial gerada pela rápida urbanização das cidades industriais como Manchester, as análises de geógrafos como David Harvey evidenciam que:",
        [
            "Os bairros operários ficavam concentrados em áreas insalubres e poluídas pela fuligem, enquanto as elites residiam em subúrbios ajardinados a barlavento.",
            "Operários e industriais compartilhavam os mesmos cortiços centrais para fortalecer laços de amizade comunitária.",
            "A prefeitura proibia a construção de fábricas no interior do perímetro urbano para preservar a qualidade do ar.",
            "As moradias operárias eram planejadas com amplas áreas verdes e parques infantis para cada quarteirão fabril.",
            "Os proprietários de teares moravam nos porões dos galpões para fiscalizar pessoalmente as máquinas durante a noite."
        ],
        "A",
        "A urbanização capitalista gerou forte segregação espacial: a classe trabalhadora vivia amontoada nos vales poluídos e esfumaçados pelas chaminés, ao passo que a burguesia construía vilas elegantes nas áreas elevadas e ventiladas."
    ),
    # Q27 (B)
    (
        "A teoria marxista da 'Mais-Valia' oferece uma chave analítica crucial para compreender as formas de exploração do trabalho fabril. A obtenção da 'Mais-Valia Absoluta' ocorre especificamente através:",
        [
            "Do aperfeiçoamento contínuo de programas de computador e robôs automáticos de pintura.",
            "Do prolongamento material da duração da jornada de trabalho diária sem aumento correspondente da remuneração real.",
            "Da redução da jornada laboral para quatro horas diárias com a duplicação dos salários pagos aos operários.",
            "Do fornecimento de refeições nutritivas gratuitas e cursos de línguas estrangeiras para os trabalhadores.",
            "Da distribuição proporcional de todos os lucros líquidos da empresa fabril entre os funcionários do chão de fábrica."
        ],
        "B",
        "A mais-valia absoluta fundamenta-se na extensão da jornada física de trabalho (ex.: de 12 para 16 horas diárias), aumentando o tempo de trabalho excedente apropriado pelo capitalista sem alteração salarial."
    ),
    # Q28 (C)
    (
        "A passagem da manufatura para a maquinofatura trouxe consequências estruturais para o corpo do trabalhador. Sobre o impacto físico do trabalho contínuo sob a tração mecânica das máquinas, os inquéritos da época registraram:",
        [
            "Aumento da estatura física e do vigor muscular geral dos jovens das cidades fabris em comparação com os camponeses.",
            "Eliminação de qualquer tipo de fadiga física devido à total automação dos processos de fiação do algodão.",
            "Proliferação de deformações ósseas, perda de membros em engrenagens desprotegidas e raquitismo crônico nas novas gerações.",
            "Erradicação de problemas de coluna e de postura pelo uso de cadeiras ergonômicas desenhadas pelo Parlamento.",
            "Redução completa dos índices de estresse mental em virtude da música suave tocada nos galpões industriais."
        ],
        "C",
        "Depoimentos como o do Relatório Sadler documentaram deformidades físicas, pernas tortas, escoliose severa e mutilações em engrenagens decorrentes do esforço repetitivo e da exaustão física precoce."
    ),
    # Q29 (D)
    (
        "Por que as elites parlamentares e empresariais da Inglaterra temiam com tanta intensidade as petições do movimento cartista, recusando sucessivamente a concessão do sufrágio universal masculino?",
        [
            "Porque receavam que o voto dos trabalhadores desse vitória a partidos favoráveis à recolonização dos Estados Unidos.",
            "Porque os operários exigiam a destruição física de todas as estradas de ferro e o retorno à Idade Média feudal.",
            "Porque os líderes cartistas defendiam abertamente a entrega do território britânico ao imperador da Rússia.",
            "Porque temiam que a maioria operária no Parlamento aprovasse leis trabalhistas protetivas, limitando os lucros da burguesia.",
            "Porque a Carta do Povo exigia a extinção da Marinha Real e o desarmamento de todos os fortes costeiros da ilha."
        ],
        "D",
        "As classes dominantes sabiam que, sendo o proletariado a maioria da população, o sufrágio universal colocaria o Parlamento sob controle operário, viabilizando leis tributárias e trabalhistas que atacariam os lucros fabris."
    ),
    # Q30 (E)
    (
        "A associação do motor a vapor com o transporte de mercadorias e passageiros gerou uma revolução logística decisiva para o capitalismo industrial a partir da década de 1830. Esse salto técnico concretizou-se:",
        [
            "Na invenção dos primeiros dirigíveis movidos a eletricidade solar para cruzar o mar do Norte.",
            "Na substituição completa de caravelas por submarinos atômicos no transporte de tecidos para as Índias.",
            "Na construção de redes de esteiras rolantes que cruzavam o canal da Mancha até a cidade de Paris.",
            "No uso em grande escala de carretas puxadas por camelos do deserto ao longo das colinas de Manchester.",
            "Na expansão das ferrovias e barcos a vapor, barateando fretes e acelerando a circulação de matérias-primas e mercadorias."
        ],
        "E",
        "A ferrovia a vapor (locomotiva de Stephenson) e os navios a vapor integraram os mercados, unindo minas de carvão, fábricas e portos de escoamento, garantindo velocidade sem precedentes ao trânsito de cargas industriais."
    ),
    # Q31 (A)
    (
        "No livro 'A Situação da Classe Trabalhadora na Inglaterra', Engels formula a tese de que a mortalidade precoce nos bairros operários devia ser considerada um 'assassinato social'. O fundamento dessa acusação radical era:",
        [
            "A sociedade burguesa conhecia as condições fatais de miséria e insalubridade impostas aos operários, mas nada fazia para remediá-las em prol da defesa do lucro.",
            "Os donos das fábricas contratavam pistoleiros mercenários para executar sumariamente qualquer tecelão idoso.",
            "Os médicos de Manchester distribuíam substâncias venenosas nos poços de água para reduzir o número de habitantes.",
            "A rainha Vitória havia determinado o confisco obrigatório de todos os remédios das farmácias populares.",
            "Os operários organizavam combates mortais nas praças como rito religioso de passagem para a fase adulta."
        ],
        "A",
        "Engels define o conceito de 'assassinato social' para demonstrar a cumplicidade consciente da classe dominante, que mantinha o proletariado em privações extremas que provocavam mortes evitáveis e previsíveis."
    ),
    # Q32 (B)
    (
        "A promulgação dos 'Combination Acts' (1799–1800) pelo Parlamento britânico ilustra o papel do Estado na primeira fase da industrialização. O propósito central dessas leis foi:",
        [
            "Criar uma comissão pública de arbitragem salarial formada por operários e magistrados de fora.",
            "Criminalizar e proibir terminantemente qualquer forma de associação sindical ou greve de trabalhadores sob pena de prisão.",
            "Obrigar as indústrias a fornecer uniformes de proteção contra queimaduras de vapor a todos os tecelões.",
            "Impor a divisão dos lucros das empresas de carvão entre os moradores das paróquias rurais vizinhas.",
            "Garantir estabilidade definitiva no emprego para todo trabalhador que operasse teares por mais de dois anos."
        ],
        "B",
        "Sob o pânico gerado pela Revolução Francesa, o Parlamento inglês aprovou os Combination Acts para proibir associações sindicais e greves, enquadrando as lutas operárias como crimes contra a ordem pública."
    ),
    # Q33 (C)
    (
        "A transição das fontes de energia hidráulica e eólica para o carvão mineral no final do século XVIII provocou transformações estruturais de localização geográfica das fábricas. Esse fenômeno caracterizou-se por:",
        [
            "Obrigatória transferência de todos os galpões fabris para o cume de vulcões inativos no interior da Escócia.",
            "Impossibilidade definitiva de construir fábricas em áreas urbanas de grande densidade demográfica.",
            "Concentração das indústrias nos centros urbanos e bacias carboníferas, desvinculando a produção da dependência de margens de rios.",
            "Fixação das unidades industriais exclusivamente no litoral atlântico para aproveitar as marés oceânicas.",
            "Retorno massivo de todas as oficinas manufatureiras para as aldeias rurais isoladas."
        ],
        "C",
        "Ao adotar a máquina a vapor a carvão mineral, os industriais puderam abandonar a dependência de quedas d'água fluviais, instalando as fábricas nas cidades onde havia oferta abundante de força de trabalho proletária."
    ),
    # Q34 (D)
    (
        "Ao tratar da introdução de crianças nos trabalhos subterrâneos das minas de carvão, os inquéritos britânicos detalham a função dos 'trappers'. O cotidiano dessas crianças consistia em:",
        [
            "Operar guindastes pneumáticos gigantescos na superfície dos poços para erguer blocos de aço de cinquenta toneladas.",
            "Supervisionar a venda de combustível mineral aos diretores de companhias ferroviárias em Londres.",
            "Navegar pequenas canoas no interior de canais subterrâneos transportando os engenheiros chefes da empresa.",
            "Permanecer catorze horas no escuro absoluto sentadas no fundo de túneis para abrir e fechar as portas de ventilação quando os vagonetes passavam.",
            "Escrever relatórios de segurança do trabalho para serem enviados trimestralmente aos gabinetes do Ministério do Interior."
        ],
        "D",
        "Os 'trappers' eram crianças de seis a oito anos submetidas à solidão no escuro subterrâneo das minas para acionar portas de circulação de ar, prevenindo o acúmulo de gases asfixiantes para a passagem dos vagonetes."
    ),
    # Q35 (E)
    (
        "A obra poética e romanesca de autores da época da industrialização frequentemente utilizava metáforas monstruosas para descrever as fábricas e chaminés. Esse recurso expressava literariamente:",
        [
            "O encantamento infantil diante do progresso tecnológico e da harmonia pacífica entre homens e natureza.",
            "O apoio entusiasmado dos poetas românticos às leis de cercamento que embelezavam o campo britânico.",
            "A celebração ufanista da vitória militar britânica contra as colônias rebeldes da América do Norte.",
            "O desejo de acelerar a substituição de todos os seres humanos por máquinas mecânicas falantes.",
            "O sentimento de horror e repulsa perante a destruição ambiental, a desfiguração da paisagem e a opressão humana."
        ],
        "E",
        "Poetas como William Blake (os 'moinhos satânicos') e romancistas como Dickens expressaram o choque moral e estético com a poluição, a degradação urbana e a mecanização desumanizadora da existência operária."
    ),
    # Q36 (A)
    (
        "Em que medida os 'Atos de Navegação' decretados por Oliver Cromwell em 1651 constituíram um pré-requisito fundamental para a liderança industrial da Inglaterra no século XVIII?",
        [
            "Asseguraram o monopólio comercial naval à marinha inglesa, enfraquecendo concorrentes e estimulando a acumulação mercantil que financiou o investimento fabril.",
            "Determinaram que todas as embarcações do mundo fossem obrigatoriamente construídas com ferro fundido em Liverpool.",
            "Proibiram a exportação de produtos têxteis ingleses para qualquer nação localizada fora do continente europeu.",
            "Estabeleceram que apenas marinheiros católicos franceses poderiam comandar navios no porto de Londres.",
            "Extinguiram as frotas mercantis privadas e transferiram todas as caravelas para o controle de sindicatos operários."
        ],
        "A",
        "Ao garantir que mercadorias só pudessem ingressar na Inglaterra em navios britânicos ou do país de origem, os Atos de Navegação sufocaram a rival Holanda e construíram a supremacia marítima e mercantil da Grã-Bretanha."
    ),
    # Q37 (B)
    (
        "A 'Lei dos Pobres' (Poor Law Amendment Act de 1834) reformulou o sistema de assistência aos desvalidos na Inglaterra. Essa nova legislação teve como consequência social direta:",
        [
            "O fornecimento de renda básica incondicional a todas as famílias operárias sem necessidade de contrapartida de trabalho.",
            "A criação das temidas 'Workhouses' (casas de trabalho), onde os indigentes eram internados sob disciplina semiprisional para forçá-los a aceitar salários aviltantes nas fábricas.",
            "A extinção do Exército britânico e a entrega de todas as terras da nobreza para cooperativas agrícolas camponesas.",
            "O perdão imediato de todas as dívidas financeiras dos artesãos que haviam perdido seus teares manuais.",
            "A proibição definitiva do trabalho de menores de dezoito anos em qualquer setor da economia britânica."
        ],
        "B",
        "A Lei dos Pobres de 1834 aboliu o auxílio paroquial tradicional e criou as workhouses, instituições disciplinares degradantes pensadas para tornar a assistência tão humilhante que qualquer salário fabril parecesse preferível."
    ),
    # Q38 (C)
    (
        "Na fábrica moderna resultante da Revolução Industrial, a relação entre concepção do trabalho e execução material sofreu uma separação radical. Esse fenômeno caracterizou-se por:",
        [
            "Transferir a responsabilidade de planejamento e cálculo da produção para a assembleia soberana dos trabalhadores do chão de fábrica.",
            "Exigir que cada tecelão mecânico desenhasse sua própria máquina e determinasse a velocidade dos fusos de algodão.",
            "Concentrar o planejamento intelectual e técnico exclusivamente nas mãos de administradores e engenheiros, restabelecendo o operário como mero executor de gestos automáticos repetitivos.",
            "Eliminar completamente as figuras do capataz, do gerente e do diretor fabril das instalações industriais.",
            "Permitir que as crianças operárias escolhessem livremente quais tipos de tecidos deveriam ser exportados para a América."
        ],
        "C",
        "A maquinaria dividiu o processo de trabalho: a concepção técnica e o controle do ritmo foram monopolizados pela administração capitalista e pela engenharia, restando ao operário a execução motora repetitiva e desprovida de reflexão."
    ),
    # Q39 (D)
    (
        "A proliferação de doenças respiratórias crônicas, como a bissinose e a tuberculose, entre os operários das indústrias têxteis inglesas do século XIX, decorria diretamente:",
        [
            "Do consumo exclusivo de bebidas geladas e sorvetes importados nos refeitórios industriais.",
            "De exercícios físicos aeróbicos obrigatórios aplicados antes do início dos turnos de tecelagem.",
            "Do contato direto com substâncias radioativas sintetizadas nos laboratórios das universidades britânicas.",
            "Da inalação contínua da poeira suspensa de fibras de algodão e lã em galpões fechados, sem janelas ou ventilação adequada.",
            "Do uso diário de máscaras de ferro fundido que sufocavam os trabalhadores durante as catorze horas de trabalho."
        ],
        "D",
        "A atmosfera dos galpões têxteis era saturada de fiapos minúsculos de algodão e poeira tóxica sob calor e umidade, destruindo os pulmões dos operários e provocando bissinose precoce e tuberculose."
    ),
    # Q40 (E)
    (
        "Qual impacto a Revolução Industrial e a produção têxtil mecanizada na Inglaterra provocaram nas economias tradicionais de colônias britânicas como a Índia?",
        [
            "O enriquecimento dos tecelões indianos tradicionais que passaram a exportar maquinários para a Europa.",
            "A fusão das manufaturas de Calcutá com as universidades de tecnologia mecânica da Alemanha.",
            "A proibição da entrada de tecidos britânicos no território indiano por ordem das Câmaras Municipais de Londres.",
            "O abandono da agricultura de exportação na Índia e a transformação do país na maior potência naval do planeta.",
            "A destruição avassaladora do secular artesanato têxtil indiano pela concorrência desleal dos tecidos industriais britânicos baratos."
        ],
        "E",
        "Os tecidos de algodão produzidos em massa pelas teares a vapor ingleses inundaram o mercado colonial indiano com tarifas privilegiadas, arruinando a tecelagem artesanal tradicional que empregava milhões de artífices na Ásia."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere a seguinte análise historiográfica de E. P. Thompson sobre a disciplina fabril:\n\n'A transição para a sociedade industrial implicou uma profunda reestruturação dos hábitos de trabalho: a imposição de uma nova pontualidade, uma nova disciplina de tempo, e uma alteração na valorização moral do próprio tempo. A perda de tempo tornou-se o mais imperdoável dos pecados na cultura capitalista nascente.'\n(THOMPSON, E. P. Tempo, Disciplina de Trabalho e Capitalismo Industrial. Adaptado).\n\nCom base no texto e nas transformações antropológicas introduzidas pela maquinofatura, constata-se que a disciplinarização fabril do tempo operou:",
        [
            "A substituição do tempo das tarefas orientado pela natureza pelo tempo mecânico e mensurável do relógio, subordinando a subjetividade operária à necessidade de maximização ininterrupta da produção de mercadorias.",
            "A emancipação do operário das rotinas rígidas do campo, assegurando-lhe autonomia integral para gerir seus próprios ritmos biológicos dentro dos galpões industriais.",
            "A preservação intacta dos costumes tradicionais de descanso comunitário, como a celebração generalizada da 'Santa Segunda-Feira' nos polos têxteis britânicos.",
            "A eliminação das sanções punitivas no chão de fábrica, visto que o relógio servia unicamente como um instrumento pedagógico voluntário para os artesãos.",
            "O retorno às formas medievais de cooperação corporativa, nas quais patrões e trabalhadores decidiam juntos o início e o término da atividade produtiva."
        ],
        "A",
        "- **Etapa 1:** Analisar a tese central de Thompson: o relógio mecânico deixou de ser um mero mostrador de horas para transformar-se no dispositivo disciplinar central do capitalismo industrial.\n- **Etapa 2:** Identificar a ruptura com os ritmos tradicionais: substituição do tempo natural das tarefas pelo tempo cronometrado e monetizado ('tempo é dinheiro'), onde qualquer pausa era punida como desídia e desperdício de capital.\n- **Etapa 3:** Concluir que a disciplinarização temporal visava converter o organismo vivo do trabalhador em um dispositivo dócil, sincronizado perfeitamente com a engrenagem ininterrupta da máquina a vapor."
    ),
    # Q42 (B)
    (
        "Examine o trecho clássico d'*O Capital* de Karl Marx sobre a maquinaria moderna:\n\n'No artesanato e na manufatura, o trabalhador serve-se da ferramenta; na fábrica, ele serve à máquina. Ali, parte dele o movimento do instrumento de trabalho; aqui, ele tem de acompanhar o movimento da máquina. Na manufatura, os trabalhadores são membros de um mecanismo vivo. Na fábrica, existe um mecanismo morto, independente deles, e os operários são acoplados a ele como apêndices vivos.'\n(MARX, Karl. O Capital, Livro I, Capítulo XIII. Adaptado).\n\nA partir da distinção conceitual formulada por Marx, a transição para a maquinofatura significou que:",
        [
            "O trabalhador conquistou a soberania plena sobre as ferramentas mecânicas, transformando as máquinas em cooperativas sob comando democrático operário.",
            "A inversão da relação homem-ferramenta degradou o operário a mero apêndice desumanizado de um aparato tecnológico mecânico que dita o ritmo e o conteúdo de sua atividade vital.",
            "A produção fabril aboliu a divisão social do trabalho ao exigir que cada operário executasse pessoalmente o projeto e a montagem integral de cada peça têxtil.",
            "As máquinas livraram a classe trabalhadora de qualquer esforço físico, reduzindo as jornadas para quatro horas de trabalho voluntário por semana.",
            "O processo produtivo fabril resgatou o caráter criativo do artesanato medieval, tornando a labuta diária uma atividade prazerosa e libertadora."
        ],
        "B",
        "- **Etapa 1:** Compreender a formulação marxiana da alienação tecnológica: a passagem da ferramenta (conduzida pela mão do artífice) para a máquina moderna (autônoma e alimentada pelo vapor).\n- **Etapa 2:** Observar a inversão radical e prática no processo produtivo: o operário não conduz o processo, mas é subordinado à máquina como uma peça acoplada e substituível de sua engrenagem motora.\n- **Etapa 3:** Concluir que a maquinaria sob a lógica capitalista expropriou o saber do trabalhador, esvaziando o sentido criativo do trabalho e gerando a alienação material em sua forma mais acabada."
    ),
    # Q43 (C)
    (
        "Analise o relato do industrial e reformador social Robert Owen perante o Parlamento britânico em 1816:\n\n'Crianças de sete e oito anos de idade são levadas às fábricas nas horas mais frias da madrugada. Elas trabalham doze, catorze e até dezesseis horas por dia em salas com temperaturas de oitenta graus Fahrenheit, respirando ar empesteado de poeira e fiapos. Como podemos esperar que seres humanos criados sob tal flagelo físico e moral sobrevivam ou se tornem cidadãos úteis à nação?'\n(OWEN, Robert. Atas Parlamentares Britânicas, 1816. Adaptado).\n\nO debate sobre a regulamentação do trabalho infantil na primeira metade do século XIX na Inglaterra revela que a exploração sistemática de menores era sustentada pela:",
        [
            "Determinação das ordens religiosas em garantir que todas as crianças abandonassem a escola formal para aprender ofícios militares marítimos.",
            "Exigência expressa dos próprios sindicatos de trabalhadores para que os filhos substituíssem seus pais na condução das máquinas mais pesadas.",
            "Lógica concorrencial do livre-mercado da época, onde a busca desenfreada por barateamento de custos salariais colocava a proteção biológica das crianças abaixo da lucratividade do capital.",
            "Necessidade geopolítica de abastecer a Marinha Real com jovens especializados na queima de carvão mineral durante os combates navais.",
            "Inexistência de máquinas mecânicas capazes de operar sem a interferência manual exclusiva de indivíduos de baixa estatura corporal."
        ],
        "C",
        "- **Etapa 1:** Compreender o contexto socioeconômico da Revolução Industrial inicial: hegemonia da ideologia do liberalismo econômico radical e ausência inicial de qualquer legislação social protetiva.\n- **Etapa 2:** Analisar a função econômica do trabalho infantil para a burguesia fabril: salários ínfimos, extrema submissão disciplinar e facilidade corporal de locomoção entre máquinas perigosas.\n- **Etapa 3:** Concluir que a superexploração de menores era o resultado direto da busca de lucros máximos em um mercado autorregulado que tratava o ser humano como insumo produtivo descartável."
    ),
    # Q44 (D)
    (
        "Considere o seguinte trecho sobre a mobilização cartista de 1838:\n\n'A Carta do Povo continha as sementes de uma revolução política sem derramamento de sangue. Ao reivindicar o sufrágio universal, o voto secreto e o fim do censo patrimonial para os deputados, a classe trabalhadora compreendeu que suas dores materiais no chão da fábrica só seriam debeladas quando o poder de legislar fosse arrancado do monopólio exclusivo dos nobres e industriais.'\n(HOBSBAWM, Eric. A Era das Revoluções. Adaptado).\n\nA centralidade das bandeiras políticas no Movimento Cartista derivava da percepção operária de que:",
        [
            "As greves econômicas isoladas e a quebra de máquinas eram suficientes para extinguir todas as injustiças sociais sem alterar a estrutura do Estado.",
            "A conquista de direitos políticos era irrelevante, devendo os trabalhadores focar unicamente na fundação de cooperativas de consumo nas paróquias rurais.",
            "O Parlamento britânico já pertencia majoritariamente aos operários das fábricas têxteis desde as reformas da Revolução Gloriosa de 1688.",
            "A legislação trabalhista protetiva e a justiça social dependiam da conquista do poder político e da transformação da representação parlamentar do Estado.",
            "O sufrágio universal masculino restauraria o absolutismo teocrático dos reis da Idade Média, eliminando a propriedade privada."
        ],
        "D",
        "- **Etapa 1:** Identificar o salto qualitativo da consciência política operária: superação da ação direta isolada (ludismo) em direção à luta política estruturada de massas (cartismo).\n- **Etapa 2:** Compreender a conexão entre poder político e legislação material: os operários perceberam que os industriais usavam o Parlamento para aprovar leis repressivas (como os Combination Acts) e barrar direitos trabalhistas.\n- **Etapa 3:** Concluir que o Cartismo colocou a democratização do sufrágio no centro da disputa, entendendo o direito de votar e ser votado como alavanca indispensável para a conquista da cidadania social e dos direitos laborais."
    ),
    # Q45 (E)
    (
        "Analise o trecho de Friedrich Engels em 'A Situação da Classe Trabalhadora na Inglaterra' (1845):\n\n'Em Manchester, a vida não vale nada para a burguesia. As ruas onde vivem os operários não têm calçamento nem esgoto; os dejetos acumulam-se sob o sol; o rio Irwell corre negro como piche, exalando miasmas insuportáveis. O operário é lançado nesse inferno físico e social para adoecer de febre tifoide ou cólera, enquanto o capitalista recolhe os frutos de seu sangue.'\n(ENGELS, Friedrich. A Situação da Classe Trabalhadora na Inglaterra. Adaptado).\n\nA descrição engelsiana articula degradação urbana e luta de classes, demonstrando que as epidemias nas metrópoles industriais do século XIX constituíam:",
        [
            "Fenômenos de origem exclusivamente climática que atingiam com idêntica intensidade e letalidade tanto os nobres latifundiários quanto os operários dos cortiços.",
            "Uma consequência imprevisível e inevitável de qualquer avanço tecnológico, desprovida de qualquer relação com a distribuição desigual de riquezas.",
            "Uma invenção fantasiosa da imprensa francesa com o objetivo de desvalorizar as ações das companhias ferroviárias britânicas na bolsa de Londres.",
            "O resultado exclusivo do desleixo dos próprios trabalhadores, que se recusavam terminantemente a utilizar as redes de saneamento público fornecidas pelo Estado.",
            "Uma manifestação visível da violência estrutural e da segregação de classe, em que a acumulação de lucros gerava a produção social da doença e a redução da vida dos trabalhadores."
        ],
        "E",
        "- **Etapa 1:** Analisar o método de Engels: correlacionar dados empíricos de saúde pública, geografia urbana e estrutura socioeconômica na primeira cidade industrial do mundo.\n- **Etapa 2:** Observar a distribuição desigual da insalubridade e da mortalidade: cólera e tifo não eram neutros, mas flagelos concentrados nos bairros operários sem saneamento, onde a água era contaminada e a alimentação deficitária.\n- **Etapa 3:** Concluir que Engels descortinou o elo direto entre a exploração econômica no local de trabalho e a degradação sanitária no espaço de reprodução da vida proletária."
    ),
    # Q46 (A)
    (
        "Considere o texto a seguir sobre o impacto das leis de cercamento:\n\n'O cercamento dos campos não foi apenas uma transformação agronômica; foi a cirurgia social violenta que separou o produtor direto de seus meios de produção. Privado da terra comunal, o camponês inglês foi esvaziado de suas bases materiais de subsistência e projetado no mercado como trabalhador assalariado faminto.'\n(POLANYI, Karl. A Grande Transformação. Adaptado).\n\nSob o prisma da economia política clássica e de sua crítica, o processo histórico dos 'Enclosures' foi indispensável para a industrialização porque:",
        [
            "Criou simultaneamente uma gigantesca massa de mão de obra desprovida de meios de vida para alimentar as fábricas e concentrou a propriedade fundiária para o abastecimento agropecuário fabril.",
            "Permitiu a fundação de comunas camponesas autogeridas que passaram a controlar democraticamente o Parlamento de Londres.",
            "Impediu que os latifundiários utilizassem as terras rurais para a produção de matérias-primas como a lã e o couro.",
            "Transformou todos os servos feudais britânicos em banqueiros prósperos do Banco da Inglaterra.",
            "Aboliu completamente a propriedade privada da terra no Reino Unido, transferindo o solo para a coroa absolutista."
        ],
        "A",
        "- **Etapa 1:** Compreender a dupla função estrutural dos cercamentos dos campos (Enclosure Acts): mercantilização do solo rural e expulsão massiva das populações camponesas.\n- **Etapa 2:** Identificar a gênese da relação salarial capitalista: indivíduos 'duplamente livres' (livres da servidão feudal jurídica, mas desprovidos de qualquer meio de produção ou terra para plantar).\n- **Etapa 3:** Concluir que essa expropriação forçada forneceu o contingente humano indispensável (o exército industrial de reserva) para a expansão fabril das cidades e permitiu a produção em larga escala de lã para o setor têxtil."
    ),
    # Q47 (B)
    (
        "Examine o seguinte relato documental de um comando de tecelões em 1812:\n\n'Nós juramos por nossa honra e por nossas famílias que não descansaremos enquanto não destruirmos o último tear a vapor que nos condena à fome. O General Ludd comanda a noite. O ferro e o fogo que eles usam para nos matar serão as armas que usarão contra as máquinas do tirano.'\n(Manifesto Ludista em Nottingham, 1812. Adaptado).\n\nA leitura analítica do manifesto operário acima, articulada ao contexto de criminalização dos sindicatos pelos Combination Acts, atesta que o Ludismo representou:",
        [
            "Uma conspiração patrocinada pelos latifundiários ingleses para impedir o avanço de qualquer forma de ferrovia no interior da ilha.",
            "Uma forma extrema e desesperada de resistência de classe e de autodefesa econômica de artífices qualificados em face da rápida precarização material de sua existência.",
            "Um movimento pacifista inspirado em princípios de não-violência e desobediência civil que rejeitava qualquer dano patrimonial.",
            "Um levante militar comandado por oficiais do Exército prussiano interessados em saquear os cofres municipais de Yorkshire.",
            "Um rito comemorativo tradicional da colheita agrícola que celebrava a quebra cerimonial de arados velhos de madeira."
        ],
        "B",
        "- **Etapa 1:** Contextualizar o ambiente legal da época: vigência dos Combination Acts (proibição absoluta de greves e sindicatos), impossibilitando negociações institucionais pacíficas.\n- **Etapa 2:** Compreender a lógica de sobrevivência do trabalhador: o tear mecânico reduzia salários em mais de 70% e lançava famílias de mestres artesãos no desemprego e na fome imediata.\n- **Etapa 3:** Concluir que a ação direta e a destruição deliberada dos maquinários funcionavam como autodefesa coletiva armada, coagindo os patrões a reverter rebaixamentos salariais sob o risco de perda material de seus investimentos."
    ),
    # Q48 (C)
    (
        "Analise a relação entre o desenvolvimento das máquinas térmicas a vapor e as transformações espaciais da urbanização industrial. A substituição definitiva da roda d'água pelo motor a vapor permitiu que os donos de teares:",
        [
            "Descentralizassem a produção, enviando pequenas ferramentas de mão para os lares rurais isolados na Escócia.",
            "Fixassem as oficinas fabris unicamente nas proximidades imediatas de geleiras alpinas para manter os tecidos refrigerados.",
            "Superassem as restrições impostas pela geografia fluvial, instalando plantas fabris gigantescas nos nós de transporte das grandes cidades onde a oferta de trabalho era abundante.",
            "Operassem sem utilizar qualquer tipo de combustível mineral ou fóssil durante todo o ano letivo.",
            "Transferissem todo o processo de manufatura para caravanas marítimas itinerantes no oceano Pacífico."
        ],
        "C",
        "- **Etapa 1:** Analisar as limitações geográficas da energia hidráulica (rodas d'água e moinhos): dependência de corredeiras fluviais, sazonalidade das cheias e secas, e isolamento espacial em vales remotos.\n- **Etapa 2:** Avaliar o salto espacial proporcionado pelo motor a vapor de Watt: funcionamento ininterrupto alimentado por carvão, independente de fatores climáticos ou proximidade de leitos de rios.\n- **Etapa 3:** Concluir que o vapor viabilizou a concentração geográfica sem precedentes do capital e do trabalho nas grandes cidades industriais (Manchester, Leeds, Birmingham), convertendo os centros urbanos em complexos fabris densamente habitados."
    ),
    # Q49 (D)
    (
        "Observe o gráfico mental sobre as etapas da divisão técnica do trabalho na transição manufatura-maquinofatura:\n\n1. Oficina Artesanal: O artífice concebe, corta o couro, costura e dá o acabamento ao sapato.\n2. Manufatura: Vinte operários reúnem-se; um corta, outro fura, outro cola, outro costura.\n3. Maquinofatura: Uma prensa mecânica corta e cola a sola; o operário apenas insere o material e remove a peça pronta.\n\nA consequência intelectual e social dessa evolução para a classe trabalhadora foi:",
        [
            "O aumento da exigência de formação acadêmica e filosófica para todos os trabalhadores do setor produtivo.",
            "A erradicação definitiva da hierarquia de comando e das diferenças de salário entre diretores e auxiliares.",
            "A recuperação do controle artístico e do prazer criativo do operário sobre a peça terminada.",
            "A fragmentação radical do saber fazer operário, que perde a compreensão global do processo e torna-se facilmente substituível no mercado de trabalho.",
            "A conversão de todos os funcionários das linhas de montagem em proprietários formais das patentes industriais."
        ],
        "D",
        "- **Etapa 1:** Acompanhar a perda progressiva de autonomia do trabalhador: no artesanato, o mestre domina o ofício completo; na manufatura, o processo é decomposto em gestos parciais manuais.\n- **Etapa 2:** Analisar a consumação desse processo na maquinofatura: o conhecimento do processo produtivo é transferido para a máquina e para os manuais de engenharia, desqualificando o operário.\n- **Etapa 3:** Concluir que a desqualificação do trabalho fragiliza o poder de barganha do trabalhador, tornando-o facilmente descartável e intercambiável perante a gerência fabril."
    ),
    # Q50 (E)
    (
        "Considere o texto a seguir sobre o Realismo literário vitoriano:\n\n'Em Tempos Difíceis, Dickens apresenta Coketown como a cidade triunfante do cálculo e do fato utilitário. Tudo ali é medido, pesado e monetizado; as pessoas são denominadas as \"mãos\", e as chaminés soltam serpentes de fumaça que nunca se desenrolam. A imaginação e o sentimento foram banidos em nome da rentabilidade do carvão.'\n(DICKENS, Charles. Tempos Difíceis. Adaptado).\n\nA obra de Dickens converte-se em documento histórico fundamental para a compreensão da Revolução Industrial porque:",
        [
            "Exalta a ideologia utilitarista da burguesia e defende que as crianças operárias deveriam ter suas jornadas ampliadas para vinte horas.",
            "Constitui um manual técnico que explica minuciosamente o funcionamento das válvulas dos motores de alta pressão de James Watt.",
            "Retrata fielmente a história militar das guerras entre a Inglaterra e o império da China pelo comércio do chá.",
            "Demonstra que o modelo econômico da fábrica eliminou todas as formas de sofrimento social ao transformar a Grã-Bretanha em um paraíso terrestre.",
            "Expõe a crítica humanista e estética contra a coisificação do ser humano e a devastação social promovidas pela ideologia do industrialismo utilitário."
        ],
        "E",
        "- **Etapa 1:** Compreender o papel da literatura como fonte e representação histórica no século XIX: o Realismo Crítico de Dickens como contraposição à frieza da economia política burguesa.\n- **Etapa 2:** Observar os elementos denunciados na cidade ficcional de Coketown: desfiguração da paisagem natural, ar irrespirável, mecanização da vida e redução dos indivíduos a meras 'mãos' descartáveis.\n- **Etapa 3:** Concluir que a criação dickensiana expressou as angústias morais de uma época em que o culto cego ao lucro material ameaçava aniquilar a dignidade e a sensibilidade humanas."
    ),
    # Q51 (A)
    (
        "Analise a seguinte reflexão sociológica sobre a formação da classe operária:\n\n'A classe operária não surgiu como o sol às nove da manhã; ela se formou em sua própria luta. A experiência comum da exploração, a memória dos cercamentos, a solidariedade nas tabernas e a dor compartilhada nas fiações forjaram a consciência de classe do proletariado britânico.'\n(THOMPSON, E. P. A Formação da Classe Operária Inglesa. Adaptado).\n\nA partir da concepção thompsoniana, a 'formação da classe operária' deve ser compreendida historicamente como:",
        [
            "Um processo dinâmico de auto-organização cultural, social e política, no qual a classe faz-se a si própria através de lutas, valores e solidariedades compartilhadas, e não como mera categoria econômica estática.",
            "Um produto mecânico exclusivo da invenção do motor a vapor, sem qualquer agência ativa ou participação consciente dos próprios trabalhadores.",
            "Uma criação voluntária da aristocracia e da monarquia parlamentar para organizar festividades cívicas nos fins de semana.",
            "Um fenômeno estritamente militarizado no qual o Estado imperial recrutava forçadamente operários para tripular navios de guerra.",
            "Uma categoria jurídica imposta por decretos papais vindos de Roma para harmonizar as classes sociais na Europa Ocidental."
        ],
        "A",
        "- **Etapa 1:** Compreender a ruptura de Thompson com o determinismo econômico simplista: classe não é uma 'coisa' ou uma mera engrenagem estática do sistema produtivo.\n- **Etapa 2:** Analisar os elementos formadores da consciência operária: tradições comunitárias, rituais leigos, experiências compartilhadas de dor, motins e redes de socorro mútuo.\n- **Etapa 3:** Concluir que a classe trabalhadora construiu sua identidade histórica ativa (agência humana) através do confronto cotidiano e organizado contra o patronato e a disciplina fabril."
    ),
    # Q52 (B)
    (
        "Considere as disposições do 'Factory Act' de 1833 aprovado pelo Parlamento britânico sob intensa pressão popular e após o impacto do Relatório Sadler. A novidade histórica dessa legislação residiu em:",
        [
            "Abolir completamente a propriedade privada de todas as indústrias têxteis inglesas e entregá-las a sindicatos operários.",
            "Instituir a primeira regulamentação estatal limitando o trabalho infantil (proibindo menores de nove anos nas fiações) e criando inspetores públicos para fiscalizar as fábricas.",
            "Autorizar que crianças a partir de quatro anos trabalhassem durante as vinte e quatro horas do dia sem interrupções.",
            "Determinar o fechamento de todas as escolas primárias da Grã-Bretanha para que a juventude se dedicasse exclusivamente ao trabalho fabril.",
            "Exigir que todos os industriais do Reino Unido pagassem o mesmo salário a homens, mulheres e crianças indistintamente."
        ],
        "B",
        "- **Etapa 1:** Analisar o contexto histórico: comoção provocada pelos inquéritos parlamentares de Sadler que expuseram a brutalidade contra menores nos distritos industriais.\n- **Etapa 2:** Identificar as disposições centrais do Factory Act de 1833: proibição do emprego de menores de 9 anos no setor têxtil, limitação para 8 horas diárias de trabalho para crianças de 9 a 13 anos e obrigatoriedade de duas horas diárias de escola.\n- **Etapa 3:** Reconhecer que, apesar de suas limitações e burlas patronais, a lei foi pioneira ao instaurar a inspeção governamental sobre o espaço fabril, rompendo o dogma do absolutismo patronal irrestrito."
    ),
    # Q53 (C)
    (
        "Analise a conexão geopolítica entre a Revolução Industrial na Inglaterra e o sistema escravista nas Américas durante o século XIX. O crescimento explosivo da indústria têxtil em Manchester teve como efeito direto:",
        [
            "A abolição espontânea da escravidão em todas as colônias e nações americanas nos primeiros anos do século XIX.",
            "A desativação completa de todas as lavouras de algodão no sul dos Estados Unidos em razão da falta de compradores europeus.",
            "O revigoramento e a expansão monumental da escravidão negra no Sul dos Estados Unidos para abastecer as fábricas britânicas com algodão cru em larga escala.",
            "A emigração em massa de escravizados americanos para trabalhar como diretores de fábricas na cidade de Birmingham.",
            "O cancelamento de todas as rotas de comércio marítimo no oceano Atlântico pela Marinha britânica."
        ],
        "C",
        "- **Etapa 1:** Compreender a cadeia global de suprimentos da Primeira Revolução Industrial: o setor têxtil britânico dependia massivamente da matéria-prima do algodão cru.\n- **Etapa 2:** Observar a origem do insumo: o Sul dos Estados Unidos estruturou seu modelo agroexportador escravista ('Rei Algodão') para abastecer a voracidade das fábricas inglesas.\n- **Etapa 3:** Concluir que a modernização fabril mecanizada da Europa industrial não extinguiu o trabalho compulsório arcaico, mas potencializou a exploração da escravidão negra nas plantations do Novo Mundo."
    ),
    # Q54 (D)
    (
        "Ao examinar a tese de Karl Marx sobre a 'Mais-Valia Relativa', identifique o mecanismo pelo qual a introdução acelerada de maquinários modernos permite ao capitalista ampliar seus lucros:",
        [
            "Estendendo o horário de trabalho noturno até completar vinte e duas horas consecutivas diárias.",
            "Obrigando os trabalhadores a trazer suas próprias ferramentas manuais de suas residências rurais.",
            "Distribuindo gratuitamente aos operários cotas de ações das empresas mineradoras de carvão.",
            "Elevando a produtividade do trabalho através da inovação técnica, barateando as mercadorias de subsistência e reduzindo o tempo de trabalho necessário para cobrir o salário.",
            "Reduzindo a produção física de peças para gerar escassez artificial de tecidos no comércio exterior."
        ],
        "D",
        "- **Etapa 1:** Distinguir mais-valia absoluta (baseada na extensão do dia de trabalho) de mais-valia relativa (baseada no aumento da força produtiva do trabalho por inovação técnica).\n- **Etapa 2:** Compreender a mecânica do processo: ao introduzir máquinas mais rápidas e eficientes, barateia-se o custo dos bens consumidos pela classe trabalhadora (roupas, alimentos, ferramentas).\n- **Etapa 3:** Concluir que a redução do valor dos meios de subsistência encurta a parcela da jornada destinada a repor o valor do salário, ampliando correspondentemente a parcela de tempo de trabalho não pago apropriada pelo capitalista."
    ),
    # Q55 (E)
    (
        "Considere o seguinte trecho da 'Carta do Povo' (1838) sobre o sufrágio universal masculino:\n\n'O bem comum exige que a voz de todo homem que contribui com seu trabalho e seus impostos para a sustentação do Estado seja ouvida na escolha dos governantes. Um Parlamento eleito exclusivamente pelos ricos legislará invariavelmente para preservar os privilégios dos ricos e perpetuar a opressão dos pobres.'\n(Associação dos Trabalhadores de Londres. Carta do Povo, 1838. Adaptado).\n\nA fundamentação cartista articulava os conceitos iluministas de soberania popular com a crítica à ordem econômica industrial, demonstrando que:",
        [
            "Os operários pretendiam manter o voto restrito aos nobres proprietários de grandes lavouras de trigo.",
            "A classe trabalhadora rejeitava as eleições e exigia a restauração de governos monárquicos vitalícios sem assembleias.",
            "A representação política censitária garantia a justa igualdade de direitos e a imparcialidade dos julgamentos judiciais.",
            "O direito de voto devia ser exercido exclusivamente em praças abertas, sem necessidade de sigilo ou privacidade.",
            "A exclusão política das maiorias operárias sustentava a dominação econômica da burguesia e bloqueava a justiça distributiva."
        ],
        "E",
        "- **Etapa 1:** Analisar o conteúdo programático da Carta do Povo: universalização do sufrágio masculino, voto secreto, abolição de barreiras de renda para candidatos e mandatos anuais.\n- **Etapa 2:** Observar a crítica estrutural: o Parlamento censitário era o braço legislativo da classe patronal, formulando leis de classe para blindar a propriedade e sufocar manifestações operárias.\n- **Etapa 3:** Concluir que o Cartismo afirmava o caráter indissociável entre democracia política e justiça social, postulando que sem a soberania eleitoral da classe operária as leis sempre perpetuariam a exploração e a miséria social."
    ),
    # Q56 (A)
    (
        "Analise o quadro comparativo sobre as transformações demográficas e sanitárias na Inglaterra durante a industrialização:\n\n| Período | Indicador Operário (Manchester/Liverpool) | Indicador Aristocrático Rural |\n| :--- | :--- | :--- |\n| Década de 1840 | Expectativa média de vida: 17 a 19 anos | Expectativa média de vida: 38 a 42 anos |\n| Década de 1840 | Mortalidade infantil antes dos 5 anos: > 50% | Mortalidade infantil antes dos 5 anos: < 15% |\n\nA disparidade abissal nos indicadores de longevidade e mortalidade exposta no quadro reflete:",
        [
            "A brutal desigualdade material na distribuição dos custos da industrialização, onde a riqueza acumulada pela elite contrastava com o colapso biológico e sanitário imposto à classe trabalhadora nos bairros fabris.",
            "A superioridade genética natural e racial dos nobres latifundiários ingleses perante os camponeses e artesãos da cidade.",
            "A recusa dos operários industriais em aceitar vacinas e tratamentos médicos gratuitos oferecidos pela rainha da Inglaterra.",
            "O impacto insignificante das condições de moradia e saneamento sobre a saúde das populações durante a era vitoriana.",
            "A ocorrência de conflitos armados contínuos nas ruas de Manchester que eliminavam dezenas de milhares de jovens em batalhas diárias."
        ],
        "A",
        "- **Etapa 1:** Interpretar os dados empíricos do quadro: mortalidade infantil que superava metade dos nascimentos operários e expectativa de vida média inferior a vinte anos nos distritos industriais.\n- **Etapa 2:** Analisar os determinantes sociais da saúde: jornadas de até 16 horas, poeiras tóxicas, ausência de água tratada, cólera epidêmica e desnutrição crônica.\n- **Etapa 3:** Concluir que os dados estatísticos evidenciam que o avanço espetacular das forças produtivas e dos lucros capitalistas assentou-se sobre a destruição precoce dos corpos da classe trabalhadora."
    ),
    # Q57 (B)
    (
        "A respeito das reações patronais contra a legalização das Trade Unions após a revogação dos Combination Acts em 1824, as associações industriais britânicas adotaram expedientes de controle privado. Um dos mais temidos era o 'documento' (the document), que consistia em:",
        [
            "Um contrato que assegurava participação nos lucros da empresa caso o operário ingressasse no sindicato da categoria.",
            "Uma declaração escrita que o trabalhador era coagido a assinar sob ameaça de demissão, jurando que não pertencia nem ingressaria em nenhuma associação sindical.",
            "Um passe livre que permitia ao tecelão viajar gratuitamente por todas as linhas férreas do Reino Unido.",
            "Uma recomendação formal do sindicato para que os membros da entidade assumissem a chefia de departamentos nas fábricas.",
            "Um diploma universitário de mérito concedido aos operários que realizassem cursos de filosofia política."
        ],
        "B",
        "- **Etapa 1:** Analisar a resistência patronal à revogação dos Combination Acts: mesmo com a permissão formal da lei, os industriais recusavam-se a negociar com sindicatos.\n- **Etapa 2:** Identificar os mecanismos extrajudiciais patronais: adoção da lista negra (blacklists) e do temido 'the document' (o termo de desfiliação compulsória).\n- **Etapa 3:** Reconhecer que o operário que se recusasse a assinar o juramento anti-sindical era imediatamente dispensado e tinha seu nome repassado a todos os industriais da região, sendo banido do emprego fabril."
    ),
    # Q58 (C)
    (
        "Considere o texto a seguir sobre o papel das invenções mecânicas no setor têxtil britânico:\n\n'A lançadeira volante de John Kay desequilibrou a tecelagem: tecia-se tão rápido que faltavam fios. A Spinning Jenny de Hargreaves e o tear hidráulico de Arkwright vieram responder a esse gargalo, inundando as oficinas com novelos finos e baratos. A técnica não surge do vazio; é o parto forçado pelas contradições do mercado em expansão.'\n(HOBSBAWM, Eric. Da Revolução Industrial Inglesa ao Imperialismo. Adaptado).\n\nA dinâmica técnica descrita por Hobsbawm evidencia que a sequência de inovações da Primeira Revolução Industrial resultou de:",
        [
            "Iniciativas isoladas de filósofos da corte que projetavam máquinas para enfeitar os jardins dos palácios reais em Londres.",
            "Um planejamento centralizado e unificado executado por ministérios estatais da França napoleônica.",
            "Um encadeamento cumulativo de desafios práticos na produção, em que um salto técnico em uma etapa forçava avanços nas etapas antecedentes e subsequentes para superar gargalos produtivos.",
            "Uma determinação expressa do Parlamento britânico que proibia a produção de tecidos sem o uso de motores térmicos alemães.",
            "Acordos corporativos com as guildas de artesãos italianos que doaram todas as patentes de tecelagem à monarquia inglesa."
        ],
        "C",
        "- **Etapa 1:** Compreender a lógica de encadeamento técnico ('desafios e respostas') na industrialização: cada inovação em um setor gera desequilíbrio estrutural nas fases vizinhas da cadeia de produção.\n- **Etapa 2:** Analisar a cadeia têxtil: a lançadeira volante acelerou a tecelagem, gerando escassez de fios; os novos fusos mecânicos (Jenny e Water Frame) multiplicaram os fios, exigindo a mecanização do tear final.\n- **Etapa 3:** Concluir que a tecnologia industrial foi o produto histórico de pressões mercantis concretas e de gargalos materiais, e não um raio de genialidade isolado desvinculado das demandas econômicas."
    ),
    # Q59 (D)
    (
        "Analise a influência das transformações da Primeira Revolução Industrial sobre o pensamento econômico clássico de Adam Smith em 'A Riqueza das Nações' (1776). O exemplo célebre da 'fábrica de alfinetes' utilizado por Smith demonstrava:",
        [
            "A superioridade produtiva do artesanato familiar isolado em comparação com as oficinas mecanizadas.",
            "A necessidade urgente de proibir qualquer tipo de comércio marítimo entre as nações do Atlântico.",
            "O perigo iminente de utilizar ferramentas de ferro fundido na confecção de pequenos artefatos domésticos.",
            "O extraordinário aumento de produtividade e riqueza gerado pela divisão social e técnica minuciosa do trabalho no interior do processo produtivo.",
            "A conveniência econômica de abolir a moeda metálica e retornar ao sistema de trocas diretas de mercadorias."
        ],
        "D",
        "- **Etapa 1:** Analisar o exemplo clássico de Adam Smith em A Riqueza das Nações (1776): um único artesão isolado mal conseguiria confeccionar vinte alfinetes por dia.\n- **Etapa 2:** Observar a divisão do trabalho na oficina: um operário estica o arame, outro corta, outro afia a ponta, outro molda a cabeça do alfinete, gerando milhares de unidades diárias.\n- **Etapa 3:** Concluir que Smith colocou a divisão técnica do trabalho e a especialização das tarefas como a fonte primordial do salto de produtividade e da acumulação de riqueza nas nações capitalistas modernas."
    ),
    # Q60 (E)
    (
        "Considere a hipótese teórica formulada por historiadores contemporâneos a respeito do legado social do século da industrialização:\n\n'A Revolução Industrial não foi apenas a vitória do vapor e do ferro; foi a arena onde nasceu a política democrática moderna. Sem a fumaça de Manchester, não teríamos a Carta do Povo; sem as greves das fiações, não existiriam direitos sociais ou jornadas limitadas de trabalho. A cidadania contemporânea foi arrancada nos galpões e praças do século XIX.'\n(HOBSBAWM, Eric. A Era das Revoluções. Adaptado).\n\nA partir da análise do autor, conclui-se que o impacto de longo prazo da Primeira Revolução Industrial sobre a sociedade ocidental:",
        [
            "Consistiu unicamente em enriquecer a burguesia fabril sem deixar qualquer legado político para as gerações posteriores.",
            "Extinguiu a participação popular na política ao entregar todas as decisões estatais aos conselhos de administração das grandes indústrias.",
            "Resultou no restabelecimento do feudalismo agrário e na extinção de todas as cidades populosas no continente europeu.",
            "Impediu que a classe trabalhadora formulasse ideias democráticas, limitando suas reivindicações à quebra sistemática de máquinas industriais.",
            "Forjou a arena histórica em que a classe trabalhadora, ao lutar contra a brutalidade da exploração fabril, conquistou direitos civis, sindicais e políticos fundamentais para a democracia contemporânea."
        ],
        "E",
        "- **Etapa 1:** Analisar o alcance histórico da Revolução Industrial para além do aspecto meramente tecnológico e produtivo: a gestação da classe operária e do conflito social moderno.\n- **Etapa 2:** Observar as formas de resistência e conquista: da autodefesa do ludismo à conquista das Trade Unions, do Cartismo democrático às primeiras leis trabalhistas (como o Factory Act de 1833 e a Lei das Dez Horas de 1847).\n- **Etapa 3:** Concluir que a cidadania social, a regulamentação do trabalho e os direitos democráticos universais foram construções históricas conquistadas através da mobilização da classe trabalhadora diante das contradições do capitalismo fabril."
    )
]

def generate_full_markdown():
    all_questions = basic_list + inter_list + diff_list
    assert len(all_questions) == 60, f"Total deve ser 60, temos {len(all_questions)}"
    
    gabaritos = [q[2] for q in all_questions]
    counts = collections.Counter(gabaritos)
    print("Total de questões:", len(all_questions))
    print("Contagem de gabaritos:", counts)
    
    max_streak = 1
    cur_streak = 1
    for i in range(1, len(gabaritos)):
        if gabaritos[i] == gabaritos[i-1]:
            cur_streak += 1
            if cur_streak > max_streak:
                max_streak = cur_streak
        else:
            cur_streak = 1
    print("Maior repetição consecutiva:", max_streak)
    assert max_streak <= 1, f"Streak máximo violado: {max_streak}"
    assert all(counts[k] == 12 for k in 'ABCDE'), f"Desbalanceamento de gabarito: {counts}"
    
    pedant_patterns = [
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
        r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
        r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
        r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
        r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
        r'\bpropedêutic\w*\b', r'\bvernáculo\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b',
        r'\baqueloutro\w*\b', r'\bprecípu[oa]s?\b', r'\bdestarte\b', r'\bsupracitad[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bassertiva\w*\b', r'\bmormente\b',
        r'\bno tocante a\b', r'\bdirimir\b', r'\bensejar\b', r'\bauferir\b'
    ]
    for q_idx, (enun, opts, gab, resol) in enumerate(all_questions, 1):
        full_text = f"{enun} {' '.join(opts)} {resol}"
        for pat in pedant_patterns:
            m = re.search(pat, full_text, re.IGNORECASE)
            if m:
                raise ValueError(f"ERRO: Palavra pedante detectada na Questão {q_idx}: '{m.group(0)}'")
                
    slug_objeto = "em-his-c18-primeira-revolucao-industrial-maquinofatura-proletariado"
    
    lines = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "A Grande Transformação Produtiva na Inglaterra do Século XVIII: Da Oficina Artesanal e Manufatura à Maquinofatura Têxtil Movida a Vapor; A Lei de Cercamento dos Campos (Enclosure Acts) e o Êxodo Rural em Massa; A Disciplinarização Fabril: O Relógio como Ditador do Tempo, A Separação entre Trabalho Intelectual e Execução Mecânica; A Condição Operária Brutal: Jornadas de 14 a 16 Horas, Emprego Massivo e Mal Pago de Mulheres e Crianças; As Primeiras Reações: O Ludismo (Destruição das Máquinas) e o Movimento Cartista."',
        'ebook_fonte: "em-his-c18-primeira-revolucao-industrial-maquinofatura-proletariado.md"',
        'habilidades: "EM13CHS202, EM13CHS401, EM13CHS402, EM13CHS404"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — A Primeira Revolução Industrial: Maquinofatura, Divisão do Trabalho e o Nascimento do Proletariado",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    letras = ["a", "b", "c", "d", "e"]
    
    # Nível Básico
    for i, (enun, opts, gab, resol) in enumerate(basic_list, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
    
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(inter_list, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS401 | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(diff_list, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS402 | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução Detalhada:**")
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    lines.append("- DICKENS, Charles. **Tempos Difíceis**. Tradução de Maria do Carmo Cary. São Paulo: Boitempo, 2014.")
    lines.append("- ENGELS, Friedrich. **A Situação da Classe Trabalhadora na Inglaterra**. Tradução de B. A. Schumann. São Paulo: Boitempo, 2008.")
    lines.append("- HOBSBAWM, Eric. **A Era das Revoluções: 1789–1848**. 25. ed. Rio de Janeiro: Paz e Terra, 2010.")
    lines.append("- HOBSBAWM, Eric. **Da Revolução Industrial Inglesa ao Imperialismo**. 5. ed. Rio de Janeiro: Forense Universitária, 2011.")
    lines.append("- MARX, Karl. **O Capital: crítica da economia política (Livro I: O processo de produção do capital)**. São Paulo: Boitempo, 2013.")
    lines.append("- POLANYI, Karl. **A Grande Transformação: as origens políticas e econômicas de nossa época**. Rio de Janeiro: Campus, 2000.")
    lines.append("- THOMPSON, E. P. **A Formação da Classe Operária Inglesa (v. 2: A Maldição de Adão)**. Rio de Janeiro: Paz e Terra, 1987.")
    lines.append("- THOMPSON, E. P. **Costumes em Comum: estudos sobre a cultura popular tradicional**. São Paulo: Companhia das Letras, 1998.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c18.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Rascunho gravado em: {draft_path}")
    
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-18-primeira-revolucao-industrial-maquinofatura-proletariado\ebooks\em-his-c18-primeira-revolucao-industrial-maquinofatura-proletariado-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 18 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)

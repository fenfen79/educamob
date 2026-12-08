# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 53: Evidências da Evolução Biológica - Fósseis, Anatomia, Embriologia e Molecular
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo
    # =========================================================================
    {
        "enunciado": "Os fósseis constituem uma das mais contundentes evidências da evolução biológica porque fornecem:",
        "correta": "Registros materiais diretos de organismos que viveram no passado geológico da Terra e que hoje estão extintos.",
        "distratores": [
            "Provas definitivas de que todas as espécies atuais foram criadas simultaneamente sem modificações.",
            "Amostras de DNA mitocondrial intacto de todas as bactérias que viveram no início do Pré-Cambriano.",
            "Estruturas ósseas idênticas em todos os filos de invertebrados conhecidos na biosfera marinha.",
            "Comprovação de que as mutações genéticas ocorrem pela vontade deliberada dos animais em perigo."
        ],
        "res": "Fósseis são restos (ossos, dentes, conchas) ou vestígios (pegadas, fezes fossilizadas/coprólitos) preservados em rochas sedimentares que documentam a biodiversidade extinta e as transformações corporais."
    },
    {
        "enunciado": "Estruturas anatômicas que compartilham a mesma origem embrionária e plano estrutural básico, embora possam desempenhar funções distintas, são chamadas de:",
        "correta": "Estruturas homólogas (homologias).",
        "distratores": [
            "Estruturas análogas (analogias).",
            "Órgãos vestigiais rudimentares.",
            "Convergências puramente adaptativas.",
            "Mutações somáticas direcionadas."
        ],
        "res": "Homologias refletem ancestralidade comum (mesma origem ontogenética e esquelética básica), como o braço humano, a nadadeira da baleia e a asa do morcego (divergência evolutiva)."
    },
    {
        "enunciado": "Por outro lado, estruturas que desempenham funções biológicas semelhantes (como o voo), mas possuem origens embrionárias e anatômicas totalmente distintas, são denominadas:",
        "correta": "Estruturas análogas (analogias).",
        "distratores": [
            "Estruturas homólogas divergentes.",
            "Órgãos vestigiais ancestrais.",
            "Adaptações de parentesco restrito.",
            "Induções de modificação física pelo uso frequente."
        ],
        "res": "Analogias decorrem de pressões seletivas similares em ambientes semelhantes (convergência evolutiva), como a asa do morcego (mamífero) e a asa da mariposa (inseto), sem origem comum do órgão."
    },
    {
        "enunciado": "O braço humano, a pata dianteira do cavalo, a nadadeira peitoral da baleia e a asa do morcego apresentam organização óssea semelhante (úmero, rádio, ulna, carpo, metacarpo e falanges). Esse é um clássico exemplo de:",
        "correta": "Divergência evolutiva (ou irradiação adaptativa) a partir de um ancestral comum tetrápode.",
        "distratores": [
            "Convergência adaptativa de animais que habitam o mesmo ecossistema florestal.",
            "Adaptação induzida pelo esforço contínuo dos indivíduos em nadar.",
            "Mimetismo defensivo contra predadores carnívoros de topo de cadeia trófica.",
            "Fixismo zoológico em que cada espécie foi criada de forma estática e independente."
        ],
        "res": "A retenção do mesmo arranjo esquelético fundamental, adaptado a funções diversas (manipulação, corrida, natação, voo), comprova a divergência adaptativa de um ancestral comum."
    },
    {
        "enunciado": "A asa de uma ave e a asa de uma borboleta são consideradas órgãos análogos porque:",
        "correta": "Exercem a mesma função (sustentação no voo), mas possuem origens embrionárias e planos estruturais distintos.",
        "distratores": [
            "Possuem o mesmo código genético de vinte aminoácidos e exatamente o mesmo número de cromossomos.",
            "Derivam diretamente de uma única espécie fóssil de réptil marinho que viveu no período Jurássico.",
            "Apresentam ossos de suporte idênticos que se articulam com a cintura escapular no tórax.",
            "São órgãos vestigiais que desaparecerão nas próximas gerações de artrópodes e vertebrados."
        ],
        "res": "A asa da ave tem sustentação óssea interna (membro anterior de tetrápode), enquanto a asa da borboleta é uma expansão membranosa de quitina do exoesqueleto (analogia funcional)."
    },
    {
        "enunciado": "Estruturas anatômicas rudimentares que perderam sua função original em uma determinada espécie, mas que se mantêm desenvolvidas e funcionais em outras espécies aparentadas, são chamadas de:",
        "correta": "Órgãos vestigiais.",
        "distratores": [
            "Órgãos análogos convergentes.",
            "Adaptações direcionadas a um propósito final ativas.",
            "Formas de transição fóssil puras.",
            "Marcadores de recombinação meiótica."
        ],
        "res": "Órgãos vestigiais (como o apêndice cecal e dentes do siso em humanos, ou ossos pélvicos em baleias) são evidências de ancestralidade compartilhada com espécies onde a estrutura é plenamente funcional."
    },
    {
        "enunciado": "A presença transitória de fendas branquiais faríngeas e de cauda pós-anal em embriões de mamíferos, répteis e aves durante o desenvolvimento inicial comprova que:",
        "correta": "Todos os vertebrados descendem de um ancestral comum aquático e compartilham programas genéticos ontogenéticos básicos.",
        "distratores": [
            "Os embriões de mamíferos respiram oxigênio dissolvido na água durante toda a gestação no útero.",
            "A embriologia é um processo aleatório que independe de genes herdados dos genitores.",
            "As aves se transformam em peixes marinhos caso seus ovos sejam mantidos em estufas úmidas.",
            "Os fetos humanos desenvolvem brânquias para nadar contra o fluxo sanguíneo da placenta."
        ],
        "res": "A embriologia comparada demonstra que vertebrados terrestres mantêm em seus genomas genes reguladores do desenvolvimento (como genes Hox) herdados de ancestrais aquáticos com fendas faríngeas."
    },
    {
        "enunciado": "No âmbito das evidências moleculares da evolução, o que o alto grau de similaridade na sequência de aminoácidos da proteína citocromo c entre humanos e chimpanzés indica?",
        "correta": "Maior proximidade filogenética e compartilhamento de um ancestral comum mais recente entre essas duas espécies.",
        "distratores": [
            "Que o chimpanzé descende diretamente do ser humano contemporâneo por clonagem reprodutiva.",
            "Que as duas espécies consomem exatamente os mesmos tipos de frutos e sementes florestais.",
            "Que o citocromo c não participa da respiração aeróbica celular nas células musculares.",
            "Que as mutações na cadeia respiratória são corrigidas por enzimas de restrição bacterianas."
        ],
        "res": "Quanto maior a identidade de aminoácidos em proteínas conservadas (como citocromo c e hemoglobina), menor o tempo decorrido desde a separação do ancestral comum exclusivo."
    },
    {
        "enunciado": "O conceito molecular de 'relógio molecular' baseia-se no princípio de que:",
        "correta": "Mutações neutras em sequências de DNA ou proteínas acumulam-se em taxa relativamente constante ao longo do tempo evolutivo.",
        "distratores": [
            "Os ribossomos celulares contam as horas do dia para acelerar a tradução antes do anoitecer.",
            "A idade da Terra pode ser medida contando o número exato de telômeros em células somáticas.",
            "Todas as espécies sofrem exatamente uma mutação cromossômica a cada duzentos anos.",
            "A seleção natural acelera o tempo geológico nas regiões tropicais ricas em biodiversidade."
        ],
        "res": "Proposto por Zuckerkandl e Pauling, o relógio molecular estima a época de divergência entre linhagens a partir do número de diferenças acumuladas em genes ou proteínas neutras com taxa de mutação constante."
    },
    {
        "enunciado": "O fóssil de Archaeopteryx lithographica é considerado uma célebre 'forma de transição' (ou fóssil transicional) porque apresenta uma combinação exclusiva de:",
        "correta": "Características típicas de répteis (como dentes nos alvéolos e cauda longa) e de aves (penas de voo e fúrcula).",
        "distratores": [
            "Nadadeiras membranosas de anfíbios e pulmões alveolares gigantes de mamíferos carnívoros.",
            "Exoesqueleto articulado de quitina e coluna vertebral óssea com medula espinhal dorsal.",
            "Folhas fotossintetizantes no dorso e aparelho circulatório fechado com quatro cavidades.",
            "Presença de concha calcária externa e mandíbulas caninas de predadores mamíferos."
        ],
        "res": "*Archaeopteryx* fornece evidência direta da transição evolutiva entre dinossauros terópodes e as aves modernas, reunindo penas e ossos pneumáticos com dentes e vértebras caudais livres de réptil."
    },
    {
        "enunciado": "O processo geológico de fossilização por 'permineralização' (ou petrificação) ocorre quando:",
        "correta": "Minerais dissolvidos na água subterrânea precipitam nos poros microscópicos de ossos ou troncos, transformando-os em pedra.",
        "distratores": [
            "O organismo é congelado instantaneamente em blocos de gelo polar sem contato com a lama.",
            "A matéria orgânica inteira evapora deixando apenas uma bolha de gás metano na rocha vulcânica.",
            "O cadáver é devorado por larvas necrófagas que secretam placas de granito sobre o esqueleto.",
            "As células somáticas realizam divisões mitóticas contínuas mesmo após a morte do indivíduo."
        ],
        "res": "Na permineralização, soluções minerais (sílica, calcita) infiltram os espaços celulares de tecidos duros e precipitam, preservando a microarquitetura óssea ou vegetal como rocha mineralizada."
    },
    {
        "enunciado": "A presença de pequenos ossos pélvicos e de fêmures vestigiais embebidos na musculatura de baleias e serpentes atesta que esses animais:",
        "correta": "Descendem de ancestrais terrestres tetrápodes que possuíam membros locomotores funcionais desenvolvidos.",
        "distratores": [
            "Estão desenvolvendo voluntariamente novas pernas para voltar a caminhar sobre a terra firme.",
            "Sofreram mutações recentes induzidas pelo contato continuado com a água salgada dos oceanos.",
            "Pertencem ao mesmo gênero zoológico dos peixes ósseos que habitam os recifes de corais.",
            "Foram criados com ossos extras com a finalidade exclusiva de aumentar seu peso corporal."
        ],
        "res": "Baleias e jiboias retêm cinturas pélvicas vestigiais herdadas de ancestrais tetrápodes com quatro patas que caminhavam em terra firme antes da adaptação à natação ou ao rastejamento."
    },
    {
        "enunciado": "Ao comparar o DNA de humanos, chimpanzés, cães e sapos, qual par de espécies apresentará o maior percentual de hibridização de fitas de DNA e maior identidade nucleotídica?",
        "correta": "Humano e chimpanzé.",
        "distratores": [
            "Humano e sapo.",
            "Chimpanzé e cão.",
            "Cão e sapo.",
            "Humano e cão."
        ],
        "res": "Humanos e chimpanzés compartilham cerca de 98,8% de identidade em suas sequências nucleotídicas codificantes, refletindo a separação filogenética mais recente (cerca de 6 a 8 milhões de anos)."
    },
    {
        "enunciado": "Os insetos preservados intactos com tecidos moles preservados em âmbar fossilizado são exemplos do modo de fossilização denominado:",
        "correta": "Preservação em resina fóssil (ou mumificação natural).",
        "distratores": [
            "Carbonização destilativa por pressão tectônica.",
            "Moldagem externa em arenito eólico seco.",
            "Permineralização por sais de magnésio marinho.",
            "Sedimentação por cinzas vulcânicas ácidas."
        ],
        "res": "A resina vegetal pegajosa secretada por coníferas ancestrais aprisionava insetos e secava; ao longo de milhões de anos, polimerizou-se em âmbar, preservando detalhes celulares em três dimensões."
    },
    {
        "enunciado": "A convergência evolutiva é o processo biológico pelo qual organismos não aparentados desenvolvem estruturas semelhantes em resposta a:",
        "correta": "Pressões seletivas similares impostas por hábitos de vida ou ambientes análogos.",
        "distratores": [
            "Cruzamentos interespecíficos férteis estimulados por hormônios vegetais.",
            "Mutações dirigidas que inserem os mesmos plasmídeos bacterianos no núcleo.",
            "A perda compartilhada de todas as enzimas de replicação semiconservativa.",
            "A migração forçada de populações clonadas para ilhas vulcânicas remotas."
        ],
        "res": "A convergência adaptativa surge quando a seleção natural molda soluções morfológicas análogas para o mesmo desafio ecológico (como corpo fusiforme em tubarões, golfinhos e ictiossauros)."
    },
    {
        "enunciado": "O tubarão (peixe cartilaginoso) e o golfinho (mamífero cetáceo) possuem corpos fusiformes hidrodinâmicos e nadadeiras dorsais. Essas semelhanças anatômicas são classificadas como:",
        "correta": "Analogias resultantes de convergência evolutiva em ambiente aquático.",
        "distratores": [
            "Homologias resultantes de divergência adaptativa recente entre carnívoros.",
            "Órgãos vestigiais rudimentares que não desempenham função natatória.",
            "Mimetismo protetor para enganar cardumes de peixes de águas profundas.",
            "Mutações somáticas provocadas pela ingestão continuada de algas marinhas."
        ],
        "res": "Tubarões e golfinhos pertencem a classes zoológicas distintas com origens filogenéticas separadas; suas formas hidrodinâmicas convergiram de modo análogo para otimizar o deslocamento na água."
    },
    {
        "enunciado": "Na datação radiométrica de fósseis, a meia-vida de um isótopo radioativo é definida como o tempo necessário para que:",
        "correta": "Metade dos núcleos atômicos instáveis da amostra original decaia em isótopos-filhos estáveis.",
        "distratores": [
            "O fóssil perca a metade de seu peso total por evaporação de água mineral.",
            "As camadas de sedimentos da bacia geológica dobrem de espessura vertical.",
            "O oxigênio molecular destrua todas as pontes de hidrogênio da rocha matriz.",
            "Os fósseis mais recentes migrem para o fundo da bacia por gravidade contínua."
        ],
        "res": "A meia-vida ($t_{1/2}$) é constante e invariável por fatores químicos ou térmicos; medindo a razão entre isótopo-pai radioativo e isótopo-filho estável (como Carbono-14 ou Urânio-235), calcula-se a idade da rocha."
    },
    {
        "enunciado": "O método de datação por Carbono-14 (com meia-vida de cerca de 5.730 anos) é indicado para estimar a idade de:",
        "correta": "Vestígios biológicos orgânicos relativamente recentes, com até cerca de 50.000 anos de idade.",
        "distratores": [
            "Rochas vulcânicas do início da formação da Terra com mais de quatro bilhões de anos.",
            "Fósseis de dinossauros do período Jurássico preservados em folhelhos betuminosos.",
            "Minerais de quartzo inorgânico presentes em meteoritos extraterrestres.",
            "Camadas basálticas do manto superior desprovidas de qualquer átomo de carbono."
        ],
        "res": "Pela sua meia-vida curta (5.730 anos), após 50 a 60 mil anos a quantidade residual de C-14 é ínfima para detecção confiável; datações de milhões de anos utilizam potássio-argônio ou urânio-chumbo."
    },
    {
        "enunciado": "A universalidade do código genético (com os mesmos códons codificando os mesmos aminoácidos em quase todas as formas de vida) constitui forte evidência de que:",
        "correta": "Todos os seres vivos da Terra compartilham um ancestral comum único na origem da vida biológica.",
        "distratores": [
            "As espécies não sofrem mutações genéticas desde a criação inicial da biosfera.",
            "Os vírus bacteriófagos foram os inventores do metabolismo celular aeróbico.",
            "A síntese de proteínas nas células vegetais independe de moléculas de RNAm.",
            "Todas as espécies conhecidas possuem exatamente o mesmo número de cromossomos."
        ],
        "res": "O fato de bactérias, fungos, plantas e animais utilizarem a mesma linguagem de trincas de nucleotídeos para produzir as mesmas proteínas sustenta uma origem evolutiva singular e comum."
    },
    {
        "enunciado": "A anatomia comparada revela que certas plantas de famílias distintas adaptadas a desertos áridos (como cactos americanos e eufórbias africanas) exibem caules suculentos e folhas reduzidas a espinhos. Esse padrão exemplifica:",
        "correta": "Convergência adaptativa (analogia ecológica) para economia de água em clima árido.",
        "distratores": [
            "Homologia estrutural exclusiva de plantas pertencentes ao mesmo gênero botânico.",
            "Perda repentina de folhas causada por danos mecânicos acumulados.",
            "Clonagem reprodutiva natural estimulada pela radiação solar das zonas tropicais.",
            "Deriva genética por efeito gargalo que eliminou todos os cloroplastos do caule."
        ],
        "res": "Cactáceas do Novo Mundo e Euforbiáceas do Velho Mundo pertencem a ordens botânicas distintas; convergiram de forma análoga para o mesmo fenótipo suculento e espinhoso em resposta à escassez de água."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Um paleontólogo encontra em uma bacia sedimentar não perturbada três camadas de rocha sobrepostas: Camada A (mais profunda), Camada B (intermediária) e Camada C (mais superficial). De acordo com a Lei da Superposição dos Estratos e os princípios evolutivos, o que se espera dos fósseis dessas camadas?",
        "correta": "Os fósseis da Camada A são os mais antigos e exibem formas mais primitivas; os da Camada C são os mais recentes e morfologicamente mais semelhantes às espécies atuais.",
        "distratores": [
            "Os fósseis da Camada C são os mais antigos e exibem maior taxa de ossificação mineral.",
            "Todas as três camadas contêm fósseis idênticos que viveram exatamente no mesmo milênio geológico.",
            "A Camada B contém fósseis extraterrestres que não compartilham sequências de ácidos nucleicos.",
            "A idade dos fósseis é independente da profundidade das rochas sedimentares acumuladas."
        ],
        "res": "Na estratigrafia geológica, camadas inferiores depositam-se antes das superiores; o registro fóssil mostra sucessão biológica coerente, com formas ancestrais basais nas camadas mais profundas."
    },
    {
        "enunciado": "O fóssil de Tiktaalik roseae, descoberto no Ártico canadense em rochas do período Devoniano (cerca de 375 milhões de anos), possui brânquias e escamas de peixe combinadas com costelas robustas, pescoço articulado móvel e ossos nos membros com articulações de pulso. Esse espécime documenta a transição entre:",
        "correta": "Peixes sarcopterígeos de nadadeiras lobadas e os primeiros vertebrados tetrápodes terrestres.",
        "distratores": [
            "Dinossauros répteis bípedes e os primeiros mamíferos placentários terrestres.",
            "Invertebrados marinhos de concha calcária e os primeiros peixes cartilaginosos sem mandíbula.",
            "Anfíbios anuros gigantes e os primeiros pássaros carnívoros providos de asas com penas.",
            "Baleias ancestrais de quatro patas e os mamíferos carnívoros semi-aquáticos modernos."
        ],
        "res": "*Tiktaalik* é o elo transicional fundamental entre peixes sarcopterígeos e tetrápodes: retém nadadeiras com escamas e brânquias, mas possui cintura escapular livre do crânio (pescoço) e pulsos capazes de flexão e apoio."
    },
    {
        "enunciado": "Em uma análise de homologia molecular da cadeia beta da hemoglobina, verificou-se que humanos e gorilas diferem por apenas 1 aminoácido; humanos e cavalos por 26 aminoácidos; humanos e aves por 45 aminoácidos; e humanos e peixes por 67 aminoácidos. A conclusão filogenética correta sobre o tempo de divergência é:",
        "correta": "A separação do ancestral comum entre humanos e gorilas foi muito mais recente que as divergências em relação a cavalos, aves e peixes.",
        "distratores": [
            "Humanos e peixes divergiram mais recentemente porque acumularam mais diferenças no sangue.",
            "Os gorilas descendem das aves porque ambos possuem hemoglobina solúvel no plasma.",
            "O cavalo é uma forma de transição direta entre o chimpanzé e as aves migratórias.",
            "O número de diferenças de aminoácidos não reflete a história evolutiva dos organismos."
        ],
        "res": "A divergência molecular é proporcional ao tempo transcorrido desde o ancestral comum: menor número de diferenças de aminoácidos atesta proximidade genealógica e menor tempo de separação."
    },
    {
        "enunciado": "Considere as asas de um morcego (mamífero) e as asas de uma ave. Ao analisar o esqueleto ósseo dos membros anteriores e a estrutura funcional da asa, como essas características são classificadas pela biologia comparada?",
        "correta": "São homólogas como membros anteriores de tetrápodes e análogas como superfícies aerodinâmicas de voo.",
        "distratores": [
            "São homólogas tanto como membros quanto como asas adaptadas ao voo ativo.",
            "São análogas tanto na anatomia óssea quanto no plano embrionário do esqueleto.",
            "São estruturas vestigiais resultantes da atrofia das patas dianteiras na árvore.",
            "Representam órgãos clonados reprodutivamente por hibridização meiótica entre classes."
        ],
        "res": "Como membros anteriores de tetrápodes vertebrados, são homólogos (mesmos ossos herdados do ancestral comum); contudo, a capacidade de voar evoluiu independentemente nas duas linhagens (asas análogas)."
    },
    {
        "enunciado": "Os 'genes Hox' (genes homeóticos) controlam o plano corporal e a diferenciação dos segmentos ao longo do eixo ântero-posterior durante o desenvolvimento embrionário. O fato de esses genes estarem presentes em uma ampla diversidade de animais (de moscas a humanos) evidencia:",
        "correta": "A conservação evolutiva de um maquinário genético fundamental herdado de um ancestral comum bilateral antigo.",
        "distratores": [
            "Que as moscas sofreram mutações orientadas pela convivência com humanos.",
            "Que o plano corporal dos animais é moldado exclusivamente pela ingestão de cálcio inorgânico.",
            "Que as espécies animais realizam transferência contínua de plasmídeos bacterianos no ar.",
            "Que a seleção natural atua apenas após o nascimento e não exerce papel na embriogênese."
        ],
        "res": "A conservação espantosa da ordem e função dos genes Hox entre invertebrados e vertebrados constitui a principal evidência da Biologia Evolutiva do Desenvolvimento (Evo-Devo), comprovando ancestralidade comum."
    },
    {
        "enunciado": "A série fóssil dos cavalos (família Equidae) é um dos registros paleontológicos mais completos conhecidos. Ao longo de 55 milhões de anos (de Hyracotherium ao moderno Equus), observa-se:",
        "correta": "Aumento no tamanho corporal geral, redução do número de dedos funcionais (de quatro para um único casco central) e dentes molares com coroas mais altas adaptadas a gramíneas duras.",
        "distratores": [
            "Diminuição progressiva do tamanho corporal transformando cavalos em roedores subterrâneos anões.",
            "Aumento no número de dedos das patas dianteiras de três para dez dedos com garras carnívoras.",
            "Perda total dos dentes de mastigação e desenvolvimento de bicos córneos semelhantes aos de aves.",
            "Conversão dos cascos em nadadeiras flexíveis para habitar pântanos salgados profundos."
        ],
        "res": "O registro fóssil detalhado documenta a transição de um pequeno habitante florestal com vários dedos adaptado a folhas macias (*Hyracotherium*) para um grande corredor de pradarias abertas com casco único e dentes altos (*Equus*)."
    },
    {
        "enunciado": "Na biogeografia histórica, a fauna nativa da Austrália é dominada por mamíferos marsupiais (como cangurus, coalas e demônios-da-tasmânia), enquanto mamíferos placentários são raros. Esse isolamento faunístico é explicado pela:",
        "correta": "Separação precoce da Austrália do supercontinente Gondwana antes da grande radiação dos mamíferos placentários no restante do mundo.",
        "distratores": [
            "Incapacidade dos mamíferos placentários de sobreviverem ao clima quente do deserto australiano.",
            "Criação espontânea de espécies marsupiais a partir de rochas vulcânicas do interior do país.",
            "Bolsas marsupiais surgidas pelo hábito repetido de carregar filhotes no colo.",
            "Eliminação de todos os animais placentários por catástrofes tectônicas no início da idade média."
        ],
        "res": "A deriva continental isolou a Austrália há dezenas de milhões de anos; os marsupiais primitivos sofreram ampla radiação adaptativa ocupando todos os nichos ecológicos sem a competição dos placentários."
    },
    {
        "enunciado": "A presença do músculo eretor do pelo em seres humanos (que provoca o arrepio quando sentimos frio ou medo) é interpretada evolutivamente como um resquício vestigial porque:",
        "correta": "Em ancestrais peludos, eriçar a pelagem densa retinha uma camada isolante de ar contra o frio e aumentava o volume visual para intimidar predadores.",
        "distratores": [
            "O ser humano utiliza o arrepio como principal mecanismo de propulsão aerodinâmica contra o vento.",
            "A contração desse músculo tem como objetivo exclusivo quebrar ligações fosfodiéster na epiderme.",
            "O arrepio é uma patologia congênita causada por mutações na enzima DNA polimerase mitocondrial.",
            "A pele humana perdeu completamente a vascularização sanguínea durante os períodos de interfase celular."
        ],
        "res": "Em mamíferos com pelagem espessa, a piloereção cumpre papel termorregulador (colchão de ar quente) e comportamental (parecer maior); na pele humana com pelos finos e escassos, o arrepio tornou-se funcionalmente vestigial."
    },
    {
        "enunciado": "Ao analisar pseudogenes no genoma humano (como o pseudogene GULO, envolvido na síntese de vitamina C que se encontra inativado por mutação em primatas antropoides), os cientistas encontram a mesma mutação deletéria compartilhada por humanos, chimpanzés e gorilas. Isso comprova que:",
        "correta": "A mutação inativadora ocorreu no ancestral comum desse grupo de primatas antes da divergência entre as linhagens.",
        "distratores": [
            "Os primatas decidiram parar de produzir vitamina C para economizar energia metabólica no fígado.",
            "A vitamina C é uma substância tóxica que destrói os ribossomos e ribozimas de todos os mamíferos.",
            "O gene GULO foi clonado artificialmente por engenharia genética no laboratório no século passado.",
            "Os três grupos de primatas pertencem à mesma espécie biológica que cruza livremente na mata."
        ],
        "res": "Pseudogenes compartilhados com o mesmo erro de cópia em posições homólogas são como 'erros tipográficos comuns' em cópias de um mesmo livro antigo, constituindo evidência inquestionável de ancestralidade comum."
    },
    {
        "enunciado": "Em uma camada de rocha vulcânica situada logo acima de um fóssil de hominídeo, os geólogos medem a razão entre os isótopos Potássio-40 e Argônio-40. Sabendo que o Potássio-40 decai para Argônio-40 com meia-vida de 1,25 bilhão de anos e que 25% do Potássio-40 original permanece na rocha (passaram-se 2 meias-vidas), qual é a idade estimada da rocha vulcânica?",
        "correta": "2,5 bilhões de anos (calculada multiplicando 2 meias-vidas por 1,25 bilhão de anos).",
        "distratores": [
            "1,25 bilhão de anos, correspondente a uma única meia-vida de decaimento isotópico.",
            "625 milhões de anos, correspondente à metade do período da primeira meia-vida.",
            "5 bilhões de anos, correspondente a quatro meias-vidas de desintegração radioativa.",
            "5.730 anos, correspondente à constante de decaimento do carbono-14 atmosférico."
        ],
        "res": "Se restam 25% ($1/4 = (1/2)^2$) do isótopo radioativo original, transcorreram exatamente 2 meias-vidas. Idade = $2 \times 1,25$ bilhão = 2,5 bilhões de anos."
    },
    {
        "enunciado": "A anatomia comparada identifica que o olho dos polvos (moluscos cefalópodes) e o olho dos seres humanos (vertebrados) possuem impressionante semelhança funcional com córnea, íris, cristalino e retina, mas nervos ópticos organizados de forma oposta (nos polvos os fotorreceptores apontam para a frente e não há ponto cego). Esse contraste estrutural comprova que:",
        "correta": "São estruturas análogas surgidas por convergência evolutiva independente a partir de tecidos embrionários totalmente distintos.",
        "distratores": [
            "Os seres humanos e os polvos divergiram de um ancestral mamífero exclusivo há apenas cem anos.",
            "O olho humano é um órgão vestigial que perdeu sua capacidade de enxergar em três dimensões.",
            "Os polvos desenvolveram olhos pela necessidade voluntária de enxergar no fundo marinho.",
            "As duas espécies compartilham o mesmo gene Hox promotor da formação de vértebras cervicais."
        ],
        "res": "O olho em câmara de moluscos e vertebrados é um exemplo supremo de convergência adaptativa: resolvem o mesmo problema óptico com soluções de engenharia biológica convergentes a partir de origens embrionárias independentes."
    },
    {
        "enunciado": "Por que o registro fóssil, embora abundante, é considerado 'intrinsecamente incompleto' pela paleontologia científica moderna?",
        "correta": "Porque a fossilização é um evento geológico raro que requer soterramento rápido sem oxigênio, preservando preferencialmente tecidos duros e animais de ambientes aquáticos.",
        "distratores": [
            "Porque todos os fósseis mais antigos foram consumidos por bactérias carnívoras de alta profundidade.",
            "Porque os fósseis se desintegram compulsoriamente a cada dez mil anos por ação da luz solar visível.",
            "Porque a teoria da evolução proíbe a conservação de esqueletos de espécies que viveram em florestas úmidas.",
            "Porque as rochas sedimentares não conseguem suportar o peso mecânico de animais de grande porte."
        ],
        "res": "Organismos de corpo mole raramente fossilizam; cadáveres expostos em terra decompõem-se ou são devorados por necrófagos; rochas sofrem erosão e metamorfismo, tornando a amostragem paleontológica fragmentária."
    },
    {
        "enunciado": "A descoberta de fósseis de Pakicetus e Ambulocetus natans em estratos sedimentares do Eoceno no Paquistão, com crânios típicos de cetáceos e membros com dedos adaptados à locomoção terrestre e anfíbia, comprovou que:",
        "correta": "As baleias e golfinhos modernos evoluíram a partir de mamíferos ungulados terrestres que retornaram secundariamente ao ambiente aquático.",
        "distratores": [
            "Os mamíferos aquáticos surgiram por geração espontânea a partir de águas salgadas tropicais.",
            "Os cetáceos são peixes ósseos modificados que adquiriram pulmões por uso e desuso das brânquias.",
            "Os fósseis de baleias foram depositados em terra firme por meteoros cósmicos do Pré-Cambriano.",
            "A locomoção sobre quatro patas é uma característica adquirida por animais que nadam no mar aberto."
        ],
        "res": "*Pakicetus* e *Ambulocetus* são fósseis transicionais extraordinários que ilustram o retorno dos mamíferos à água, exibindo o invólucro auditivo ósseo característico de cetáceos associado a patas funcionais."
    },
    {
        "enunciado": "A análise comparativa do mapa cromossômico entre humanos (2n = 46) e grandes símios (chimpanzés, gorilas e orangotangos, todos com 2n = 48) revelou que o cromossomo 2 humano:",
        "correta": "Resultou da fusão telômero-com-telômero de dois cromossomos acrocêntricos ancestrais presentes nos símios, retendo sequências teloméricas internas e dois centrômeros vestigiais.",
        "distratores": [
            "Foi criado do zero por mutações direcionadas que adicionaram dez mil novos genes codificantes.",
            "Surgiu pela perda espontânea de dois cromossomos sexuais durante a fertilização do primeiro casal humano.",
            "Representa um plasmídeo bacteriano gigante circular que se integrou ao carioplasma de primatas primitivos.",
            "É formado exclusivamente por fitas de RNA mensageiro retrotranscrito sem proteínas histonas de suporte."
        ],
        "res": "O cromossomo 2 humano apresenta evidências citogenéticas e moleculares irrefutáveis de fusão ancestral: possui sequências de telômeros invertidas no meio do braço longo e um centrômero inativado vestigial."
    },
    {
        "enunciado": "Em um estudo sobre o processo de atavismo biológico (reaparecimento ocasional de uma característica ancestral que havia desaparecido há gerações), identificou-se o nascimento raro de baleias com patas traseiras rudimentares externas protuberantes. O atavismo é explicado geneticamente por:",
        "correta": "Reativação de genes ancestrais silenciados que permaneciam inativos no genoma mas que foram desreprimidos por mutação no desenvolvimento.",
        "distratores": [
            "Contaminação do sangue materno com hormônios vegetais de soja transgênica resistente ao glifosato.",
            "Esforço mecânico repetido de ancestrais aquáticos tentando caminhar na areia.",
            "Formação compulsiva de teratomas contendo células-tronco totipotentes purificadas de anfíbios.",
            "Duplicação semiconservativa descontrolada de todos os cromossomos somáticos na interfase."
        ],
        "res": "Genes que codificavam pernas traseiras não foram totalmente eliminados, mas silenciados por mutações regulatórias na evolução dos cetáceos; falhas no silenciamento durante a embriogênese causam o atavismo."
    },
    {
        "enunciado": "A biogeografia dos fósseis de Glossopteris (um gênero de samambaia fóssil extinta) e do réptil Mesosaurus encontrados exclusivamente na América do Sul e no sul da África em estratos idênticos do Permiano comprova que:",
        "correta": "Os continentes sul-americano e africano estiveram unidos no passado geológico formando a massa continental de Gondwana.",
        "distratores": [
            "O réptil Mesosaurus nadou milhares de quilômetros de oceano aberto salgado entre os continentes.",
            "As sementes de Glossopteris foram transportadas pelo vento atmosférico através de correntes árticas.",
            "Os mesmos organismos sofreram criação espontânea idêntica e independente nos dois litorais.",
            "A América do Sul e a África foram povoadas por animais clonados reprodutivamente por civilizações prévias."
        ],
        "res": "*Mesosaurus* era um pequeno réptil de água doce incapaz de atravessar o oceano Atlântico; sua presença fóssil nos dois lados do oceano é prova contundente da tectônica de placas e da Pangéia/Gondwana."
    },
    {
        "enunciado": "Por que a comparação de sequências de RNA ribossômico (RNAr 16S em procariontes e RNAr 18S em eucariontes) é a ferramenta molecular padrão-ouro utilizada por Carl Woese para construir a árvore da vida e estabelecer os Três Domínios (Bacteria, Archaea e Eukarya)?",
        "correta": "Porque o RNAr é uma molécula universal e funcionalmente indispensável em todas as células, com taxa de evolução extremamente lenta e resistente a transferências horizontais.",
        "distratores": [
            "Porque o RNAr só existe em seres vivos que habitam fontes hidrotermais submarinas de alta pressão.",
            "Porque a molécula de RNAr altera todas as suas bases nitrogenadas a cada ciclo mitótico celular.",
            "Porque o RNAr se degrada espontaneamente na presença de oxigênio gasoso na atmosfera terrestre.",
            "Porque os ribossomos eucarióticos não utilizam códons de início para sintetizar proteínas citosólicas."
        ],
        "res": "Como a síntese de proteínas é conservada e vital em todos os seres vivos, o RNAr sofre forte seleção purificadora; sua estrutura muda tão lentamente que permite traçar conexões genealógicas de bilhões de anos."
    },
    {
        "enunciado": "A embriologia comparada documenta que o arco aórtico esquerdo é mantido nos mamíferos adultos, enquanto as aves retêm o arco aórtico direito a partir do mesmo plano de seis pares de arcos aórticos embrionários de vertebrados. Esse padrão demonstra que:",
        "correta": "Mamíferos e aves divergiram independentemente a partir de linhagens distintas de ancestrais répteis com o mesmo plano vascular embrionário básico.",
        "distratores": [
            "As aves desenvolveram o coração de quatro cavidades por esforço continuado de respirar ar puro.",
            "Os mamíferos e as aves pertencem ao mesmo gênero taxonômico com capacidade de hibridização meiótica.",
            "O sistema circulatório dos vertebrados é moldado pelo desuso dos pulmões nas primeiras semanas de vida.",
            "O coração dos embriões de mamíferos não realiza batimentos cardíacos até o momento do parto cesáreo."
        ],
        "res": "Ambos os grupos herdaram o padrão embrionário dos 6 arcos aórticos dos ancestrais vertebrados; a seleção para circulação dupla completa selecionou a persistência do arco esquerdo nos mamíferos e do direito nas aves."
    },
    {
        "enunciado": "Em uma caverna no México, peixes da espécie Astyanax mexicanus que vivem no exterior possuem olhos normais e pele pigmentada; populações da mesma espécie que habitam cavernas escuras são cegas e desprovidas de melanina. O cruzamento em laboratório entre populações de cavernas diferentes gera filhotes com olhos parcialmente funcionais e pigmentação. Isso demonstra que:",
        "correta": "Diferentes populações de caverna acumularam mutações inativadoras em genes complementares distintos da via de desenvolvimento da visão e da melanina.",
        "distratores": [
            "A iluminação artificial estimulou diretamente a reconstrução das córneas dos filhotes.",
            "Os peixes de caverna aprenderam voluntariamente a enxergar para fugir de predadores no aquário.",
            "A perda dos olhos foi provocada por infecções bacterianas que não deixam marcas genéticas no DNA.",
            "O cruzamento quebrou a barreira de Weismann permitindo a herança de caracteres adquiridos na escuridão."
        ],
        "res": "A complementação genética em híbridos F1 de cavernas distintas revela evolução convergente: cada população isolada perdeu a visão por mutações em locos diferentes; o cruzamento restaura a heterozigose funcional."
    },
    {
        "enunciado": "O registro fóssil detalhado dos foraminíferos marinhos microscópicos ao longo de camadas contínuas de sedimentos do fundo oceânico exibe uma transição gradual e milimétrica de carapaças ao longo de milhões de anos. Esse achado paleontológico é considerado o suporte mais claro para o modelo evolutivo do:",
        "correta": "Gradualismo filético clássico proposto por Charles Darwin.",
        "distratores": [
            "Catastrofismo geológico súbito defendido por Georges Cuvier.",
            "Equilíbrio pontuado com estase morfológica de Stephen Jay Gould.",
            "Modificação rápida de conchas pelo uso frequente em corais.",
            "Criacionismo fixista com espécies imutáveis em todas as profundidades."
        ],
        "res": "O gradualismo filético defende que a evolução morfológica ocorre de forma contínua, lenta e cumulativa ao longo do tempo geológico, padrão perfeitamente registrado em microfósseis marinhos sem lacunas de estratos."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos / Scaffolding
    # =========================================================================
    {
        "enunciado": "Cientistas comparam a anatomia dos ossos da orelha média de mamíferos (martelo, bigorna e estribo) com o crânio de répteis fósseis (sinapsídeos cinodontes). Eles descobrem que o martelo e a bigorna dos mamíferos são homólogos ao osso articular da mandíbula inferior e ao osso quadrado da mandíbula superior dos répteis. Qual processo evolutivo e embriológico documenta essa espetacular transição anatômica?",
        "correta": "Exaptação e homologia embrionária: ossos que participavam da articulação da mandíbula em ancestrais répteis migraram e foram cooptados para a transmissão acústica na orelha dos mamíferos.",
        "distratores": [
            "Analogia pura decorrente de convergência funcional forçada pela audição em ambientes aquáticos marinhos.",
            "Modificações dentárias adquiridas pelo hábito de mastigar gramíneas duras.",
            "Atavismo somático causado por mutações químicas nas enzimas de restrição do canal auditivo externo.",
            "Formação de tecidos inorgânicos de quartzo que substituíram a cartilagem timpânica na interfase mitótica."
        ],
        "res": "- **Etapa 1:** Analisar a evidência embriológica e paleontológica: nos embriões de mamíferos e nos fósseis transicionais de sinapsídeos, os ossos articular e quadrado desenvolvem-se a partir do primeiro arco faríngeo na articulação da mandíbula.\n- **Etapa 2:** Concluir sobre a transição evolutiva: com a evolução do novo osso dentário na mandíbula de mamíferos, a antiga articulação mandíbular tornou-se redundante; em vez de se perderem, os ossos migraram para a orelha média, sofrendo exaptação para amplificar vibrações sonoras no tímpano."
    },
    {
        "enunciado": "Em uma bacia fóssil do Cretáceo, paleontólogos encontram o esqueleto fóssil de um dinossauro terópode carnívoro. Uma amostra de osso foi enviada para datação isotópica utilizando o método Carbono-14. O laboratório recusa a análise e recomenda o método Urânio-Chumbo ou Argônio-Argônio em rochas vulcânicas vizinhas. Qual fundamento químico e metodológico justifica a recusa do laboratório?",
        "correta": "O método Carbono-14 possui meia-vida curta (cerca de 5.730 anos) e só é confiável até cerca de 50.000 anos; fósseis de dinossauros do Cretáceo têm mais de 66 milhões de anos e não contêm C-14 residual detectável.",
        "distratores": [
            "Os ossos de dinossauros não contêm átomos de carbono em sua matriz colágena original fossilizada.",
            "O Carbono-14 só pode ser medido em fósseis de organismos que realizavam fotossíntese anoxigênica.",
            "A radiação das rochas do Cretáceo destrói instantaneamente todos os espectrômetros de massa atômica.",
            "O método de Carbono-14 foi proibido pela legislação de biossegurança por emitir raios gama letais."
        ],
        "res": "- **Etapa 1:** Analisar o limite temporal da datação por C-14: após cerca de 10 meias-vidas (~57.000 anos), a quantidade de C-14 radioativo cai para níveis indistinguíveis do ruído de fundo instrumental.\n- **Etapa 2:** Confrontar com a escala de tempo geológico: o Cretáceo terminou há 66 milhões de anos; datar materiais dessa antiguidade requer radioisótopos de meia-vida longa (como Urânio-235/238 ou Potássio-40/Argônio-40) em cinzas vulcânicas associadas."
    },
    {
        "enunciado": "A presença de estruturas como o canal do ducto deferente em machos de mamíferos, que sobe da cavidade pélvica, contorna os ureteres e desce novamente até a uretra, é um clássico exemplo de imperfeição anatômica. Como a história evolutiva explica esse trajeto tortuoso e ineficiente?",
        "correta": "O trajeto reflete a descida evolutiva e ontogenética dos testículos, que se localizavam no abdômen em ancestrais aquáticos e migraram para a bolsa escrotal externa sem romper conexões pré-existentes.",
        "distratores": [
            "O ducto deferente foi desenhado por seleção artificial planejada por criadores de animais de pasto.",
            "A volta em torno dos ureteres é uma estrutura criada para acelerar a respiração aeróbica dos espermatozoides.",
            "Os machos de mamíferos adquirem esse trajeto por uso e desuso continuado dos músculos abdominais.",
            "Trata-se de uma mutação induzida pela radiação solar que alterou a sequência promotora da testosterona."
        ],
        "res": "- **Etapa 1:** Compreender a ancestralidade e o desenvolvimento embrionário: nos vertebrados primitivos e embriões humanos, as gônadas formam-se na cavidade celômica dorsal, próximas aos rins e ureteres.\n- **Etapa 2:** Analisar a restrição histórica: a descida dos testículos para a bolsa escrotal (necessária para a espermatogênese em temperatura menor) puxou o ducto deferente para frente; a seleção natural improvisou com a fiação disponível, 'laçando' o ureter sem cortar o canal, comprovando a evolução por bricolagem histórica."
    },
    {
        "enunciado": "Em um estudo genômico de larga escala comparando o genoma de humanos modernos (Homo sapiens) com o genoma de Neandertais fósseis (Homo neanderthalensis) sequenciado por Svante Pääbo a partir de ossos antigos, identificou-se que populações humanas não africanas carregam entre 1% e 2% de DNA neandertal. Essa evidência molecular comprovou que:",
        "correta": "Ocorreu hibridização e introgressão gênica fértil entre humanos modernos e neandertais na Eurásia após a saída de Homo sapiens da África.",
        "distratores": [
            "Os Neandertais foram criados por clonagem reprodutiva de humanos modernos em laboratórios pré-históricos.",
            "O genoma humano é composto exclusivamente por fragmentos de DNA mitocondrial de chimpanzés.",
            "Os humanos modernos descendem de uma única espécie de dinossauro carnívoro preservado em âmbar.",
            "O isolamento reprodutivo entre todas as espécies do gênero Homo foi absoluto e nunca permitiu cruzamentos."
        ],
        "res": "- **Etapa 1:** Analisar a distribuição geográfica do DNA fóssil compartilhado: populações nativas da África subsaariana quase não apresentam DNA neandertal, enquanto eurasiáticos e seus descendentes exibem 1-2%.\n- **Etapa 2:** Deduzir o evento evolutivo: quando grupos de *H. sapiens* migraram para fora da África há cerca de 60.000 anos, encontraram e cruzaram com populações de Neandertais no Oriente Médio e Europa, integrando alelos neandertais (como variantes imunes e de queratina) ao pool gênico humano moderno."
    },
    {
        "enunciado": "O nervo laríngeo recorrente é um ramo do nervo vago que inerva a laringe. Em vez de ir diretamente do encéfalo à garganta, ele desce pelo pescoço até o tórax, dá uma volta completa ao redor da artéria aorta (ou ducto arterioso) e sobe novamente pelo pescoço até a laringe. Em girafas, esse desvio atinge quase 5 metros de comprimento desnecessário. Qual explicação evolutiva elucida esse padrão anatômico?",
        "correta": "O nervo passava atrás do sexto arco aórtico em ancestrais peixes sem pescoço; com o alongamento evolutivo do pescoço e recuo do coração para o tórax, o nervo foi sendo esticado em laço.",
        "distratores": [
            "A girafa esticou voluntariamente o nervo laríngeo para alcançar as folhas mais altas das acácias.",
            "O nervo recorrente longo atua sintetizando hemoglobina para nutrir o cérebro das girafas durante a corrida.",
            "Trata-se de uma analogia adaptativa com o aparelho respiratório de aves marinhas pelágicas.",
            "O desvio do nervo é uma consequência da contaminação do cariótipo por plasmídeos bacterianos."
        ],
        "res": "- **Etapa 1:** Lembrar a anatomia comparada de vertebrados primitivos: nos peixes sem pescoço, o nervo vago inerva as brânquias posteriores em linha reta, passando imediatamente atrás do arco arterial.\n- **Etapa 2:** Analisar a evolução gradual do pescoço em tetrápodes: à medida que o pescoço surgiu e se alongou e o coração recuou para a cavidade torácica, cada pequeno passo evolutivo manteve o nervo no mesmo lado da aorta; a seleção natural nunca teve como 'cortar e religar' o nervo pelo outro lado, resultando no desvio bizarro da girafa."
    },
    {
        "enunciado": "A análise filogenética de sequências nucleotídicas de DNA nuclear versus DNA mitocondrial (mtDNA) em uma população de elefantes revela uma incongruência: o mtDNA sugere que duas populações divergiram há 4 milhões de anos, enquanto o DNA nuclear indica divergência há apenas 1 milhão de anos com fluxo gênico contínuo. Sabendo que o mtDNA é de herança puramente matrilinear e não recombina, qual dinâmica comportamental e ecológica explica essa discrepância?",
        "correta": "Matrilocalidade estrita com machos dispersantes: fêmeas permanecem na manada natal preservando linhagens antigas de mtDNA isoladas, enquanto machos migram entre grupos promovendo fluxo de DNA nuclear.",
        "distratores": [
            "As fêmeas de elefante perdem todo o DNA nuclear antes da meiose para acelerar a gestação fetal.",
            "O DNA mitocondrial sofreu mutações reversas induzidas por ingestão continuada de água salobra.",
            "Os machos de elefante realizam clonagem reprodutiva de espermatozoides sem participar da fertilização.",
            "A incongruência decorre da destruição de todos os telômeros mitocondriais por enzimas de restrição."
        ],
        "res": "- **Etapa 1:** Compreender os modos de herança dos marcadores moleculares: o genoma nuclear é herdado biparentalmente e recombinante; o mtDNA passa exclusivamente pela mãe sem recombinação meiótica.\n- **Etapa 2:** Conectar à estrutura social da espécie: em elefantes, as fêmeas nunca deixam o grupo familiar natal (filopatria feminina/matrilocalidade), mantendo o mtDNA isolado e antigo; os machos adultos tornam-se nômades e cruzam com fêmeas de manadas distantes, homogeneizando o DNA nuclear."
    },
    {
        "enunciado": "Em uma expedição paleontológica na Formação Santana (Ceará, Brasil), são encontrados fósseis excepcionais de pterossauros e peixes nos quais até impressões de tecidos moles (como músculos, vasos sanguíneos e membranas das asas) estão preservadas em nódulos calcários. Quais condições geoquímicas e tafonômicas extremas permitiram essa fossilização excepcional (Lagerstätte)?",
        "correta": "Soterramento rápido em ambiente aquático anóxico com hipersalinidade e ação precoce de bactérias que precipitaram carbonato de cálcio ao redor da matéria orgânica.",
        "distratores": [
            "Exposição prolongada dos cadáveres ao ar livre sob radiação ultravioleta intensa durante tempestades de areia.",
            "Preservação em blocos de gelo perene mantidos a temperaturas abaixo de zero por milhões de anos no Ceará.",
            "Queima térmica das florestas por lava vulcânica que transformou todas as células vivas em carvão betuminoso.",
            "Ação de predadores carnívoros que mumificaram os ossos através de enzimas digestivas salivares."
        ],
        "res": "- **Etapa 1:** Reconhecer os requisitos para a preservação de tecidos moles: a ausência total de oxigênio (anoxia) no fundo da laguna impede a atividade de necrófagos e retarda a putrefação por bactérias comuns.\n- **Etapa 2:** Analisar a diagênese mineral: a mineralização precoce por bactérias redutoras formou concreções calcárias protetoras (concreções de carbonato de cálcio) em poucas semanas ao redor do animal, selando tecidos moles antes de sua degradação mecânica."
    },
    {
        "enunciado": "A teoria da 'Evo-Devo' (Biologia Evolutiva do Desenvolvimento) demonstrou que grandes alterações morfológicas entre espécies (como a perda de pernas em serpentes ou a perda de asas em formigas operárias) decorrem com frequência não do surgimento de genes totalmente novos, mas sim de:",
        "correta": "Mutações em sequências regulatórias não codificantes (enhancers/promotores) que alteram a expressão espacial e temporal de genes de desenvolvimento pré-existentes.",
        "distratores": [
            "Destruição completa de todos os ribossomos nucleares através da atividade da enzima Taq polimerase.",
            "Duplicação semiconservativa compulsória que transforma animais diploides em organismos triploides viáveis.",
            "Herança direta de cicatrizes somáticas induzidas pelo atrito das escamas contra troncos de árvores.",
            "Conversão de todo o DNA cromossômico em moléculas circulares de plasmídeos bacterianos extracelulares."
        ],
        "res": "- **Etapa 1:** Compreender a caixa de ferramentas genética (genetic toolkit): animais compartilham praticamente os mesmos genes estruturais do desenvolvimento corporal (genes *Pax6*, *Distal-less*, *Hox*).\n- **Etapa 2:** Explicar a macroevolução por regulação: mutações na região codificante de um gene pleiotrópico seriam letais; contudo, mutações modulares em enhancers específicos desligam o gene em um tecido específico (como *Distal-less* nas pernas de cobras) sem afetar suas funções vitais no restante do corpo."
    },
    {
        "enunciado": "Em uma caverna escura da Eslovênia vive o olm (Proteus anguinus), uma salamandra aquática que retém brânquias externas plumosas, pele despigmentada e olhos vestigiais na fase adulta madura. Essa retenção de características larvais na fase adulta reprodutiva é um clássico exemplo evolutivo de:",
        "correta": "Neotenia (ou pedomorfose), um tipo de heterocronia que altera o ritmo relativo do desenvolvimento somático e reprodutivo.",
        "distratores": [
            "Convergência adaptativa análoga resultante de cruzamento meiótico com peixes marinhos carnívoros.",
            "Surgimento de brânquias pelo esforço repetido de respirar debaixo d'água.",
            "Atrofia congênita induzida pela presença de toxinas bacterianas Cry secretadas por coníferas.",
            "Seleção artificial praticada por mineradores medievais que criavam salamandras em poços profundos."
        ],
        "res": "- **Etapa 1:** Definir heterocronia: mudanças na velocidade ou no tempo relativo dos eventos de desenvolvimento ontogenético ao longo da evolução filogenética.\n- **Etapa 2:** Caracterizar a neotenia: o desenvolvimento somático desacelera enquanto o sistema reprodutivo amadurece normalmente; o adulto preserva a morfologia larval aquática (brânquias), adaptação vantajosa para viver permanentemente submerso em cavernas sem necessidade de metamorfose para a terra."
    },
    {
        "enunciado": "Ao comparar o cariótipo e sequências genômicas de humanos com o de chimpanzés, detecta-se que diversas inversões pericêntricas e paracêntricas diferenciam os cromossomos das duas espécies. Qual é o papel evolutivo das inversões cromossômicas na manutenção do isolamento reprodutivo e na divergência genética entre linhagens?",
        "correta": "Inversões suprimem a recombinação meiótica na região invertida em híbridos heterozigotos, protegendo blocos de alelos co-adaptados de serem desfeitos pelo crossing-over.",
        "distratores": [
            "Inversões aceleram a taxa de mutações pontuais em cem vezes transformando íntrons em éxons codificantes.",
            "Inversões eliminam a presença de centrômeros obrigando os cromossomos a se dividirem por amitose simples.",
            "Inversões forçam a degradação dos telômeros celulares provocando envelhecimento precoce dos embriões.",
            "Inversões alteram o código genético fazendo com que o códon de início AUG seja lido como parada."
        ],
        "res": "- **Etapa 1:** Compreender o comportamento meiótico de heterozigotos para inversão: durante o emparelhamento na prófase I, forma-se uma alça de inversão; se ocorrer crossing-over dentro da alça, geram-se gametas com grandes deleções e duplicações desbalanceadas inviáveis.\n- **Etapa 2:** Concluir sobre a especiação: como gametas recombinantes são eliminados, o bloco cromossômico invertido não recombina (supressão de recombinação), acumulando alelos adaptados a cada espécie sem mistura genética."
    },
    {
        "enunciado": "A descoberta de proteínas de colágeno fóssil preservadas no interior de ossos compactos de dinossauro carnívoro Tyrannosaurus rex com cerca de 68 milhões de anos permitiu o sequenciamento de peptídeos antigos. A comparação molecular das sequências de aminoácidos do colágeno de T. rex revelou maior proximidade evolutiva com:",
        "correta": "Aves modernas (como galinhas e avestruzes), sustentando a hipótese paleontológica de que as aves são dinossauros terópodes vivos.",
        "distratores": [
            "Crocodilos e lagartos exclusivamente, sem qualquer conexão com espécies que possuem penas.",
            "Mamíferos placentários terrestres como cavalos e elefantes da savana africana contemporânea.",
            "Peixes pulmonados fósseis desprovidos de coluna vertebral e de tecidos ósseos calcificados.",
            "Anfíbios anuros da Mata Atlântica brasileira que realizam respiração cutânea na água doce."
        ],
        "res": "- **Etapa 1:** Analisar o teste molecular independente: até então, o parentesco de aves e dinossauros terópodes baseava-se puramente em morfologia óssea de fósseis (penas, ossos ocos, fúrcula, pulsos).\n- **Etapa 2:** Interpretar o resultado do sequenciamento de colágeno fóssil por espectrometria de massa: os peptídeos de colágeno de *T. rex* alinharam-se com maior identidade à galinha e ao avestruz do que a qualquer réptil vivo (como aligátores), confirmando filogeneticamente a tese anatômica clássica."
    },
    {
        "enunciado": "A embriologia comparada e a genética moderna demonstraram que a nadadeira lobada carnosa do fóssil transicional Eusthenopteron e os membros anteriores com dedos de Acanthostega desenvolveram-se através de duas fases de expressão dos genes Hoxd (Hoxd11, Hoxd12 e Hoxd13). A transição evolutiva de nadadeiras lobadas para patas com dedos dependeu fundamentalmente de:",
        "correta": "Uma segunda fase de ativação tardia dos genes Hoxd na margem distal da placa do membro, que direcionou a formação das falanges dos dedos dos tetrápodes.",
        "distratores": [
            "A perda total de todos os promotores de RNA ribossômico nos embriões de vertebrados aquáticos.",
            "A ação de enzimas de restrição bacterianas que cortaram as escamas em fragmentos digitais retos.",
            "Dedos esculpidos diretamente pelo impacto contínuo das nadadeiras nas pedras.",
            "A duplicação meiótica espontânea do cariótipo que converteu peixes diploides em anfíbios triploides."
        ],
        "res": "- **Etapa 1:** Analisar a expressão gênica em peixes basais: peixes expressam genes *Hoxd* em uma única fase precoce que define o eixo do braço/antebraço, mas a fase cessa antes da margem distal da nadadeira.\n- **Etapa 2:** Identificar a novidade evolutiva na linhagem dos tetrápodes: a evolução de um enhancer específico ativou uma segunda onda distal tardia de expressão de *Hoxd13*; essa fase dobrou o eixo de crescimento e permitiu a proliferação e condensação dos dígitos (autópode com falanges), inventando as patas a partir da nadadeira lobada."
    },
    {
        "enunciado": "O conceito de 'estase morfológica' (períodos de milhões de anos em que uma linhagem fóssil quase não apresenta alterações anatômicas detectáveis) é um pilar da teoria do Equilíbrio Pontuado formulada por Stephen Jay Gould e Niles Eldredge. Como os autores explicam a estase sob a ótica ecológica e populacional?",
        "correta": "Grandes populações centrais em ambientes estáveis sofrem intensa seleção estabilizadora que resiste a mudanças, ocorrendo especiação rápida e pontuada apenas em pequenas populações periféricas isoladas.",
        "distratores": [
            "As espécies em estase perdem a capacidade de realizar mutações genéticas devido ao resfriamento do magma.",
            "A estase resulta da clonagem reprodutiva de embriões fósseis que não sofrem a influência da seleção natural.",
            "Os fósseis em estase foram preservados por civilizações humanas que utilizavam formaldeído na lama.",
            "A ausência de mudanças decorre da inibição mecânica do desenvolvimento de membros."
        ],
        "res": "- **Etapa 1:** Desconstruir a visão gradualista uniforme: o registro fóssil com frequência mostra espécies que permanecem idênticas por 5 a 10 milhões de anos e depois são substituídas subitamente por novas formas.\n- **Etapa 2:** Fundamentar a teoria pontuada: a população principal é vasta e coesa, mantida em equilíbrio pela seleção estabilizadora e fluxo gênico; novidades evolutivas e especiação ocorrem rapidamente em isolados periféricos pequenos (modelo alopátrico peripátrico), que reingressam e substituem a espécie ancestral de forma abrupta na escala geológica."
    },
    {
        "enunciado": "A análise filogenômica revela que o genoma humano contém milhares de sequências derivadas de Retrovírus Endógenos (HERVs), que invadiram o DNA germinativo de ancestrais primatas há dezenas de milhões de anos e se fixaram. Um caso notável de domesticação molecular desses vírus na evolução humana é o gene da:",
        "correta": "Sincitina, uma proteína derivada do envelope retroviral que foi cooptada pelos mamíferos para formar a barreira do sinciciotrofoblasto na placenta.",
        "distratores": [
            "Insulina, cuja sequência foi copiada diretamente de bacteriófagos termófilos marinhos.",
            "Hemoglobina, que se desenvolveu a partir de cápsulas de vírus que infectavam dinossauros.",
            "Melanina, que surgiu por retrotranscrição de RNA ribossômico em células basais da epiderme.",
            "Amilase salivar, gerada por fusão meiótica de plasmídeos bacterianos na saliva de chimpanzés."
        ],
        "res": "- **Etapa 1:** Conhecer os retrovírus endógenos: são provírus que infectaram óvulos ou espermatozoides no passado e tornaram-se parte permanente da herança genética dos descendentes.\n- **Etapa 2:** Analisar a exaptação molecular da sincitina: a proteína de fusão do envelope retroviral (*env*) tem a propriedade nativa de fundir membranas celulares; na evolução dos mamíferos placentários, esse gene foi cooptado pela seleção natural para fundir as células trofoblásticas e criar a camada contínua da placenta (sinciciotrofoblasto), essencial para a nutrição e tolerância imunológica do feto."
    },
    {
        "enunciado": "No arquipélago do Havaí, uma única espécie ancestral de ave colonizadora originou mais de 50 espécies de 'honeycreepers' com extrema variedade morfológica de bicos (curvos para néctar ou robustos para sementes). Quais fatores evolutivos conjugados propiciaram essa rápida radiação adaptativa nas ilhas?",
        "correta": "Efeito fundador inicial, ausência de competidores ecológicos e de predadores mamíferos pré-existentes na ilha, gerando múltiplos nichos ecológicos vagos sob forte seleção diversificadora.",
        "distratores": [
            "Aumento da taxa de mutações induzidas pela ingestão continuada de cinzas vulcânicas ricas em sílica ácida.",
            "Bicos alongados desenvolvidos pela tentativa voluntária de quebrar madeira dura.",
            "Hibridização meiótica obrigatória com aves migratórias vindas de continentes do hemisfério norte.",
            "Clonagem reprodutiva de embriões mutantes estimulada pela ausência de radiação solar visível nas florestas."
        ],
        "res": "- **Etapa 1:** Analisar o ponto de partida biogeográfico: uma ilha vulcânica recém-erguida do mar é um ambiente virgem com milhares de oportunidades ecológicas (flores com néctar, insetos, sementes) e ausência de guildas competidoras especializadas.\n- **Etapa 2:** Integrar os mecanismos microevolutivos: o pequeno bando colonizador passa por efeito fundador; com múltiplos nichos desocupados e isolamento entre vales e ilhas do arquipélago, a seleção natural diversificadora opera sobre variações aleatórias, acelerando a divergência morfológica dos bicos e promovendo especiação radiativa."
    },
    {
        "enunciado": "Cientistas que realizam a reconstituição molecular de enzimas ancestrais em laboratório (ressurreição de proteínas ancestrais) sintetizam em bactérias a molécula predita para o ancestral comum de répteis e mamíferos. Ao testar a proteína ancestral da rodopsina (pigmento visual), verificam que ela apresentava maior absorção de luz no comprimento de onda vermelho do que as rodopsinas modernas. Esse tipo de experimento sustenta:",
        "correta": "O princípio da ancestralidade comum e a capacidade preditiva da evolução molecular em reconstruir estados fenotípicos de linhagens extintas.",
        "distratores": [
            "A teoria de que macromoléculas antigas se modificam espontaneamente para alcançar maior perfeição.",
            "O fixismo geológico que estabelece que moléculas biológicas permanecem imutáveis desde a origem da Terra.",
            "A teoria da geração espontânea comprovando que proteínas complexas nascem a partir de caldos minerais puros.",
            "A perda irreversível de todas as bases nitrogenadas púricas nas linhagens contemporâneas de vertebrados."
        ],
        "res": "- **Etapa 1:** Compreender a ressurreição proteica ancestral: através de alinhamento de sequências homólogas e modelos probabilísticos de máxima verossimilhança, deduz-se a sequência de aminoácidos do nó filogenético ancestral.\n- **Etapa 2:** Analisar a validação experimental in vitro: o gene ancestral sintetizado produz uma proteína funcional cujas propriedades bioquímicas (sensibilidade espectral) coincidem com as previsões de nicho ecológico dos ancestrais fósseis, demonstrando que a teoria evolutiva é testável e preditiva ao nível molecular."
    },
    {
        "enunciado": "O conceito de 'órgão análogo' aplica-se a estruturas que convergem para a mesma função. Contudo, em nível genético compartilhado, o estudo do desenvolvimento dos olhos de animais tão distintos como a mosca Drosophila (olho composto) e o ser humano (olho em câmara) revelou que ambos são ativados pelo mesmo gene regulador mestre homeótico (Pax6/eyeless). A presença desse mesmo gene comandando o início da formação de olhos morfologicamente análogos é explicada pela:",
        "correta": "Homologia profunda (deep homology), indicando que o circuito genético que orienta a fotorrecepção já existia no ancestral comum bilateral primitivo antes da divergência morfológica dos olhos.",
        "distratores": [
            "Contaminação do laboratório por plasmídeos bacterianos recombinantes durante a realização de testes de PCR.",
            "Clonagem reprodutiva de embriões de moscas que foram transformados em tecidos epiteliais humanos maduros.",
            "Herança de caracteres adquiridos na qual os olhos compostos de moscas se transformaram em olhos humanos por uso.",
            "Ausência de mutações e recombinações genéticas nos filos de invertebrados terrestres ao longo das eras."
        ],
        "res": "- **Etapa 1:** Identificar o aparente paradoxo: os olhos de moscas e humanos são classicamente análogos na anatomia macroscópica (olhos compostos de omatídeos vs olhos de lente única vesicular).\n- **Etapa 2:** Resolver pela homologia profunda: o gene *Pax6* é compartilhado porque o ancestral comum (*Urbilateria*) já possuía uma mancha ocular rudimentar controlada por esse gene; cada linhagem diversificou a anatomia externa ao longo de 500 milhões de anos, mantendo o interruptor genético mestre intacto no topo da cascata."
    },
    {
        "enunciado": "A análise da sequência completa do cromossomo Y humano e do cromossomo W de aves revela que ambos sofrem degradação progressiva e perda de genes codificantes ao longo do tempo evolutivo, contendo grande proporção de heterocromatina e sequências repetitivas. Qual mecanismo evolutivo explica a degeneração molecular dos cromossomos sexuais não recombinantes?",
        "correta": "A ausência de crossing-over (recombinação homóloga) com o cromossomo parceiro, o que impede a remoção de mutações deletérias por seleção natural purificadora (Catraca de Muller).",
        "distratores": [
            "A ação seletiva direta exercida por predadores carnívoros que devoram preferencialmente indivíduos machos.",
            "A clivagem contínua de telômeros por enzimas de restrição bacterianas presentes na saliva humana.",
            "O desuso mecânico dos cromossomos durante as fases de interfase e respiração celular mitocondrial.",
            "A transformação espontânea de desoxirribonucleotídeos em moléculas inorgânicas de fosfato de cálcio."
        ],
        "res": "- **Etapa 1:** Analisar a peculiaridade dos cromossomos diferenciados (Y em mamíferos XY e W em aves ZW): a maior parte de seu comprimento não recombina com o parceiro homólogo (X ou Z) durante a meiose.\n- **Etapa 2:** Aplicar a dinâmica da Catraca de Muller: em regiões sem recombinação, mutações deletérias acumulam-se de forma irreversível; como não há troca de fitas sadias com um par homólogo para regenerar cromossomos sem falhas, os genes funcionais inativam-se e degradam-se progressivamente ao longo de centenas de milhões de anos."
    },
    {
        "enunciado": "O fóssil de Tiktaalik roseae e os fósseis de tetrápodes primitivos (como Acanthostega e Ichthyostega) apresentam cinturas pélvicas maiores e mais articuladas à coluna vertebral do que os peixes basais, além de perda da conexão óssea entre a cintura escapular e o crânio (surgimento do pescoço funcional). Sob a perspectiva biomecânica e evolutiva, qual vantagem adaptativa imediata o surgimento de um pescoço móvel conferiu a esses pioneiros da terra?",
        "correta": "Permitiu que o animal movesse a cabeça lateralmente e verticalmente para caçar presas e respirar ar na superfície de águas rasas sem precisar girar todo o corpo.",
        "distratores": [
            "Possibilitou que o animal voasse acima da copa de grandes árvores coníferas para escapar de dinossauros.",
            "Permitiu a digestão direta de celulose inorgânica sem a necessidade de manter bactérias cecais fermentadoras.",
            "Eliminou compulsoriamente a exigência de realizar a divisão celular por mitose em tecidos epiteliais.",
            "Evitou que o animal sofresse o impacto da desnaturação térmica das histonas em dias ensolarados de verão."
        ],
        "res": "- **Etapa 1:** Analisar a anatomia dos peixes ósseos basais: a cintura peitoral está fundida diretamente aos ossos operculares do crânio; para olhar para o lado, o peixe precisa virar o corpo inteiro com as nadadeiras na água.\n- **Etapa 2:** Avaliar a transição em águas rasas pantanosas devonianas: a perda dos ossos operculares e a desconexão do crânio da cintura escapular criaram o pescoço verdadeiro articulado; em ambientes de vegetação densa e águas rasas, mover a cabeça de forma independente foi crucial para abocanhar presas e projetar as narinas para respirar ar atmosférico sem esforço corporal."
    },
    {
        "enunciado": "Um filósofo da biologia afirma: 'O fato de o código genético ser universal e redundante, os ribossomos serem estruturalmente homólogos em todos os seres vivos e as moléculas de ATP serem a moeda energética de bactérias a humanos é a prova mais definitiva de que toda a vida na Terra compartilha uma genealogia comum e singular (LUCA - Last Universal Common Ancestor)'. Essa proposição é considerada um fato científico consolidado porque:",
        "correta": "A probabilidade de sistemas bioquímicos e moleculares tão complexos, arbitrários e integrados terem surgido de forma idêntica e independente múltiplas vezes ao acaso é virtualmente nula.",
        "distratores": [
            "O criacionismo fixista previu matematicamente que todas as espécies utilizariam os mesmos 64 códons no ribossomo.",
            "As bactérias realizam clonagem reprodutiva de células animais no interior de rochas sedimentares do Cambriano.",
            "A geração espontânea comprovou que reações inorgânicas sintetizam moléculas de ATP prontas no solo sedimentar.",
            "Todas as moléculas de DNA são destruídas e recriadas do zero pelo sol no início de cada estação climática anual."
        ],
        "res": "- **Etapa 1:** Ponderar a arbitrariedade dos sistemas bioquímicos fundamentais: o código genético utiliza 64 trincas para 20 aminoácidos; quimicamente, outros códons e outros aminoácidos poderiam ter sido usados por linhagens que tivessem surgido separadamente.\n- **Etapa 2:** Concluir pela ancestralidade comum (LUCA): a partilha universal da mesma maquinaria central (ATP, DNA, RNAm, RNAt, ribossomos conservados, chiralidade L para aminoácidos e D para açúcares) atesta com certeza matemática que todas as linhagens da biosfera descendem de uma única população primordial de células que viveu há cerca de 3,8 bilhões de anos."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Evidências da Evolução Biológica: Paleontologia (Fósseis e Formas de Transição), Anatomia Comparada (Homologia vs Analogia), Estruturas Vestigiais, Embriologia e Evidências Moleculares (Citocromo c e Relógio Molecular)"')
    linhas.append('ebook_fonte: "em-bio-c53-obj1-evidencias-evolucao-homologia-analogia-fosseis.md"')
    linhas.append('habilidades: "EM13CNT201, EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Evidências da Evolução Biológica - Fósseis, Anatomia e Bioquímica")
    linhas.append("")

    for idx, q in enumerate(raw_questoes, 1):
        if idx == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif idx == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif idx == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        if idx <= 20:
            dif = "basico"
        elif idx <= 40:
            dif = "intermediario"
        else:
            dif = "dificil"

        objeto = "Evidências da Evolução: Fósseis, Homologia, Analogia, Embriologia e Biologia Molecular"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT201 | dificuldade: {dif} | objeto: {objeto} -->"
        linhas.append(tag)
        linhas.append(f"### Questão {idx:02d}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")

        target_letra = letras[(idx - 1) % 5]
        target_idx = letras.index(target_letra)

        opts = [None] * 5
        opts[target_idx] = q["correta"]

        d_idx = 0
        for i in range(5):
            if i != target_idx:
                opts[i] = q["distratores"][d_idx]
                d_idx += 1

        for i, opt in enumerate(opts):
            l = letras[i].lower()
            linhas.append(f"{l}) {opt}")

        linhas.append("")
        linhas.append(f"**Gabarito:** {target_letra}")
        if idx <= 40:
            linhas.append(f"**Resolução:** {q['res']}")
        else:
            linhas.append("**Resolução Detalhada:**")
            linhas.append(q["res"])
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("1. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("3. DARWIN, Charles. *A Origem das Espécies*. São Paulo: Martin Claret, 2014.")
    linhas.append("4. FUTUYMA, Douglas J.; KIRKPATRICK, Mark. *Evolução*. 4. ed. Porto Alegre: Artmed, 2021.")
    linhas.append("5. GOULD, Stephen Jay. *O Polegar do Panda: Reflexões sobre História Natural*. São Paulo: Martins Fontes, 2004.")
    linhas.append("6. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("7. RIDLEY, Mark. *Evolução*. 3. ed. Porto Alegre: Artmed, 2006.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c53.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-53-evidencias-evolucao-homologia-analogia-fosseis", "ebooks",
        "em-bio-c53-obj1-evidencias-evolucao-homologia-analogia-fosseis-exercicios.md"
    )

    # Verificações prévias rigorosas
    print("[INFO] Executando auditoria prévia de qualidade...")
    assert len(raw_questoes) == 60, f"Total de questões deve ser 60, obtido {len(raw_questoes)}"
    
    # 1. Checagem de tamanho de enunciados e alternativas
    for i, q in enumerate(raw_questoes, 1):
        if len(q["enunciado"]) > 500:
            print(f"[ALERTA] Enunciado Q{i} tem {len(q['enunciado'])} caracteres (> 500)!")
        if len(q["correta"]) > 250:
            print(f"[ALERTA] Correta Q{i} tem {len(q['correta'])} caracteres (> 250)!")
        for d_i, d in enumerate(q["distratores"]):
            if len(d) > 250:
                print(f"[ALERTA] Distrator {d_i+1} Q{i} tem {len(d)} caracteres (> 250)!")
        if i > 40:
            assert "- **Etapa 1:**" in q["res"] and "- **Etapa 2:**" in q["res"], f"Q{i} sem scaffolding!"

    # 2. Checagem de similaridade pairwise entre enunciados
    enunciados = [(i+1, q["enunciado"]) for i, q in enumerate(raw_questoes)]
    max_r = 0.0
    pior_par = None
    for i in range(len(enunciados)):
        for j in range(i+1, len(enunciados)):
            r = difflib.SequenceMatcher(None, enunciados[i][1], enunciados[j][1]).ratio()
            if r > max_r:
                max_r = r
                pior_par = (enunciados[i][0], enunciados[j][0], enunciados[i][1][:50], enunciados[j][1][:50])
                
    print(f"[INFO] Maior similaridade entre enunciados: {max_r:.1%} (Par Q{pior_par[0]} vs Q{pior_par[1]})")
    if max_r >= 0.60:
        print(f"[ERRO CRÍTICO] Similaridade pairwise de {max_r:.1%} excede o teto de 60%!")
        sys.exit(1)

    md_conteudo = gerar_markdown()
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(md_conteudo)

    print(f"[OK] Rascunho temporário gerado em: {draft_path}")
    print("[INFO] Executando validador_educamob.py...")

    validador_script = os.path.join(caminho_base, "validador_educamob.py")
    res = subprocess.run([sys.executable, validador_script, draft_path, dest_path], capture_output=True, text=True, encoding="utf-8")

    print(res.stdout)
    if res.stderr:
        print("[STDERR]", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO] Capítulo 53 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

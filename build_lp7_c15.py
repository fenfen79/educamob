# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 15: Textos Legais e o Estatuto da Igualdade Racial (7º Ano - Língua Portuguesa)
Habilidades: EF67LP17, EF67LP18, EF67LP19, EF69LP22
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis com resoluções em duas etapas)
Gabarito rigorosamente equilibrado: 12 A, 12 B, 12 C, 12 D, 12 E
"""

import sys
import difflib

# Gabaritos equilibrados (12 A, 12 B, 12 C, 12 D, 12 E)
gabaritos = [
    # Q01 - Q20 (Básicas): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    # Q21 - Q40 (Intermediárias): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    # Q41 - Q60 (Difíceis): 4A, 4B, 4C, 4D, 4E
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E",
    "A", "B", "C", "D", "E"
]

raw_questions = [
    # =============================================================
    # BÁSICO (Q01 - Q20)
    # =============================================================
    # Q01 (A)
    (
        "Como se chama a parte inicial de uma lei que resume resumidamente o seu conteúdo e finalidade no topo à direita?",
        [
            "Ementa, texto curto que indica o objetivo da norma jurídica.",
            "Caput, que expressa a regra principal de cada artigo.",
            "Alínea, subdivisão indicada por letras minúsculas no texto.",
            "Parágrafo único, que apresenta exceções à regra comum.",
            "Inciso, bloco enumerativo indicado por algarismos romanos."
        ],
        "A ementa sintetiza o conteúdo da lei e fica posicionada no cabeçalho do documento oficial."
    ),
    # Q02 (B)
    (
        "Qual é a unidade elementar de estruturação do texto de uma lei no sistema legislativo brasileiro?",
        [
            "O verso poético rimado.",
            "O artigo, que expressa comandos normativos fundamentais.",
            "O diálogo dramático teatral.",
            "A crônica informativa periódica.",
            "O conto ficcional de aventura."
        ],
        "O artigo (Art.) constitui a célula normativa básica em torno da qual a lei se estrutura."
    ),
    # Q03 (C)
    (
        "Segundo as regras da técnica legislativa brasileira, como se deve ler e pronunciar o 'Art. 8º'?",
        [
            "Artigo oito apenas.",
            "Oitavo artigo da federação.",
            "Artigo oitavo, usando o numeral ordinal.",
            "Artigo subitem oitavo.",
            "Oitava alínea regulamentar."
        ],
        "Do artigo 1º ao 9º, a técnica legislativa determina a leitura e pronúncia com numerais ordinais."
    ),
    # Q04 (D)
    (
        "Qual é o padrão gramatical e numérico obrigatório para indicar dispositivos legais a contar do 'Art. 10'?",
        [
            "Artigo décimo primeiro.",
            "Artigo décimo redondo.",
            "Artigo décima classe.",
            "Artigo dez, empregando o numeral cardinal.",
            "Artigo dezena inicial."
        ],
        "Do artigo 10 em diante, a legislação estabelece o uso obrigatório de numerais cardinais."
    ),
    # Q05 (E)
    (
        "Qual símbolo tipográfico universal representa o parágrafo em documentos jurídicos e leis brasileiras?",
        [
            "O sinal de arroba (@).",
            "O sinal de jogo da velha (#).",
            "O asterisco simples (*).",
            "A barra inclinada dupla (//).",
            "O símbolo duplo de seção (§)."
        ],
        "O parágrafo é graficamente representado pelo símbolo duplo de seção (§)."
    ),
    # Q06 (A)
    (
        "Quando um artigo de lei possui somente um parágrafo explicativo, como ele é oficialmente redigido?",
        [
            "Parágrafo único, grafado por extenso.",
            "Parágrafo primeiro ordinal.",
            "Parágrafo zero com numeração arábica.",
            "Parágrafo singular de exceção.",
            "Parágrafo solitário isolado."
        ],
        "Havendo apenas um parágrafo, adota-se a expressão obrigatória 'Parágrafo único.'."
    ),
    # Q07 (B)
    (
        "De que maneira os incisos de um artigo de lei são formalmente identificados na estrutura da norma?",
        [
            "Por letras maiúsculas entre parênteses.",
            "Por algarismos romanos em sequência lógica.",
            "Por traços horizontais contínuos.",
            "Por desenhos geométricos triangulares.",
            "Por palavras inteiras sublinhadas."
        ],
        "Os incisos são desdobramentos de artigos ou parágrafos representados por algarismos romanos (I, II, III...)."
    ),
    # Q08 (C)
    (
        "Como são demarcadas as alíneas que desdobram o conteúdo de um inciso em uma lei?",
        [
            "Por estrelas tipográficas de destaque.",
            "Por números cardinais entre colchetes.",
            "Por letras minúsculas seguidas de parêntese.",
            "Por reticências no início de cada linha.",
            "Por aspas duplas no fecho do parágrafo."
        ],
        "As alíneas representam desdobramentos de incisos identificadas por letras minúsculas (a, b, c...)."
    ),
    # Q09 (D)
    (
        "No ordenamento jurídico brasileiro, qual instrumento legal reuniu diretrizes nacionais para combater o racismo institucional?",
        [
            "O Código Florestal voltado à exploração sustentável de madeiras nobres.",
            "O Código de Trânsito Brasileiro destinado à regulamentação do tráfego urbano.",
            "O Estatuto do Torcedor instituído para coibir fraudes na venda de ingressos.",
            "O Estatuto da Igualdade Racial, que consolidou políticas públicas afirmativas.",
            "A Consolidação das Leis do Trabalho focada em benefícios previdenciários rurais."
        ],
        "O Estatuto da Igualdade Racial (Lei nº 12.288/2010) reuniu e formalizou as diretrizes estatais de combate à discriminação."
    ),
    # Q10 (E)
    (
        "Qual é o principal objetivo da criação do Estatuto da Igualdade Racial na sociedade brasileira?",
        [
            "Estimular a segregação entre grupos sociais diferentes.",
            "Impedir a entrada de estrangeiros nos cursos superiores.",
            "Cobrar impostos adicionais de quem reside em áreas rurais.",
            "Eliminar todas as comemorações cívicas da história nacional.",
            "Garantir a igualdade real de oportunidades e combater o racismo estrutural."
        ],
        "O Estatuto visa garantir a efetivação da igualdade e combater a discriminação racial histórica."
    ),
    # Q11 (A)
    (
        "Segundo o Estatuto, quem compõe a população negra para efeitos das políticas públicas nacionais?",
        [
            "O conjunto de pessoas que se autodeclaram pretas e pardas conforme o quesito do IBGE.",
            "Apenas as pessoas que residem oficialmente em comunidades de quilombo.",
            "Os indivíduos que possuem certidão de nascimento expedida fora do território nacional.",
            "Apenas os trabalhadores com curso de formação superior completo em humanas.",
            "Exclusivamente as pessoas que atuam no serviço público federal concursado."
        ],
        "A lei define população negra como as pessoas que se autodeclaram pretas e pardas nos critérios oficiais."
    ),
    # Q12 (B)
    (
        "O que caracteriza a discriminação racial de acordo com o texto expresso do Estatuto da Igualdade Racial?",
        [
            "A aceitação pacífica das tradições e manifestações de todos os povos.",
            "Toda distinção ou exclusão que anule o exercício de direitos e liberdades.",
            "A oferta de condições iguais de atendimento a qualquer cidadão.",
            "A celebração de acordos internacionais de cooperação educacional e científica.",
            "O incentivo financeiro à criação de novas bibliotecas comunitárias."
        ],
        "Discriminação racial é qualquer exclusão, restrição ou preferência que restrinja direitos e liberdades."
    ),
    # Q13 (C)
    (
        "Como o Estatuto da Igualdade Racial define as ações afirmativas no âmbito público e privado?",
        [
            "Penalidades carcerárias aplicadas a empresas que descumprirem horários.",
            "Sistemas de multas financeiras cobrados de escolas que usarem computadores.",
            "Programas e medidas especiais para corrigir desigualdades históricas de oportunidades.",
            "Regras que proíbem o acesso de jovens a centros esportivos públicos.",
            "Tributos cobrados pelo governo sobre bens importados de outros países."
        ],
        "Ações afirmativas são políticas ativas para reparar desigualdades históricas e promover oportunidades reais."
    ),
    # Q14 (D)
    (
        "Qual componente curricular tornou-se obrigatório nas escolas pela Lei 10.639 e reforçado no Estatuto?",
        [
            "O ensino exclusivo de línguas mortas sem literatura viva.",
            "Apenas o estudo da culinária típica das regiões polares.",
            "Aulas práticas de pilotagem de veículos de transporte coletivo.",
            "O ensino da História Geral da África e da Cultura Afro-Brasileira.",
            "A instrução militar sobre estratégias de navegação em alto-mar."
        ],
        "A legislação estabeleceu a obrigatoriedade do ensino de História e Cultura Afro-Brasileira nas escolas."
    ),
    # Q15 (E)
    (
        "Em relação às religiões de matriz africana, quais garantias expressas a legislação antidiscriminatória assegura?",
        [
            "A proibição de cultos e rituais fora do horário escolar normal.",
            "A exigência de autorização policial escrita para qualquer reza.",
            "A cobrança de tributos estaduais sobre as oferendas tradicionais.",
            "A limitação da frequência aos templos a pessoas de maior idade.",
            "A garantia do livre exercício dos cultos e a proteção jurídica contra a intolerância."
        ],
        "A lei garante a liberdade de consciência e culto, assegurando proteção contra vandalismos e intolerância."
    ),
    # Q16 (A)
    (
        "Qual é o direito das comunidades remanescentes de quilombos previsto no artigo 31 do Estatuto?",
        [
            "A propriedade definitiva de suas terras, devendo o Estado expedir os títulos correspondentes.",
            "A obrigação de abandonar suas lavouras para habitar áreas urbanas centrais.",
            "A perda automática da posse de suas casas em caso de plantio comunitário.",
            "A permissão temporária de permanência condicionada ao pagamento de taxas diárias.",
            "O aluguel compulsório de suas florestas para indústrias madeireiras da região."
        ],
        "O artigo 31 do Estatuto garante aos quilombolas a titulação definitiva da propriedade de suas terras ancestrais."
    ),
    # Q17 (B)
    (
        "Qual sigla identifica o sistema nacional criado para articular as políticas de igualdade racial no país?",
        [
            "SUS, voltado à atenção primária de saúde da família.",
            "Sinpir, Sistema Nacional de Promoção da Igualdade Racial.",
            "Detran, encarregado da fiscalização de carteiras de trânsito.",
            "Procon, responsável pela defesa dos direitos do consumidor.",
            "Inep, organizador de avaliações nacionais de rendimento escolar."
        ],
        "O Sinpir congrega União, estados e municípios para implementar as diretrizes da igualdade racial."
    ),
    # Q18 (C)
    (
        "Como deve ser a linguagem empregada na redação dos textos de lei segundo as diretrizes oficiais?",
        [
            "Repleta de metáforas poéticas para comover os leitores de romances.",
            "Carregada de gírias populares e construções coloquiais do dia a dia.",
            "Precisa, concisa e impessoal, sem margem para dúvidas ou ambiguidade.",
            "Enigmática e com palavras inventadas para dificultar o acesso público.",
            "Baseada em histórias infantis com personagens lendários e mitológicos."
        ],
        "A língua da lei requer precisão, sobriedade, clareza e ausência de sentidos ambíguos."
    ),
    # Q19 (D)
    (
        "Por que as leis brasileiras são redigidas com verbos no presente do indicativo com sentido de dever?",
        [
            "Para indicar que os mandamentos podem ser cumpridos no futuro distante.",
            "Para permitir que o cidadão decida livremente se deseja obedecer ou não.",
            "Para transformar o documento legislativo em uma peça literária de ficção.",
            "Para conferir força obrigatória imediata e prescritiva às normas estabelecidas.",
            "Para copiar o estilo das fábulas medievais que ensinam valores morais aos jovens."
        ],
        "O presente do indicativo legal exprime vigência obrigatória e força imperativa contínua."
    ),
    # Q20 (E)
    (
        "Que papel desempenha o caput na formulação da regra central de um dispositivo legal?",
        [
            "Apresentar a assinatura dos ministros que redigiram o documento legal.",
            "Descrever as penalidades orçamentárias aplicadas a empresas em falência.",
            "Listar as datas comemorativas aprovadas pelas prefeituras do país.",
            "Publicar fotografias dos autores de projetos de lei arquivados no plenário.",
            "Enunciar o mandamento principal da norma que orienta todos os seus desdobramentos."
        ],
        "O caput (cabeça) contém a proposição jurídica central que abre e rege o artigo."
    ),

    # =============================================================
    # INTERMEDIÁRIO (Q21 - Q40)
    # =============================================================
    # Q21 (A)
    (
        "Analise: 'Art. 11. Nos estabelecimentos de ensino fundamental e de ensino médio (...) é obrigatório o estudo da história da África'. O verbo expressa:",
        [
            "Um dever legal incontornável imposto a todas as escolas da rede pública e privada.",
            "Uma sugestão didática que os professores podem adotar apenas se tiverem tempo livre.",
            "Um conselho facultativo reservado aos colégios localizados em áreas de praia.",
            "Um pedido informal que depende da aprovação unânime dos estudantes da turma.",
            "Uma hipótese teórica válida somente para os estabelecimentos de ensino superior."
        ],
        "A expressão 'é obrigatório' evidencia o caráter prescritivo imperativo e vinculante da legislação educacional."
    ),
    # Q22 (B)
    (
        "Em um processo seletivo, candidatos negros com a mesma pontuação recebem salários menores. De acordo com o Estatuto, essa prática é:",
        [
            "Uma conduta autorizada pelo princípio da autonomia das empresas privadas.",
            "Uma discriminação racial direta e ilegal que viola o princípio de igualdade no trabalho.",
            "Um modelo legítimo de corte de despesas admitido pelos órgãos trabalhistas.",
            "Uma decorrência natural das leis de mercado que dispensa a atuação de fiscais.",
            "Uma ação afirmativa benéfica que estimula a competição individual nos escritórios."
        ],
        "Remunerar de modo desigual pessoas que exercem a mesma atividade por motivo de cor é crime e discriminação ilícita."
    ),
    # Q23 (C)
    (
        "Ao ler 'Art. 4º, § 2º, inciso III, alínea b', como o estudante deve interpretar essa sequência hierárquica?",
        [
            "A alínea é o texto maior que comanda o artigo e anula todos os outros incisos.",
            "O inciso anula a autoridade do caput e cria uma lei independente do código.",
            "A alínea b detalha o inciso III, que desdobra o § 2º, subordinado ao caput do artigo 4º.",
            "O parágrafo é uma sugestão poética sem valor formal perante os tribunais judiciais.",
            "Todos os elementos são blocos soltos sem nenhuma hierarquia entre si na lei."
        ],
        "A hierarquia legal subordina as alíneas aos incisos, estes aos parágrafos e estes ao caput do artigo."
    ),
    # Q24 (D)
    (
        "Por qual razão histórica o Estatuto da Igualdade Racial rejeita o mito da 'democracia racial' no Brasil?",
        [
            "Porque considera que os impostos municipais são cobrados com rigor em todo o país.",
            "Porque pretende proibir que pessoas de etnias diferentes convivam em locais públicos.",
            "Porque busca impedir a divulgação de músicas folclóricas de compositores nacionais.",
            "Porque reconhece que as marcas da escravidão geraram disparidades socioeconômicas reais.",
            "Porque nega a importância da educação básica na construção da cidadania participativa."
        ],
        "O Estatuto reconhece as desigualdades herdadas do passado colonial e a urgência de políticas de reparação ativa."
    ),
    # Q25 (E)
    (
        "Uma escola recusa matrícula a um estudante porque ele utiliza guias de proteção de sua religião de matriz africana. A conduta da escola:",
        [
            "Encontra respaldo na liberdade das diretorias escolares de criarem regras internas.",
            "Constitui procedimento pedagógico recomendado para manter a padronização das salas.",
            "Está autorizada pela legislação federal desde que haja aviso prévio no ato da inscrição.",
            "Pode ser aplicada sempre que os familiares não apresentarem atestado médico formal.",
            "Viola o Estatuto da Igualdade Racial e comete crime de racismo e intolerância religiosa."
        ],
        "Impedir o acesso escolar motivado por vestimenta ou símbolo religioso de matriz africana é crime inafiançável."
    ),
    # Q26 (A)
    (
        "De que maneira as cotas raciais em universidades públicas atuam para promover a igualdade de oportunidades?",
        [
            "Constituem ações afirmativas destinadas a acelerar a inclusão e reduzir abismos históricos.",
            "Representam privilégios temporários concedidos a pessoas com notas inferiores sem motivo.",
            "Funcionam como medidas de punição financeira contra os estudantes de classes abastadas.",
            "Trata-se de mecanismo provisório para desestimular a pesquisa científica nos estados.",
            "Servem apenas para preencher vagas desocupadas em cursos com baixa procura regional."
        ],
        "As cotas são instrumentos consagrados de ação afirmativa para garantir equidade de acesso ao ensino superior."
    ),
    # Q27 (B)
    (
        "Em um texto legislativo, o que significa dizer que uma norma jurídica possui eficácia vinculante?",
        [
            "Significa que ela vale unicamente para quem concordar com seus termos em assembleia.",
            "Significa que ela obriga o cumprimento por parte de todos os destinatários alcançados pela lei.",
            "Significa que ela perde a validade se chover forte na data de sua publicação no diário.",
            "Significa que seu texto pode ser modificado individualmente por qualquer cidadão leitor.",
            "Significa que seus mandamentos são recomendações estéticas sem sanções punitivas formais."
        ],
        "Eficácia vinculante expressa a obrigatoriedade imperativa da lei sobre os governantes e a sociedade."
    ),
    # Q28 (C)
    (
        "Considere: 'Parágrafo único. Os programas referidos no caput serão avaliados a cada dois anos'. A função desse parágrafo é:",
        [
            "Substituir integralmente a regra geral estabelecida no início do artigo correspondente.",
            "Declarar que a lei foi cancelada e que novos projetos devem ser protocolados na câmara.",
            "Complementar a regra do caput determinando um prazo específico para a aferição dos resultados.",
            "Proibir que a sociedade civil organizada tenha acesso aos relatórios governamentais.",
            "Transferir a responsabilidade da fiscalização para entidades privadas estrangeiras."
        ],
        "O parágrafo único estabelece uma condição e temporalidade de avaliação ligada diretamente ao caput."
    ),
    # Q29 (D)
    (
        "Qual é o objetivo de incluir a História Geral da África no currículo escolar obrigatório do Ensino Fundamental?",
        [
            "Substituir o ensino da língua portuguesa por dialetos medievais africanos.",
            "Descartar o estudo das ciências naturais para priorizar lendas mitológicas antigas.",
            "Estimular disputas desportivas internacionais entre colégios de cidades litorâneas.",
            "Romper a visão eurocêntrica e reconhecer a riqueza civilizatória dos povos africanos.",
            "Garantir bolsas de intercâmbio escolar exclusivas para quem mora em capitais."
        ],
        "O estudo histórico da África desmistifica preconceitos e valoriza a ancestralidade e saberes formadores do país."
    ),
    # Q30 (E)
    (
        "Por que as leis brasileiras evitam termos polissêmicos ou figuras de linguagem poéticas na sua redação?",
        [
            "Porque os redatores parlamentares desconhecem as figuras de linguagem tradicionais.",
            "Porque o papel oficial das gráficas públicas é incompatível com textos que tenham rimas.",
            "Porque o regimento interno do Congresso exige que todas as leis sejam lidas cantando.",
            "Porque os magistrados e juízes não têm autorização legal para ler poemas em casa.",
            "Porque a segurança jurídica depende de termos com significado exato, direto e unívoco."
        ],
        "Evitar polissemia assegura que a norma seja aplicada de maneira justa e uniforme sem interpretações erráticas."
    ),
    # Q31 (A)
    (
        "Um município aprova uma lei que proíbe apresentações culturais afro-brasileiras em praças públicas. Essa norma local é:",
        [
            "Inconstitucional e inválida por ferir a liberdade cultural e o Estatuto da Igualdade Racial.",
            "Plenamente legítima porque as câmaras de vereadores têm autoridade absoluta nas cidades.",
            "Válida caso a maioria dos comerciantes locais assine um documento apoiando a restrição.",
            "Aceitável desde que as manifestações ocorram em recintos fechados mediante pagamento de taxa.",
            "Correta se a prefeitura construir um galpão distante do centro urbano para os artistas."
        ],
        "Normas municipais não podem violar a Constituição nem o Estatuto federal, sendo nulas se proibirem cultura negra."
    ),
    # Q32 (B)
    (
        "No Estatuto da Igualdade Racial, a proteção aos remanescentes de quilombos fundamenta-se:",
        [
            "Em concessões temporárias de terras que podem ser revogadas a cada nova eleição.",
            "No reconhecimento de direitos históricos originários e na preservação de modos de vida ancestrais.",
            "Na obrigatoriedade de conversão dos moradores em trabalhadores de fábricas urbanas.",
            "No pagamento de aluguéis mensais para a superintendência do patrimônio da União.",
            "Na proibição do cultivo de hortaliças e criação de animais para consumo familiar."
        ],
        "A titulação das terras quilombolas repara a espoliação histórica e garante a sobrevivência de sua cultura."
    ),
    # Q33 (C)
    (
        "Por que os conselhos de igualdade racial são fundamentais para o controle social das decisões governamentais?",
        [
            "Reduzir o quadro de professores nas escolas públicas de periferia dos municípios.",
            "Impedir que cidadãos comuns façam queixas na ouvidoria dos ministérios federais.",
            "Assegurar o controle social democrático e a escuta ativa das demandas da comunidade negra.",
            "Substituir o trabalho pericial dos delegados de polícia e dos promotores de justiça.",
            "Eliminar a necessidade de votação parlamentar para aprovação de leis financeiras."
        ],
        "Os conselhos garantem que a sociedade civil fiscalize e oriente as ações estatais contra a desigualdade."
    ),
    # Q34 (D)
    (
        "Se uma propaganda comercial associa cor de pele a situações de inferioridade ou servidão, o Estatuto permite:",
        [
            "Que a sociedade civil tolere o comercial caso a música de fundo seja animada.",
            "Que o anunciante receba prêmios de criatividade em festivais de publicidade regional.",
            "Que as emissoras cobrem valores maiores para exibir o anúncio nos horários nobres.",
            "Que o Ministério Público e entidades civis acionem a Justiça por ofensa coletiva e racismo.",
            "Que os consumidores sejam multados se mudarem de canal durante a transmissão da peça."
        ],
        "A legislação proíbe veiculações discriminatórias e legitima a responsabilização cível e penal dos autores."
    ),
    # Q35 (E)
    (
        "O artigo 1º, inciso II do Estatuto define desigualdade racial como 'diferenciação injustificada'. Isso significa que:",
        [
            "Toda desigualdade é natural e decorre puramente da vontade individual dos indivíduos.",
            "O Estado brasileiro considera corretas as diferenças financeiras geradas por herança familiar.",
            "A lei só atua quando todos os prejudicados apresentam diplomas escolares idênticos.",
            "As empresas privadas estão isentas de cumprir as diretrizes dos direitos fundamentais.",
            "As barreiras que excluem pessoas negras de oportunidades não possuem justificativa ética ou legal."
        ],
        "A lei tipifica como inaceitável a desvantagem que atinge a população negra sem lastro de justiça."
    ),
    # Q36 (A)
    (
        "Como a técnica legislativa orienta a redação de incisos que enumeram competências de um órgão público?",
        [
            "Cada inciso deve iniciar com verbo no infinitivo ou substantivo que indique a ação a cumprir.",
            "Cada inciso deve trazer rimas infantis para facilitar a memorização por crianças de creches.",
            "Cada inciso precisa conter no mínimo quinhentas palavras para valorizar o trabalho jurídico.",
            "Os incisos devem misturar idiomas estrangeiros para demonstrar conhecimento internacional.",
            "Os incisos devem ser redigidos em ordem alfabética inversa sem algarismos romanos."
        ],
        "Os incisos enumeram atribuições de modo padronizado, iniciando com verbos no infinitivo ou formas substantivas claras."
    ),
    # Q37 (B)
    (
        "Qual motivo de saúde pública levou à criação do programa de atenção integral à anemia falciforme na rede pública?",
        [
            "Porque é uma doença contagiosa que exige o fechamento de aeroportos internacionais.",
            "Porque é uma condição genética de alta prevalência na população negra que requer cuidados especializados.",
            "Porque os postos de saúde de bairros periféricos contavam com excesso de médicos no plantão.",
            "Porque a legislação sanitária proíbe o tratamento de doenças comuns em hospitais gerais.",
            "Porque o Ministério da Saúde resolveu transferir o atendimento de pacientes para farmácias caseiras."
        ],
        "O Estatuto reconhece particularidades genéticas e garante políticas específicas de saúde pública no SUS."
    ),
    # Q38 (C)
    (
        "Em qual situação a adoção de medidas afirmativas em concursos públicos respeita o princípio constitucional da igualdade?",
        [
            "Quando elimina a necessidade de realização de provas teóricas e práticas pelos candidatos.",
            "Quando concede posse vitalícia nos cargos sem necessidade de comprovação de escolaridade.",
            "Quando promove a igualdade material, criando condições para que desiguais concorram com equidade.",
            "Quando proíbe que candidatos de outros estados da federação participem do processo seletivo.",
            "Quando reserva cem por cento das vagas da administração exclusivamente a uma única família."
        ],
        "A igualdade material consiste em tratar desigualmente os desiguais na medida de suas desigualdades para alcançar a justiça."
    ),
    # Q39 (D)
    (
        "Quando um cidadão sofre injúria racial em um ambiente esportivo, qual é a natureza jurídica dessa agressão no Brasil?",
        [
            "Trata-se de brincadeira inofensiva própria do entusiasmo das torcidas de futebol.",
            "Trata-se de desentendimento comum que deve ser resolvido unicamente com um pedido de desculpas.",
            "Trata-se de contravenção leve que prescreve em vinte e quatro horas caso ninguém reclame.",
            "Trata-se de crime inafiançável e imprescritível de racismo, passível de punição penal severa.",
            "Trata-se de infração de trânsito punida com perda de pontos na carteira de habilitação."
        ],
        "A equiparação legal tornou a injúria racial crime de racismo, inafiançável e imprescritível perante a Constituição."
    ),
    # Q40 (E)
    (
        "Qual é a importância pedagógica de os alunos do 7º ano estudarem a estrutura dos textos legais?",
        [
            "Aprender a redigir contratos comerciais complexos para compra e venda de empresas.",
            "Tornar-se habilitados para atuar como advogados em tribunais de justiça do país.",
            "Decorar todos os números dos artigos de leis para obter premiações em gincanas da escola.",
            "Aprender a evitar o pagamento de taxas municipais e impostos obrigatórios no comércio.",
            "Compreender seus direitos e deveres e capacitar-se para exercer a cidadania ativa e participativa."
        ],
        "Conhecer a língua da lei desenvolve a consciência cidadã e fortalece a defesa dos direitos na vida pública."
    ),

    # =============================================================
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # =============================================================
    # Q41 (A)
    (
        "Analise: 'Art. 39. O poder público promoverá ações afirmativas para a inclusão da população negra no mercado de trabalho'. Como interpretar a força verbal dessa regra?",
        [
            "O verbo 'promoverá' estabelece um dever estatal compulsório e irrenunciável de formular políticas de inclusão.",
            "O verbo expressa mera possibilidade futura dependente de sobra orçamentária dos ministérios.",
            "A regra transfere para as famílias pobres o custo total da abertura de postos de trabalho no país.",
            "O texto tem caráter meramente informativo sem autorizar a cobrança por parte dos cidadãos.",
            "A disposição legal é nula por interferir indevidamente na liberdade econômica das empresas privadas."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Na linguagem jurídica, o verbo no futuro com valor asseverativo ('promoverá') opera como imposição mandatória do Estado.\n>\n"
            "> - **Etapa 2:** O mandamento vincula as políticas de emprego e renda, legitimando que órgãos como o Ministério Público exijam o cumprimento prático da inclusão."
        )
    ),
    # Q42 (B)
    (
        "Uma escola privada alega que não ensina História da África porque a mensalidade é paga pelos pais e estes preferem temas europeus. O que a lei determina?",
        [
            "A escola tem razão pois contratos particulares de ensino sobrepõem-se às leis federais.",
            "A escola comete infração legal grave, pois a obrigatoriedade fixada no Art. 11 do Estatuto atinge todas as redes.",
            "A escola pode substituir o tema por viagens de férias a parques temáticos de entretenimento.",
            "A escola deve apenas enviar uma circular aos pais explicando que a história clássica é prioritária.",
            "A escola está isenta do cumprimento desde que obtenha declaração de apoio da associação do bairro."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A legislação educacional (Lei 10.639 e Art. 11 do Estatuto) possui natureza de ordem pública e alcance nacional irrestrito.\n>\n"
            "> - **Etapa 2:** Nenhuma instituição particular pode alegar autonomia contratual ou vontade de clientes para descumprir as diretrizes curriculares nacionais obrigatórias."
        )
    ),
    # Q43 (C)
    (
        "Considere: 'Art. 1º, § 1º, inciso I: discriminação racial'. Um candidato negro é barrado em uma vaga de recepção sob a alegação de 'não ter boa aparência'. Julgue a conduta.",
        [
            "É conduta aceitável em empresas que atuam com atendimento visual de clientes sofisticados.",
            "Trata-se de preferência estética subjetiva que a ordem jurídica reconhece como legítima.",
            "Constitui ato ilícito e crime de discriminação racial camuflado sob expressão preconceituosa.",
            "É um critério profissional técnico amparado pela legislação de recrutamento de funcionários.",
            "Trata-se de prática permitida desde que a empresa ofereça uma vaga no setor de estoques."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O termo 'boa aparência' tem sido historicamente utilizado como código velado para barrar pessoas negras do contato com o público.\n>\n"
            "> - **Etapa 2:** A conduta amolda-se com precisão à definição legal de discriminação racial (Art. 1º, parágrafo único, I), gerando responsabilização penal e civil."
        )
    ),
    # Q44 (D)
    (
        "Em um projeto de lei municipal, o vereador redige: 'Artigo décimo primeiro: serão criadas hortas nos quilombos'. Qual erro de técnica legislativa ocorreu?",
        [
            "O vereador utilizou numeral cardinal quando a técnica exige numeral fracionário.",
            "O vereador deveria ter escrito o artigo utilizando algarismos romanos minúsculos.",
            "O texto deveria ter sido grafado em verso e rima segundo o regimento municipal.",
            "A partir do artigo 10, a técnica legislativa federal determina o uso de numeral cardinal ('Artigo 11').",
            "A técnica legislativa proíbe terminantemente a criação de artigos com numeração superior a dez."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A Lei Complementar nº 95/1998 prescreve numeração ordinal apenas do artigo 1º ao 9º.\n>\n"
            "> - **Etapa 2:** Do artigo 10 em diante, a designação deve ser cardinal: deve-se ler e grafar 'Artigo 11' e não 'Artigo décimo primeiro'."
        )
    ),
    # Q45 (E)
    (
        "Uma comunidade quilombola aguarda a titulação de suas terras e sofre ameaças de invasão por madeireiros. À luz do Art. 31 do Estatuto, que providência cabe ao Estado?",
        [
            "Ordenar a remoção pacífica dos quilombolas para periferias de cidades vizinhas.",
            "Sugerir que a comunidade arque com os custos de advogados particulares internacionais.",
            "Conceder licença para que os madeireiros explorem a vegetação durante os finais de semana.",
            "Determinar o pagamento de impostos atrasados sobre as árvores nativas preservadas.",
            "Garantir a proteção das famílias e acelerar a expedição definitiva dos títulos de propriedade."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O Art. 31 do Estatuto impõe ao poder público o dever indeclinável de emitir a titulação definitiva das terras quilombolas.\n>\n"
            "> - **Etapa 2:** A inércia estatal viola comando legal expresso, autorizando ações judiciais para proteger o território e repelir invasores ilegais."
        )
    ),
    # Q46 (A)
    (
        "Analise: 'Art. 24. O direito à liberdade de consciência e de crença é inviolável (...), sendo assegurado o livre exercício dos cultos religiosos de matriz africana'. O texto consagra:",
        [
            "A imunidade e proteção constitucional contra perseguições, vandalismos e discriminações religiosas.",
            "A subordinação dos cultos de matriz africana à fiscalização prévia de templos majoritários.",
            "A obrigatoriedade de cobrança de dízimos para manutenção de sedes governamentais.",
            "A proibição do uso de instrumentos musicais percussivos durante rituais religiosos sagrados.",
            "A autorização expressa para que moradores vizinhos interrompam orações que considerem estranhas."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O caput do Art. 24 reafirma a garantia fundamental de inviolabilidade da liberdade de crença prevista na Carta de 1988.\n>\n"
            "> - **Etapa 2:** Ao mencionar explicitamente as tradições de matriz africana, a norma confere blindagem jurídica contra o preconceito e ataques a terreiros."
        )
    ),
    # Q47 (B)
    (
        "Um texto de lei apresenta: 'Art. 5º São objetivos do programa: I - promover a saúde; II - reduzir a evasão; III - capacitar jovens'. Esses blocos são:",
        [
            "Parágrafos numerados em ordem ordinal que estabelecem exceções ao mandamento.",
            "Incisos representados por algarismos romanos que enumeram os objetivos em lista articulada.",
            "Alíneas minúsculas subordinadas que trazem desdobramentos de detalhe operacional.",
            "Itens numéricos arábicos criados para separar orações subordinadas substantivas.",
            "Ementas setoriais distribuídas ao longo dos capítulos para orientar a leitura da norma."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** Na técnica legislativa pátria, a enumeração de deveres ou finalidades sob o caput faz-se prioritariamente por meio de incisos.\n>\n"
            "> - **Etapa 2:** A identificação por numerais romanos (I, II, III) confirma formalmente a natureza de incisos subordinados ao caput do artigo 5º."
        )
    ),
    # Q48 (C)
    (
        "O Estatuto define população negra como as pessoas que se autodeclaram pretas e pardas. Qual é o fundamento sociológico dessa formulação?",
        [
            "Copiar padrões de censos realizados em nações que não passaram por miscigenação.",
            "Permitir que a cor da pele seja avaliada unicamente por comissões de exames de sangue.",
            "Reconhecer que pretos e pardos compartilham vulnerabilidades históricas decorrentes do racismo estrutural.",
            "Impedir que pessoas pardas tenham acesso aos serviços de atendimento do sistema de saúde.",
            "Facilitar o cancelamento de cadastros de aposentadoria de cidadãos que residam em fazendas."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O IBGE agrega as categorias 'preto' e 'pardo' na denominação população negra para fins estatísticos e demográficos.\n>\n"
            "> - **Etapa 2:** Sociologicamente, ambos os grupos enfrentam índices equivalentes de desigualdade em renda, saneamento, escolaridade e violência."
        )
    ),
    # Q49 (D)
    (
        "Um órgão governamental publica edital de concurso com 20% das vagas reservadas para cotas raciais. Um participante alega que a medida fere a igualdade. Como a lei responde?",
        [
            "Concorda com o participante e determina a anulação imediata das cotas no concurso.",
            "Transfere as vagas reservadas para os candidatos com maior patrimônio financeiro.",
            "Afirma que concursos públicos não precisam respeitar os tratados internacionais.",
            "Rejeita a alegação, pois as cotas são ações afirmativas para concretizar a igualdade material e corrigir exclusões.",
            "Determina que os candidatos cotistas sejam contratados com salários reduzidos pela metade."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O Supremo Tribunal Federal e o Estatuto pacificaram a constitucionalidade das ações afirmativas no ingresso ao serviço público.\n>\n"
            "> - **Etapa 2:** A reserva temporária de vagas concretiza o ideal de justiça redistributiva sem anular a exigência de aprovação em provas públicas."
        )
    ),
    # Q50 (E)
    (
        "Ao examinar a ementa de uma lei, um estudante lê: 'Institui o Estatuto da Igualdade Racial e dá outras providências'. A expressão 'dá outras providências' indica:",
        [
            "Que a lei foi arquivada pelo presidente e não tem nenhum efeito normativo.",
            "Que o diploma legislativo comete erros gramaticais e precisa de nova votação.",
            "Que o texto estabelece penalidades exclusivas para as forças armadas do país.",
            "Que todos os artigos da norma tratam de impostos aduaneiros e de importação.",
            "Que a lei contém disposições complementares correlatas ao tema principal enunciado."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A fórmula 'dá outras providências' é praxe da técnica legislativa brasileira para assinalar a presença de normas acessórias ligadas ao assunto central.\n>\n"
            "> - **Etapa 2:** Informa ao leitor que a lei não apenas cria o Estatuto, mas altera normas preexistentes para harmonizar o ordenamento jurídico."
        )
    ),
    # Q51 (A)
    (
        "Considere: 'Art. 8º É assegurado aos remanescentes das comunidades dos quilombos o direito à preservação de seus monumentos históricos'. O adjetivo 'remanescentes' expressa:",
        [
            "A continuidade histórica de grupos tradicionais que resistiram à escravidão e mantêm vínculo ancestral com a terra.",
            "A condição de pessoas que foram transferidas involuntariamente de estado pela defesa civil.",
            "A natureza provisória de habitantes que alugaram terras por tempo determinado.",
            "O estatuto de estrangeiros que receberam autorização temporária de permanência no país.",
            "A situação de trabalhadores rurais que prestam serviços eventuais durante o plantio."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O termo 'remanescente' possui sentido histórico-jurídico que consagra a ancestralidade e resistência dos quilombos no Brasil.\n>\n"
            "> - **Etapa 2:** O mandamento assegura que seu legado cultural, material e imaterial seja protegido pelo patrimônio público nacional."
        )
    ),
    # Q52 (B)
    (
        "Um morador sofre agressão verbal racista e a autoridade policial tenta registrar a queixa como 'mero desentendimento entre vizinhos'. Como avaliar essa conduta policial?",
        [
            "Correta, pois a polícia tem autoridade soberana para ignorar termos racistas na rua.",
            "Inadequada e ilegal, pois a autoridade deve tipificar o ato como crime de racismo conforme a legislação em vigor.",
            "Adequada, pois ofensas verbais entre particulares não possuem relevância penal no Brasil.",
            "Permitida, desde que o agressor pague uma indenização simbólica de dez reais no balcão.",
            "Recomendada, para desestimular a abertura de novos processos nos tribunais da cidade."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A lei equiparou a injúria racial ao crime de racismo, tornando obrigatória a instauração de inquérito criminal inafiançável.\n>\n"
            "> - **Etapa 2:** Minimizar a agressão como simples atrito desqualifica a gravidade do crime e perpetua a impunidade estrutural do racismo."
        )
    ),
    # Q53 (C)
    (
        "No estudo de um artigo de lei, observa-se a seguinte estrutura: '§ 1º (...) a) (...); b) (...)'. O que representam as letras 'a' e 'b'?",
        [
            "Artigos complementares aprovados em plebiscito popular municipal.",
            "Ementas regionais destinadas a magistrados que atuam em comarcas do interior.",
            "Alíneas subordinadas ao parágrafo primeiro para desdobrar minuciosamente suas hipóteses.",
            "Incisos cardinais que revogam os mandamentos centrais estabelecidos no caput.",
            "Parágrafos soltos adicionados após a sanção definitiva da presidência da república."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Na técnica legislativa federal, letras minúsculas em sequência (a, b, c) designam formalmente as alíneas.\n>\n"
            "> - **Etapa 2:** As alíneas servem para detalhar itens ou condições subordinadas imediatamente a um parágrafo ou a um inciso."
        )
    ),
    # Q54 (D)
    (
        "Uma empresa de comunicação veicula programa zombando de penteados e traços físicos de pessoas negras. À luz do Estatuto, que consequência jurídica pode advir?",
        [
            "O programa receberá incentivos fiscais da comissão de cultura para aumentar a audiência.",
            "O apresentador ficará isento de penalidades caso afirme que se tratava de comédia inocente.",
            "A emissora poderá continuar as exibições desde que mude o horário para as madrugadas.",
            "A empresa responderá judicialmente por dano moral coletivo e discriminação racial difusa.",
            "Os telespectadores ofendidos perderão o direito de acionar os órgãos de defesa civil."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** A difusão midiática de estigmas raciais ultrapassa a ofensa individual e agride a honra coletiva de toda a população negra.\n>\n"
            "> - **Etapa 2:** O Ministério Público pode ajuizar Ação Civil Pública com base no Estatuto exigindo indenizações vultosas e direito de resposta proporcional."
        )
    ),
    # Q55 (E)
    (
        "Por qual motivo o Artigo 1º do Estatuto da Igualdade Racial cuidou de conceituar tecnicamente os termos 'discriminação', 'desigualdade' e 'ações afirmativas'?",
        [
            "Para transformar a lei em um dicionário escolar de consulta facultativa para vestibulandos.",
            "Para demonstrar a erudição literária dos deputados que integraram a comissão redatora.",
            "Para impedir que cidadãos com pouca leitura tenham acesso aos tribunais judiciais do país.",
            "Para substituir os manuais de língua portuguesa por volumes de direito administrativo.",
            "Para conferir rigor conceitual unívoco, orientando os juízes e impedindo interpretações distorcidas."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A definição de conceitos centrais no pórtico da lei delimita o alcance exato das normas e sanções.\n>\n"
            "> - **Etapa 2:** Evita que juízes ou gestores esvaziem a proteção legal alegando dúvidas sobre o que constitui racismo ou ação afirmativa."
        )
    ),
    # Q56 (A)
    (
        "Considere: 'Art. 43. O poder público estimulará as atividades esportivas nas comunidades quilombolas e nos bairros populares'. O vocábulo 'estimulará' denota:",
        [
            "Diretriz programática vinculante que orienta os orçamentos e as políticas públicas de lazer.",
            "Ordem judicial de fechamento de quadras esportivas administradas por associações comunitárias.",
            "Permissão para que as prefeituras cobrem ingressos de crianças para acesso aos campos.",
            "Aviso de que as atividades esportivas serão canceladas em caso de queda de arrecadação.",
            "Sugestão para que as famílias financiem reformas em clubes particulares da cidade."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Em textos normativos, verbos no futuro com teor de incentivo operam como diretrizes programáticas do Estado.\n>\n"
            "> - **Etapa 2:** O comando exige destinação de verbas e planos de fomento ao esporte como direito de cidadania da juventude periférica."
        )
    ),
    # Q57 (B)
    (
        "Um projeto escolar propõe debates sobre o Estatuto da Igualdade Racial. Um estudante alega que leis não devem ser estudadas na escola. Como justificar o projeto?",
        [
            "Afirmar que o estudo de leis substitui integralmente a necessidade de aprender matemática.",
            "Explicar que decodificar textos de lei desenvolve a leitura crítica e emancipa o jovem como sujeito de direitos.",
            "Informar que a leitura de diplomas legais é exigida apenas de quem pretende ingressar na carreira policial.",
            "Declarar que debater leis escolares serve apenas para preencher horários vagos no calendário.",
            "Reconhecer que o estudo legal deve ficar restrito aos alunos que possuem notas altas em gramática."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** A BNCC (EF67LP17, EF69LP22) estabelece a análise do gênero normativo como competência essencial do campo da vida pública.\n>\n"
            "> - **Etapa 2:** Compreender a linguagem legal permite ao estudante reconhecer violações, combater o racismo e atuar com autonomia democrática."
        )
    ),
    # Q58 (C)
    (
        "Analise o parágrafo: 'Parágrafo único. A participação de artistas negros em produções audiovisuais será incentivada'. Esse mandamento visa combater:",
        [
            "O pagamento de salários a roteiristas de cinema que trabalham na produção independente.",
            "A exibição de filmes nacionais em salas de cinema localizadas em shoppings centers.",
            "A sub-representação histórica e o apagamento estético de pessoas negras nos meios de comunicação.",
            "O uso de equipamentos modernos de filmagem em produções gravadas fora dos estúdios.",
            "A contratação de atores estrangeiros para interpretar personagens da dramaturgia internacional."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Historicamente, a teledramaturgia e o cinema brasileiros relegaram atores negros a papéis secundários ou estereotipados.\n>\n"
            "> - **Etapa 2:** O mandamento normativo visa induzir a diversidade e garantir visibilidade digna aos profissionais da cultura negra."
        )
    ),
    # Q59 (D)
    (
        "Em um processo licitatório, o edital exige que a empresa contratada comprove programa interno de combate ao racismo. A legitimidade dessa exigência decorre:",
        [
            "De capricho administrativo de fiscais municipais que desejam atrasar a assinatura de contratos.",
            "De normas internacionais de comércio exterior que proíbem empresas nacionais de prestar serviços.",
            "De diretrizes regimentais restritas aos colégios federais que não possuem validade geral.",
            "Do poder regulatório do Estado em utilizar as contratações públicas para induzir a igualdade racial.",
            "De convênios particulares assinados por sindicatos de trabalhadores do setor de transportes."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O Estatuto da Igualdade Racial autoriza a administração pública a criar incentivos para empresas que adotem ações afirmativas.\n>\n"
            "> - **Etapa 2:** Condicionar contratos à promoção da equidade utiliza a força de compra do Estado como vetor de transformação social contra o racismo."
        )
    ),
    # Q60 (E)
    (
        "Ao finalizar a leitura do Estatuto da Igualdade Racial, qual síntese conceitual expressa com exatidão o seu papel na ordem jurídica brasileira?",
        [
            "Um conjunto de recomendações facultativas sem poder de sanção ou obrigatoriedade estatal.",
            "Um diploma que revoga todas as leis trabalhistas do país para criar tribunais autônomos.",
            "Um tratado de política internacional que cuida apenas da recepção de migrantes temporários.",
            "Uma coletânea de crônicas literárias escritas para homenagear personalidades do século dezenove.",
            "Um diploma legal imperativo que instrumentaliza o combate ao racismo e consolida a igualdade material."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O Estatuto é norma cogente vinculante dotada de densidade jurídica e mecanismos institucionais de efetivação (Sinpir).\n>\n"
            "> - **Etapa 2:** Ele simboliza a vitória da luta cívica contra a discriminação racial, conferindo amparo legal à dignidade, à memória e aos direitos do povo negro."
        )
    )
]

def validar_regras():
    print(f"Total de questões: {len(raw_questions)}")
    assert len(raw_questions) == 60, f"Esperava 60 questões, obteve {len(raw_questions)}"
    
    # 1. Contagem do gabarito
    cont = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    for g in gabaritos:
        cont[g] += 1
    print("Contagem do gabarito:", cont)
    for letra, qtd in cont.items():
        assert qtd == 12, f"Erro no gabarito: {letra} possui {qtd} ocorrências!"

    # 2. Comprimento e termos proibidos
    termos_proibidos = [
        "consubstancia", "prerrogativa", "prescinde", "inexorável", "efêmera",
        "estamental", "macroeconômico", "deixis", "dêitico", "oração reduzida",
        "mesóclise", "dicotomia", "assertiva", "elucubração", "R$"
    ]
    for idx, (enunc, alts, res) in enumerate(raw_questions):
        q_num = idx + 1
        assert len(enunc) <= 420, f"Q{q_num}: Enunciado com {len(enunc)} chars (> 420)"
        for a_idx, alt in enumerate(alts):
            assert len(alt) <= 210, f"Q{q_num} alt {chr(97+a_idx)}: {len(alt)} chars (> 210)"
        
        texto_completo = enunc + " " + " ".join(alts) + " " + (res if isinstance(res, str) else "")
        for t in termos_proibidos:
            assert t.lower() not in texto_completo.lower(), f"Q{q_num}: termo proibido '{t}' detectado!"

    # 3. Similaridade cruzada (< 55%)
    enunciados = [q[0] for q in raw_questions]
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            r = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            assert r < 0.55, f"Q{i+1} e Q{j+1} similares ({r*100:.1f}%): '{enunciados[i][:40]}' vs '{enunciados[j][:40]}'"

    # 4. Prefixo de 3 palavras (<= 6)
    prefixos = {}
    for enunc in enunciados:
        palavras = enunc.strip().split()
        if len(palavras) >= 3:
            pfx = " ".join(palavras[:3]).lower()
            prefixos[pfx] = prefixos.get(pfx, 0) + 1
    max_pfx = max(prefixos.values())
    print(f"Máximo de repetição de prefixo de 3 palavras: {max_pfx}")
    assert max_pfx <= 6, f"Prefixo excedeu limite de 6 repetições: {prefixos}"

def gerar_markdown():
    header = """---
série: "7º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo de Atuação na Vida Pública"
objeto_de_conhecimento: "Textos Reivindicatórios e Normativos: O Estatuto da Igualdade Racial, Legislação Antidiscriminatória e a Estrutura Linguística dos Textos de Lei"
habilidades: "EF67LP17, EF67LP18, EF67LP19, EF69LP22"
ebook_fonte: "ef67lp17-ef67lp19-igualdade-racial-leis.md"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
distribuicao_gabarito: "12 A, 12 B, 12 C, 12 D, 12 E"
tempo_estimado_resolucao: "120-150 minutos"
status_de_revisao: "Homologado"
fonte_bibliografica: "ALMEIDA, Silvio Luiz de. Racismo Estrutural. São Paulo: Sueli Carneiro; Pólen, 2019; BRASIL. [Estatuto da Igualdade Racial (2010)]. Lei nº 12.288, de 20 de julho de 2010. Brasília, DF: Presidência da República, 2010; BRASIL. [Lei de Diretrizes e Bases da Educação Nacional (1996)]. Lei nº 10.639, de 9 de janeiro de 2003 (História e Cultura Afro-Brasileira). Brasília, DF: Presidência da República, 2003; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; GOMES, Nilma Lino. O Movimento Negro Educador: Saberes Construídos nas Lutas por Emancipação. Petrópolis: Vozes, 2017."
---

# Banco de Exercícios: Textos Legais e o Estatuto da Igualdade Racial

"""

    body = []
    for idx, (enunc, alts, res) in enumerate(raw_questions):
        q_num = idx + 1
        gab = gabaritos[idx]
        
        if q_num == 1:
            body.append("## Nível Básico (Questões 01 a 20)\n\n")
        elif q_num == 21:
            body.append("## Nível Intermediário (Questões 21 a 40)\n\n")
        elif q_num == 41:
            body.append("## Nível Difícil (Questões 41 a 60)\n\n")
            
        dif = "basico" if q_num <= 20 else ("intermediario" if q_num <= 40 else "dificil")
        tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF67LP17, EF67LP18, EF67LP19, EF69LP22 | dificuldade: {dif} | objeto: textos-legais-estatuto-igualdade-racial -->\n"
        body.append(tag)
        body.append(f"### Questão {q_num:02d}\n\n")
        body.append(f"{enunc}\n\n")
        
        for alt_letter, alt_text in zip("abcde", alts):
            body.append(f"{alt_letter}) {alt_text}\n")
        body.append("\n")
        
        body.append(f"> **Gabarito:** ({gab})\n>\n")
        if q_num <= 40:
            body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
        else:
            body.append(f"> **Resolução:** {res}\n\n")

    footer = """## Referências Bibliográficas

1. ALMEIDA, Silvio Luiz de. **Racismo Estrutural**. São Paulo: Sueli Carneiro; Pólen, 2019.
2. BRASIL. [Estatuto da Igualdade Racial (2010)]. **Lei nº 12.288, de 20 de julho de 2010**. Brasília, DF: Presidência da República, 2010.
3. BRASIL. [Lei de Diretrizes e Bases da Educação Nacional (1996)]. **Lei nº 10.639, de 9 de janeiro de 2003 (História e Cultura Afro-Brasileira)**. Brasília, DF: Presidência da República, 2003.
4. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
5. GOMES, Nilma Lino. **O Movimento Negro Educador: Saberes Construídos nas Lutas por Emancipação**. Petrópolis: Vozes, 2017.
"""

    return header + "".join(body) + footer

if __name__ == "__main__":
    validar_regras()
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 15!")
